from playwright.sync_api import sync_playwright
import os
B='''<meta charset=utf8><style>@font-face{font-family:KP;src:url(font.ttf)}*{box-sizing:border-box;margin:0}body{background:transparent;font-family:Inter,"DejaVu Sans",sans-serif}
.c{background:#07090c;border:2px solid #262a32;overflow:hidden;position:relative}h2{font:400 62px KP;color:#f3f4f8;display:flex;align-items:center;gap:24px;white-space:nowrap}h2:before{content:"";width:32px;height:32px;background:#F59E0B;flex:none}p{color:#9aa3b2;line-height:1.4}</style>'''
cl=B+'''<div class=c id=x style="width:1680px;height:644px"><div style="position:absolute;left:52px;top:176px;width:520px"><h2>Kecks Client</h2><p style="font-size:38px;margin-top:26px">Minecraft Launcher aus Rust. 63 eigene Mods für PvP, HUD und Leistung.</p></div>
<img src=launcher.png style="position:absolute;left:640px;top:54px;width:900px;border:2px solid #3a2c20"><img src=ingame-pvp.jpg style="position:absolute;right:-60px;bottom:-30px;width:560px;border:4px solid #F59E0B"></div>'''
clm=B+'''<div class=c id=x style="width:840px;height:770px"><img src=launcher.png style="position:absolute;left:0;top:0;width:840px"><img src=ingame-pvp.jpg style="position:absolute;right:24px;top:270px;width:380px;border:4px solid #F59E0B"><div style="position:absolute;left:0;right:0;bottom:0;height:262px;background:#07090c;padding:40px 42px;border-top:2px solid #262a32"><h2 style="font-size:56px">Kecks Client</h2><p style="font-size:33px;margin-top:14px">Minecraft Launcher aus Rust. 63 eigene Mods für PvP, HUD und Leistung.</p></div></div>'''
da=B+'''<div class=c id=x style="width:840px;height:740px"><div style="height:472px;background:radial-gradient(#4b2f78,#1c1233);display:flex;align-items:center;justify-content:center"><img src=dare.png style="height:472px;image-rendering:pixelated"></div><div style="padding:46px 42px"><h2 style="font-size:52px;gap:20px">Dare Mod</h2><p style="font-size:33px;margin-top:20px">Zufällige Mutproben für den ganzen Server. Wer versagt, wird bestraft.</p></div></div>'''
def head(t,col):return B+f'<div id=x style="display:inline-block;padding:6px 6px 6px 0"><h2 style="font-size:84px;color:{col}">{t}</h2></div>'
def btn(t,a):
    bg,hi,lo,fg=('#F59E0B','#ffcf6b','#a85f04','#1a0f02') if a else ('#262b34','#454d5b','#12151a','#f3f4f8')
    return B+f'<div id=x style="display:inline-block;padding:18px 36px 22px;background:{bg};border:6px solid;border-color:{hi} {lo} {lo} {hi};color:{fg};font:400 50px KP;white-space:nowrap">{t}</div>'
J={'kecksclient.png':cl,'kecksclient-mobile.png':clm,'daremod.png':da}
for k,t in dict(projekte='Projekte',in_arbeit='In Arbeit',stats='Stats',atmos='Atmos: Weather').items():
    J[f'h_{k}-dark.png']=head(t,'#f3f4f8');J[f'h_{k}-light.png']=head(t,'#1b1f27')
for k,t,a in [('atmos','Atmos laden',1),('modrinth','Modrinth',0),('code','Quellcode',0),('discord','Zum Discord',1),('server','Zum Server',0)]:J[f'b_{k}.png']=btn(t,a)
W=[('tornado','Tornado'),('sky-storm','Superzelle'),('hurricane-eye','Auge des Hurrikans'),('rain-heavy','Starkregen'),('winter','Winter'),('autumn','Herbst')]
for k,t in W:J[f'w_{k}.png']=B+f'<div class=c id=x style="width:1200px;height:500px;border:0"><img src={k}.png style="width:1200px;image-rendering:pixelated;display:block"><div style="position:absolute;left:0;bottom:0;background:#07090c;padding:14px 30px 16px 26px"><h2 style="font-size:44px;gap:18px">{t}</h2></div></div>'
os.makedirs('co',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1700,'height':900})
    for n,h in J.items():
        open(f'c/{n}.html','w').write(h);g.goto(f'http://localhost:8123/c/{n}.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(120);g.locator('#x').screenshot(path='co/'+n,omit_background=True)
