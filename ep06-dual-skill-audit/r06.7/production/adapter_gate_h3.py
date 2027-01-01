#!/usr/bin/env python3
import pathlib,re,sys
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from gate_protocol import emit
t=pathlib.Path(sys.argv[1]).read_text(); fails=[]
secs=["subject_definitions:","summary:","retention_analysis:","detailed_description:","overall_soundscape:","non_diegetic_music:"]
idx=[t.find(s) for s in secs]
order=idx==sorted(idx) and all(i>=0 for i in idx)
if not order: fails.append("六段顺序")
det=t[idx[3]:idx[4]] if order else ""
w=len(re.findall(r"[A-Za-z']+",det))
if not 350<=w<=500: fails.append(f"词数{w}")
if "VOICE_LOCK" not in t: fails.append("VOICE_LOCK")
if "non_diegetic_music: N/A" not in t: fails.append("music")
from gate_protocol import sha
import pathlib as _p
emit("adapter_gate_h3","PASS" if not fails else "FAIL",{"six_part":order,"words":w,"fails":fails},
     {"output":sha(sys.argv[1]),"adapter_config":sha(_p.Path(__file__).parent/"adapter_registry.json")})
sys.exit(0 if not fails else 1)
