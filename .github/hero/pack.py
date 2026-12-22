from PIL import Image
import glob,os
A='/home/claude/keckskruemmel/assets/v4/';os.makedirs(A,exist_ok=True)
def sv(fr,n,ms,q):fr[0].save(A+n,save_all=True,append_images=fr[1:],duration=ms,loop=0,quality=q,method=4,minimize_size=False);print(n,os.path.getsize(A+n)//1024,'KB',len(fr))
L=lambda d:[Image.open(f).convert('RGB') for f in sorted(glob.glob(d+'/*.jpg'))]
h=L('f1');sv(h,'hero.webp',80,58);h[0].save(A+'hero-still.webp',quality=88)
sv(L('f3'),'hero-mobile.webp',109,52)
f=L('f2');sv(f,'footer.webp',100,64);f[0].save(A+'footer-still.webp',quality=88)
# Atmos: harte Blockkante zieht wie eine Wetterfront durch
W=[Image.open(f'co/w_{k}.png').convert('RGB') for k in ['tornado','sky-storm','hurricane-eye','rain-heavy','winter','autumn']]
w,hh=W[0].size;B=50;fr=[];du=[];import random;random.seed(4);jit=[random.randint(0,5)*B for _ in range(hh//B+1)]
for i,a in enumerate(W):
    b=W[(i+1)%len(W)];fr.append(a);du.append(2200);N=14
    for s in range(1,N):
        m=a.copy();e=w-(w+6*B)*s/N
        for r in range(hh//B+1):
            x=max(0,int((e+jit[r])//B*B))
            if x<w:
                m.paste(b.crop((x,r*B,w,min(hh,r*B+B))),(x,r*B))
                m.paste((245,158,11),(x,r*B,min(w,x+10),min(hh,r*B+B)))
        fr.append(m);du.append(45)
sv(fr,'atmos.webp',du,72);W[0].save(A+'atmos-still.webp',quality=88)
for n in os.listdir('co'):
    if n.startswith('w_'):continue
    i=Image.open('co/'+n)
    if n[0] in 'hb' :i.save(A+n,optimize=True)
    else:i.convert('RGB').save(A+n[:-4]+'.webp',quality=90)
