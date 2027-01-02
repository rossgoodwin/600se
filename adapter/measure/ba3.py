"""As ba2, plus cloth points, so the height of the rulers above the cloth is solved instead of assumed."""
import numpy as np,cv2;from photo_ba import *;import photo_ba as pb
from scipy.optimize import least_squares;from scipy.spatial.transform import Rotation as Ro
g=cv2.imread(U+ids[0]+'-image.jpg',0);m=np.zeros_like(g)
m[40:270,440:1880]=255;m[1240:1640,790:1880]=255;m[300:1640,1500:1880]=255;m[600:1070,960:1260]=255;m[480:1640,440:560]=255
c=cv2.goodFeaturesToTrack(cv2.GaussianBlur(g,(0,0),1.2),170,.02,45,mask=m).reshape(-1,2)
nobj=len(P);nr=len(uv0)
pb.uv0=np.r_[uv0,c];obs=pb.track();obs[ids[0]]=pb.uv0
import scipy.sparse as sp
levels=[v[0] for v in P.values()];nm=len(mm);ni=len(inch);nc=len(c);lk=['R','F','K','L2','L3','O1','O4'];nO=nobj
for i_ in ids[1:]:
    obs[i_][[q for q,l in enumerate([v[0] for v in P.values()]) if l=='R']]=np.nan
def run(hr=(5,6),f0=1540,sf=120,th=None,s0=1,sz=.5,out=True):
    th=th or dict(R=18.,F=15.3,K=18.7,L2=17.,L3=16.,O1=15.2,O4=12.);nF=nO+nc
    def unpack(p):
        hz=dict(zip(lk,p[1:8]));r1=p[8:12];r2=p[12:16];xy=p[17:17+2*nF].reshape(-1,2);zc=p[17+2*nF:17+2*nF+nc];cams=p[17+2*nF+nc:].reshape(-1,6)
        d=np.array([np.cos(r1[2]),np.sin(r1[2])]);M=np.c_[r1[:2]+np.array([[k*10] for k,_,_ in mm])*d,np.full(nm,r1[3])]
        d=np.array([np.cos(r2[2]),np.sin(r2[2])]);I=np.c_[r2[:2]+np.array([[k*25.4] for k,_,_ in inch])*d,np.full(ni,r2[3])]
        return f0,hz,p[16],np.r_[np.c_[xy[:nO],[hz[l] for l in levels]],M,I,np.c_[xy[nO:],zc]],cams,zc
    def proj(f,k1,X,c):
        Y=(X-np.r_[c[3:5],0])@Ro.from_rotvec(c[:3]).as_matrix().T;D=c[5];x=Y[:,0]/(D-Y[:,2]);y=Y[:,1]/(D-Y[:,2]);r=1+k1*(x*x+y*y)
        return np.c_[1106+f*x*r,833-f*y*r]
    def res(p):
        f,hz,k1,X,cams,zc=unpack(p);o=[]
        for i,c in zip(ids,cams):
            e=np.nan_to_num(proj(f,k1,X,c)-obs[i]);o.append(e.ravel()/.5)
        return np.concatenate(o+[[(f-f0)/sf,k1/.03],[(hz[l]-th[l]*s0)/sz for l in lk],[(p[11]-hr[0])/hr[1],(p[15]-hr[0])/hr[1]],zc/.6,1e-2*p[17:17+2*nF].reshape(-1,2).mean(0),[cams[0][2]*10]])
    a=lambda uv:(uv-[1106,833])/5.84*[1,-1]
    p0=np.r_[f0,[th[l] for l in lk],a(uv0[nO+nm-1]),np.pi,5,a(uv0[nO+nm]),-np.pi/2,5,0,a(uv0[:nO]).ravel(),a(c).ravel(),np.zeros(nc),np.tile([0,0,0,0,0,265.],4)]
    r=least_squares(res,p0,loss='soft_l1',x_scale='jac',max_nfev=300)
    f,hz,k1,X,cams,zc=unpack(r.x);sd=np.sqrt(np.diag(np.linalg.pinv(r.jac.T@r.jac)))
    if out:print(f'f {f:.0f}±{sd[0]:.0f} k1 {k1:.3f} ruler h {r.x[11]:.2f}±{sd[11]:.2f} {r.x[15]:.2f}±{sd[15]:.2f} levels',{l:(round(float(v),1),round(float(s),2)) for (l,v),s in zip(hz.items(),sd[1:8])},'D',cams[:,5].round(0),'cost',round(r.cost,1),'zc sd',zc.std().round(2))
    return X,hz,r,f,cams
if __name__=='__main__':
    n=list(P);ix=n.index;R=[]
    def dims(X):
        d=lambda a,b:np.linalg.norm(X[ix(a),:2]-X[ix(b),:2])
        return {'opening long':(d('iNE','iSE')+d('iNW','iSW'))/2,'opening short':(d('iNE','iNW')+d('iSE','iSW'))/2,'body width':(d('rNWa','rNEc')+d('rSWa','rSEc'))/2,'rail outer':d('rNEb','rSEb')}
    for a in [dict(),dict(hr=(4,1)),dict(sz=5),dict(s0=.95),dict(sf=30)]:
        print(a);X,hz,r,f,cams=run(**a);R.append(dims(X))
        if not a:np.savez('photo_xy.npz',X=X[:nobj],names=n,f=f,cams=cams)
    for k in R[0]:print(f'{k:16s}',' '.join(f'{r[k]:7.2f}' for r in R))
