from pathlib import Path
import json,re,collections,hashlib
from html.parser import HTMLParser
ROOT=Path(__file__).resolve().parent
report=json.loads((ROOT/'validation-report.json').read_text(encoding='utf-8'))
md=(ROOT/'BBGRE-六选二错题复盘-20261203.md').read_text(encoding='utf-8')
page=(ROOT/'BBGRE-六选二错题复盘-20261203.html').read_text(encoding='utf-8')
base_path=ROOT/'snapshot-20261203.txt'
addendum_path=ROOT/'snapshot-addendum-20261203.txt'
base_keys=base_path.read_text(encoding='utf-8').split()
addendum_keys=addendum_path.read_text(encoding='utf-8').split()
base_target={2:47,3:131,4:54,5:29}
addendum_target={2:6,3:0,4:7,5:5}
target={d:base_target[d]+addendum_target[d] for d in base_target}
base_hash=hashlib.sha256(base_path.read_bytes()).hexdigest()
addendum_hash=hashlib.sha256(addendum_path.read_bytes()).hexdigest()
assert len(base_keys)==len(set(base_keys))==sum(base_target.values())
assert base_hash=='51d2aaf5b982a5bbf47e23a6411a26cad4c2ec0ea70572fb817f8482e5cac6be', 'original frozen list changed'
assert len(addendum_keys)==len(set(addendum_keys))==sum(addendum_target.values())
assert set(base_keys).isdisjoint(addendum_keys), 'addendum repeats an original key'
keys=base_keys+addendum_keys
assert all(re.fullmatch(r'[0-9a-f]{8}',k) for k in keys), 'invalid snapshot key'
order={k:i+1 for i,k in enumerate(keys)}
assert report['frozen']==len(keys) and report['baseFrozen']==len(base_keys) and report['addendumFrozen']==len(addendum_keys), 'report scope mismatch'
assert report['baseSnapshotSHA256']==base_hash and report['addendumSnapshotSHA256']==addendum_hash, 'report snapshot mismatch'
assert report['documentSHA256']==hashlib.sha256((ROOT/'BBGRE-六选二错题复盘-20261203.md').read_bytes()).hexdigest(), 'report is for an older Markdown build'
class Check(HTMLParser):
 def __init__(self):super().__init__();self.ids=[];self.hrefs=[];self.tags=collections.Counter();self.pre=[];self.in_pre=False;self.buf=[]
 def handle_starttag(self,tag,attrs):
  self.tags[tag]+=1;a=dict(attrs)
  if 'id' in a:self.ids.append(a['id'])
  if tag=='a':self.hrefs.append(a.get('href',''))
  if tag=='pre':self.in_pre=True;self.buf=[]
 def handle_endtag(self,tag):
  if tag=='pre':self.pre.append(''.join(self.buf));self.in_pre=False
 def handle_data(self,data):
  if self.in_pre:self.buf.append(data)
p=Check();p.feed(page)
assert len(p.ids)==len(set(p.ids)), 'duplicate HTML anchors'
assert all(h[1:] in p.ids for h in p.hrefs if h.startswith('#')), 'broken internal link'
expected_ids={f'se-{i:03d}' for i in range(1,len(keys)+1)}
assert {x for x in p.ids if re.fullmatch(r'se-\d{3}',x)}==expected_ids, 'HTML card IDs do not match merged snapshots'
md_ids=re.findall(r'^### (SE-\d{3})｜',md,re.M)
assert len(md_ids)==len(set(md_ids))==len(keys), 'missing or duplicate Markdown card'
assert {x.lower() for x in md_ids}==expected_ids, 'Markdown card IDs do not match merged snapshots'
assert not re.search(r'<(?:img|iframe)\b',page), 'unexpected external resource'
assert p.tags['script']==0
raw={}
for f in ROOT.glob('page*-raw.json'):
 allowed=set(addendum_keys if f.name=='page4-addendum-raw.json' else base_keys)
 for x in json.loads(f.read_text(encoding='utf-8')):
  assert x['key'] in allowed, ('raw outside its snapshot',f.name,x['key'])
  assert len(x['options'])==6 and len(x['answers'])==2
  assert len(x['review'])==4 and len(x['supplement'])==1 and len(x['improvement'])==1
  assert x['source'] in x['info']
  if x['key'] in raw:assert raw[x['key']]==x, ('conflicting raw records',x['key'])
  raw[x['key']]=x
assert set(raw)==set(keys), 'raw coverage does not match merged snapshots'
question_groups=collections.defaultdict(list)
for k in keys:
 x=raw[k]
 assert isinstance(x.get('prompt'),str) and x['prompt'].strip(), ('missing question text',k)
 identity=(re.sub(r'\s+',' ',x['prompt']).strip(),tuple(x['options']))
 question_groups[identity].append(k)
duplicate_keys=[ks for ks in question_groups.values() if len(ks)>1]
def wrong_time(k):
 match=re.search(r'\t错题时间[:：]?\s*\t?\s*([^\n]+)',raw[k]['info'])
 return match.group(1).strip() if match else '未读取到'
duplicate_groups=[{'keys':ks,'localIds':[f'SE-{order[k]:03d}' for k in ks],'sources':[raw[k]['source'] for k in ks],'wrongTimes':[wrong_time(k) for k in ks]} for ks in duplicate_keys]
unique_questions=len(question_groups)
related_records={k:[other for other in ks if other!=k] for ks in duplicate_keys for k in ks}
assert report['questionIdentityRule']=='whitespace-normalized full prompt + ordered six options', 'question identity rule mismatch'
assert report['uniqueQuestions']==unique_questions, 'unique question count mismatch'
assert report['duplicateGroups']==duplicate_groups, 'duplicate question groups mismatch'
scope_text=f'{len(keys)} 条错题记录（{unique_questions} 道不同题目）'
assert scope_text in md and scope_text in page, 'record/question count distinction missing from delivery'
review_files=['review-001-032.json','review-033-062.json','review-063-092.json','review-093-137.json','review-138-152.json','review-153-172.json','review-173-202.json','review-203-232.json','review-233-261.json','review-262-279.json']
reviews={}
for name in review_files:
 allowed=set(addendum_keys if name=='review-262-279.json' else base_keys)
 for x in json.loads((ROOT/name).read_text(encoding='utf-8')):
  k=x['key']
  assert k in allowed, ('analysis outside its snapshot',name,k)
  assert k not in reviews, ('duplicate analysis',k)
  assert x.get('local_id',f'SE-{order[k]:03d}')==f'SE-{order[k]:03d}', ('local ID changed',k)
  for field in ['title','translation','signals','logic','pairReason','trap','errorAssessment','nextAction','tags']:
   assert x.get(field), ('empty analysis',k,field)
  assert len(x['options'])==6 and [o['letter'] for o in x['options']]==list('ABCDEF'), ('option labels',k)
  assert [o['word'] for o in x['options']]==raw[k]['options'], ('option text',k)
  correct=re.findall('[A-F]',next(t for t in raw[k]['answers'] if t.startswith('正确答案：')))
  assert len(correct)==len(set(correct))==2, ('invalid publisher answer',k)
  assert [o['letter'] for o in x['options'] if o.get('decision')=='select']==correct, ('answer mismatch',k)
  for o in x['options']:
   assert o.get('decision') in ['select','reject']
   for field in ['pos','core','context','reason']:
    assert isinstance(o.get(field),str) and o[field].strip(), (k,o['letter'],field)
  reviews[k]=x
assert set(reviews)==set(keys), 'analysis coverage does not match merged snapshots'
counts=collections.Counter(int(x['text'].splitlines()[1]) for x in raw.values())
assert dict(counts)==target, ('merged difficulty mismatch',dict(counts))
for scope_keys,expected,field in [(base_keys,base_target,'baseDifficulty'),(addendum_keys,addendum_target,'addendumDifficulty')]:
 actual=collections.Counter(int(raw[k]['text'].splitlines()[1]) for k in scope_keys)
 assert {d:actual[d] for d in expected}==expected, (field,dict(actual))
 assert {int(d):n for d,n in report[field].items()}==expected, ('report difficulty mismatch',field)
assert {int(d):n for d,n in report['difficulty'].items()}==target, 'report merged difficulty mismatch'
option_count=sum(len(x['options']) for x in reviews.values())
assert report['raw']==len(raw) and report['reviewed']==len(reviews) and report['optionAnalyses']==option_count, 'report counts mismatch'
assert report['completeScope'] and not report['missingKeys'] and not report['notWrittenKeys'], 'delivery is incomplete'
note_fields=0;plan_fields=0
for k,x in raw.items():
 sid=f'SE-{order[k]:03d}'
 anchor=f'<a id="{sid.lower()}"></a>'
 assert md.count(anchor)==1, (sid,'missing or duplicate Markdown anchor')
 start=md.index(anchor);end=md.find('<a id="se-',start+1);card=md[start:end if end>=0 else len(md)]
 if k in related_records:
  assert '**同题关联：**' in card, (sid,'duplicate association missing')
  for other in related_records[k]:
   assert f'](#se-{order[other]:03d})' in card, (sid,'duplicate association link missing')
 for v in x['review']+x['supplement']:
  if v.strip():
   assert v in card,(sid,'note placement');assert v in p.pre,(sid,'HTML note text');note_fields+=1
 for v in x['improvement']:
  if v.strip():
   assert v in card and v in p.pre,(sid,'improvement text');plan_fields+=1
visual_path=ROOT/'visual-check.json'
visual=json.loads(visual_path.read_text(encoding='utf-8')) if visual_path.exists() else {'status':'not_recorded'}
if visual.get('htmlSHA256'):
 assert visual['htmlSHA256']==hashlib.sha256((ROOT/'BBGRE-六选二错题复盘-20261203.html').read_bytes()).hexdigest(), 'browser check is for an older HTML build'
result={'frozen':len(keys),'baseFrozen':len(base_keys),'addendumFrozen':len(addendum_keys),'baseSnapshotSHA256':base_hash,'addendumSnapshotSHA256':addendum_hash,'raw':len(raw),'cards':len(reviews),'uniqueQuestions':unique_questions,'duplicateGroups':duplicate_groups,'questionIdentityRule':'whitespace-normalized full prompt + ordered six options','options':option_count,'difficulty':dict(counts),'exactPersonalFields':note_fields,'exactImprovementFields':plan_fields,'uniqueAnchors':True,'internalLinksValid':True,'externalResources':0,'browserCheck':visual,'missingCount':len(report['missingKeys']),'pendingAnalysisCount':len(report['notWrittenKeys']),'completeScope':report['completeScope']}
(ROOT/'delivery-check.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False))
