import hashlib,json,pathlib
VERSION="PROPOSED-R06.8.3"
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def emit(gate,status,checks,bindings):
    print(json.dumps({"gate":gate,"status":status,"checks":checks,"bindings":bindings,"version":VERSION},ensure_ascii=False))
