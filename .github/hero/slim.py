from PIL import Image,ImageSequence
import glob,os,sys
from concurrent.futures import ProcessPoolExecutor
def go(p):
    im=Image.open(p);fr=[f.convert('RGBA') for f in ImageSequence.Iterator(im)][::2];w,h=fr[0].size;fr=[f.resize((round(w*.92),92),Image.LANCZOS) for f in fr];a=fr[0].getchannel('A')
    for f in fr:f.putalpha(a)
    q='o2/'+os.path.basename(p);fr[0].save(q,save_all=True,append_images=fr[1:],duration=110,loop=0,quality=58,alpha_quality=70,method=6);return os.path.getsize(q)
os.makedirs('o2',exist_ok=True)
if __name__=='__main__':
    L=sorted(glob.glob('o/btn_*.webp'))
    with ProcessPoolExecutor(2) as e:r=list(e.map(go,L))
    print(sum(r)//1024,'KB',max(r)//1024)
