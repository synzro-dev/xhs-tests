#!/usr/bin/env python3
"""Approval / execution key tools. Private keys live OUTSIDE the project.
  sign_tools.py keygen --out /secure/path/approver.key   # prints public key hex
  sign_tools.py sign-approval MANIFEST.json --shot S02 --key /secure/path/approver.key \
      --key-id approver-1 --approver '甲方爸爸（制作人）'
sign-approval fills approval + approval_signature in the manifest (digest recomputed first).
Only the producer runs this; generation agents must not hold the approver private key."""
import json,sys,os,datetime,secrets
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import ed25519
from gate_executor import manifest_digest,approval_payload,ROLES
def main():
    a=sys.argv[1:]
    if a and a[0]=="keygen":
        out=Path(a[a.index("--out")+1]); seed=secrets.token_bytes(32)
        out.write_text(seed.hex()); out.chmod(0o600)
        print("public_key_hex",ed25519.keypair(seed)[1].hex()); return 0
    if a and a[0]=="sign-approval":
        mpath=Path(a[1]); m=json.loads(mpath.read_text())
        opt=lambda n:a[a.index(n)+1]
        shot=opt("--shot"); keyfile=Path(opt("--key"))
        if mpath.parent.resolve() in keyfile.resolve().parents:
            print("BLOCK [KEY_IN_PROJECT] approver private key inside project"); return 2
        seed=bytes.fromhex(keyfile.read_text().strip())
        m["manifest_digest"]=manifest_digest(m)
        now=datetime.datetime.now(datetime.timezone.utc).isoformat()
        for s in m["shots"]:
            if s["shot_id"]!=shot: continue
            s["approval"].update({"status":"APPROVED","approver":opt("--approver"),"approval_time":now,
                "manifest_version":"R05","manifest_digest":m["manifest_digest"],
                "approved_file_hashes":{r:s["images"][r]["sha256"] for r in ROLES}})
            sig={"key_id":opt("--key-id"),"approver":opt("--approver"),"approval_time":now,"status":"APPROVED",
                 "episode_id":m["episode_id"],"shot_id":shot,"manifest_digest":m["manifest_digest"],
                 "D07_version":s["approval"]["D07_version"],
                 "image_hashes":{r:s["images"][r]["sha256"] for r in ROLES},
                 "sizes":{r:[s["images"][r]["width"],s["images"][r]["height"]] for r in ROLES},
                 "aspect_ratio":m["project_aspect_ratio"],"character_position":s["composition"]["character_position"],
                 "crowd_plan":s["crowd_plan"]}
            sig["signature"]=ed25519.sign(approval_payload(sig),seed).hex()
            s["approval_signature"]=sig
        mpath.write_text(json.dumps(m,ensure_ascii=False,indent=1))
        print("signed",shot,"digest",m["manifest_digest"]); return 0
    print(__doc__); return 2
if __name__=="__main__": sys.exit(main())
