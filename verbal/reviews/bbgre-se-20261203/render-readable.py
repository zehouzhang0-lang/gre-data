from pathlib import Path
import re,html
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'BBGRE-六选二错题复盘-20261203.md'

def inline(s):
 s=html.escape(s)
 s=re.sub(r'`([^`]+)`',r'<code>\1</code>',s)
 s=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',s)
 s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'<a href="\2">\1</a>',s)
 return s.replace('&lt;br&gt;','<br>').replace('\\|','|')

lines=SOURCE.read_text(encoding='utf-8').splitlines()
out=[];i=0
while i<len(lines):
 s=lines[i]
 if not s.strip():i+=1;continue
 if re.match(r'^`{3,}',s):
  marker=re.match(r'^`+',s).group();buf=[];i+=1
  while i<len(lines) and lines[i]!=marker:buf.append(lines[i]);i+=1
  out.append('<pre><code>'+html.escape('\n'.join(buf))+'</code></pre>');i+=1;continue
 if re.match(r'^<(?:(?:details(?: open)?|/details)|summary|/summary|a\s)',s):out.append(s);i+=1;continue
 if s.startswith('#'):
  m=re.match(r'^(#{1,6})\s+(.*)',s);level=len(m[1]);title=m[2];slug=re.sub(r'\s+','-',title.lower())
  out.append(f'<h{level} id="{html.escape(slug)}">'+inline(title)+f'</h{level}>');i+=1;continue
 if s=='---':out.append('<hr>');i+=1;continue
 if s.startswith('|'):
  rows=[]
  while i<len(lines) and lines[i].startswith('|'):
   cells=re.split(r'(?<!\\)\|',lines[i].strip())[1:-1]
   if not all(re.fullmatch(r'\s*:?-+:?\s*',c) for c in cells):rows.append(cells)
   i+=1
  out.append('<div class="table-wrap"><table>')
  for n,row in enumerate(rows):
   tag='th' if n==0 else 'td'
   out.append('<tr>'+''.join(f'<{tag}>'+inline(c.strip())+f'</{tag}>' for c in row)+'</tr>')
  out.append('</table></div>');continue
 if s.startswith('- '):
  out.append('<ul>')
  while i<len(lines) and lines[i].startswith('- '):out.append('<li>'+inline(lines[i][2:])+'</li>');i+=1
  out.append('</ul>');continue
 if s.startswith('> '):out.append('<blockquote>'+inline(s[2:])+'</blockquote>');i+=1;continue
 out.append('<p>'+inline(s)+'</p>');i+=1

STYLE='''
:root{color-scheme:light;--ink:#24302c;--muted:#66716b;--accent:#27664c;--line:#dce4de}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:#f5f6f2;color:var(--ink);font:16px/1.75 "Segoe UI","Microsoft YaHei",sans-serif}
main{max-width:1050px;margin:auto;padding:42px 48px 90px;background:#fff}h1{font-size:30px;line-height:1.35;margin:12px 0 24px}h2{margin-top:48px;padding-top:16px;border-top:2px solid var(--accent);font-size:24px}h3{font-size:20px;margin-top:32px;line-height:1.5;break-after:avoid}
p{margin:12px 0}a{color:var(--accent);text-decoration-thickness:1px;text-underline-offset:3px}blockquote{margin:18px 0;padding:12px 18px;border-left:4px solid var(--accent);background:#f3f8f3;color:var(--muted)}strong{font-weight:650}code{font-family:Consolas,"Microsoft YaHei",monospace;font-size:.92em}
details{border:1px solid var(--line);border-radius:8px;padding:0 16px;margin:14px 0}summary{cursor:pointer;padding:12px 0;color:var(--accent);font-weight:600}details[open]>summary{border-bottom:1px solid var(--line);margin-bottom:12px}details details{background:#f8faf7}pre{white-space:pre-wrap;overflow-wrap:anywhere;line-height:1.65;background:#f5f7f3;padding:13px 16px;border-radius:5px}
.table-wrap{overflow:auto;margin:16px 0}table{border-collapse:collapse;width:100%;font-size:14px;line-height:1.7}th,td{padding:10px 12px;border:1px solid var(--line);text-align:left;vertical-align:top}th{background:#edf3ed;font-weight:650}td:first-child{min-width:125px}td{min-width:130px}hr{border:0;border-top:1px solid var(--line);margin:36px 0}li{margin:7px 0}
.toolbar{position:sticky;top:0;z-index:5;display:flex;gap:9px;flex-wrap:wrap;background:#eff4efee;padding:10px 18px;border-bottom:1px solid var(--line)}button,.toolbar a{font:14px inherit;background:white;color:var(--accent);border:1px solid #c6d6cb;border-radius:6px;padding:7px 12px;cursor:pointer;text-decoration:none}
@media(max-width:700px){main{padding:20px 18px 60px}h1{font-size:25px}table{font-size:13px}th,td{padding:8px}details{padding:0 10px}}
@media print{@page{size:A4;margin:15mm}body,main{background:white}main{max-width:none;padding:0;font-size:10pt}.toolbar{display:none}h1{font-size:20pt}h2{font-size:16pt;break-before:page}h3{font-size:13pt}table{font-size:9pt}details{border:0;padding:0}summary{color:#222}a{color:inherit;text-decoration:none}pre{background:#fafafa}tr,pre{break-inside:avoid}}
'''
TOOLS='''<div class="toolbar"><button onclick="document.querySelectorAll('details').forEach(x=>x.open=true)">展开全部</button><button onclick="document.querySelectorAll('details').forEach(x=>x.open=false)">收起全部</button><button onclick="document.querySelectorAll('details').forEach(x=>x.open=true);window.print()">打印 / 保存 PDF</button><a href="#跨题复盘索引">复盘索引</a><a href="#难度-2">难度 2</a><a href="#难度-3">难度 3</a><a href="#难度-4">难度 4</a><a href="#难度-5">难度 5</a></div>'''
page='<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>BBGRE 六选二错题复盘</title><style>'+STYLE+'</style>'+TOOLS+'<main>'+''.join(out)+'</main></html>'
DEST=SOURCE.with_suffix('.html');DEST.write_text(page,encoding='utf-8');print(DEST.name,len(page.encode()))
