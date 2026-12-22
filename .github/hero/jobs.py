import sys,time;sys.path.insert(0,'v5');from engine import *
from playwright.sync_api import sync_playwright
k=int(sys.argv[1]);J=[]
for a in [('atmos','atmos','storm'),('client','kecks client','gold'),('kexplorer','kexplorer','lime'),('voice','kecks voice','rose'),('redactor','screenredactor','mint'),('led','led studio','red'),('spectra','spectra','prism'),('pixel','kecks pixel','silver'),('network','kecks network','gold')]:J.append(('B',*a,110))
for a in [('cerno','cerno','amethyst'),('deck','claude deck','rose'),('amethyst','amethyst','amethyst'),('brain','kecksbrain','storm'),('pvp','kecks pvp','amethyst'),('support','support bot','gold'),('brpbot','bayern rp','bavaria'),('brpliv','liveries','bavaria'),('toolkit','kecks toolkit','mint'),('skripte','cookie skripte','gold'),('jarvis','jarvis','storm'),('backrooms','backrooms delivery','lime'),('intro','minecraft intro','mint')]:J.append(('B',*a,60))
for a in [('discord_gold','Zum Discord','gold'),('server','Zum Server','silver'),('atmos_de','Atmos laden','storm'),('modrinth','Modrinth','mint'),('code','Quellcode','silver'),('curseforge','CurseForge','red'),('github','GitHub','storm'),('discord','Discord','silver'),
 ('l_client','Kecks Client','gold'),('l_kexplorer','Kexplorer','lime'),('l_voice','KecksVoice','rose'),('l_redactor','ScreenRedactor','mint'),('l_pixel','Kecks Pixel','silver'),('l_led','LED Studio','red'),
 ('dl_gold','Herunterladen','gold'),('dl_gold_en','Download','gold'),('dl_lime','Herunterladen','lime'),('dl_lime_en','Download','lime'),('dl_rose','Herunterladen','rose'),('dl_mint','Download','mint'),('dl_red','Herunterladen','red'),('dl_purple','Download','purple'),('dl_silver','Download','silver'),
 ('try','Try it online','gold'),('guide','Gameplay guide','prism'),('changelog','Changelog','silver'),('issues','Issues','silver'),('join','Discord beitreten','gold'),('join_en','Join Discord','gold'),('vote','Voten','silver'),('vote_en','Vote','silver'),('en','English','silver'),('de','Deutsch','silver')]:J.append(('T',*a))
W=[('h_atmos','Atmos: Weather','storm'),('h_projekte','Projekte','gold'),('h_arbeit','In Arbeit','gold'),('h_stats','Stats','gold'),('w_client','Kecks Client','gold'),('w_kexplorer','Kexplorer','lime'),('w_voice','KecksVoice','rose'),('w_redactor','ScreenRedactor','mint'),('w_pixel','Kecks Pixel','silver'),('w_led','LED Studio','red'),('w_spectra','Spectra','prism'),('w_dare','Dare Mod','purple')]+[('x_%d'%i,t,'storm') for i,t in enumerate(['Tornado','Superzelle','Auge des Hurrikans','Starkregen','Winter','Herbst'])]
for a in W:J.append(('W',*a))
os.makedirs('o',exist_ok=True)
with sync_playwright() as p:
    e=Eng(p)
    for i,j in enumerate(J):
        if i%2!=k:continue
        kd,key,t,pa=j[:4]
        try:
            if kd=='B':e.banner('n'+key,t,pa,f'o/banner_{key}.webp',j[4])
            elif kd=='T':e.button('t'+key,t,pa,f'o/btn_{key}.webp')
            else:e.word('q'+key,t,pa,h=120).save(f'o/{key}.png')
            print('ok',key,time.strftime('%X'),flush=True)
        except Exception as x:print('FAIL',key,str(x)[:200],flush=True)
print('DONE')
