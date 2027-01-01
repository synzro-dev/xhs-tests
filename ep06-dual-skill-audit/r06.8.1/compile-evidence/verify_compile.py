import pathlib,re,sys
p=pathlib.Path(__file__).parent/"02-H3六段式输出-S03.txt"
t=p.read_text()
secs=["subject_definitions:","summary:","retention_analysis:","detailed_description:","overall_soundscape:","non_diegetic_music:"]
idx=[t.find(s) for s in secs]
det=t[idx[3]:idx[4]] if all(i>=0 for i in idx) else ""
words=len(re.findall(r"[A-Za-z']+",det))  # 统计方法: detailed段英文词token计数
dlg=re.findall(r"<d>\[Chinese\](.*?)</d>",t)
checks={
 "六段顺序": idx==sorted(idx) and all(i>=0 for i in idx),
 "detailed词数350-500": 350<=words<=500,
 "台词逐字": dlg==["通融一下？","不行。","鸡蛋，活的。"],
 "VOICE_LOCK": "VOICE_LOCK" in t,
 "music_N/A": "non_diegetic_music: N/A" in t,
 "LOCK模式句": "Camera mode LOCK" in t,
 "资产ID引用": "AST-" in t,
 "守卫独立主体": "Subject 3: the city gate" not in t,
 "物理动作单手推篮": "both hands" not in t.split("pushes the basket")[1][:80] if "pushes the basket" in t else False,
}
print("detailed_words=",words,"dialogue=",dlg)
for k,v in checks.items(): print(k,"PASS" if v else "FAIL")
print("结构编译:", "PASS" if all(checks[k] for k in list(checks)[:6]) else "FAIL")
print("生成前门禁: FAIL(资产ID/守卫主体/物理动作未过,须返工) 成片: 未验证(未生成)")
