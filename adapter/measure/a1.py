import numpy as np;from geo import *
m=Model('A/txt');P=m.pts[:,:3];err=m.pts[:,6]
rng=np.random.default_rng(0);best=0
for _ in range(2000):
    s=P[rng.choice(len(P),3,False)];n=np.cross(s[1]-s[0],s[2]-s[0]);n/=np.linalg.norm(n)
    c=(abs((P-s[0])@n)<.01*np.std(P)).sum()
    if c>best:best=c;B=(s[0],n)
i=abs((P-B[0])@B[1])<.01*np.std(P);c,n=plane(P[i])
o=m.ray('0049',(1080,1920))[0]
if (o-c)@n<0:n=-n
h=(P-c)@n;print(len(P),i.sum(),'camdist',(o-c)@n,'std',h[i].std())
# project: opening corner scale guess: frame 0049 opening
H,e=np.histogram(h,np.linspace(-.1,1.0,111)*((o-c)@n)*.2);[print(f'{a:.3f}',b) for a,b in zip(e,H) if b>8]
np.savez('A/plane.npz',c=c,n=n)
