"""Build private static staging files from the tested StudioStart.zip. No publish step."""
from pathlib import Path
import json,re,hashlib,zipfile,sys
root=Path(__file__).resolve().parent
html=(root/'index.html').read_text()
index=json.loads(re.search(r'const index=(\[.*\]);',html).group(1))
def digest(b): return hashlib.sha256(b).hexdigest()
site=Path('site563')
site.mkdir(exist_ok=False)
def put(path,data):
 if not re.fullmatch(r'[a-zA-Z0-9._ /-]+',path) or any(x in ['.','..',''] for x in path.split('/')):raise ValueError(path)
 file=site/path
 file.parent.mkdir(parents=True,exist_ok=True)
 with file.open('xb') as f:f.write(data)
put('index.html',html.encode())
with zipfile.ZipFile(sys.argv[1]) as archive:
 for a in index:
  if a['category'] not in ('cover','icon','static'):continue
  entry=archive.getinfo('preview/'+a['path'])
  if entry.file_size>8388608:raise ValueError('Oversized media')
  data=archive.read(entry)
  if digest(data)!=a['sha256']:raise ValueError('Hash mismatch')
  put(a['path'],data)
 for name in ('classic','paper-a','paper-b','scenes','storybook'):
  path='v3/'+name+'.webp'
  data=(root/path).read_bytes()
  if data!=archive.read('preview/'+path):raise ValueError(path)
  put(path,data)
files=sorted(x for x in site.rglob('*') if x.is_file())
if len(files)!=158:raise ValueError('Incorrect staging inventory')
with zipfile.ZipFile('StudioWeb563.zip','x',zipfile.ZIP_DEFLATED) as z:
 for file in files:z.write(file,file.relative_to(site).as_posix())
print(len(files),'files packaged')
