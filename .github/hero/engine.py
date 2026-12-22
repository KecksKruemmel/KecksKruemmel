import sys,os,json,io,base64,urllib.parse
sys.path.insert(0,'v5');from inf import make
from PIL import Image,ImageDraw,ImageFont
P=lambda A,B,D,E,K:dict(A=A,B=B,D=D,E=E,K=K)
PAL=dict(
 gold=P([.012,.014,.03],[.72,.09,.03],[1,.52,.05],[1,.93,.74],[.55,.62,.85]),
 purple=P([.05,.015,.12],[.45,.08,.75],[1,.36,.05],[1,.93,.74],[.55,.35,1]),
 storm=P([.008,.02,.05],[.03,.16,.55],[.12,.62,1],[.86,.97,1],[.55,.62,.85]),
 prism=P([.03,.01,.09],[.75,.05,.55],[.08,.75,.95],[.95,1,.9],[.45,.25,1]),
 red=P([.03,.006,.012],[.55,.01,.05],[1,.13,.07],[1,.86,.78],[.75,.45,.6]),
 mint=P([.005,.025,.025],[.01,.28,.26],[.10,.85,.52],[.88,1,.92],[.4,.65,.8]),
 rose=P([.03,.01,.025],[.55,.04,.22],[1,.36,.30],[1,.90,.82],[.7,.5,.9]),
 amethyst=P([.02,.012,.06],[.22,.06,.62],[.62,.36,1],[.95,.90,1],[.35,.5,1]),
 bavaria=P([.008,.02,.06],[.02,.18,.62],[.35,.70,1],[1,1,1],[.8,.88,1]),
 lime=P([.03,.02,.008],[.45,.24,.02],[1,.70,.13],[1,.97,.80],[.72,.66,.60]),
 silver=P([.02,.022,.03],[.16,.18,.24],[.62,.66,.75],[1,1,1],[.6,.68,.9]))
class Eng:
    def __init__(s,pw):s.b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);
    def frames(s,key,W,H,pal,n,al=0,ts=None):
        g=s.b.new_page();g.goto('http://localhost:8123/v5/x.html?'+urllib.parse.urlencode(dict(w=W*2,h=H*2,s='b/'+key,v=1,al=al,p=json.dumps(PAL[pal]))));g.wait_for_function('window.ready',timeout=60000);r=[]
        for t in (ts or [i/n for i in range(n)]):
            d=g.evaluate('([t,a])=>{draw(t);return document.querySelector("canvas").toDataURL(a?"image/png":"image/jpeg",.96)}',[t,al])
            im=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1])));r.append(im.resize((W,H),Image.LANCZOS))
        g.close();return r
    def banner(s,key,text,pal,out,n,H=360,W=1200,width=1000,q=58,ms=60):
        make(text,W,H,width,f'v5/b/{key}.bin',maxh=175);f=s.frames(key,W,H,pal,n);save(f,out,ms,q);f[0].save(out.replace('.webp','-still.webp'),quality=90)
    def word(s,key,text,pal,h=90,t=.0):
        f=ImageFont.truetype('v5/ub9.ttf',100);b=f.getbbox(text);w=int((b[2]-b[0])*h*.62/ (f.getbbox('kd')[3]-f.getbbox('kd')[1]))+30
        make(text,w,h,w-24,f'v5/b/{key}.bin',maxh=h*.8);i=s.frames(key,w,h,pal,1,1,[t])[0];return i
    def button(s,key,text,pal,out,n=56):
        f=ImageFont.truetype('v5/ub6.ttf',34*2);b=f.getbbox(text);W=(b[2]-b[0])//2+104;H=100;W+=W%2
        make('x',W,H,50,f'v5/b/{key}.bin',pill=True);fr=[]
        for im in s.frames(key,W,H,pal,n,1):
            T=Image.new('RGBA',(W*2,H*2));d=ImageDraw.Draw(T);x=(W*2-b[2]-b[0])/2;y=H-(f.getbbox('Ho')[3]+f.getbbox('Ho')[1])/2
            d.text((x,y+3),text,font=f,fill=(255,255,255,120));d.text((x,y),text,font=f,fill=(16,12,14,255));fr.append(Image.alpha_composite(im.convert('RGBA'),T.resize((W,H),Image.LANCZOS)))
        save(fr,out,70,72)
def save(f,out,ms,q):os.makedirs(os.path.dirname(out),exist_ok=True);f[0].save(out,save_all=True,append_images=f[1:],duration=ms,loop=0,quality=q,method=4,kmin=0,kmax=1)
os.makedirs('v5/b',exist_ok=True)
