from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageSequence
import numpy as np,os,shutil,random,sys
sys.path.insert(0,'v5');from engine import PAL
K='/home/claude/keckskruemmel/assets/';A=K+'v6/';os.makedirs(A,exist_ok=True)
F=ImageFont.truetype('v5/inter.ttf',33);F2=ImageFont.truetype('v5/inter.ttf',38)
c8=lambda c:np.array([min(1,x)**(1/1.85) for x in c])*255
def rim(w,h,pal,r=34,t=6):
    p=PAL[pal];st=[(0,c8(p['E'])),(.22,c8(p['D'])),(.45,c8(p['B'])*.6),(.6,c8(p['A'])),(.78,c8(p['D'])),(.9,c8(p['E'])),(1,c8(p['K']))]
    y,x=np.mgrid[0:h,0:w];u=(x/w+y/h)/2;im=np.stack([np.interp(u,[s[0] for s in st],[s[1][i] for s in st]) for i in range(3)],-1).astype('u1')
    S=3;m=Image.new('L',(w*S,h*S));d=ImageDraw.Draw(m);d.rounded_rectangle((0,0,w*S-1,h*S-1),r*S,fill=255);o=m.resize((w,h),Image.LANCZOS).copy();d.rounded_rectangle((t*S,t*S,(w-t)*S-1,(h-t)*S-1),(r-t)*S,fill=0)
    return Image.fromarray(im),m.resize((w,h),Image.LANCZOS),o
def bg(w,h,pal):
    p=PAL[pal];y,x=np.mgrid[0:h,0:w];g=np.exp(-(((x-w*.2)/(w*.7))**2+((y-h*.55)/(h*.5))**2))[...,None];return Image.fromarray((np.array([7,6,10])+g*c8(p['B'])*.30).clip(0,255).astype('u1'))
def wrap(d,t,x,y,w,f,lh):
    l='';
    for q in t.split():
        if d.textlength((l+' '+q).strip(),font=f)>w:d.text((x,y),l,font=f,fill=(196,201,212));y+=lh;l=q
        else:l=(l+' '+q).strip()
    d.text((x,y),l,font=f,fill=(196,201,212))
def word(k,h):i=Image.open(f'o/{k}.png').convert('RGBA');i=i.crop(i.getbbox());return i.resize((int(i.width*h/i.height),h),Image.LANCZOS)
def fin(c,pal):
    g,m,o=rim(*c.size,pal);c=c.convert('RGB');c.paste(g,(0,0),m);c=c.convert('RGBA');c.putalpha(o);return c
def sv(fr,n,dur=None):
    if len(fr)==1:fr[0].save(A+n,quality=90)
    else:fr[0].save(A+n,save_all=True,append_images=fr[1:],duration=dur,loop=0,quality=72,method=4)
    print(n,os.path.getsize(A+n)//1024)
def small(src,k,pal,txt,n,H=740,top=472,wh=52):
    im=Image.open(src);base=bg(840,H,pal);w=word(k,wh);base.paste(w,(42,top+38),w);wrap(ImageDraw.Draw(base),txt,42,top+118,756,F,45);fr=[];du=[]
    for f in ImageSequence.Iterator(im):
        f=f.convert('RGB');c=base.copy();c.paste(f.crop((0,0,840,top)),(0,0));fr.append(fin(c,pal));du.append(im.info.get('duration',100))
    sv(fr,n,du)
small(K+'cards2/kecksvoice.png','w_voice','rose','Taste halten, reden, Text steht da. Läuft komplett offline.','voice.webp',wh=48)
small(K+'cards2/screenredactor.png','w_redactor','mint','Schwärzt Passwörter und API Keys live, bevor dein Stream sie sieht.','redactor.webp',wh=48)
small(K+'cards2/kecks_pixel.png','w_pixel','silver','Meine eigene Pixelschrift. Frei nutzbar, auch kommerziell.','pixel.webp')
small(K+'cards2/led_studio.png','w_led','red','Steuert ein Bluetooth LED Display im Browser oder aus Home Assistant.','led.webp',wh=48)
small(K+'cards3/spectra.webp','w_spectra','prism','Lichtoptik für Minecraft. Sonnenlicht mit Prismen spalten, mit Spiegeln lenken.','spectra.webp',wh=60)
small('co/daremod.png','w_dare','purple','Zufällige Mutproben für den ganzen Server. Wer versagt, wird bestraft.','dare.webp',wh=48)
CT='Minecraft Launcher aus Rust. Eigener Mod mit 76 Modulen für PvP, HUD und Leistung.'
small('co/kecksclient-mobile.png','w_client','gold',CT,'client-mobile.webp',H=770,top=506,wh=48)
small(K+'cards3/kexplorer-mobile.webp','w_kexplorer','lime','Datei Explorer aus Rust. Findet jede Datei auf deinem PC, während du noch tippst.','kexplorer-mobile.webp',H=770,top=500,wh=60)
c=bg(1680,644,'gold');s=Image.open('co/kecksclient.png').convert('RGB');c.paste(s.crop((640,2,1678,642)),(640,2));w=word('w_client',60);w=w.resize((520,int(w.height*520/w.width)),Image.LANCZOS);c.paste(w,(56,190),w);wrap(ImageDraw.Draw(c),CT,56,290,540,F2,54);sv([fin(c,'gold')],'client.webp')
im=Image.open(K+'cards3/kexplorer.webp');b=bg(1680,644,'lime').transpose(Image.FLIP_LEFT_RIGHT);w=word('w_kexplorer',84);w=w.resize((500,int(w.height*500/w.width)),Image.LANCZOS);b.paste(w,(1096,190),w);wrap(ImageDraw.Draw(b),'Datei Explorer aus Rust. Findet jede Datei auf deinem PC, während du noch tippst.',1096,310,520,F2,54);fr=[];du=[]
for f in ImageSequence.Iterator(im):c=b.copy();c.paste(f.convert('RGB').crop((0,0,1026,644)),(0,0));fr.append(fin(c,'lime'));du.append(im.info.get('duration',900))
sv(fr,'kexplorer.webp',du)
W=[]
for i,k in enumerate(['tornado','sky-storm','hurricane-eye','rain-heavy','winter','autumn']):
    a=Image.open(f'c/{k}.png').convert('RGB').resize((1200,675),Image.NEAREST).crop((0,0,1200,500));g=np.zeros((500,1200));y,x=np.mgrid[0:500,0:1200];g=np.exp(-((x/620)**2+((500-y)/170)**2))*.86;a=Image.fromarray((np.asarray(a)*(1-g[...,None])+np.array([5,8,16])*g[...,None]).astype('u1'))
    w=word(f'x_{i}',54);a.paste(w,(36,416),w);W.append(a)
B=50;random.seed(4);jit=[random.randint(0,5)*B for _ in range(11)];fr=[];du=[]
for i,a in enumerate(W):
    b=W[(i+1)%6];fr.append(fin(a,'storm'));du.append(2200)
    for s in range(1,14):
        m=a.copy();e=1200-(1200+6*B)*s/14
        for r in range(10):
            x=max(0,int((e+jit[r])//B*B))
            if x<1200:m.paste(b.crop((x,r*B,1200,r*B+B)),(x,r*B));m.paste((225,245,255),(x,r*B,x+4,r*B+B));m.paste((47,155,255),(x+4,r*B,x+10,r*B+B))
        fr.append(fin(m,'storm'));du.append(45)
sv(fr,'atmos.webp',du);fr[0].save(A+'atmos-still.webp',quality=88)
for k in ['h_atmos','h_projekte','h_arbeit','h_stats']:word(k,96).save(A+k+'.png',optimize=True)
for k in ['discord_gold','server','atmos_de','modrinth','code','l_client','l_kexplorer','l_voice','l_redactor','l_pixel','l_led']:shutil.copy(f'o/btn_{k}.webp',A)
