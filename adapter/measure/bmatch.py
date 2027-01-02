"""Match object features straight from the ruler photo into the video, triangulate, and fit scale."""
import numpy as np,cv2;from ortho import *;from track import patch,follow;from align_photo import photo_ortho,pz
k0=.93
f=np.load('B/frame2.npz');s=Scene('B/txt2','B/im/vid',f['O'],f['X'],f['n'],24.9249/1)
print('S',float(f['S']))
s.S=float(np.load('B/frame.npz')['S'])*1.0*np.linalg.norm(1) ; 
# unit: use frame2 S rescaled to ~mm
s.S=float(f['S'])/0.9402*k0
names=[str(n) for n in pz['names']];X=pz['X'];lev=dict(R=16.8,F=14.3,K=17.4,L2=15.8,L3=15,O1=14.2,O4=11.2)
from photo_ba import P
tp=lambda q:np.array([-q[1],q[0]])  # photo xy -> B xy
res=8;r=3.0;N=int(2*r*res)+1
def tmpl(x,y,z):
    box=(x-r-.001,y-r,x+r+1.0/res,y+r+1.0/res);o=photo_ortho(0,'9a6cff39',box,res,z);o=cv2.cvtColor(o,cv2.COLOR_BGR2GRAY)[:N,:N]
    # photo right=+B y, photo up=-B x ; patch has B x right, B y up
    o=cv2.rotate(o,cv2.ROTATE_90_COUNTERCLOCKWISE)
    return np.log1p(cv2.GaussianBlur(o,(0,0),.8).astype(np.float32))
off=np.zeros(3);res_={}
for rnd in range(3):
    got=[];sea=6 if rnd==0 else 3
    for n in names:
        q=X[names.index(n)];z=lev[P[n][0]];T=tmpl(q[0],q[1],z);b=tp(q[:2])
        if rnd==0:p=np.r_[b+off[:2],z]
        else:p=np.r_[(Rm@b)*sc+tr,z*sc]
        ob={}
        for fr in s.m.im:
            I=patch(s,fr,p,r+sea,res)
            if I is None:continue
            M=cv2.matchTemplate(I,T,cv2.TM_CCOEFF_NORMED);_,v,_,l=cv2.minMaxLoc(M)
            if v<.62 or min(l)<1 or max(l)>M.shape[0]-2:continue
            d=(np.array(l)-(M.shape[0]-1)/2)/res;ob[fr]=s.m.proj(fr,s.world([p[0]+d[0],p[1]-d[1],p[2]]))[0]
        if len(ob)<4:continue
        for _ in range(3):
            W,_r=s.m.tri(ob);e={a:np.linalg.norm(s.m.proj(a,W)[0]-u) for a,u in ob.items()};t=max(8,1.6*np.median(list(e.values())))
            o2={a:u for a,u in ob.items() if e[a]<t}
            if len(o2)==len(ob) or len(o2)<4:break
            ob=o2
        got.append((n,b,s.local(W)[0],len(ob),np.median(list(e.values()))))
    A=np.array([g[1] for g in got]);C=np.array([g[2][:2] for g in got]);w=np.ones(len(A))
    for _ in range(25):
        a0=(A*w[:,None]).sum(0)/w.sum();c0=(C*w[:,None]).sum(0)/w.sum();H=((C-c0)*w[:,None]).T@(A-a0);Us,Sg,Vt=np.linalg.svd(H);Rm=Us@np.diag([1,np.linalg.det(Us@Vt)])@Vt
        sc=np.trace(np.diag(Sg)@np.diag([1,np.linalg.det(Us@Vt)]))/((A-a0)**2*w[:,None]).sum();tr=c0-sc*Rm@a0;e=np.linalg.norm(C-(sc*(A@Rm.T)+tr),axis=1);w=1/(1+(e/.5)**2)
    print('round',rnd,'n',len(got),'units per mm',sc.round(4),'rot',np.degrees(np.arctan2(Rm[1,0],Rm[0,0])).round(2),'median resid',np.median(e).round(2))
for g,x in sorted(zip(got,e),key=lambda a:P[a[0][0]][0]):print(g[0],P[g[0]][0],'z mm',(g[2][2]/sc).round(2),'res',(x/sc).round(2),'n',g[3],'px',g[4].round(1))
np.savez('B/final.npz',O=s.world([tr[0],tr[1],0])[0],X=s.world([tr[0]+Rm[0,0],tr[1]+Rm[1,0],0])[0]-s.world([tr[0],tr[1],0])[0],n=s.n,S=s.S/sc)
