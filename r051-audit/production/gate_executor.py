#!/usr/bin/env python3
"""R05 unified production gate executor - SOLE production entry. Exit 0 PASS, 2 BLOCK.
P0: Ed25519 approval signatures + one-time signed execution credentials (no env-token trust).
P1: JSON Schema in-chain, dependency registry/STALE, path containment, immutable snapshot.
Usage:
  gate_executor.py MANIFEST.json                      # check only
  gate_executor.py MANIFEST.json --prepare --task-id ID --authorized-by NAME -- CMD...
  gate_executor.py MANIFEST.json --run-snapshot SNAPDIR -- CMD...
  gate_executor.py MANIFEST.json --exec --task-id ID --authorized-by NAME -- CMD...
Execution signing key: env GATE_EXEC_PRIVATE_KEY=<file with 64-hex seed, OUTSIDE project>,
GATE_EXEC_KEY_ID=<key id in trusted_keys.json>. Trusted config: env GATE_TRUSTED_KEYS or
trusted_keys.json beside this file. Fail-closed on any missing piece."""
import json,hashlib,sys,re,os,subprocess,datetime,copy,shutil,secrets
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import ed25519,trust_root,generator_whitelist
VERSION="R05.1-1.1.0"; SCHEMA_VERSION="R05.1-1.1.0"
ROLES=["first_frame","key_frame","last_frame","storyboard","camera_map"]
THRESHOLDS={"actions":3,"characters":4,"scene_changes":1,"prop_interactions":2,"effects":2,"dialogue_cps":4.0}
def sha_bytes(b): return hashlib.sha256(b).hexdigest()
def sha(p): return sha_bytes(Path(p).read_bytes())
def canon(o): return json.dumps(o,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()
def manifest_digest(m):
    c=copy.deepcopy({k:v for k,v in m.items() if k!="manifest_digest"})
    for s in c.get("shots",[]):
        s.pop("approval",None); s.pop("approval_signature",None)  # covered by approval signature payload
    return sha_bytes(canon(c))
def approval_payload(sig): return canon({k:v for k,v in sig.items() if k!="signature"})
def credential_payload(c): return canon({k:v for k,v in c.items() if k!="signature"})
def trusted():
    return trust_root.load_trusted()
def img_size(p):
    try:
        from PIL import Image
        with Image.open(p) as im: im.verify()
        with Image.open(p) as im: return im.size
    except Exception: return None
def within(root,p):
    try: Path(p).resolve().relative_to(Path(root).resolve()); return True
    except ValueError: return False
def check(mpath):
    B=[]; mpath=Path(mpath); base=mpath.parent.resolve()
    try: m=json.loads(mpath.read_text())
    except Exception as e: return [("MANIFEST_UNREADABLE",str(e))],None
    # --- P1-01 schema in-chain, pinned hash ---
    try:
        cfg,_=trusted()
    except trust_root.TrustError as e:
        return [(e.code,str(e))],m
    except Exception as e:
        return [("TRUSTED_KEYS_MISSING",str(e))],m
    schema_path=Path(__file__).parent/"gate-manifest.schema.json"
    if not schema_path.is_file(): B.append(("SCHEMA_MISSING",str(schema_path)))
    elif cfg.get("schema_sha256")!=sha(schema_path): B.append(("SCHEMA_TAMPERED","schema sha != trusted config"))
    else:
        try:
            import jsonschema
            schema=json.loads(schema_path.read_text())
            if schema.get("version")!=SCHEMA_VERSION: B.append(("SCHEMA_VERSION",schema.get("version")))
            v=jsonschema.Draft7Validator(schema)
            for e in sorted(v.iter_errors(m),key=lambda x:list(x.path)):
                B.append(("SCHEMA_INVALID",f"{'/'.join(map(str,e.path))}: {e.message[:160]}"))
        except ImportError: B.append(("SCHEMA_VALIDATOR_MISSING","jsonschema not installed"))
    if B and any(c.startswith("SCHEMA") for c,_ in B): return B,m
    if m.get("manifest_version")!="R05": B.append(("GATE_VERSION","manifest_version != R05"))
    if m.get("manifest_digest")!=manifest_digest(m): B.append(("MANIFEST_TAMPERED","manifest_digest mismatch"))
    root=(base/(m.get("authorized_root") or ".")).resolve()
    if not within(base,root): B.append(("PATH_ESCAPE","authorized_root outside manifest dir")); root=base
    ar=m.get("project_aspect_ratio") or [16,9]; shots=m.get("shots") or []
    if len(shots)>40: B.append(("COMPLEXITY_SHOTS",f"{len(shots)}>40"))
    byid={s.get("shot_id"):s for s in shots}
    upstream={}
    for a in m.get("upstream_assets") or []:
        p=(base/a["path"]).resolve()
        if not within(root,p): B.append(("PATH_ESCAPE",f"upstream {a['asset_id']} {a['path']}")); continue
        if not p.is_file(): B.append(("UPSTREAM_NOT_FOUND",a["asset_id"])); continue
        upstream[a["asset_id"]]=sha(p)
        # declared sha is approval-time baseline; drift handled via dependency STALE, not here
    registry=m.get("dependency_registry") or {}
    for s in shots:
        sid=s.get("shot_id") or "?"; imgs=s.get("images") or {}; seen={}
        for role in ROLES:
            e=imgs.get(role) or {}
            if e.get("shot_id")!=sid: B.append(("IMG_SHOT_MISMATCH",f"{sid} {role}"))
            p=(base/(e.get("path") or "")).resolve()
            if not within(root,p): B.append(("PATH_ESCAPE",f"{sid} {role} {e.get('path')}")); continue
            if not p.is_file(): B.append(("IMG_NOT_FOUND",f"{sid} {role}")); continue
            actual=sha(p)
            if actual!=e.get("sha256"): B.append(("IMG_SHA_MISMATCH",f"{sid} {role}"))
            if actual in seen: B.append(("IMG_DUPLICATE_CONTENT",f"{sid} {role}={seen[actual]}"))
            seen[actual]=role; sz=img_size(p)
            if sz is None: B.append(("IMG_UNREADABLE",f"{sid} {role}"))
            else:
                if list(sz)!=[e.get("width"),e.get("height")]: B.append(("IMG_SIZE_MISMATCH",f"{sid} {role} {sz}"))
                if abs(sz[0]/sz[1]-ar[0]/ar[1])>0.05: B.append(("IMG_ASPECT_MISMATCH",f"{sid} {role} {sz} vs {ar}"))
        comp=s.get("composition") or {}
        if comp.get("aspect_ratio")!=ar: B.append(("COMP_ASPECT",sid))
        # --- P0-02 signed approval ---
        ap=s.get("approval") or {}; sig=s.get("approval_signature") or {}
        if ap.get("status")!="APPROVED": B.append(("APPROVAL_NOT_APPROVED",f"{sid} {ap.get('status')}"))
        if ap.get("manifest_version")!="R05": B.append(("APPROVAL_OLD_VERSION",sid))
        if ap.get("manifest_digest")!=m.get("manifest_digest"): B.append(("APPROVAL_MANIFEST_UNBOUND",sid))
        for role in ROLES:
            if (ap.get("approved_file_hashes") or {}).get(role)!=(imgs.get(role) or {}).get("sha256"):
                B.append(("APPROVAL_SHA_UNBOUND",f"{sid} {role}"))
        key,kst=trust_root.key_status(cfg,"approver_keys",sig.get("key_id"))
        if not key: B.append(("APPROVAL_KEY_UNTRUSTED",f"{sid} key_id={sig.get('key_id')}"))
        elif kst!="active": B.append(("APPROVAL_KEY_REVOKED",f"{sid} {sig.get('key_id')}"))
        else:
            if sig.get("approver")!=key.get("approver") or ap.get("approver")!=key.get("approver"):
                B.append(("APPROVAL_IDENTITY_MISMATCH",sid))
            expect={"episode_id":m.get("episode_id"),"shot_id":sid,"manifest_digest":m.get("manifest_digest"),
                    "D07_version":ap.get("D07_version"),"status":"APPROVED","approver":ap.get("approver"),
                    "approval_time":ap.get("approval_time"),"aspect_ratio":ar,
                    "character_position":comp.get("character_position"),"crowd_plan":s.get("crowd_plan")}
            for k,v in expect.items():
                if sig.get(k)!=v: B.append(("APPROVAL_SCOPE_MISMATCH",f"{sid} {k}"))
            if sig.get("image_hashes")!={r:(imgs.get(r) or {}).get("sha256") for r in ROLES}:
                B.append(("APPROVAL_SCOPE_MISMATCH",f"{sid} image_hashes"))
            if sig.get("sizes")!={r:[(imgs.get(r) or {}).get("width"),(imgs.get(r) or {}).get("height")] for r in ROLES}:
                B.append(("APPROVAL_SCOPE_MISMATCH",f"{sid} sizes"))
            try: ok=ed25519.verify(bytes.fromhex(sig.get("signature") or ""),approval_payload(sig),bytes.fromhex(key["public_key_hex"]))
            except Exception: ok=False
            if not ok: B.append(("APPROVAL_SIGNATURE_INVALID",sid))
        # prompt
        pp=(base/(s.get("prompt_path") or "")).resolve()
        if not within(root,pp): B.append(("PATH_ESCAPE",f"{sid} prompt"))
        elif not pp.is_file(): B.append(("PROMPT_NOT_FOUND",sid))
        elif sha(pp)!=s.get("prompt_sha256"): B.append(("PROMPT_SHA_MISMATCH",sid))
        else:
            t=pp.read_text(errors="ignore"); secs=["subject_definitions","summary","retention_analysis","detailed_description","overall_soundscape","non_diegetic_music"]
            idx=[t.find(x) for x in secs]
            if -1 in idx or idx!=sorted(idx): B.append(("PROMPT_SECTIONS",sid))
            elif not 350<=len(t[idx[3]:idx[4]].split())<=500: B.append(("PROMPT_WORDS",sid))
        if s.get("camera_mode") in ("MOVE","COMPOUND") and not s.get("movement_exception_id"): B.append(("CAM_MOVE_UNREGISTERED",sid))
        cx=s.get("complexity") or {}
        for k,lim in THRESHOLDS.items():
            if cx.get(k) is not None and cx[k]>lim: B.append((f"COMPLEXITY_{k.upper()}",f"{sid} {k}={cx[k]}>{lim}"))
        if not s.get("no_dialogue"):
            lines=s.get("dialogue_lines") or []
            if not lines or all(not re.search(r"[\u4e00-\u9fff]",x) for x in lines): B.append(("DIALOGUE_EMPTY",sid))
            win=s.get("dialogue_window_seconds") or 0
            if win and sum(len(x) for x in lines)/win>4: B.append(("DIALOGUE_TOO_FAST",sid))
        # --- P1-02 dependency registry / STALE ---
        if sid not in registry: B.append(("DEP_REGISTRY_MISSING",sid)); reg=[]
        else: reg=registry[sid]
        if sorted(s.get("depends_on") or [])!=sorted(reg):
            B.append(("DEP_DECLARATION_MISMATCH",f"{sid} depends_on={s.get('depends_on')} registry={reg}"))
        dh=s.get("dependency_hashes") or {}
        if sorted(dh)!=sorted(reg): B.append(("DEP_HASHES_MISMATCH",sid))
        for dep in reg:
            if dep in upstream: cur=upstream[dep]
            elif dep in byid:
                up=byid[dep]; cur=sha_bytes(canon({r:(up.get("images") or {}).get(r,{}).get("sha256") for r in ROLES}))
            else: B.append(("STALE_DEP_MISSING",f"{sid}->{dep}")); continue
            if dh.get(dep)!=cur: B.append(("STALE_DOWNSTREAM",f"{sid} upstream changed: {dep}"))
    return B,m
def report(B):
    for c,msg in B: print(f"BLOCK [{c}] {msg}")
    return 2
def prepare(mpath,task_id,by,cmd):
    B,m=check(mpath)
    if B: return report(B),None
    try: entry=generator_whitelist.validate_argv(cmd)
    except generator_whitelist.WLError as e: print(f"BLOCK [{e.code}] {e}"); return 2,None
    cfg,_=trusted(); base=Path(mpath).parent.resolve()
    key_id=os.environ.get("GATE_EXEC_KEY_ID") or ""; key,kst=trust_root.key_status(cfg,"executor_keys",key_id)
    if key and kst!="active": print(f"BLOCK [EXEC_KEY_REVOKED] {key_id}"); return 2,None
    keyfile=os.environ.get("GATE_EXEC_PRIVATE_KEY") or ""
    if not key or key.get("identity")!=by: print(f"BLOCK [EXEC_UNAUTHORIZED] {by} key={key_id}"); return 2,None
    if not keyfile or not Path(keyfile).is_file(): print("BLOCK [EXEC_NO_KEY] GATE_EXEC_PRIVATE_KEY missing"); return 2,None
    if within(base,Path(keyfile).resolve()): print("BLOCK [EXEC_KEY_IN_PROJECT] private key inside project dir"); return 2,None
    seed=bytes.fromhex(Path(keyfile).read_text().strip())
    snap_id=task_id+"-"+secrets.token_hex(4); snap=base/".gate_snapshots"/snap_id; snap.mkdir(parents=True)
    files={}
    rels=[Path(mpath).name]
    for s in m["shots"]:
        rels += [s["images"][r]["path"] for r in ROLES]+[s["prompt_path"]]
    rels += [a["path"] for a in m.get("upstream_assets") or []]
    for rel in sorted(set(rels)):
        dst=snap/rel; dst.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(base/rel,dst); files[rel]=sha(dst)
    now=datetime.datetime.now(datetime.timezone.utc)
    cred={"task_id":task_id,"manifest_digest":m["manifest_digest"],"manifest_version":m["manifest_version"],
          "approval_signature_hashes":{s["shot_id"]:sha_bytes(canon(s["approval_signature"])) for s in m["shots"]},
          "executor_identity":by,"issued_at":now.isoformat(),"expires_at":(now+datetime.timedelta(minutes=10)).isoformat(),
          "nonce":secrets.token_hex(16),"allowed_generator":entry["name"],
          "generator_path":str(Path(cmd[1]).resolve()),"generator_sha256":entry["sha256"],
          "whitelist_version":generator_whitelist.load().get("version"),
          "argv":cmd,"argv_hash":generator_whitelist.argv_hash(cmd),
          "credential_id":secrets.token_hex(8),
          "params_hash":sha_bytes(canon(cmd[2:])),"snapshot_id":snap_id,"key_id":key_id}
    cred["signature"]=ed25519.sign(credential_payload(cred),seed).hex()
    (snap/"credential.json").write_text(json.dumps(cred,indent=1))
    (snap/"snapshot.json").write_text(json.dumps({"snapshot_id":snap_id,"manifest_digest":m["manifest_digest"],"files":files},indent=1))
    for p in snap.rglob("*"):
        if p.is_file(): p.chmod(0o444)
    print(f"PASS gate {VERSION} prepare snapshot={snap} task={task_id}")
    return 0,snap
def run_snapshot(mpath,snap,cmd):
    snap=Path(snap); base=Path(mpath).parent.resolve()
    B,m=check(mpath)  # re-validate originals at execution time (TOCTOU)
    if B: return report(B)
    try:
        cred=json.loads((snap/"credential.json").read_text()); meta=json.loads((snap/"snapshot.json").read_text())
    except Exception as e: print(f"BLOCK [SNAPSHOT_UNREADABLE] {e}"); return 2
    if cred.get("manifest_digest")!=m["manifest_digest"] or meta.get("manifest_digest")!=m["manifest_digest"]:
        print("BLOCK [SNAPSHOT_MANIFEST_MISMATCH] originals changed after prepare"); return 2
    for rel,h in (meta.get("files") or {}).items():
        p=snap/rel
        if not p.is_file() or sha(p)!=h: print(f"BLOCK [SNAPSHOT_TAMPERED] {rel}"); return 2
    if not cmd: print("BLOCK [EXEC_NO_CMD]"); return 2
    try: entry=generator_whitelist.validate_argv(cmd)
    except generator_whitelist.WLError as e: print(f"BLOCK [{e.code}] {e}"); return 2
    if cred.get("argv_hash")!=generator_whitelist.argv_hash(cmd) or cred.get("generator_sha256")!=entry["sha256"]:
        print("BLOCK [EXEC_ARGV_MISMATCH] actual argv != authorized argv"); return 2
    env=dict(os.environ,GATE_CREDENTIAL=str(snap/"credential.json"),GATE_SNAPSHOT_DIR=str(snap),
             GATE_MANIFEST_DIGEST=m["manifest_digest"])
    env.pop("GATE_PASS_TOKEN",None)
    print("EXEC snapshot",snap,"cmd",cmd)
    rc=subprocess.run(cmd,env=env,cwd=snap).returncode
    for rel,h in (meta.get("files") or {}).items():
        if not (snap/rel).is_file() or sha(snap/rel)!=h:
            print(f"BLOCK [SNAPSHOT_TAMPERED_DURING_EXEC] {rel}"); return 2
    return rc
def main():
    a=sys.argv[1:]
    if not a: print(__doc__); return 2
    mpath=a[0]
    def opt(name):
        return a[a.index(name)+1] if name in a and a.index(name)+1<len(a) else None
    cmd=a[a.index("--")+1:] if "--" in a else []
    if "--prepare" in a:
        rc,_=prepare(mpath,opt("--task-id") or "task",opt("--authorized-by"),cmd); return rc
    if "--run-snapshot" in a:
        return run_snapshot(mpath,opt("--run-snapshot"),cmd)
    if "--exec" in a:
        rc,snap=prepare(mpath,opt("--task-id") or "task",opt("--authorized-by"),cmd)
        return rc if rc else run_snapshot(mpath,snap,cmd)
    B,m=check(mpath)
    if B: return report(B)
    print(f"PASS gate {VERSION} {mpath}"); return 0
if __name__=="__main__": sys.exit(main())
