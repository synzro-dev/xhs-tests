#!/usr/bin/env python3
"""R05.1 P0-02 fixed trust root. Production: trusted_keys.json beside this file ONLY;
env override is BLOCK. Test mode (GATE_TEST_MODE=1) may point GATE_TRUSTED_KEYS at a
test config, strictly isolated (test keys carry scope=test, production scope=production).
Validates real path, owner, permissions, pinned SHA256 (trust pin file beside config),
config version, key status (active/revoked). Fail-closed."""
import json,hashlib,os,stat
from pathlib import Path
HERE=Path(__file__).parent.resolve()
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class TrustError(Exception):
    def __init__(self,code,msg=""): self.code=code; super().__init__(f"{code} {msg}")
def test_mode(): return os.environ.get("GATE_TEST_MODE")=="1"
def load_trusted():
    env_path=os.environ.get("GATE_TRUSTED_KEYS")
    if test_mode():
        if not env_path: raise TrustError("TRUSTED_KEYS_MISSING","test mode requires GATE_TRUSTED_KEYS")
        p=Path(env_path)
    else:
        p=HERE/"trusted_keys.json"
        if env_path and Path(env_path).resolve()!=p:
            raise TrustError("TRUST_ROOT_OVERRIDE","env GATE_TRUSTED_KEYS cannot replace production trust root")
    if p.is_symlink() or not p.is_file(): raise TrustError("TRUSTED_KEYS_MISSING",str(p))
    st=p.stat()
    if st.st_uid!=os.getuid(): raise TrustError("TRUST_CONFIG_OWNER",str(p))
    if st.st_mode & (stat.S_IWGRP|stat.S_IWOTH): raise TrustError("TRUST_CONFIG_PERMISSIONS",oct(st.st_mode))
    pin=p.parent/"trusted_keys.pin.json"
    if pin.is_file():
        try: pinj=json.loads(pin.read_text())
        except Exception: raise TrustError("TRUST_PIN_UNREADABLE")
        if pinj.get("trusted_keys_sha256")!=sha(p):
            raise TrustError("TRUST_CONFIG_TAMPERED","trusted_keys sha != pin")
    elif not test_mode():
        raise TrustError("TRUST_PIN_MISSING","production requires trusted_keys.pin.json")
    try: cfg=json.loads(p.read_text())
    except Exception as e: raise TrustError("TRUSTED_KEYS_UNREADABLE",str(e))
    scope=cfg.get("scope","production")
    if test_mode() and scope!="test": raise TrustError("TRUST_SCOPE_MISMATCH","production keys in test mode")
    if not test_mode() and scope!="production": raise TrustError("TRUST_SCOPE_MISMATCH","test keys in production")
    if not cfg.get("version"): raise TrustError("TRUST_VERSION_MISSING")
    return cfg,p
def key_status(cfg,section,key_id):
    k=(cfg.get(section) or {}).get(key_id or "")
    if not k: return None,"UNTRUSTED"
    if k.get("status","active")!="active": return k,"REVOKED"
    return k,"active"
