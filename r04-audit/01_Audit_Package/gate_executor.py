#!/usr/bin/env python3
"""R04 unified production gate executor - sole entry. Exit 0 PASS, 2 BLOCK."""
import json,hashlib,sys,re,os,subprocess,datetime
from pathlib import Path
VERSION="R04-1.0.0"
ROLES=["first_frame","key_frame","last_frame","storyboard","camera_map"]
THRESHOLDS={"actions":3,"characters":4,"scene_changes":1,"prop_interactions":2,"effects":2,"dialogue_cps":4.0}  # source: skill S43/S44.6, uncalibrated=pending validation
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def manifest_digest(m):
 import copy; c=copy.deepcopy({k:v for k,v in m.items() if k!="manifest_digest"})
 for s in c.get("shots",[]): (s.get("approval") or {}).pop("manifest_digest",None)
 return hashlib.sha256(json.dumps(c,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
def img_size(p):
 try:
  from PIL import Image
  with Image.open(p) as im: im.verify()
  with Image.open(p) as im: return im.size
 except Exception: return None
def check(mpath):
 m=json.loads(Path(mpath).read_text()); base=Path(mpath).parent; B=[]  # (code,msg)
 if m.get("manifest_version")!="R04": B.append(("GATE_VERSION","manifest_version != R04"))
 if m.get("manifest_digest")!=manifest_digest(m): B.append(("MANIFEST_TAMPERED","manifest_digest mismatch"))
 auth=m.get("authorized_approvers") or []
 cfg=Path(__file__).parent/"authorized_approvers.json"
 if cfg.is_file(): auth=json.loads(cfg.read_text()).get("authorized_approvers",auth)
 ar=m.get("project_aspect_ratio") or [16,9]
 shots=m.get("shots") or []
 if not shots: B.append(("GATE_EMPTY","no shots"))
 if len(shots)>40: B.append(("COMPLEXITY_SHOTS",f"shots {len(shots)}>40"))
 byid={s.get("shot_id"):s for s in shots}
 for s in shots:
  sid=s.get("shot_id") or "?"
  imgs=s.get("images") or {}; seen={}
  for role in ROLES:
   e=imgs.get(role)
   if not e: B.append((f"IMG_MISSING_{role.upper()}",f"{sid} missing {role}")); continue
   for f in ["path","sha256","width","height","shot_id"]:
    if e.get(f) in (None,""): B.append(("IMG_FIELD_MISSING",f"{sid} {role}.{f}"))
   if e.get("shot_id")!=sid: B.append(("IMG_SHOT_MISMATCH",f"{sid} {role} shot_id={e.get('shot_id')}"))
   p=base/(e.get("path") or "")
   if not p.is_file(): B.append(("IMG_NOT_FOUND",f"{sid} {role} {e.get('path')}")); continue
   actual=sha(p)
   if actual!=e.get("sha256"): B.append(("IMG_SHA_MISMATCH",f"{sid} {role}"))
   if actual in seen: B.append(("IMG_DUPLICATE_CONTENT",f"{sid} {role} same content as {seen[actual]}"))
   seen[actual]=role
   sz=img_size(p)
   if sz is None: B.append(("IMG_UNREADABLE",f"{sid} {role}"))
   else:
    if list(sz)!=[e.get("width"),e.get("height")]: B.append(("IMG_SIZE_MISMATCH",f"{sid} {role} actual {sz}"))
    if abs(sz[0]/sz[1]-ar[0]/ar[1])>0.05: B.append(("IMG_ASPECT_MISMATCH",f"{sid} {role} {sz} vs {ar}"))
  comp=s.get("composition") or {}
  if not comp.get("character_position"): B.append(("COMP_MISSING",f"{sid} character_position"))
  if comp.get("aspect_ratio")!=ar: B.append(("COMP_ASPECT",f"{sid} composition aspect"))
  ap=s.get("approval") or {}
  if ap.get("status")!="APPROVED": B.append(("APPROVAL_NOT_APPROVED",f"{sid} {ap.get('status')}"))
  if not ap.get("approver"): B.append(("APPROVAL_NO_APPROVER",sid))
  elif ap["approver"] not in auth: B.append(("APPROVAL_UNAUTHORIZED",f"{sid} {ap['approver']}"))
  if not ap.get("approval_time"): B.append(("APPROVAL_NO_TIME",sid))
  if ap.get("manifest_version")!="R04": B.append(("APPROVAL_OLD_VERSION",sid))
  if ap.get("manifest_digest")!=m.get("manifest_digest"): B.append(("APPROVAL_MANIFEST_UNBOUND",sid))
  ah=ap.get("approved_file_hashes") or {}
  for role in ROLES:
   e=imgs.get(role) or {}
   if ah.get(role)!=e.get("sha256"): B.append(("APPROVAL_SHA_UNBOUND",f"{sid} {role}"))
  # prompt
  pp=base/(s.get("prompt_path") or "")
  if not pp.is_file(): B.append(("PROMPT_NOT_FOUND",sid))
  elif sha(pp)!=s.get("prompt_sha256"): B.append(("PROMPT_SHA_MISMATCH",sid))
  else:
   t=pp.read_text(errors="ignore"); secs=["subject_definitions","summary","retention_analysis","detailed_description","overall_soundscape","non_diegetic_music"]
   idx=[t.find(x) for x in secs]
   if -1 in idx or idx!=sorted(idx): B.append(("PROMPT_SECTIONS",sid))
   else:
    wc=len(t[idx[3]:idx[4]].split())
    if not 350<=wc<=500: B.append(("PROMPT_WORDS",f"{sid} {wc}"))
  if s.get("camera_mode") in ("MOVE","COMPOUND") and not s.get("movement_exception_id"): B.append(("CAM_MOVE_UNREGISTERED",sid))
  if s.get("camera_mode") not in ("LOCK","MOVE","COMPOUND"): B.append(("CAM_MODE",sid))
  if not s.get("composition_anchor") or not s.get("crowd_plan"): B.append(("ANCHOR_MISSING",sid))
  cx=s.get("complexity") or {}
  for k,lim in THRESHOLDS.items():
   v=cx.get(k)
   if v is None: B.append(("COMPLEXITY_MISSING",f"{sid} {k}"))
   elif v>lim: B.append((f"COMPLEXITY_{k.upper()}",f"{sid} {k}={v}>{lim}"))
  if not s.get("no_dialogue"):
   lines=s.get("dialogue_lines") or []
   if not lines or all(not re.search(r"[\u4e00-\u9fff]",x) for x in lines): B.append(("DIALOGUE_EMPTY",sid))
   win=s.get("dialogue_window_seconds") or 0
   if win and sum(len(x) for x in lines)/win>4: B.append(("DIALOGUE_TOO_FAST",sid))
  # STALE cascade: dependency_hashes must match upstream current image-set hash
  for dep,expected in (s.get("dependency_hashes") or {}).items():
   up=byid.get(dep)
   if not up: B.append(("STALE_DEP_MISSING",f"{sid}->{dep}")); continue
   cur=hashlib.sha256(json.dumps({r:(up.get("images") or {}).get(r,{}).get("sha256") for r in ROLES},sort_keys=True).encode()).hexdigest()
   if cur!=expected: B.append(("STALE_DOWNSTREAM",f"{sid} depends on changed {dep}"))
 return B
def main():
 a=sys.argv[1:]
 if not a: print("usage: gate_executor.py MANIFEST [--exec --authorized-by NAME -- CMD...]"); return 2
 mpath=a[0]; blocks=check(mpath)
 if blocks:
  for c,msg in blocks: print(f"BLOCK [{c}] {msg}")
  return 2
 print(f"PASS gate {VERSION} {mpath}")
 if "--exec" in a:
  i=a.index("--exec"); rest=a[i+1:]
  by=None
  if "--authorized-by" in rest: by=rest[rest.index("--authorized-by")+1]
  m=json.loads(Path(mpath).read_text())
  cfg=Path(__file__).parent/"authorized_approvers.json"
  auth=json.loads(cfg.read_text())["authorized_approvers"] if cfg.is_file() else m.get("authorized_approvers",[])
  if by not in auth: print(f"BLOCK [EXEC_UNAUTHORIZED] {by}"); return 2
  if "--" not in rest: print("BLOCK [EXEC_NO_CMD]"); return 2
  cmd=rest[rest.index("--")+1:]
  token=hashlib.sha256((m["manifest_digest"]+by+datetime.datetime.now(datetime.timezone.utc).isoformat()).encode()).hexdigest()
  env=dict(os.environ,GATE_PASS_TOKEN=token,GATE_MANIFEST_DIGEST=m["manifest_digest"])
  print("EXEC authorized, running:",cmd)
  return subprocess.run(cmd,env=env).returncode
 return 0
if __name__=="__main__": sys.exit(main())
