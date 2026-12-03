# Генерация текстур: рифлёный алюминий (тёмный) и шлифованный алюминий (светлый). Нужны numpy, scipy, Pillow.
import numpy as np, os
from scipy.ndimage import gaussian_filter, gaussian_filter1d
from PIL import Image
OUT=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'assets','textures');os.makedirs(OUT,exist_ok=True)
rng=np.random.default_rng(54)
# --- diamond plate: ромбовидные рёбра, чередующиеся под ±45° ---
T=192;cell=T//4;yy,xx=np.mgrid[0:T,0:T].astype(float)
h=np.zeros((T,T))
for i in range(4):
    for j in range(4):
        cx,cy=(i+.5)*cell,(j+.5)*cell;a=np.pi/4 if (i+j)%2==0 else -np.pi/4
        dx,dy=xx-cx,yy-cy;u=dx*np.cos(a)+dy*np.sin(a);v=-dx*np.sin(a)+dy*np.cos(a)
        r=1-(abs(u)/(cell*.47)+abs(v)/(cell*.19));r=np.clip(r,0,1)
        h=np.maximum(h,np.sin(r*np.pi/2)**.8*(r>0))
h=gaussian_filter(h,1.7,mode='wrap')
gy,gx=np.gradient(h);k=5.0
n=np.dstack([-gx*k,-gy*k,np.ones_like(h)]);n/=np.linalg.norm(n,axis=2,keepdims=True)
L=np.array([-.55,-.65,.52]);L/=np.linalg.norm(L)
sh=np.clip(n@L,0,1.2)
base=.145+.115*(sh-sh.min())/(sh.max()-sh.min())*(h>0.02)+.055*(sh-.5).clip(-.5,.6)*(h>0.02)
lum=np.where(h>0.02,base,.14+.03*(1-h))+rng.normal(0,.003,(T,T))
lum=np.clip(lum,0,1)
rgb=np.dstack([lum*.97,lum*1.0,lum*1.06])
Image.fromarray((np.clip(rgb,0,1)*255).astype('uint8')).save(f'{OUT}/diamond-plate.png',optimize=True)
# --- brushed aluminum: горизонтальные тонкие штрихи ---
S=512;nz=rng.normal(0,1,(S,S))
fine=gaussian_filter1d(nz,22,axis=1,mode='wrap');fine=gaussian_filter1d(fine,.5,axis=0,mode='wrap')
mid=gaussian_filter1d(rng.normal(0,1,(S,S)),70,axis=1,mode='wrap');mid=gaussian_filter1d(mid,1.4,axis=0,mode='wrap')
fine/=fine.std();mid/=mid.std()
v=.918+.016*fine+.010*mid
rgb=np.dstack([v*.985,v*.99,v*1.0])
Image.fromarray((np.clip(rgb,0,1)*255).astype('uint8')).save(f'{OUT}/brushed-aluminum.jpg',quality=86,optimize=True)
print('ok')
