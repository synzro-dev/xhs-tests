#!/usr/bin/env python3
"""PROFILE-selected Adapter Gate: H3专属, 非H3项目不执行."""
import pathlib,re,sys
t=pathlib.Path(sys.argv[1]).read_text(); fails=[]
secs=["subject_definitions:","summary:","retention_analysis:","detailed_description:","overall_soundscape:","non_diegetic_music:"]
idx=[t.find(s) for s in secs]
if not(idx==sorted(idx) and all(i>=0 for i in idx)): fails.append("六段顺序")
det=t[idx[3]:idx[4]] if all(i>=0 for i in idx) else ""
w=len(re.findall(r"[A-Za-z']+",det))
if not 350<=w<=500: fails.append(f"词数{w}")
if "VOICE_LOCK" not in t: fails.append("VOICE_LOCK")
if "non_diegetic_music: N/A" not in t: fails.append("music")
print("H3 ADAPTER GATE",fails or "PASS"); sys.exit(1 if fails else 0)
