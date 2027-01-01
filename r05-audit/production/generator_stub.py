#!/usr/bin/env python3
"""Production generator entry (stub for the real H3/workstation/cloud generator).
R05 P0-01: independently verifies the signed one-time execution credential.
Env-token presence (GATE_PASS_TOKEN) is NOT authorization and is ignored.
Real generators (workstation API / cloud) MUST embed this same verification
server-side; see DEPLOY note on security boundary."""
import json,hashlib,sys,os,datetime
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import ed25519
def canon(o): return json.dumps(o,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()
def block(code,msg=""): print(f"BLOCK [{code}] {msg}"); return 2
def main():
    cred_path=os.environ.get("GATE_CREDENTIAL") or ""
    if not cred_path or not Path(cred_path).is_file():
        return block("EXEC_NO_CREDENTIAL","direct generator call without signed credential")
    try: cred=json.loads(Path(cred_path).read_text())
    except Exception as e: return block("EXEC_CREDENTIAL_UNREADABLE",str(e))
    cfg_path=os.environ.get("GATE_TRUSTED_KEYS") or str(Path(__file__).parent/"trusted_keys.json")
    try: cfg=json.loads(Path(cfg_path).read_text())
    except Exception as e: return block("TRUSTED_KEYS_MISSING",str(e))
    key=(cfg.get("executor_keys") or {}).get(cred.get("key_id") or "")
    if not key: return block("EXEC_KEY_UNTRUSTED",str(cred.get("key_id")))
    payload=canon({k:v for k,v in cred.items() if k!="signature"})
    try: ok=ed25519.verify(bytes.fromhex(cred.get("signature") or ""),payload,bytes.fromhex(key["public_key_hex"]))
    except Exception: ok=False
    if not ok: return block("EXEC_SIGNATURE_INVALID")
    if cred.get("executor_identity")!=key.get("identity"): return block("EXEC_IDENTITY_MISMATCH")
    now=datetime.datetime.now(datetime.timezone.utc)
    try: exp=datetime.datetime.fromisoformat(cred["expires_at"])
    except Exception: return block("EXEC_EXPIRY_INVALID")
    if now>exp: return block("EXEC_CREDENTIAL_EXPIRED",cred["expires_at"])
    if os.environ.get("GATE_MANIFEST_DIGEST")!=cred.get("manifest_digest"):
        return block("EXEC_MANIFEST_MISMATCH","credential bound to another manifest")
    if cred.get("params_hash")!=hashlib.sha256(canon(sys.argv[1:])).hexdigest():
        return block("EXEC_PARAMS_MISMATCH","parameters changed after authorization")
    snap=os.environ.get("GATE_SNAPSHOT_DIR") or ""
    if snap:
        try: meta=json.loads((Path(snap)/"snapshot.json").read_text())
        except Exception as e: return block("SNAPSHOT_UNREADABLE",str(e))
        if meta.get("snapshot_id")!=cred.get("snapshot_id"): return block("SNAPSHOT_MISMATCH")
        for rel,h in (meta.get("files") or {}).items():
            p=Path(snap)/rel
            if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=h:
                return block("SNAPSHOT_TAMPERED",rel)
    reg=Path(os.environ.get("GATE_NONCE_REGISTRY") or (Path(cred_path).parent/".gate_nonces.json"))
    consumed=json.loads(reg.read_text()) if reg.is_file() else []
    if cred.get("nonce") in consumed: return block("EXEC_NONCE_REUSED")
    consumed.append(cred["nonce"]); reg.write_text(json.dumps(consumed))
    print(f"GENERATOR RAN task={cred.get('task_id')} snapshot={cred.get('snapshot_id')} params={sys.argv[1:]}")
    return 0
if __name__=="__main__": sys.exit(main())
