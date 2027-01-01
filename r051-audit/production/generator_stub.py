#!/usr/bin/env python3
"""Production generator entry (stub for the real H3/workstation/cloud generator).
R05 P0-01: independently verifies the signed one-time execution credential.
Env-token presence (GATE_PASS_TOKEN) is NOT authorization and is ignored.
Real generators (workstation API / cloud) MUST embed this same verification
server-side; see DEPLOY note on security boundary."""
import json,hashlib,sys,os,datetime
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import ed25519,trust_root,nonce_store,generator_whitelist
def canon(o): return json.dumps(o,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()
def block(code,msg=""): print(f"BLOCK [{code}] {msg}"); return 2
def main():
    cred_path=os.environ.get("GATE_CREDENTIAL") or ""
    if not cred_path or not Path(cred_path).is_file():
        return block("EXEC_NO_CREDENTIAL","direct generator call without signed credential")
    try: cred=json.loads(Path(cred_path).read_text())
    except Exception as e: return block("EXEC_CREDENTIAL_UNREADABLE",str(e))
    try: cfg,_=trust_root.load_trusted()
    except trust_root.TrustError as e: return block(e.code,str(e))
    key,kst=trust_root.key_status(cfg,"executor_keys",cred.get("key_id"))
    if not key: return block("EXEC_KEY_UNTRUSTED",str(cred.get("key_id")))
    if kst!="active": return block("EXEC_KEY_REVOKED",str(cred.get("key_id")))
    # self must be the whitelisted generator named in credential, sha unchanged
    try: entry=generator_whitelist.validate_argv([sys.executable,str(Path(__file__).resolve())]+sys.argv[1:])
    except generator_whitelist.WLError as e: return block(e.code,str(e))
    if cred.get("generator_sha256")!=entry["sha256"] or cred.get("allowed_generator")!=entry["name"]:
        return block("GEN_CREDENTIAL_MISMATCH","credential generator != this generator")
    if cred.get("argv_hash") and cred["argv_hash"]!=generator_whitelist.argv_hash([sys.executable,str(Path(__file__).resolve())]+sys.argv[1:]) and os.environ.get("GATE_ARGV0"):
        return block("EXEC_ARGV_MISMATCH")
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
    try:
        nonce_store.consume(cred.get("nonce"),cred.get("task_id"),cred.get("manifest_digest"),
            cred.get("executor_identity"),cred.get("credential_id"),cred.get("expires_at"),
            cfg.get("nonce_installation_id"))
    except nonce_store.NonceError as e: return block(e.code,str(e))
    print(f"GENERATOR RAN task={cred.get('task_id')} snapshot={cred.get('snapshot_id')} params={sys.argv[1:]}")
    return 0
if __name__=="__main__": sys.exit(main())
