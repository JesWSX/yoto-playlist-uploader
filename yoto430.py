import subprocess as sp, json,sys,secrets,tempfile,zipfile,os,shutil,hashlib,threading,time
from pathlib import Path
from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
os.umask(0o077)
root='/apps/bdpan/'
cli='/root/.local/bin/bdpan'
limit=100*1024**2
def run(*args,mount=None):
    cmd=['proot-distro','login','debian']
    if mount: cmd+=['--bind',str(mount)+':/mnt']
    r=sp.run(cmd+['--',cli,*args,'--no-check-update'],stdout=sp.PIPE,stderr=sp.DEVNULL,timeout=45 if args[0]=='ls' else 165,stdin=sp.DEVNULL)
    if r.returncode: raise ValueError('Baidu command failed. Check the connection and sign-in.')
    return r.stdout
def nameok(n):
    return isinstance(n,str) and n not in ('','.','..') and not any(ord(c)<32 or c in '/\\' for c in n)
def listing(folder):
    d=json.loads(run('ls',folder,'--json').decode('utf8'))
    for _ in range(3):
        if isinstance(d,dict): d=next((d[k] for k in ('data','list','files','items') if k in d),None)
    if not isinstance(d,list): raise ValueError('Unexpected Baidu listing format.')
    for obj in d:
        n=obj.get('server_filename') or obj.get('name') or obj.get('filename')
        if not nameok(n): raise ValueError('Unrecognised file name in listing.')
        if str(obj.get('isdir',obj.get('is_dir',False))).lower() in ('true','1'): yield folder+n+'/',0
        elif n.lower().endswith('.mp3'): yield folder+n,int(obj.get('size') or 0)
def walk(folder):
    for p,s in listing(folder):
        if p.endswith('/'): yield from walk(p)
        else: yield p,s
def fetch(p,s):
    if s>limit: raise ValueError('File exceeds 100 MB.')
    with tempfile.TemporaryDirectory(dir=Path.home()) as tmp:
        run('download',p,'/mnt/',mount=tmp)
        f=Path(tmp)/p.split('/')[-1]
        if f.is_symlink() or not f.is_file() or not 0<f.stat().st_size<=limit or (s and f.stat().st_size!=s): raise ValueError('Download size or name mismatch.')
        return f.read_bytes()
def batch():
    base=Path.home()/'storage/downloads'
    if not base.is_dir(): sys.exit('Downloads unavailable. Check Termux storage permission.')
    saved=skipped=failed=0
    for p,s in walk(root):
        try:
            f=base/'YotoMusic'/p[len(root):]
            if not f.resolve().is_relative_to(base.resolve()): raise ValueError()
            if f.exists():
                if s and f.stat().st_size==s: skipped+=1;continue
                raise ValueError()
            f.parent.mkdir(exist_ok=True,parents=True)
            data=fetch(p,s)
            with f.open('xb') as out: out.write(data)
            saved+=1
            print('Saved',saved,flush=True)
        except Exception:
            failed+=1;print('Skipped conflict or failed transfer at item',saved+skipped+failed)
    print('Saved',saved,'• same name and size skipped',skipped,'• conflicts/errors',failed)
if sys.argv[1:]==['all']:
    try: batch()
    except Exception: sys.exit('Listing failed. Check Baidu sign-in and network.')
    sys.exit()
origin='https://jeswsx.github.io'
key=secrets.token_hex(12)
known={'root':(root,0)}
def entry(p,s):
    i=hashlib.sha256(p.encode()).hexdigest()
    known[i]=(p,s)
    return dict(id=i,name=p.rstrip('/').split('/')[-1],folder=p.endswith('/'),size=s)
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args): pass
    def send(self,data,mime='text/plain',code=200):
        self.send_response(code)
        self.send_header('Content-Security-Policy', "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; media-src blob:; connect-src 'self'; frame-ancestors 'none'; form-action 'none'")
        if self.headers.get('Origin')==origin:
            self.send_header('Access-Control-Allow-Origin',origin)
            self.send_header('Access-Control-Allow-Headers','X-Key')
            self.send_header('Access-Control-Allow-Methods','POST')
            self.send_header('Access-Control-Allow-Private-Network','true')
        for k,v in [('Content-Type',mime),('Content-Length',str(len(data))),('Cache-Control','no-store'),('X-Frame-Options','DENY'),('Cross-Origin-Resource-Policy','same-origin'),('X-Content-Type-Options','nosniff')]:self.send_header(k,v)
        self.end_headers();self.wfile.write(data)
    def do_GET(self):
        if self.headers.get('Host')!=host:return self.send(b'',code=403)
        self.send(b'<!doctype html><html lang="en"><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Baidu \xe2\x80\xa2 Phone picker</title>\n<style>body{background:#fff5ed;color:#39434d;font:17px/1.5 system-ui;margin:20px auto;max-width:560px;padding:14px}main{background:white;border-radius:18px;padding:16px}h2{color:#674f79;margin:0}input,button{font:inherit;max-width:100%;box-sizing:border-box;padding:10px;border:1px solid #b7aebe;border-radius:10px;margin:5px 0}input:not([type=checkbox]),audio{width:100%}button{background:#ceebe3;color:#222}#send,#join{color:white;background:#674f79}#rows div{border-bottom:1px solid #eee;padding:9px 0}label,button,p{overflow-wrap:anywhere}input[type=checkbox]{width:20px;height:20px;accent-color:#674f79}button:disabled{opacity:.55}</style>\n<main><h2>Baidu on this phone</h2><p>Yoto 4.3.0 \xc2\xb7 Keep Termux running.</p>\n<form id="auth"><label>Private code from Termux<input id="code" type=password autocomplete=off required></label><button id="join">Show my songs</button></form>\n<p id="status" role=status></p>\n<section hidden id="list"><strong id="path"></strong><br><button id="back">Up</button> <button id="reload">Refresh</button>\n<details><summary>Smart Baidu search</summary>\n<p>Search all folders by song or folder name. Enter one per line. Only selected songs are transferred.</p>\n<textarea style="width:95%;font-size:16px" rows="4" id="queries" placeholder="Five Little Monkeys&#10;\xe5\x84\xbf\xe6\xad\x8c/\xe5\xb0\x8f\xe6\x98\x9f\xe6\x98\x9f.mp3"></textarea>\n<label><input type="checkbox" id="folders"> Match folder names</label>\n<button id="findSongs">Find songs</button><button id="refreshIndex">Refresh index</button>\n<div id="matches"></div><button hidden id="choose">Use these matches</button><p id="pickNote" role="status"></p></details><input type=search id="search" placeholder="Search this folder">\n<audio id="player" hidden controls></audio><div id="rows"></div>\n<p id="count"></p><button id="send">Send selection to uploader</button> <button id="save">Save selected MP3s</button><p id="result" role=status></p></section></main>\n<script>\nconst $=s=>document.getElementById(s),target=\'https://jeswsx.github.io\',path4=[{id:\'root\',name:\'bdpan\'}],selected=new Map();\nlet key=\'\',items=[],url,waiting=false;\nasync function request(op,x){\n const r=await fetch(\'/\'+op+\'/\'+x.id,{method:\'POST\',headers:{\'X-Key\':key},signal:AbortSignal.timeout(op===\'list\'?60000:180000)});\n if(r.status===403){$(\'auth\').hidden=false;throw Error(\'Use the current pairing code.\')}\n if(!r.ok)throw Error(\'Check the Baidu connection in Termux.\');\n return op===\'list\'?r.json():r.blob()\n}\nasync function work(fn){\n if(waiting)return;waiting=true;\n document.querySelectorAll(\'button,input,textarea,select\').forEach(b=>b.disabled=true);\n $(\'result\').textContent=\'\';\n try{await fn()}catch(e){$(\'result\').textContent=$(\'status\').textContent=e.message}\n finally{waiting=false;document.querySelectorAll(\'button,input,textarea,select\').forEach(b=>b.disabled=false);paint()}\n}\nfunction load(p){work(async()=>{\n $(\'status\').textContent=\'Reading folder\xe2\x80\xa6\';items=await request(\'list\',p.at(-1));path4.splice(0,path4.length,...p);\n $(\'status\').textContent=\'Connected \xc2\xb7 \'+items.length+\' listed\';$(\'search\').value=\'\';$(\'auth\').hidden=true;$(\'list\').hidden=false\n})}\nfunction count(){\n $(\'count\').textContent=selected.size+\' selected\';$(\'send\').disabled=!selected.size||!opener||opener.closed;$(\'save\').disabled=!selected.size\n}\nfunction paint(){\n $(\'back\').disabled=path4.length===1;$(\'path\').textContent=path4.map(x=>x.name).join(\' / \');$(\'rows\').replaceChildren();\n for(const x of items.filter(x=>x.name.toLowerCase().includes($(\'search\').value.toLowerCase()))){\n x.path=path4.slice(1).map(y=>y.name).concat(x.name).join("/");const row=document.createElement(\'div\'),b=document.createElement(\'button\');\n if(x.folder){b.textContent=\'\xe2\x96\xb8 \'+x.name;b.onclick=()=>load([...path4,x])}\n else{const label=document.createElement(\'label\'),c=document.createElement(\'input\');c.type=\'checkbox\';c.checked=selected.has(x.id);c.onchange=()=>{if(c.checked)selected.set(x.id,x);else selected.delete(x.id);count()};label.append(c,\' \'+x.name+\' \');row.append(label);\n b.textContent=\'Preview\';b.onclick=()=>work(async()=>{const f=await request(\'audio\',x);if(url)URL.revokeObjectURL(url);$(\'player\').src=url=URL.createObjectURL(f);$(\'player\').hidden=false;$(\'player\').play().catch(()=>{})})}\n row.append(b);$(\'rows\').append(row)\n }count()\n}\n$(\'auth\').onsubmit=e=>{e.preventDefault();key=$(\'code\').value.trim().toLowerCase();$(\'code\').value=\'\';if(!/^[a-f0-9]{24}$/.test(key)){$(\'status\').textContent=\'Enter the 24-character code.\';return}load(path4.slice())};\n$(\'reload\').onclick=()=>load(path4.slice());$(\'back\').onclick=()=>load(path4.slice(0,-1));$(\'search\').oninput=paint;\nfunction transfer(save){work(async()=>{\n const files=[];let size=0;\n if(!save&&(selected.size>200||[...selected.values()].reduce((n,x)=>n+x.size,0)>104857600))throw Error(\'Select up to 200 songs and 100 MB.\');\n let i=0;for(const x of selected.values()){\n $(\'result\').textContent=\'Getting \'+(++i)+\' of \'+selected.size;\n const blob=await request(\'audio\',x);size+=blob.size;\n if(save){const a=document.createElement(\'a\');a.href=URL.createObjectURL(blob);a.download=x.name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),60000)}\n else{if(size>104857600)throw Error(\'Over 100 MB.\');files.push(new File([blob],x.name,{type:\'audio/mpeg\'}))}\n }\n if(save){$(\'result\').textContent=\'Check Downloads, then choose downloaded MP3s in the uploader.\';return}\n if(!opener||opener.closed)throw Error(\'Use Save selected MP3s instead.\');\n $(\'result\').textContent=\'Waiting for Studio to confirm receipt\xe2\x80\xa6\';\n clearTimeout(receiptTimer);\n receiptTimer=setTimeout(()=>{$(\'result\').textContent=\'No confirmation yet. Check the original Studio draft before retrying. If the song is missing, save the MP3 here and import it.\'},12000);\n opener.postMessage({kind:\'yoto404\',files,paths:[...selected.values()].map(x=>x.path)},target)\n})}\n$(\'send\').onclick=()=>transfer(false);$(\'save\').onclick=()=>transfer(true);\nlet receiptTimer;onmessage=e=>{if(e.origin===target&&e.source===opener&&e.data===\'received404\'){clearTimeout(receiptTimer);$(\'result\').textContent=\'Received. Return to the uploader and tap Add to draft.\'}};\nfunction folded(s){return s.normalize(\'NFKC\').toLowerCase().trim()}\nfunction simple(s){return folded(s).replace(/\\.mp3$/,\'\').replace(/^\\d+[.\\s_-]+(?=\\D)/,\'\').replace(/[^\\p{L}\\p{N}]/gu,\'\')}\nfunction matchFiles(pool,name,folder=\'\',partial=false){\n const a=pool.filter(x=>!folder||folded(x.path.split(\'/\').slice(0,-1).join(\'/\'))===folded(folder));\n const exact=a.filter(x=>folded(x.name)===folded(name));\n if(exact.length)return exact;\n const n=simple(name);if(!n)return [];\n const same=a.filter(x=>simple(x.name)===n);\n return same.length||!partial?same:a.filter(x=>simple(x.name).includes(n))\n}\nlet catalog=null;\nasync function scanTree(){\n const list=[],todo=[{id:\'root\',path:\'\'}];let i=0;\n while(todo.length){\n  if(++i>500||list.length>20000)throw Error(\'Index too large. Browse by folder instead.\');\n  $(\'status\').textContent=\'Reading folder \'+i+\' \xc2\xb7 \'+list.length+\' MP3s\';\n  const dir=todo.pop();\n  for(const x of await request(\'list\',dir)){\n   x.path=dir.path+x.name;\n   if(x.folder)todo.push({...x,path:x.path+\'/\'});else list.push(x)\n  }\n }\n catalog=list.sort((a,b)=>a.path.localeCompare(b.path,undefined,{numeric:true}));\n $(\'status\').textContent=catalog.length+\' MP3s indexed\';\n}\nfunction invalidate(){ $(\'pickNote\').textContent=\'\'; $(\'matches\').replaceChildren();$(\'choose\').hidden=true }\n$(\'queries\').oninput=$(\'folders\').onchange=invalidate;\nfunction findSongs(refresh){work(async()=>{\n invalidate();\n if(refresh)catalog=null;\n if(!catalog)await scanTree();\n const lines=$(\'queries\').value.split(/\\n/).map(x=>x.trim()).filter(Boolean);\n if(!lines.length){$(\'status\').textContent=catalog.length+\' indexed. Enter a name.\';return}\n if(lines.length>200)throw Error(\'Search up to 200 lines.\');\n const picks=[];let missing=0;\n for(const line of lines){\n  const parts=line.split(\'/\'),name=parts.pop();\n  const folders=$(\'folders\').checked;\n  const hits=folders?catalog.filter(x=>folded(x.path.split(\'/\').slice(0,-1).join(\'/\')).includes(folded(line))):matchFiles(catalog,name,parts.join(\'/\'),true);\n  const row=document.createElement(\'label\');row.textContent=line+\' \xc2\xb7 \'+(hits.length?hits.length+\' found\':\'Missing\');\n  $(\'matches\').append(row);\n  if(!hits.length){missing++;continue}\n  if(hits.length>200){invalidate();throw Error(\'Too many matches. Narrow your search.\')}\n  if(folders){\n   for(const x of hits){const b=document.createElement(\'input\');b.type=\'checkbox\';b.checked=true;const l=document.createElement(\'label\');l.append(b,x.path);$(\'matches\').append(l);picks.push(()=>b.checked?[x]:[])}\n  }else{\n   const s=document.createElement(\'select\');s.style.width=\'100%\';\n   if(hits.length>1)s.add(new Option(\'Choose a match\',\'\'));\n   hits.forEach((x,i)=>s.add(new Option(x.path,i)));row.append(s);\n   picks.push(()=>s.value===\'\'?null:[hits[s.value]])\n  }\n }\n const tell=msg=>{$(\'pickNote\').textContent=$(\'result\').textContent=msg};\n $(\'choose\').hidden=!picks.length;\n if(missing)$(\'pickNote\').textContent=picks.length?missing+\' missing. Use these matches will skip missing names.\':\'No matches. Try a different name. Your selection is unchanged.\';\n $(\'choose\').onclick=()=>{\n  const choices=picks.map(f=>f());\n  if(choices.includes(null)){ tell(\'Resolve multiple matches by choosing a file for each name first.\');return }\n  const next=new Map(choices.flat().map(x=>[x.id,x]));\n  if(!next.size||next.size>200){tell(\'Choose 1\xe2\x80\x93200 tracks.\');return}\n  if(selected.size&&!confirm(\'Replace the picker selection?\'))return;\n  selected.clear();next.forEach((x,k)=>selected.set(k,x));paint();tell(next.size+\' selected in search order. \'+(missing?missing+\' missing skipped. \':\'\')+\'Tap Send selection to uploader.\');$(\'count\').scrollIntoView()\n };\n})}\n$(\'findSongs\').onclick=()=>findSongs(false);$(\'refreshIndex\').onclick=()=>findSongs(true);\n</script></html>\n','text/html; charset=utf-8')
    def do_OPTIONS(self):
        self.send(b'',code=204)
    def do_POST(self):
        if self.headers.get('Host')!=host or self.headers.get('Origin') not in (origin,'http://'+host):
            print('Address or origin rejected.',flush=True)
            return self.send(b'',code=403)
        if not secrets.compare_digest(self.headers.get('X-Key','').encode(),key.encode()):
            print('Pairing code rejected.',flush=True)
            return self.send(b'',code=403)
        if self.path=='/status/root':
            print('Phone paired.',flush=True)
            return self.send(b'{"ready":true}','application/json')
        if self.path=='/list/root' and initial:
            return self.send(initial.pop(),'application/json')
        print('Reading from Baidu...',flush=True)
        try:
            _,op,i=self.path.split('/')
            p,s=known[i]
            if op=='audio' and s>=0 and p.lower().endswith('.mp3'):return self.send(fetch(p,s),'audio/mpeg')
            if op=='list' and p.endswith('/'):return self.send(json.dumps([entry(*x) for x in listing(p)]).encode(),'application/json')
            raise ValueError()
        except Exception as ex:
            self.send(b'Check Baidu login, network and file size. Refresh the folder and retry.',code=502)
server=ThreadingHTTPServer(('127.0.0.1',48739),Handler)
host='127.0.0.1:'+str(server.server_port)
server.timeout=1
initial=[]
print('Checking Baidu folder in the foreground...',flush=True)
try:
    records=[entry(*x) for x in listing(root)]
    initial.append(json.dumps(records).encode())
    print('Baidu ready. Items:',len(records),flush=True)
except Exception:
    print('Baidu folder check failed. Connect to retry.',flush=True)
print('Private pairing code for the uploader. Expires in 60 minutes. Ctrl+C to stop.',flush=True)
print(key,flush=True)
end=time.monotonic()+3600
try:
    while time.monotonic()<end:server.handle_request()
except KeyboardInterrupt:pass
