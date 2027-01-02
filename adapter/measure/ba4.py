import sys,io,contextlib
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import ba3
from ba3 import *
n=list(P);ix=n.index
d=lambda X,a,b:np.linalg.norm(X[ix(a),:2]-X[ix(b),:2])
def dims(X):return {'opening long':(d(X,'iNE','iSE')+d(X,'iNW','iSW'))/2,'opening short':(d(X,'iNE','iNW')+d(X,'iSE','iSW'))/2,'body width':(d(X,'rNWa','rNEc')+d(X,'rSWa','rSEc'))/2,'rail outer':d(X,'rNEb','rSEb'),'discs long':d(X,'dNE','dSE'),'pits':d(X,'pE1','pE2')}
k=float(sys.argv[1]) if len(sys.argv)>1 else 1
T=dict(R=18.15,F=14.8,K=18.5,L2=17.2,L3=16,O1=14.5,O4=11.5);T={a:b*k for a,b in T.items()}
R=[]
for a in [dict(th=T,sz=.1,f0=1570),dict(th=T,sz=.1,f0=1570,hr=(4,.1)),dict(th=T,sz=.1,f0=1570,hr=(5,.1)),dict(th=T,sz=.1,f0=1500),dict(th=T,sz=.1,f0=1650),dict(th={a:b+1 for a,b in T.items()},sz=.1,f0=1570)]:
    X,hz,r,f,cams=run(**a);R.append(dims(X));print(r.nfev,r.status)
    if len(R)==1:np.savez('photo_xy.npz',X=X[:len(P)],names=n,f=f,cams=cams)
for q in R[0]:print(f'{q:16s}',' '.join(f'{x[q]:7.2f}' for x in R))
