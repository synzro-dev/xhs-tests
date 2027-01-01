#!/usr/bin/env python3
import json,os,sys,shutil,subprocess,hashlib,copy,datetime
from pathlib import Path
sys.path.insert(0,"<workspace>/your_files/短剧生产系统V2/production")
import ed25519
from gate_executor import manifest_digest,approval_payload,credential_payload,canon,ROLES
PROD=Path("<workspace>/your_files/短剧生产系统V2/production")
ROOT=Path("/tmp/r05work"); KEYS=Path("/tmp/r05keys")
LOGS=Path("<workspace>/your_files/R05_DELIVERY/test-logs")
from PIL import Image
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def img(p,color): p.parent.mkdir(parents=True,exist_ok=True); Image.new("RGB",(320,180),color).save(p)
def prompt_text():
    return ("subject_definitions a b\nsummary c\nretention_analysis d\ndetailed_description "
            +" ".join(["word"]*400)+"\noverall_soundscape e\nnon_diegetic_music N/A\n")
def build_base():
    if ROOT.exists(): shutil.rmtree(ROOT)
    if KEYS.exists(): shutil.rmtree(KEYS)
    KEYS.mkdir(parents=True); base=ROOT/"base"; base.mkdir(parents=True)
    seeds={}
    for name in ["approver","executor"]:
        seed=hashlib.sha256(("r05-test-"+name).encode()).digest(); seeds[name]=seed
        (KEYS/f"{name}.key").write_text(seed.hex())
    cfg={"version":"R05-1.0.0","schema_sha256":sha(PROD/"gate-manifest.schema.json"),
         "approver_keys":{"approver-1":{"approver":"甲方爸爸（制作人）","public_key_hex":ed25519.keypair(seeds["approver"])[1].hex()}},
         "executor_keys":{"executor-1":{"identity":"甲方爸爸（制作人）","public_key_hex":ed25519.keypair(seeds["executor"])[1].hex()}}}
    (KEYS/"trusted_keys.json").write_text(json.dumps(cfg,ensure_ascii=False))
    for aid,kind in [("script","script"),("character","character"),("prop","prop"),("storyboard_up","storyboard")]:
        (base/f"{aid}.txt").write_text(aid+" v1")
    shots=[]
    for i,sid in enumerate(["S01","S02"]):
        images={}
        for j,role in enumerate(ROLES):
            rel=f"{sid}/{role}.jpg"; img(base/rel,(30+i*90,40+j*40,200-j*30))
            images[role]={"path":rel,"sha256":sha(base/rel),"width":320,"height":180,"shot_id":sid}
        (base/f"{sid}/prompt.txt").write_text(prompt_text())
        shots.append({"shot_id":sid,"images":images,
            "composition":{"aspect_ratio":[16,9],"character_position":"阿智左巴蒂右"},
            "crowd_plan":"群演虚化","composition_anchor":"人占画高38%","camera_mode":"LOCK",
            "complexity":{"actions":1,"characters":2,"scene_changes":0,"prop_interactions":1,"effects":0,"dialogue_cps":3.0},
            "dialogue_lines":["进城买灯芯"],"dialogue_window_seconds":3,
            "prompt_path":f"{sid}/prompt.txt","prompt_sha256":sha(base/f"{sid}/prompt.txt"),
            "depends_on":[],"dependency_hashes":{},
            "approval":{"status":"PENDING_APPROVAL","approver":"","approval_time":"","manifest_version":"R05",
                        "D07_version":"D07-v1","manifest_digest":"0"*64,"approved_file_hashes":{}},
            "approval_signature":{"key_id":"none","approver":"","approval_time":"","status":"PENDING_APPROVAL",
                "episode_id":"EP06","shot_id":sid,"manifest_digest":"0"*64,"D07_version":"D07-v1",
                "image_hashes":{},"sizes":{},"aspect_ratio":[16,9],"character_position":"阿智左巴蒂右",
                "crowd_plan":"群演虚化","signature":"0"*128}})
    m={"manifest_version":"R05","episode_id":"EP06","project_aspect_ratio":[16,9],"authorized_root":".",
       "upstream_assets":[{"asset_id":a,"kind":k,"path":f"{a}.txt","sha256":sha(base/f"{a}.txt")}
                          for a,k in [("script","script"),("character","character"),("prop","prop"),("storyboard_up","storyboard")]],
       "dependency_registry":{"S01":["script","character","storyboard_up"],"S02":["script","prop","S01"]},
       "shots":shots,"manifest_digest":"0"*64}
    for s in shots:
        s["depends_on"]=list(m["dependency_registry"][s["shot_id"]])
    def dep_hash(dep):
        if dep in ("script","character","prop","storyboard_up"): return sha(base/f"{dep}.txt")
        up=[s for s in shots if s["shot_id"]==dep][0]
        return hashlib.sha256(canon({r:up["images"][r]["sha256"] for r in ROLES})).hexdigest()
    for s in shots: s["dependency_hashes"]={d:dep_hash(d) for d in s["depends_on"]}
    m["manifest_digest"]=manifest_digest(m)
    (base/"manifest.json").write_text(json.dumps(m,ensure_ascii=False,indent=1))
    env=dict(os.environ)
    for sid in ["S01","S02"]:
        r=subprocess.run([sys.executable,str(PROD/"sign_tools.py"),"sign-approval",str(base/"manifest.json"),
            "--shot",sid,"--key",str(KEYS/"approver.key"),"--key-id","approver-1","--approver","甲方爸爸（制作人）"],
            capture_output=True,text=True,env=env)
        assert r.returncode==0,r.stdout+r.stderr
    return base
BASE=build_base()
RESULTS=[]
def fresh(name):
    d=ROOT/name
    if d.exists(): shutil.rmtree(d)
    shutil.copytree(BASE,d)
    for x in [d/".gate_nonces.json",d/".gate_snapshots"]:
        if x.is_dir(): shutil.rmtree(x)
        elif x.exists(): x.unlink()
    return d
def env(extra=None):
    e=dict(os.environ,GATE_TRUSTED_KEYS=str(KEYS/"trusted_keys.json"),
           GATE_EXEC_PRIVATE_KEY=str(KEYS/"executor.key"),GATE_EXEC_KEY_ID="executor-1")
    e.pop("GATE_PASS_TOKEN",None); e.pop("GATE_CREDENTIAL",None)
    if extra: e.update(extra)
    return e
def run(name,expected,cmd,extra_env=None,cwd=None):
    r=subprocess.run(cmd,capture_output=True,text=True,env=env(extra_env),cwd=cwd)
    ok=(r.returncode==0) if expected=="PASS" else (r.returncode==2)
    RESULTS.append((name,expected,r.returncode,ok))
    LOGS.mkdir(parents=True,exist_ok=True)
    (LOGS/f"{name}.log").write_text(f"TEST {name}\nEXPECTED {expected}\nCMD {' '.join(map(str,cmd))}\nEXIT {r.returncode}\n--- STDOUT ---\n{r.stdout}--- STDERR ---\n{r.stderr}")
    print(name,expected,"exit",r.returncode,"OK" if ok else "** MISMATCH **", (r.stdout.strip().splitlines() or [""])[-1][:110])
    return r
def check_cmd(d,prod=PROD): return [sys.executable,str(prod/"gate_executor.py"),str(d/"manifest.json")]
def exec_cmd(d,by="甲方爸爸（制作人）",params=("--shot","S01")):
    return [sys.executable,str(PROD/"gate_executor.py"),str(d/"manifest.json"),"--exec","--task-id","t1",
            "--authorized-by",by,"--",sys.executable,str(PROD/"generator_stub.py"),*params]
def load(d): return json.loads((d/"manifest.json").read_text())
def save(d,m,redigest=True):
    if redigest: m["manifest_digest"]=manifest_digest(m)
    (d/"manifest.json").write_text(json.dumps(m,ensure_ascii=False,indent=1))
def resign(d):
    for sid in ["S01","S02"]:
        r=subprocess.run([sys.executable,str(PROD/"sign_tools.py"),"sign-approval",str(d/"manifest.json"),
            "--shot",sid,"--key",str(KEYS/"approver.key"),"--key-id","approver-1","--approver","甲方爸爸（制作人）"],
            capture_output=True,text=True,env=env()); assert r.returncode==0,r.stdout+r.stderr
def prepare(d,params=("--shot","S01")):
    r=subprocess.run([sys.executable,str(PROD/"gate_executor.py"),str(d/"manifest.json"),"--prepare","--task-id","t1",
        "--authorized-by","甲方爸爸（制作人）","--",sys.executable,str(PROD/"generator_stub.py"),*params],
        capture_output=True,text=True,env=env()); assert r.returncode==0,r.stdout+r.stderr
    snap=sorted((d/".gate_snapshots").iterdir())[-1]; return snap
def gen_direct(d,snap=None,params=("--shot","S01"),extra=None):
    e={}
    if snap:
        e={"GATE_CREDENTIAL":str(snap/"credential.json"),"GATE_SNAPSHOT_DIR":str(snap),
           "GATE_MANIFEST_DIGEST":load(d)["manifest_digest"],"GATE_NONCE_REGISTRY":str(d/".gate_nonces.json")}
    if extra: e.update(extra)
    return [sys.executable,str(PROD/"generator_stub.py"),*params],e

# T01-T21 regression
d=fresh("T01"); run("T01","PASS",check_cmd(d))
d=fresh("T02"); shutil.copy2(d/"S01/storyboard.jpg",d/"S01/camera_map.jpg"); m=load(d); m["shots"][0]["images"]["camera_map"]["sha256"]=sha(d/"S01/camera_map.jpg"); save(d,m); resign(d); run("T02","BLOCK",check_cmd(d))
for t,role in [("T03","storyboard"),("T04","camera_map")]:
    d=fresh(t); img(d/f"S01/{role}.jpg",(255,0,0)); run(t,"BLOCK",check_cmd(d))
d=fresh("T05"); m=load(d); m["shots"][0]["approval"]["approved_file_hashes"]["storyboard"]="a"*64; save(d,m); run("T05","BLOCK",check_cmd(d))
d=fresh("T06"); m=load(d); del m["shots"][0]["approval"]["approver"]; save(d,m); run("T06","BLOCK",check_cmd(d))
d=fresh("T07"); m=load(d); del m["shots"][0]["approval"]["approval_time"]; save(d,m); run("T07","BLOCK",check_cmd(d))
for t,role in [("T08","first_frame"),("T09","key_frame"),("T10","last_frame")]:
    d=fresh(t); m=load(d); del m["shots"][0]["images"][role]; save(d,m); run(t,"BLOCK",check_cmd(d))
d=fresh("T11"); (d/"S01/first_frame.jpg").write_bytes(b"not an image"); m=load(d); m["shots"][0]["images"]["first_frame"]["sha256"]=sha(d/"S01/first_frame.jpg"); save(d,m); resign(d); run("T11","BLOCK",check_cmd(d))
d=fresh("T12"); Image.new("RGB",(100,100),(9,9,9)).save(d/"S01/first_frame.jpg"); m=load(d); m["shots"][0]["images"]["first_frame"]["sha256"]=sha(d/"S01/first_frame.jpg"); save(d,m); resign(d); run("T12","BLOCK",check_cmd(d))
d=fresh("T13"); m=load(d); m["episode_id"]="EP99"; save(d,m,redigest=False); run("T13","BLOCK",check_cmd(d))
d=fresh("T14"); m=load(d); m["shots"][0]["approval"]["manifest_version"]="R04"; save(d,m); run("T14","BLOCK",check_cmd(d))
d=fresh("T15"); (d/"script.txt").write_text("script v2"); run("T15","BLOCK",check_cmd(d))
d=fresh("T16"); m=load(d); m["shots"][0]["complexity"]["actions"]=99; save(d,m); resign(d); run("T16","BLOCK",check_cmd(d))
d=fresh("T17"); cmd,e=gen_direct(d); run("T17","BLOCK",cmd,e)
d=fresh("T18"); run("T18","BLOCK",exec_cmd(d,by="路人甲"))
d=fresh("T19"); m=load(d); m["shots"][0]["images"]["storyboard"]["path"]="S01/nope.jpg"; save(d,m); resign(d); run("T19","BLOCK",check_cmd(d))
d=fresh("T20"); os.rename(d/"S01/storyboard.jpg",d/"S01/storyboard-renamed.jpg"); m=load(d); m["shots"][0]["images"]["storyboard"]["path"]="S01/storyboard-renamed.jpg"; save(d,m); resign(d); run("T20","PASS",check_cmd(d))
d=fresh("T21"); run("T21","PASS",exec_cmd(d))
# T22-T29 credential
d=fresh("T22"); cmd,e=gen_direct(d); run("T22","BLOCK",cmd,e)
d=fresh("T23"); cmd,e=gen_direct(d,extra={"GATE_PASS_TOKEN":"anything"}); run("T23","BLOCK",cmd,e)
d=fresh("T24"); snap=prepare(d); cred=json.loads((snap/"credential.json").read_text()); cred["signature"]="ab"*64; os.chmod(snap/"credential.json",0o644); (snap/"credential.json").write_text(json.dumps(cred)); cmd,e=gen_direct(d,snap); run("T24","BLOCK",cmd,e)
d=fresh("T25"); snap=prepare(d); cred=json.loads((snap/"credential.json").read_text())
cred["expires_at"]=(datetime.datetime.now(datetime.timezone.utc)-datetime.timedelta(hours=1)).isoformat()
seed=bytes.fromhex((KEYS/"executor.key").read_text()); cred["signature"]=ed25519.sign(credential_payload(cred),seed).hex()
os.chmod(snap/"credential.json",0o644); (snap/"credential.json").write_text(json.dumps(cred)); cmd,e=gen_direct(d,snap); run("T25","BLOCK",cmd,e)
d=fresh("T26"); snap=prepare(d); cmd,e=gen_direct(d,snap)
r1=subprocess.run(cmd,capture_output=True,text=True,env=env(e)); assert r1.returncode==0,r1.stdout
run("T26","BLOCK",cmd,e)
d=fresh("T27"); snap=prepare(d); cmd,e=gen_direct(d,snap,extra={"GATE_MANIFEST_DIGEST":"f"*64}); run("T27","BLOCK",cmd,e)
d=fresh("T28"); snap=prepare(d); cmd,e=gen_direct(d,snap,params=("--shot","S02")); run("T28","BLOCK",cmd,e)
d=fresh("T29"); run("T29","PASS",exec_cmd(d))
# T30-T37 approval signature
d=fresh("T30"); run("T30","PASS",check_cmd(d))
d=fresh("T31"); m=load(d); m["shots"][0]["approval"]["approver"]="甲方爸爸（制作人）"; m["shots"][0]["approval_signature"]["approver"]="伪造者"; save(d,m); run("T31","BLOCK",check_cmd(d))
d=fresh("T32"); m=load(d); m["shots"][0]["approval_signature"]["signature"]="cd"*64; save(d,m,redigest=False); run("T32","BLOCK",check_cmd(d))
d=fresh("T33"); m=load(d); m["shots"][0]["images"]["storyboard"]["sha256"]="b"*64; save(d,m); run("T33","BLOCK",check_cmd(d))
d=fresh("T34"); m=load(d); m["shots"][0]["approval_signature"]=copy.deepcopy(m["shots"][1]["approval_signature"]); save(d,m,redigest=False); run("T34","BLOCK",check_cmd(d))
d=fresh("T35"); m=load(d); m["shots"][0]["crowd_plan"]="改范围"; save(d,m); run("T35","BLOCK",check_cmd(d))
d=fresh("T36"); m=load(d); m["shots"][0]["approval"]["approver"]="别人"; m["shots"][0]["approval_signature"]["approver"]="别人"; save(d,m); run("T36","BLOCK",check_cmd(d))
d=fresh("T37"); m=load(d); m["shots"][0]["approval"]["D07_version"]="D07-v0"; save(d,m); run("T37","BLOCK",check_cmd(d))
# T38-T44 schema
d=fresh("T38"); run("T38","PASS",check_cmd(d))
d=fresh("T39"); m=load(d); del m["episode_id"]; save(d,m); run("T39","BLOCK",check_cmd(d))
d=fresh("T40"); m=load(d); m["shots"][0]["complexity"]["actions"]="many"; save(d,m); run("T40","BLOCK",check_cmd(d))
d=fresh("T41"); m=load(d); m["shots"][0]["approval"]["status"]="MAYBE"; save(d,m); run("T41","BLOCK",check_cmd(d))
d=fresh("T42"); m=load(d); m["shots"][0]["images"]["extra_role"]=copy.deepcopy(m["shots"][0]["images"]["storyboard"]); save(d,m); run("T42","BLOCK",check_cmd(d))
d=fresh("T43"); m=load(d); m["shots"][0]["complexity"]["luck"]=5; save(d,m); run("T43","BLOCK",check_cmd(d))
d=fresh("T44"); prod2=ROOT/"T44prod"; shutil.copytree(PROD,prod2); s=json.loads((prod2/"gate-manifest.schema.json").read_text()); s["title"]="tampered"; (prod2/"gate-manifest.schema.json").write_text(json.dumps(s)); run("T44","BLOCK",check_cmd(d,prod=prod2))
# T45-T51 STALE
for t,asset in [("T45","storyboard_up"),("T46","character"),("T47","prop")]:
    d=fresh(t); (d/f"{asset}.txt").write_text(asset+" v2"); run(t,"BLOCK",check_cmd(d))
d=fresh("T48"); m=load(d); del m["shots"][0]["depends_on"]; save(d,m); run("T48","BLOCK",check_cmd(d))
d=fresh("T49"); m=load(d); m["shots"][0]["dependency_hashes"]["script"]="e"*64; save(d,m); resign(d); run("T49","BLOCK",check_cmd(d))
d=fresh("T50"); (d/"character.txt").write_text("same name new content"); run("T50","BLOCK",check_cmd(d))
d=fresh("T51"); (d/"script.txt").write_text("script v2"); m=load(d)
for s in m["shots"]:
    if "script" in s["dependency_hashes"]: s["dependency_hashes"]["script"]=sha(d/"script.txt")
save(d,m); resign(d); run("T51","PASS",check_cmd(d))
# T52-T56 path
d=fresh("T52"); run("T52","PASS",check_cmd(d))
d=fresh("T53"); m=load(d); m["shots"][0]["images"]["storyboard"]["path"]="../outside.jpg"; save(d,m); resign(d); run("T53","BLOCK",check_cmd(d))
d=fresh("T54"); img(ROOT/"outside.jpg",(1,2,3)); m=load(d); e=m["shots"][0]["images"]["storyboard"]; e["path"]="../outside.jpg"; e["sha256"]=sha(ROOT/"outside.jpg"); save(d,m); resign(d); run("T54","BLOCK",check_cmd(d))
d=fresh("T55"); img(ROOT/"outside2.jpg",(4,5,6)); os.symlink(ROOT/"outside2.jpg",d/"S01/link.jpg"); m=load(d); e=m["shots"][0]["images"]["storyboard"]; e["path"]="S01/link.jpg"; e["sha256"]=sha(ROOT/"outside2.jpg"); save(d,m); resign(d); run("T55","BLOCK",check_cmd(d))
d=fresh("T56"); (ROOT/"outside-prompt.txt").write_text(prompt_text()); m=load(d); m["shots"][0]["prompt_path"]="../outside-prompt.txt"; m["shots"][0]["prompt_sha256"]=sha(ROOT/"outside-prompt.txt"); save(d,m); resign(d); run("T56","BLOCK",check_cmd(d))
# T57-T61 snapshot TOCTOU
def run_snap_cmd(d,snap):
    return [sys.executable,str(PROD/"gate_executor.py"),str(d/"manifest.json"),"--run-snapshot",str(snap),
            "--",sys.executable,str(PROD/"generator_stub.py"),"--shot","S01"]
d=fresh("T57"); snap=prepare(d); img(d/"S01/storyboard.jpg",(255,255,0)); run("T57","BLOCK",run_snap_cmd(d,snap))
d=fresh("T58"); snap=prepare(d); m=load(d); m["episode_id"]="EP99"; save(d,m); run("T58","BLOCK",run_snap_cmd(d,snap))
d=fresh("T59"); snap=prepare(d); (d/"S01/prompt.txt").write_text(prompt_text()+"tamper"); run("T59","BLOCK",run_snap_cmd(d,snap))
d=fresh("T60"); tamper=d/"tamper_then_gen.py"
tamper.write_text("import os,sys,subprocess\nfrom pathlib import Path\nsnap=Path(os.environ['GATE_SNAPSHOT_DIR'])\np=snap/'S01/storyboard.jpg'; p.chmod(0o644); p.write_bytes(b'tampered')\n"
  f"sys.exit(subprocess.run([sys.executable,{str(PROD/'generator_stub.py')!r},'--shot','S01']).returncode)\n")
r=subprocess.run([sys.executable,str(PROD/"gate_executor.py"),str(d/"manifest.json"),"--exec","--task-id","t1",
    "--authorized-by","甲方爸爸（制作人）","--",sys.executable,str(tamper)],capture_output=True,text=True,env=env())
RESULTS.append(("T60","BLOCK",r.returncode,r.returncode==2)); LOGS.mkdir(parents=True,exist_ok=True)
(LOGS/"T60.log").write_text(f"TEST T60\nEXPECTED BLOCK\nEXIT {r.returncode}\n--- STDOUT ---\n{r.stdout}--- STDERR ---\n{r.stderr}")
print("T60 BLOCK exit",r.returncode)
d=fresh("T61"); snap=prepare(d); run("T61","PASS",run_snap_cmd(d,snap))
# Composites
d=fresh("COMP-A"); img(d/"S01/storyboard.jpg",(0,255,255)); m=load(d); m["shots"][0]["images"]["storyboard"]["sha256"]=sha(d/"S01/storyboard.jpg"); save(d,m); run("COMP-A","BLOCK",exec_cmd(d))
d=fresh("COMP-B"); cmd,e=gen_direct(d,extra={"GATE_PASS_TOKEN":"forged"}); run("COMP-B","BLOCK",cmd,e)
d=fresh("COMP-C"); (d/"script.txt").write_text("script changed after lock"); run("COMP-C","BLOCK",check_cmd(d))
bad=[r for r in RESULTS if not r[3]]
print(f"\nTOTAL {len(RESULTS)} OK {len(RESULTS)-len(bad)} MISMATCH {bad}")
(LOGS/"SUMMARY.json").write_text(json.dumps([{"test":a,"expected":b,"exit":c,"ok":o} for a,b,c,o in RESULTS],indent=1))
sys.exit(1 if bad else 0)
