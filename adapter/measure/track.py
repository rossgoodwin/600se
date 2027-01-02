"""Follow a feature through many rectified frames, then triangulate it robustly."""
import numpy as np,cv2
from ortho import *
_c={}
def im(s,n):
    k=(s.dir,n)
    if k not in _c:_c[k]=cv2.GaussianBlur(cv2.cvtColor(s.img(n),cv2.COLOR_BGR2GRAY),(0,0),1.0)
    return _c[k]
def patch(s,n,p,half,res):
    N=int(2*half*res)+1;a=(np.arange(N)-N//2)/res;u,v=np.meshgrid(p[0]+a,p[1]-a)
    q=s.m.proj(n,s.world(np.c_[u.ravel(),v.ravel(),np.full(N*N,p[2])])).astype(np.float32)
    g=im(s,n);h,w=g.shape
    if q[:,0].min()<3 or q[:,1].min()<3 or q[:,0].max()>w-4 or q[:,1].max()>h-4:return None
    o=cv2.remap(g,q[:,0].reshape(N,N),q[:,1].reshape(N,N),cv2.INTER_LINEAR).astype(np.float32)
    o=np.log1p(o);return o
def follow(s,p,ref,r=2.0,search=2.0,res=10,frames=None,thr=.7,it=3,verbose=0):
    p=np.array(p,float);frames=frames or sorted(s.m.im)
    for k in range(it):
        sr=search if k==0 else 1.2
        T=patch(s,ref,p,r,res)
        if T is None:return p,9,0
        ob={};cs=[]
        for n in frames:
            I=patch(s,n,p,r+sr,res)
            if I is None:continue
            M=cv2.matchTemplate(I,T,cv2.TM_CCOEFF_NORMED);_,v,_,l=cv2.minMaxLoc(M)
            if v<thr or n!=ref and (min(l)<1 or max(l)>M.shape[0]-2):continue
            d=(np.array(l)-(M.shape[0]-1)/2)/res
            ob[n]=s.m.proj(n,s.world([p[0]+d[0],p[1]-d[1],p[2]]))[0]
        if len(ob)<3:return p,9,len(ob)
        X,_=s.m.tri(ob);q=s.local(X)[0]
        # refine the reference point itself stays on reference ray
        e=np.array([np.linalg.norm(s.m.proj(n,X)[0]-uv) for n,uv in ob.items()])
        good={n:u for (n,u),x in zip(ob.items(),e) if x<max(6,1.8*np.median(e))}
        if len(good)>=3:X,_=s.m.tri(good);q=s.local(X)[0];ob=good
        e=np.array([np.linalg.norm(s.m.proj(n,X)[0]-uv) for n,uv in ob.items()])
        p=q
    return p,np.median(e),len(ob)
