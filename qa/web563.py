from pathlib import Path
from playwright.sync_api import sync_playwright,expect
import tempfile,subprocess,hashlib,threading,json,re,functools,http.server,urllib.request
site=Path('site563').resolve()
class Quiet(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(site)))
threading.Thread(target=server.serve_forever,daemon=True).start()
url='http://127.0.0.1:%d/'%server.server_port
index=json.loads(re.search(r'const index=(\[.*\]);',(site/'index.html').read_text()).group(1))
count=0
for a in index:
 if a['category'] not in ['cover','icon','static']:continue
 with urllib.request.urlopen(url+urllib.parse.quote(a['path'])) as r:
  assert r.headers.get_content_type().startswith('image/') and hashlib.sha256(r.read()).hexdigest()==a['sha256']
 count+=1
print(count,'HTTP hashes passed')
with sync_playwright() as p,tempfile.TemporaryDirectory() as tmp:
 b=p.chromium.launch(executable_path='/tmp/btest/chrome',args=['--no-sandbox'])
 t=b.new_page(viewport={'width':360,'height':800},is_mobile=True,has_touch=True)
 errors=[];t.on('pageerror',lambda e:errors.append(str(e)))
 t.set_default_timeout(5500)
 t.goto(url)
 assert not t.evaluate("performance.getEntriesByType('resource').some(e=>/\\.(gif|jpg|png)$/.test(e.name))")
 f=Path(tmp)/'tone.mp3'
 subprocess.run(['ffmpeg','-loglevel','error','-f','lavfi','-i','sine=duration=1',str(f)],check=True)
 t.click('#createU');t.fill('#nameU','Children Song')
 t.set_input_files('#chooseU',[dict(name=n+'.mp3',mimeType='audio/mpeg',buffer=f.read_bytes()) for n in ['Brush Your Teeth','小星星','Five Little Pumpkins','Little Snowflake','Qxzx']])
 t.click('#prepU');expect(t.locator('#messageU')).to_contain_text('Preview the suggestions')
 print(t.locator('#rowsU select').evaluate_all('xs=>xs.map(x=>x.value)'), t.input_value('#coverU'))
 assert 'toothbrush' in t.locator('#rowsU select').first.input_value()
 assert 'star' in t.locator('#rowsU select').nth(1).input_value()
 assert not t.locator('#rowsU select').last.input_value()
 t.click('#jumpReviewU');t.click('#finalU');expect(t.locator('#totalU')).to_contain_text('5 tracks')
 assert t.evaluate('document.body.scrollWidth<=innerWidth')
 t.click('#sendU');expect(t.locator('#messageU')).to_contain_text('Save your ZIP')
 assert not errors,errors
 t.reload();t.route('**/*.gif',lambda r:r.fulfill(body=b'wrong',content_type='image/gif'))
 t.click('#createU');t.set_input_files('#chooseU',dict(name='Brush Your Teeth.mp3',mimeType='audio/mpeg',buffer=f.read_bytes()))
 t.click('#prepU');expect(t.locator('#messageU')).to_contain_text('verification failed')
 assert not t.is_visible('#doneU')
 print('Lazy load, Android viewport, review, signed-out block and changed asset rejection passed')
 b.close()
server.shutdown()
