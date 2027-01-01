import hashlib,json,pathlib
def emit(gate,status,checks,input_path):
    h=hashlib.sha256(pathlib.Path(input_path).read_bytes()).hexdigest()
    print(json.dumps({"gate":gate,"status":status,"checks":checks,"input_sha256":h},ensure_ascii=False))
