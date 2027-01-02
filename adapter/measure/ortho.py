"""Ortho-rectify frames onto a plane parallel to the table at height z (model units*S = mm)."""
import numpy as np,cv2,sys
from geo import *
class Scene:
    def __init__(s,d,imdir,O,X,n,S):
        s.m=Model(d);s.dir=imdir;s.O=O;s.n=n/np.linalg.norm(n);X=X-(X@s.n)*s.n;s.X=X/np.linalg.norm(X);s.Y=np.cross(s.n,s.X);s.S=S
    def world(s,p): p=np.atleast_2d(p)/s.S; return s.O+p[:,:1]*s.X+p[:,1:2]*s.Y+p[:,2:3]*s.n
    def local(s,X): d=np.atleast_2d(X)-s.O;return np.c_[d@s.X,d@s.Y,d@s.n]*s.S
    def img(s,n):
        import glob;return cv2.imread(glob.glob(f'{s.dir}/{n}.jpg')[0])
    def ortho(s,n,z,box,res=8,grid=10):
        x0,y0,x1,y1=box;W=int((x1-x0)*res);H=int((y1-y0)*res)
        u,v=np.meshgrid(x0+(np.arange(W)+.5)/res,y1-(np.arange(H)+.5)/res)
        p=s.m.proj(n,s.world(np.c_[u.ravel(),v.ravel(),np.full(W*H,z)])).astype(np.float32)
        o=cv2.remap(s.img(n),p[:,0].reshape(H,W),p[:,1].reshape(H,W),cv2.INTER_AREA if 0 else cv2.INTER_LINEAR)
        if not grid: return o
        g=cv2.convertScaleAbs(o,alpha=1.7,beta=12)
        if grid:
            for a in np.arange(np.ceil(x0/grid)*grid,x1,grid):
                X=int((a-x0)*res);cv2.line(g,(X,0),(X,H),(0,255,255),1);cv2.putText(g,f'{a:g}',(X+2,11),0,.42,(0,255,0),1)
            for a in np.arange(np.ceil(y0/grid)*grid,y1,grid):
                Y=int((y1-a)*res);cv2.line(g,(0,Y),(W,Y),(0,255,255),1);cv2.putText(g,f'{a:g}',(2,Y-2),0,.42,(0,255,0),1)
        return g
def atz(m,n,uv,c,nn,z):
    o,d=m.ray(n,uv);return o+d[0]*((z-(o-c)@nn)/(d[0]@nn))
