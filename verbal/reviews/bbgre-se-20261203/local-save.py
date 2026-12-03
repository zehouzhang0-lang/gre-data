from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent
PAGE='''<!doctype html><meta charset="utf-8"><title>本地错题资料保存</title><h1>本地错题资料保存</h1><p>仅监听本机。将当前批次 JSON 保存至本地忽略目录。</p><form method="post"><label>文件名 <input name="name" value="page1-raw.json"></label><p><label>JSON 内容<br><textarea name="content" rows="20" cols="110"></textarea></label></p><button>保存本地文件</button></form>'''
class Handler(BaseHTTPRequestHandler):
 def do_GET(self):
  content=(ROOT/'BBGRE-六选二错题复盘-20261203.html').read_bytes() if self.path.split('?')[0]=='/review' else PAGE.encode()
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.end_headers();self.wfile.write(content)
 def do_POST(self):
  from urllib.parse import parse_qs
  data=parse_qs(self.rfile.read(int(self.headers['Content-Length'])).decode(),keep_blank_values=True)
  name=data['name'][0]
  if not name.endswith('.json') or Path(name).name!=name: raise ValueError('Invalid filename')
  content=data['content'][0];parsed=json.loads(content)
  (ROOT/name).write_text(content,encoding='utf-8')
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.end_headers();self.wfile.write(('<meta charset="utf-8"><h1>已保存 '+name+'</h1><p>记录数 '+str(len(parsed))+'</p><a href="/">返回编辑器</a>').encode())
 def log_message(self,*args): pass
ThreadingHTTPServer(('127.0.0.1',8766),Handler).serve_forever()
