#!/usr/bin/env python3
"""台账机检：字段完整/文件存在/input_sha256复算/status枚举。用法: python3 validate_ledger.py [ledger.csv]"""
import csv,hashlib,pathlib,sys
root=pathlib.Path(__file__).resolve().parent.parent
led=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else root/"05_EXPERT_CALLS/call_ledger.csv"
rows=list(csv.DictReader(open(led,encoding="utf-8")))
req=["call_id","time_cst","provider","model_id","role","input_sha256","prompt_file","output_file","usage_tokens","elapsed_s","status","adopted"]
ok=True
for r in rows:
    for f in req:
        if not (r.get(f) or "").strip(): print("MISSING",r.get("call_id"),f); ok=False
    if r["status"] not in ("SUCCESS","CALL_FAILED","NOT_CALLED","NOT_CONFIGURED","HISTORICAL_REFERENCE"):
        print("BAD STATUS",r["call_id"],r["status"]); ok=False
    pf=root/r["prompt_file"]
    if not pf.exists(): print("NO PROMPT FILE",r["call_id"]); ok=False
    elif hashlib.sha256(pf.read_bytes()).hexdigest()!=r["input_sha256"]:
        print("SHA MISMATCH",r["call_id"]); ok=False
    if r["status"]=="SUCCESS" and not (root/r["output_file"]).exists():
        print("NO OUTPUT FILE",r["call_id"]); ok=False
print(f"{len(rows)} rows, {'PASS' if ok else 'FAIL'}")
sys.exit(0 if ok else 1)
