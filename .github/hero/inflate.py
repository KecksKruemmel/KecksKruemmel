import sys,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import cg
from scipy.ndimage import gaussian_filter as G
def make(text,W,H,width,out,font='ub9',dy=0):
    W*=2;H*=2;width*=2;S=3;fs=100;f=ImageFont.truetype(f'v5/{font}.ttf',fs*S);b=f.getbbox(text);fs=int(fs*S*width*S/(b[2]-b[0]));f=ImageFont.truetype(f'v5/{font}.ttf',fs)
    b=f.getbbox(text);im=Image.new('L',(W*S,H*S));ImageDraw.Draw(im).text(((W*S-b[2]-b[0])/2,(H*S-b[3]-b[1])/2+dy*S),text,font=f,fill=255)
    # Ecken weich machen: Gummi statt Pappe
    a=np.asarray(im)/255.;a=G(a,fs*.017);a=np.clip((a-.5)*6/1+.5,0,1);m=cv2.resize(a.astype('f4'),(W,H),interpolation=cv2.INTER_AREA)
    ins=m>.5;idx=-np.ones((H,W),int);ys,xs=np.nonzero(ins);n=len(ys);idx[ys,xs]=np.arange(n);R=[np.arange(n)];C=[np.arange(n)];V=[np.full(n,4.)]
    for dy_,dx in((0,1),(0,-1),(1,0),(-1,0)):
        j=idx[np.clip(ys+dy_,0,H-1),np.clip(xs+dx,0,W-1)];k=j>=0;R.append(np.nonzero(k)[0]);C.append(j[k]);V.append(np.full(k.sum(),-1.))
    A=coo_matrix((np.concatenate(V),(np.concatenate(R),np.concatenate(C)))).tocsr();x,_=cg(A,np.ones(n),rtol=1e-6,maxiter=4000)
    h=np.zeros((H,W));h[ys,xs]=np.sqrt(np.maximum(x,0)*2);h=G(h,2.6);gy,gx=np.gradient(h)
    sh=G(m,W*.012)
    np.stack([h/h.max(),gx,gy,m],-1).astype('f4').tofile(out);sh.astype('f4').tofile(out+'s')
if __name__=='__main__':
    make('kecks',1200,440,980,'v5/kecks.bin');make('kecks',800,520,720,'v5/kecksm.bin',dy=0);make('discord',1200,300,860,'v5/discord.bin');make('dare mod',1200,440,1010,'v5/dare.bin')
