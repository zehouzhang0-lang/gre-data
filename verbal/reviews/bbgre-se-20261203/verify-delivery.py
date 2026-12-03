from pathlib import Path
import json,re,collections,hashlib
from html.parser import HTMLParser
ROOT=Path(__file__).resolve().parent
report=json.loads((ROOT/'validation-report.json').read_text(encoding='utf-8'))
md=(ROOT/'BBGRE-六选二错题复盘-20261203.md').read_text(encoding='utf-8')
page=(ROOT/'BBGRE-六选二错题复盘-20261203.html').read_text(encoding='utf-8')
keys=(ROOT/'snapshot-20261203.txt').read_text().split()
assert len(keys)==len(set(keys))==261
assert hashlib.sha256((ROOT/'snapshot-20261203.txt').read_bytes()).hexdigest()=='51d2aaf5b982a5bbf47e23a6411a26cad4c2ec0ea70572fb817f8482e5cac6be', 'frozen list changed'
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
assert sum(bool(re.fullmatch(r'se-\d{3}',x)) for x in p.ids)==report['reviewed']
assert len(re.findall(r'^### SE-\d{3}｜',md,re.M))==report['reviewed']
assert not re.search(r'<(?:img|iframe)\b',page), 'unexpected external resource'
assert p.tags['script']==0
raw={}
for f in ROOT.glob('page*-raw.json'):
 for x in json.loads(f.read_text(encoding='utf-8')):
  assert x['key'] in keys
  assert len(x['options'])==6 and len(x['answers'])==2
  assert len(x['review'])==4 and len(x['supplement'])==1 and len(x['improvement'])==1
  assert x['source'] in x['info']
  raw[x['key']]=x
note_fields=0;plan_fields=0
for k,x in raw.items():
 sid=f'SE-{keys.index(k)+1:03d}'
 anchor=f'<a id="{sid.lower()}"></a>'
 if anchor not in md:continue
 start=md.index(anchor);end=md.find('<a id="se-',start+1);card=md[start:end if end>=0 else len(md)]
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
result={'raw':len(raw),'cards':report['reviewed'],'options':report['optionAnalyses'],'exactPersonalFields':note_fields,'exactImprovementFields':plan_fields,'uniqueAnchors':True,'internalLinksValid':True,'externalResources':0,'browserCheck':visual,'missingCount':len(report['missingKeys']),'pendingAnalysisCount':len(report['notWrittenKeys']),'completeScope':report['completeScope']}
(ROOT/'delivery-check.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False))
