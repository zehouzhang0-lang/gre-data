from pathlib import Path
import json,re,hashlib,collections

ROOT=Path(__file__).resolve().parent
KEYS=(ROOT/'snapshot-20261203.txt').read_text(encoding='utf-8').split()
ORDER={k:i+1 for i,k in enumerate(KEYS)}
TARGET={2:47,3:131,4:54,5:29}
REVIEW_FILES=['review-001-032.json','review-033-062.json','review-063-092.json','review-093-137.json','review-138-152.json','review-153-172.json','review-173-202.json','review-203-232.json','review-233-261.json']
raw={}
for p in sorted(ROOT.glob('page*-raw.json')):
 for x in json.loads(p.read_text(encoding='utf-8')):
  assert x['key'] in ORDER, ('not frozen',x['key'])
  if x['key'] in raw: assert raw[x['key']]==x, ('raw conflict',x['key'])
  raw[x['key']]=x
reviews={}
for name in REVIEW_FILES:
 p=ROOT/name
 if not p.exists(): continue
 for x in json.loads(p.read_text(encoding='utf-8')):
  assert x['key'] in raw, ('missing raw',x['key'])
  assert x['key'] not in reviews, ('duplicate analysis',x['key'])
  for field in ['title','translation','signals','logic','pairReason','trap','errorAssessment','nextAction','tags']:
   assert x.get(field), ('empty analysis',x['key'],field)
  assert len(x['options'])==6
  assert [o['letter'] for o in x['options']]==list('ABCDEF')
  assert [o['word'] for o in x['options']]==raw[x['key']]['options']
  site_answers=re.findall('[A-F]',next(t for t in raw[x['key']]['answers'] if t.startswith('正确答案：')))
  assert len(site_answers)==len(set(site_answers))==2
  assert [o['letter'] for o in x['options'] if o.get('decision')=='select']==site_answers, ('answer mismatch',x['key'])
  for o in x['options']:
   assert o.get('decision') in ['select','reject']
   for field in ['pos','core','context','reason']: assert isinstance(o.get(field),str) and o[field].strip(),(x['key'],o['letter'],field)
  reviews[x['key']]=x

def ident(k): return f'SE-{ORDER[k]:03d}'
def difficulty(x): return int(x['text'].splitlines()[1])
def metadata(text,label):
 m=re.search(r'\t'+re.escape(label)+r'[:：]?\s*\t?\s*([^\n]+)',text)
 return m.group(1).strip() if m else '未读取到'
def line(v): return '；'.join(v) if isinstance(v,list) else str(v)
def cell(v): return line(v).replace('|','\\|').replace('\n','<br>')
def fence(v):
 n=max([len(t) for t in re.findall(r'`+',v)]+[2])+1
 return '`'*n+'text\n'+v+'\n'+'`'*n
def notes(x): return x.get('review',[])+x.get('supplement',[])
def has_notes(x): return any(isinstance(s,str) and s.strip() for s in notes(x))
def link(k): return f'[{ident(k)}](#{ident(k).lower()})'
def answer_letters(x):
 t=next((a for a in x['answers'] if a.startswith('正确答案：')),'')
 return re.findall('[A-F]',t)
def answer_pair(x):
 return ' / '.join(f'{a} **{x["options"][ord(a)-65]}**' for a in answer_letters(x)) or '站点答案未读取到'

counts=collections.Counter(difficulty(x) for x in raw.values())
explained=collections.Counter(difficulty(raw[k]) for k in reviews)
pending=[k for k,x in reviews.items() if x.get('status')=='needs_review']
missing=[k for k in KEYS if k not in raw]
unwritten=[k for k in KEYS if k in raw and k not in reviews]
complete=len(raw)==len(KEYS) and len(reviews)==len(KEYS)
out=['# BBGRE 六选二错题复盘','',f'> 冻结日期：2026-12-03（Asia/Kuala_Lumpur）。范围：个人中心 → 错题 → Sentence Equivalence，难度 2–5，共 **261 道**。冻结清单之后新增的题不纳入。','']
if not complete:
 out += [f'**进度版，尚未完成全部范围。** 已读取并保存 {len(raw)}/261 道，已整理 {len(reviews)}/261 道；尚有 {len(missing)} 道未读取、{len(unwritten)} 道已读取待整理。未读取题不编造内容，编号仍为最终冻结编号。','']
else:
 out += ['**261/261 道已整理。** 本文保留站点答案与原始个人记录；有争议的答案另列待复核，不将第三方答案冒充 ETS 官方认证。','']
out += ['| 难度 | 冻结范围 | 原始资料已保存 | 中文题卡 |','| --- | ---: | ---: | ---: |']
for d in TARGET:out.append(f'| {d} | {TARGET[d]} | {counts[d]} | {explained[d]} |')
out += ['',f'个人文字笔记：**{sum(has_notes(x) for x in raw.values())} 道**；已选错因：**{sum(bool(x["reasons"]) for x in raw.values())} 道**。计数仅覆盖已读取资料。“改进方案”独立保留，不计入亲写笔记覆盖，因为无法确认是否由站点自动生成。','',
 '编号按冻结顺序固定，正文按难度排列。同一题保留题源、错误日期和短校验键；没有公开题号时不补造题号。原始选项与答案均按读取时站点展示；已填笔记原样保留，拼写或词义修正放在教练分析中。空白不等于未读取。',
 '', '## 怎么复练','',
 '统一技巧：`v_se_dual_equivalence`。遮住答案，先说空格的语义方向和一处决定性线索，再分别代入两词。通过标准：两句都成立、整体意思等价，并能指出原误选项在哪个条件上失败。只记住两个近义词不算通过；本文整理本身不新增作答、分数或掌握证据。',
 '', '## 跨题复盘索引','']
tag_index=collections.defaultdict(list)
tag_alias={
 '范围限定':'程度与范围','语义范围':'程度与范围','范围强度':'程度与范围','程度强度':'程度与范围','条件限定':'程度与范围',
 '递进比较':'对照比较','时间对照':'对照比较','今昔对照':'对照比较','数量对照':'对照比较','年龄线索':'对照比较',
 '比喻义':'语境词义','语法搭配':'语境词义','动作对象':'语境词义','动作方向':'语境词义',
 '指代回指':'指代关系','指代结构':'指代关系','因果与相关':'因果解释','因果关系':'因果解释','变量关系':'因果解释',
 '预期反差':'转折让步','并列关系':'重述例证','递进补充':'重述例证','整体概括':'重述例证',
 '词义争议':'待复核','答案待复核':'待复核','双项完整性':'同义陷阱',
 '否定限定':'否定范围','程度限定':'程度与范围','对比关系':'对照比较'
}
for k in KEYS:
 if k in reviews:
  for tag in dict.fromkeys(tag_alias.get(t,t) for t in reviews[k]['tags']):tag_index[tag].append(k)
for tag,ks in sorted(tag_index.items(),key=lambda kv:(-len(kv[1]),kv[0])):
 out += [f'<details><summary>{tag} · {len(ks)} 道</summary>','', ' · '.join(link(k) for k in ks),'','</details>','']
out += ['### 原记录中的错因聚集','', '以下按你在网站选过的标签计数；一题可有多个标签。这描述本批记录，不推断未记录的思考过程。','', '<details><summary>展开原错因统计与逐题定位</summary>','', '| 原错因标签 | 题数 | 定位 |','| --- | ---: | --- |']
reason_index=collections.defaultdict(list)
for k in KEYS:
 if k in raw:
  for t in raw[k]['reasons']:reason_index[t].append(k)
for t,ks in sorted(reason_index.items(),key=lambda kv:-len(kv[1])):
 out.append(f'| {cell(t)} | {len(ks)} | '+ ' · '.join(link(k) if k in reviews else ident(k)+'（待整理）' for k in ks)+' |')
out += ['','</details>','','### 答案或等价关系待复核','']
if pending:
 for k in pending:
  uncertainty={'SE-021':'词义等价未确证','SE-153':'排他证据不足'}.get(ident(k),'待复核')
  out += [f'- {link(k)}｜**{uncertainty}**：{reviews[k]["title"]}。{reviews[k].get("reviewNote",reviews[k]["pairReason"])}']
else:out += ['当前已整理题未另列待复核项；这不代表已用 ETS 官方答案逐题认证。']
out += ['']
for d in TARGET:
 out += [f'## 难度 {d}','']
 for k in KEYS:
  if k not in reviews or difficulty(raw[k])!=d:continue
  x=raw[k];a=reviews[k];sid=ident(k);info=x['info']
  original=next((t.replace('我的答案：','',1).strip() for t in x['answers'] if t.startswith('我的答案：')),'未读取到')
  out += [f'<a id="{sid.lower()}"></a>',f'### {sid}｜{a["title"]}','',
   f'{x["source"]} · 错误时间 {metadata(info,"错题时间")} · 难度 {d} · 校验键 `{k}`','',
   f'**站点答案：** {answer_pair(x)}　｜　**原选：** {original}','',
   f'**关系词与提示词：** {line(a["signals"])}', '',f'**整句逻辑：** {a["logic"]}','',f'**为什么等价：** {a["pairReason"]}','',f'**主要干扰：** {a["trap"]}','']
  if a.get('status')=='needs_review':out += ['**待复核：本题保留站点答案，不将其当作已证实的无争议等价对。**','']
  if a.get('reviewNote'):out += [f'**语义提醒：** {a["reviewNote"]}','']
  note_count=sum(bool(v.strip()) for v in notes(x))
  note_summary=f'个人原记录 · {note_count} 项文字 · {len(x["reasons"])} 项错因'
  out += [f'<details{" open" if has_notes(x) else ""}><summary>{note_summary}</summary>','',
   '**已选错因：** '+('；'.join(x['reasons']) if x['reasons'] else '未选择（已读取字段）'),'']
  fields=list(zip(['做题回顾','理解的难点','掌握的新方法','仍有困惑之处'],x.get('review') or []))+list(zip(['补充笔记'],x.get('supplement') or []))
  for label,value in fields:
   if value.strip():out += [f'**{label}（原文）：**','',fence(value),'']
  if not has_notes(x):out+=['五个个人文字字段均为空白（已读取）。','']
  out += [f'耗时：{metadata(info,"耗时")}；错误次数：{metadata(info,"错误次数")}；练习次数：{metadata(info,"练习次数")}；站点复盘标记：'+('未复盘' if '未复盘' in info else '已复盘' if '已复盘' in info else '未读取到')+'。','']
  for value in x.get('improvement') or []:
   if value.strip():out += ['<details><summary>改进方案（站点字段，自动生成与亲写来源未区分）</summary>','',fence(value),'','</details>','']
  out += ['</details>','', '<details><summary>完整中文题干与 A–F 逐项辨析</summary>','',
   '**完整中文题干：** '+a['translation'],'',
   '| 选项 | 核心义 | 本题语境义／中文翻译 | 选择或排除依据 |','| --- | --- | --- | --- |']
  for o in a['options']:out.append(f'| {o["letter"]} {cell(o["word"])} · {o["pos"]} | {cell(o["core"])} | {cell(o["context"])} | {cell(o["reason"])} |')
  out += ['',f'**错因与证据边界：** {a["errorAssessment"]}','',f'**下次动作：** {a["nextAction"]} 成功标准：两词各自成立且整句等价，能排除原误选。','']
  if a.get('sources'):
   out += ['**词义核验：**']
   for src in a['sources']:
    if isinstance(src,str):out.append('- '+src)
    else:out.append(f'- [{src.get("title",src.get("publisher","词典"))}]({src["url"]})'+('：'+src['note'] if src.get('note') else ''))
   out.append('')
  out += ['</details>','', '---','']
out += ['## 范围与保真校验','',
 f'- 冻结清单：261 个唯一键；SHA-256 `{hashlib.sha256((ROOT/"snapshot-20261203.txt").read_bytes()).hexdigest()}`。',
 f'- 原始资料：{len(raw)} 个唯一键，均在冻结清单内；中文题卡：{len(reviews)} 个唯一键。',
 f'- 全部已整理题均有完整中文题干及按原顺序的 A–F 六项辨析，共 {6*len(reviews)} 项。',
 '- 原笔记在文本块内逐字保留；原记录不因教练纠错被替换。网站改进方案单列，未冒充个人原话。',
 '- 文件只保存在本地忽略目录；未写入学习事件、未改掌握状态、未提交或推送。','']
if missing:out += [f'**尚未读取（{len(missing)} 道）：** '+ '、'.join(f'{ident(k)} `{k}`' for k in missing),'']
if unwritten:out += [f'**已读取待整理（{len(unwritten)} 道）：** '+ '、'.join(ident(k) for k in unwritten),'']
document='\n'.join(out)
for k in reviews:
 start=document.index(f'<a id="{ident(k).lower()}"></a>')
 end=document.find('<a id="se-',start+1)
 card=document[start:end if end>=0 else len(document)]
 for s in notes(raw[k])+(raw[k].get('improvement') or []):
  if s.strip():assert s in card,('note altered or misplaced',k)
assert len(re.findall(r'<details(?: open)?>',document))==document.count('</details>')
name='BBGRE-六选二错题复盘-20261203.md'
(ROOT/name).write_text(document,encoding='utf-8')
report={'frozen':261,'raw':len(raw),'reviewed':len(reviews),'optionAnalyses':6*len(reviews),'completeScope':complete,'difficulty':dict(counts),'notes':sum(has_notes(x) for x in raw.values()),'reasons':sum(bool(x['reasons']) for x in raw.values()),'needsReview':[ident(k) for k in pending],'missingKeys':missing,'notWrittenKeys':unwritten,'noteExactMatch':True,'documentSHA256':hashlib.sha256((ROOT/name).read_bytes()).hexdigest()}
(ROOT/'validation-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k not in ['missingKeys','notWrittenKeys']},ensure_ascii=False))
