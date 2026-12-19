# 5.6.2 hosted staging review

Source 61653d260373fdb0d430103172eb6254abc91f57. No public deployment or account activity. Existing Android 5.6.1 is unchanged. Work verified the archived starting source matched ce422a5767357a0e6c4316c188fad9199e20e467.

## Evidence
Chromium with local routes, synthetic MP3s, the 5.6.1 asset package and mock authorization and media responses. The prior regression suite passed including cancelled confirmation with zero requests, transient storage retry, uncertain POST guard, session cleanup and successful retry. The additional creator test passed with Five Little Monkeys, 小星星 and a placeholder unmatched title. Verified shared icon state, manual choice through refresh, review shortcut, signed-out stop, explicit upload, simulated 503 at playlist creation, successful approved retry with no extra audio PUTs. No automatic retry of playlist creation.

## Remaining
Work must stage the matching asset paths and hashes, confirm OAuth redirect configuration and verify the hosted interface on Android. Sign in before selecting songs. Save a full ZIP before reauthentication because navigation can discard unsaved work. Verify a real interruption using a disposable playlist, check Yoto before retrying, then verify playback, icons, runtime and cover. The duplicate warning within the current review session cannot guarantee remote uniqueness. Pixel's proposed bilingual metadata audit is separate. Jeslyn owns deployment approval.

## Additional test
Run from the extracted development/qa directory with the staged HTML at development/index.html, original StudioStart.zip one level above development, and CHROME set to the test browser executable.

```python
import subprocess as sp, os, zipfile, json,tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
base=Path(__file__).absolute().parent.parent
with tempfile.TemporaryDirectory() as tmp:
 os.chdir(tmp)
 env=dict(os.environ,HOME=tmp,PATH=str(base/'qa/mock')+':'+os.environ['PATH'])
 sp.run(['ffmpeg','-loglevel','error','-f','lavfi','-i','sine=duration=2','tone.mp3'],check=True)
 a=sp.Popen(['python',base/'yoto430.py'],env=env,stdout=sp.PIPE,text=True)
 try:
  for i in range(4):k=a.stdout.readline().strip()
  with sync_playwright() as p:
   b=p.chromium.launch(executable_path=os.getenv('CHROME','/tmp/btest/chrome'),args=['--no-sandbox'])
   t=b.new_page(viewport={'width':360,'height':800});t.set_default_timeout(4500)
   from urllib.parse import unquote
   errors=[];t.on('pageerror',lambda e:errors.append(str(e)))
   url='https://jeswsx.github.io/yoto-playlist-uploader/'
   z=zipfile.ZipFile(base.parent/'StudioStart.zip')
   def route(r):
    f=unquote(r.request.url[len(url):])
    if not f:r.fulfill(path=base/'index.html',content_type='text/html')
    elif 'preview/'+f in z.namelist():r.fulfill(body=z.read('preview/'+f))
    else:r.abort()
   t.route('**/*',route);t.goto(url)
   t.click('#createU');t.fill('#nameU','Bedtime 晚安')
   t.set_input_files('#chooseU',[dict(name=n+'.mp3',mimeType='audio/mpeg',buffer=Path('tone.mp3').read_bytes()) for n in ['Five Little Monkeys','小星星','Qxzx']])
   t.click('#prepU');expect(t.locator('#messageU')).to_contain_text('Preview the suggestions',timeout=10000)
   assert t.evaluate("songs.map(s=>!!s.icon)")==[True,True,False]
   t.locator('#rowsU select').last.select_option(index=3)
   t.click('#redoU');t.click('#jumpReviewU');t.click('#finalU')
   expect(t.locator('#totalU')).to_contain_text('0 missing icons')
   t.click('#sendU');expect(t.locator('#messageU')).to_contain_text('Save your ZIP')
   print('Artwork sync, manual override, review shortcut and signed-out protection passed')
   t.evaluate("""()=>{window.calls=[];token='mock';expires=Date.now()+60000;window.fetch=async(url,opt)=>{
    calls.push(String(url));let data={};
    if(opt.method==='PUT')return new Response('',{status:calls.filter(x=>x.includes('amazonaws')).length===1?503:200});
    if(url.endsWith('uploadUrl'))data={upload:{uploadId:'fake',uploadUrl:'https://test.amazonaws.com/put'}};
    if(url.includes('transcoded'))data={transcode:{transcodedSha256:'fake',transcodedInfo:{duration:2,fileSize:9300,channels:2,format:'mp3'}}};
    if(url.includes('displayIcons'))data={displayIcon:{mediaId:'mock'}};
    if(url.includes('coverImage'))data={coverImage:{mediaUrl:'https://test.yotoplay.com/image'}};
    if(url.endsWith('/content')&&!window.okNow)return new Response('',{status:503});
    return Response.json(data)};controls()}""")
   t.on('dialog',lambda d:d.accept())
   t.click('#sendU');expect(t.locator('#transferU')).to_contain_text('Upload stopped. playlist creation',timeout=20000)
   assert t.evaluate("calls.filter(x=>x.endsWith('/content')).length")==1
   t.evaluate("window.okNow=true");t.click('#sendU')
   expect(t.locator('#transferU')).to_contain_text('Playlist request succeeded')
   assert t.evaluate("calls.filter(x=>x.includes('amazonaws')).length")==4
   assert not errors,errors
   print('Failure stage, recovery, audio reuse and explicit upload passed')
 finally:a.terminate();a.wait()

```