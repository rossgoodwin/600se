import numpy as np;from scipy.optimize import least_squares;from scipy.spatial.transform import Rotation as Ro
from photo_ba import *
ob=dict(np.load('photo_obs.npz'));nO=len(P);nm=len(mm);ni=len(inch);levels=[v[0] for v in P.values()]
def run(f0=1540,sf=60,hr=(3.5,1.0),s0=1.0,ss=.03,zfree=True,use=ids,verbose=True):
    x0=(uv0[:nO]-[1106,833])/6.1*[1,-1]
    th={'R':18.,'F':15.3,'K':18.7,'L2':17.,'L3':16.,'O1':15.2,'O4':12.}
    lk=list(th)
    def unpack(p):
        f=p[0];hz=dict(zip(lk,p[1:8]));r1=p[8:12];r2=p[12:16];k1=p[16];xy=p[17:17+2*nO].reshape(-1,2);cams=p[17+2*nO:].reshape(-1,6)
        X=np.c_[xy,[hz[l] for l in levels]]
        d=np.array([np.cos(r1[2]),np.sin(r1[2])]);M=np.c_[r1[:2]+np.array([[k*10] for k,_,_ in mm])*d,np.full(nm,r1[3])]
        d=np.array([np.cos(r2[2]),np.sin(r2[2])]);I=np.c_[r2[:2]+np.array([[k*25.4] for k,_,_ in inch])*d,np.full(ni,r2[3])]
        return f,hz,k1,np.r_[X,M,I],cams
    def proj(f,k1,X,c):
        Y=(X-np.r_[c[3:5],0])@Ro.from_rotvec(c[:3]).as_matrix().T; D=c[5]
        # camera looks down: depth = D - z
        x=Y[:,0]/(D-Y[:,2]);y=Y[:,1]/(D-Y[:,2]);r=1+k1*(x*x+y*y)
        return np.c_[1106+f*x*r,833-f*y*r]
    def res(p):
        f,hz,k1,X,cams=unpack(p);o=[]
        for i,c in zip(use,cams):
            e=(proj(f,k1,X,c)-ob[i]);e=e[~np.isnan(e[:,0])];o.append(e.ravel()/.6)
        o.append([(f-f0)/sf,(k1)/.03]);o.append([(hz[l]-th[l]*s0)/(.6) for l in lk]);o.append([(p[11]-hr[0])/hr[1],(p[15]-hr[0])/hr[1]])
        o.append(1e-2*p[17:17+2*nO].reshape(-1,2).mean(0));o.append([cams[0][2]*10]);
        return np.concatenate(o)
    m0=(uv0[nO+nm-1]-[1106,833])/5.84*[1,-1];i0=(uv0[nO+nm]-[1106,833])/5.84*[1,-1]
    p0=np.r_[f0,[th[l] for l in lk],m0,np.pi,hr[0],i0,-np.pi/2,hr[0],0,x0.ravel(),np.tile([0,0,0,0,0,265.],len(use))]
    r=least_squares(res,p0,loss='soft_l1',x_scale='jac',max_nfev=300)
    f,hz,k1,X,cams=unpack(r.x);J=r.jac;C=np.linalg.pinv(J.T@J);sd=np.sqrt(np.diag(C))
    if verbose:
        print(f'f {f:.0f}±{sd[0]:.0f} k1 {k1:.4f} cost {r.cost:.1f} ruler h {r.x[11]:.1f} {r.x[15]:.1f} levels',{l:round(v,1) for l,v in hz.items()})
        print(' cam tilt deg',np.degrees(cams[:,:2]).round(1).tolist(),'D',cams[:,5].round(0),'shift',cams[:,3:5].round(0).tolist())
        for i,c in zip(use,cams): print(' rms',i,np.sqrt(np.nanmean((proj(f,k1,X,c)-ob[i])**2)).round(2),end='')
        print()
    return X[:nO],hz,r,C
if __name__=='__main__':
    n=list(P);ix=n.index
    def dims(X):
        d=lambda a,b:np.linalg.norm(X[ix(a),:2]-X[ix(b),:2])
        D={'opening long':(d('iNE','iSE')+d('iNW','iSW'))/2,'opening short':(d('iNE','iNW')+d('iSE','iSW'))/2,'outer step long':d('oNE','oSE'),'outer step short':d('oNE','oNW'),
        'body width (rails)':(d('rNWa','rNEc')+d('rSWa','rSEc'))/2,'rail inner-inner':(d('rNWa','rSWa')+d('rNEc','rSEc'))/2,'rail outer-outer':(d('rNEb','rSEb')),'discs long':d('dNE','dSE'),'discs short':d('dNE','dNW')}
        return D
    R=[]
    for a in [dict(),dict(f0=1480),dict(f0=1600),dict(f0=1540,sf=500),dict(hr=(2.5,.3)),dict(hr=(4.5,.3)),dict(s0=.95),dict(s0=1.05)]:
        print(a);X,hz,r,C=run(**a);R.append(dims(X))
    for k in R[0]:print(f'{k:20s}',' '.join(f'{r[k]:7.2f}' for r in R))
    X,hz,r,C=run(verbose=False);np.savez('photo_xy.npz',X=X,names=n)
