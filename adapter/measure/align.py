"""Carry the local axes over to the square-pixel models, then set mm scale by matching the cloth to the ruler photo's cloth."""
import numpy as np,cv2,os,subprocess
from ortho import *;from scipy.spatial.transform import Rotation as Ro
import importlib
pz=np.load('photo_xy.npz',allow_pickle=True);f=float(pz['f']);U='/mnt/user-data/uploads/'
def photo_ortho(i,name,box,res,z=0):
    c=pz['cams'][i];x0,y0,x1,y1=box;W,H=int((x1-x0)*res),int((y1-y0)*res)
    u,v=np.meshgrid(x0+(np.arange(W)+.5)/res,y1-(np.arange(H)+.5)/res);X=np.c_[u.ravel(),v.ravel(),np.full(W*H,float(z))]
    Y=(X-np.r_[c[3:5],0])@Ro.from_rotvec(c[:3]).as_matrix().T;D=c[5];px=1106+f*Y[:,0]/(D-Y[:,2]);py=833-f*Y[:,1]/(D-Y[:,2])
    return cv2.remap(cv2.imread(U+name+'-image.jpg'),px.astype(np.float32).reshape(H,W),py.astype(np.float32).reshape(H,W),1)
res=6
ph=photo_ortho(0,'9a6cff39',(-115,-130,140,140),res);cv2.imwrite('ph0.jpg',ph)
def pitch(o,res,half=20,ang0=90):
    """local weave-rib pitch in mm (or units) from tile spectra"""
    g=cv2.cvtColor(o,cv2.COLOR_BGR2HSV);sat=(g[...,1]>60)&(g[...,2]>45);y=np.log1p(cv2.cvtColor(o,cv2.COLOR_BGR2GRAY).astype(np.float32));N=int(2*half*res);w=np.outer(np.hanning(N),np.hanning(N));Z=2048;out=[]
    for r in range(0,o.shape[0]-N,N//2):
        for c in range(0,o.shape[1]-N,N//2):
            if sat[r:r+N,c:c+N].mean()<.70:continue
            p=y[r:r+N,c:c+N];F=abs(np.fft.rfft2((p-p.mean())*w,(Z,Z)));fy=np.fft.fftfreq(Z)*res;fx=np.fft.rfftfreq(Z)*res;R=np.hypot(*np.meshgrid(fy,fx,indexing='ij'))
            AN=abs(np.degrees(np.arctan2(*np.meshgrid(fy,fx,indexing='ij'))));G=np.where((R>1/4.0)&(R<1/2.3)&(abs(AN-ang0)<14),F,0);k=np.unravel_index(G.argmax(),G.shape);out.append((1/R[k],G.max()/F[R>.2].mean(),np.degrees(np.arctan2(fy[k[0]],fx[k[1]])),c,r))
    return np.array(out)
pp=pitch(ph,res,ang0=0);good=pp[:,1]>np.percentile(pp[:,1],30);PM=np.median(pp[good,0]);print('photo pitch mm',PM.round(3),'sd',pp[good,0].std().round(3),'n',good.sum(),'ang',np.median(pp[good,2]).round(1))
def scale(s,frames,tag):
    out=[]
    for n in frames:
        o=s.ortho(n,0,(-130,-130,130,130),res=res,grid=0);q=pitch(o,res)
        if len(q)<3:continue
        g=q[:,1]>np.percentile(q[:,1],30);v=np.median(q[g,0]);out.append((PM/v,g.sum()));print(tag,n,'pitch',v.round(3),'sd',q[g,0].std().round(3),'n',g.sum(),'scale',(PM/v).round(4))
    return out
def carry(seg):
    f0=np.load(f'{seg}/frame.npz');o=Scene(f'{seg}/txt',f'{seg}/im/vid',f0['O'],f0['X'],f0['n'],float(f0['S']))
    os.makedirs(f'{seg}/txt2',exist_ok=True);subprocess.run(f'colmap model_converter --input_path {seg}/sp2/0 --output_path {seg}/txt2 --output_type TXT',shell=True,capture_output=True)
    L=open(f'{seg}/txt2/cameras.txt').read().splitlines();print(L[-1]);p=L[-1].split()  # SIMPLE_RADIAL -> OPENCV
    F,cx,cy,k=p[4:8];L[-1]=f'{p[0]} OPENCV {p[2]} {p[3]} {F} {F} {cx} {cy} {k} 0 0 0';open(f'{seg}/txt2/cameras.txt','w').write('\n'.join(L)+'\n')
    m=Model(f'{seg}/txt2');ks=[k for k in m.im if k in o.m.im]
    C=lambda M,k:-M.im[k][0].T@M.im[k][1]
    a=o.local(np.array([C(o.m,k) for k in ks]));b=np.array([C(m,k) for k in ks])
    ma,mb=a.mean(0),b.mean(0);Us,Sg,Vt=np.linalg.svd((b-mb).T@(a-ma));D=np.diag([1,1,np.sign(np.linalg.det(Us@Vt))]);R=Us@D@Vt;s=((Sg*np.diag(D)).sum())/((a-ma)**2).sum()
    O=mb-s*R@ma;print(seg,'camera fit residual',np.sqrt((((a@R.T*s+O-b)/s)**2).sum(1).mean()).round(2))
    # re-fit cloth plane
    P=m.pts[:,:3];n=R[:,2];h=(P-O)@n/s;i=abs(h)<2.5
    for _ in range(6):
        c,n2=plane(P[i]);n2=n2*np.sign(n2@n);h=(P-c)@n2/s;i=abs(h-np.median(h[abs(h)<2]))<1.0
    print('tilt change',np.degrees(np.arccos(n2@n)).round(2));O=O-((O-c)@n2)*n2
    return m,O,R[:,0],n2,1/s
for seg,fr in(('A',['0005','0008','0020','0035','0049','0062','0079','0091','0123','0134','0142','0154']),('B',['0268','0270','0281','0284','0295','0305','0312','0318','0322','0330','0340','0348','0357','0366','0375'])):
    m,O,X,n,S=carry(seg);np.savez(f'{seg}/frame2.npz',O=O,X=X,n=n,S=S)
    s=Scene(f'{seg}/txt2',f'{seg}/im/vid',O,X,n,S);r=scale(s,fr,seg)
    if r:
        r=np.array(r,float);k=(r[:,0]*r[:,1]).sum()/r[:,1].sum();print(seg,'SCALE mm/unit',k.round(4),'spread',r[:,0].std().round(4));np.savez(f'{seg}/frame2.npz',O=O,X=X,n=n,S=S*k)
