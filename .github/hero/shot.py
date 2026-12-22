import sys,base64,os,time
from playwright.sync_api import sync_playwright
qs,out,ts=sys.argv[1],sys.argv[2],[float(x) for x in sys.argv[3].split(',')] if ',' in sys.argv[3] else [i/int(sys.argv[3]) for i in range(int(sys.argv[3]))]
os.makedirs(out,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page();g.on('console',lambda m:print(m.text[:200]));g.on('pageerror',lambda e:print('ERR',e))
    g.goto('http://localhost:8123/index.html?'+qs);g.wait_for_function('window.ready',timeout=60000);a=time.time()
    for i,t in enumerate(ts):
        d=g.evaluate('t=>{draw(t);return document.querySelector("canvas").toDataURL("image/jpeg",.95)}',t)
        open(f'{out}/{i:04d}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
    print('s/frame',(time.time()-a)/len(ts))
