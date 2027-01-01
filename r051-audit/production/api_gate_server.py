#!/usr/bin/env python3
"""R05.1 P0-04 server-side authorization for generation API entrypoints.
Local integration implementation (stdlib HTTP). Endpoints:
 POST /workstation/generate /cloud/generate /batch/generate /queue/submit
 POST /revoke  {credential_id}
Body: {"credential": {...signed...}, "argv": [...], "manifest_digest": "..."}
Server verifies BEFORE creating any task: Ed25519 signature, trusted+active key,
expiry, manifest binding, generator whitelist+sha, argv hash, params, revocation,
atomic nonce consumption. States distinguished: authorized -> task_created -> generated(stub).
REAL workstation/cloud services are NOT this process: they must embed verify_request()
server-side; until deployed there they are UNPROTECTED (see SECURITY_BOUNDARIES.md)."""
import json,hashlib,sys,os,datetime
from http.server import BaseHTTPRequestHandler,HTTPServer
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import ed25519,trust_root,nonce_store,generator_whitelist
REVOKED=set()
def canon(o): return json.dumps(o,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()
def verify_request(body,consume=True):
    cred=body.get("credential") or {}
    if not cred: return 403,"EXEC_NO_CREDENTIAL"
    try: cfg,_=trust_root.load_trusted()
    except trust_root.TrustError as e: return 403,e.code
    key,kst=trust_root.key_status(cfg,"executor_keys",cred.get("key_id"))
    if not key: return 403,"EXEC_KEY_UNTRUSTED"
    if kst!="active": return 403,"EXEC_KEY_REVOKED"
    if cred.get("credential_id") in REVOKED: return 403,"EXEC_CREDENTIAL_REVOKED"
    payload=canon({k:v for k,v in cred.items() if k!="signature"})
    try: ok=ed25519.verify(bytes.fromhex(cred.get("signature") or ""),payload,bytes.fromhex(key["public_key_hex"]))
    except Exception: ok=False
    if not ok: return 403,"EXEC_SIGNATURE_INVALID"
    if cred.get("executor_identity")!=key.get("identity"): return 403,"EXEC_IDENTITY_MISMATCH"
    try: exp=datetime.datetime.fromisoformat(cred["expires_at"])
    except Exception: return 403,"EXEC_EXPIRY_INVALID"
    if datetime.datetime.now(datetime.timezone.utc)>exp: return 403,"EXEC_CREDENTIAL_EXPIRED"
    if body.get("manifest_digest")!=cred.get("manifest_digest"): return 403,"EXEC_MANIFEST_MISMATCH"
    argv=body.get("argv") or []
    try: entry=generator_whitelist.validate_argv(argv)
    except generator_whitelist.WLError as e: return 403,e.code
    if cred.get("argv_hash")!=generator_whitelist.argv_hash(argv): return 403,"EXEC_ARGV_MISMATCH"
    if cred.get("generator_sha256")!=entry["sha256"]: return 403,"GEN_CREDENTIAL_MISMATCH"
    if consume:
        try: nonce_store.consume(cred.get("nonce"),cred.get("task_id"),cred.get("manifest_digest"),
                cred.get("executor_identity"),cred.get("credential_id"),cred.get("expires_at"),
                cfg.get("nonce_installation_id"))
        except nonce_store.NonceError as e: return 403,e.code
    return 200,"AUTHORIZED"
class H(BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def do_POST(self):
        n=int(self.headers.get("Content-Length") or 0)
        try: body=json.loads(self.rfile.read(n) or b"{}")
        except Exception: body={}
        if self.path=="/revoke":
            REVOKED.add(body.get("credential_id")); code,msg=200,"REVOKED"
        elif self.path in ("/workstation/generate","/cloud/generate","/batch/generate","/queue/submit"):
            code,msg=verify_request(body)
            if code==200: msg="AUTHORIZED task_created generated_stub"
        else: code,msg=404,"NOT_FOUND"
        out=json.dumps({"status":msg,"endpoint":self.path}).encode()
        self.send_response(code); self.send_header("Content-Type","application/json")
        self.send_header("Content-Length",str(len(out))); self.end_headers(); self.wfile.write(out)
if __name__=="__main__":
    port=int(sys.argv[1]) if len(sys.argv)>1 else 18765
    print(f"api_gate_server listening {port}",flush=True)
    HTTPServer(("127.0.0.1",port),H).serve_forever()
