"""Triangulate hand-picked pixels using camera poses from COLMAP (text export)."""
import numpy as np, cv2
from scipy.optimize import least_squares
class Model:
    def __init__(s,d):
        s.cam={};s.im={}
        for l in open(d+'/cameras.txt'):
            if l[0]!='#': p=l.split();s.cam[p[0]]=np.array(p[4:],float)
        L=[l for l in open(d+'/images.txt') if l[0]!='#']
        for l in L[::2]:
            p=l.split();q=np.array(p[1:5],float);w,x,y,z=q
            R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
            s.im[p[9].split('/')[-1].split('.')[0]]=(R,np.array(p[5:8],float),s.cam[p[8]])
        s.pts=np.array([l.split()[1:8] for l in open(d+'/points3D.txt') if l[0]!='#'],float)
    def proj(s,n,X):
        R,t,c=s.im[n];K=np.array([[c[0],0,c[2]],[0,c[1],c[3]],[0,0,1]])
        X=np.atleast_2d(X);r,_=cv2.Rodrigues(R)
        Y=X@R.T+t;x=Y[:,0]/Y[:,2];y=Y[:,1]/Y[:,2];r2=x*x+y*y;k1,k2,p1,p2=c[4:8];g=1+k1*r2+k2*r2*r2
        return np.c_[c[0]*(x*g+2*p1*x*y+p2*(r2+2*x*x))+c[2],c[1]*(y*g+p1*(r2+2*y*y)+2*p2*x*y)+c[3]]
    def ray(s,n,uv):
        R,t,c=s.im[n];K=np.array([[c[0],0,c[2]],[0,c[1],c[3]],[0,0,1]])
        u=cv2.undistortPoints(np.array(uv,float).reshape(-1,1,2),K,c[4:8]).reshape(-1,2)
        d=np.c_[u,np.ones(len(u))]@R;return -R.T@t,d/np.linalg.norm(d,axis=1)[:,None]
    def tri(s,obs):
        """obs {image:(u,v)} -> X, rms px"""
        A=np.zeros((3,3));b=np.zeros(3)
        for n,uv in obs.items():
            o,d=s.ray(n,uv);P=np.eye(3)-np.outer(d[0],d[0]);A+=P;b+=P@o
        X=np.linalg.solve(A,b)
        f=lambda X:np.concatenate([(s.proj(n,X)[0]-uv) for n,uv in obs.items()])
        r=least_squares(f,X,loss='soft_l1',f_scale=3);return r.x,np.sqrt((r.fun**2).mean()*2)
def plane(P):
    c=P.mean(0);return c,np.linalg.svd(P-c,full_matrices=False)[2][2]
