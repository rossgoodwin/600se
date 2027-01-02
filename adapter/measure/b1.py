import numpy as np;from geo import *
m=Model('B/txt');P=m.pts[:,:3]
rng=np.random.default_rng(0);best=0
n0=[k for k in m.im if k[0]=='0'][0]
for _ in range(3000):
    s=P[rng.choice(len(P),3,False)];n=np.cross(s[1]-s[0],s[2]-s[0]);n/=np.linalg.norm(n)
    c=(abs((P-s[0])@n)<.01*np.std(P)).sum()
    if c>best:best=c;B=(s[0],n)
i=abs((P-B[0])@B[1])<.01*np.std(P);c,n=plane(P[i])
o=m.ray(n0,(1080,1920))[0]
if (o-c)@n<0:n=-n
h=(P-c)@n;print(len(P),i.sum(),'camdist',(o-c)@n,'std',h[i].std())
H,e=np.histogram(h,np.linspace(0,.25,60)*((o-c)@n));print([(round(a,3),int(b)) for a,b in zip(e,H)])
np.savez('B/plane.npz',c=c,n=n)
for k in sorted(m.im):
    o=m.ray(k,(1080,1920))[0];print(k,round(float((o-c)@n),2),end='; ')
