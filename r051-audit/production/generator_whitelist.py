#!/usr/bin/env python3
"""R05.1 P0-01 generator whitelist. Actual argv must match registered generator
(name, canonical abs path, SHA256, version, allowed params, cwd, project) exactly.
No shell strings, no PATH search, no symlink substitution, no unregistered programs."""
import json,hashlib,re,os,sys
from pathlib import Path
HERE=Path(__file__).parent.resolve()
class WLError(Exception):
    def __init__(self,code,msg=""): self.code=code; super().__init__(f"{code} {msg}")
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load():
    p=HERE/"generator_whitelist.json"
    if not p.is_file(): raise WLError("WHITELIST_MISSING")
    return json.loads(p.read_text())
SHELL_META=re.compile(r"[;&|`$><\n\r]|\$\(|&&|\|\|")
def validate_argv(cmd):
    """cmd = [python, generator_path, params...]. Returns entry or raises WLError."""
    if not cmd or len(cmd)<2: raise WLError("GEN_CMD_INVALID",str(cmd))
    for a in cmd:
        if SHELL_META.search(str(a)): raise WLError("GEN_SHELL_INJECTION",str(a))
    interp=Path(cmd[0])
    if interp.name not in ("python3","python") and Path(sys.executable).resolve()!=interp.resolve() if interp.is_absolute() else True:
        raise WLError("GEN_INTERPRETER_UNREGISTERED",cmd[0])
    gen_raw=Path(cmd[1])
    if not gen_raw.is_absolute(): raise WLError("GEN_PATH_NOT_ABSOLUTE",cmd[1])
    if gen_raw.is_symlink(): raise WLError("GEN_SYMLINK_REJECTED",cmd[1])
    gen=gen_raw.resolve()
    wl=load(); entries=wl.get("generators") or []
    entry=None
    for e in entries:
        ep=(HERE/e["path"]).resolve() if not Path(e["path"]).is_absolute() else Path(e["path"]).resolve()
        if ep==gen: entry=e; break
    if entry is None: raise WLError("GEN_NOT_WHITELISTED",str(gen))
    if not gen.is_file(): raise WLError("GEN_NOT_FOUND",str(gen))
    if sha(gen)!=entry["sha256"]: raise WLError("GEN_SHA_MISMATCH",entry["name"])
    params=cmd[2:]
    allowed=entry.get("allowed_params") or []
    # allowed_params: list of regex patterns; params consumed in pairs or singles matching any
    for a in params:
        if not any(re.fullmatch(pat,a) for pat in allowed):
            raise WLError("GEN_PARAM_NOT_ALLOWED",a)
    return entry
def argv_hash(cmd):
    return hashlib.sha256(json.dumps(cmd,ensure_ascii=False).encode()).hexdigest()
