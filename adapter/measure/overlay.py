"""Draw the CAD model's edges over a ruler photo and video frames, as a check on the fit."""
import numpy as np,cv2,cadquery as cq,sys
from scipy.spatial.transform import Rotation as Ro
import pxy;from am import AM
sh=cq.importers.importStep('g.step');E=[]
for s in sh.solids().vals():
    n=len(s.Faces());
    for e in s.Edges():
        k=2 if e.geomType()=='LINE' else 24
        E.append(np.array([e.positionAt(t).toTuple() for t in np.linspace(0,1,max(k,8))]))
def photo(i,name,out,al=1.4):
    c=pxy.pz['cams'][i];f=1570.;R=Ro.from_rotvec(c[:3]).as_matrix();k1=float(sys.argv[1]) if len(sys.argv)>1 else -.014
    im=cv2.convertScaleAbs(cv2.resize(cv2.imread(f'/mnt/user-data/uploads/{name}-image.jpg'),None,fx=2,fy=2,interpolation=3),alpha=al)
    for e in E:
        if e[:,2].max()>-.4:continue
        p=np.c_[(np.c_[e[:,1],e[:,0]]@pxy.R)+pxy.c,12.05-e[:,2]];Y=(p-np.r_[c[3:5],0])@R.T;D=c[5];x=Y[:,0]/(D-Y[:,2]);y=Y[:,1]/(D-Y[:,2]);r=1+k1*(x*x+y*y)
        uv=np.c_[1106+f*x*r,833-f*y*r]*2;cv2.polylines(im,[uv.astype(int)],False,(0,255,0),1,cv2.LINE_AA)
    cv2.imwrite(out,im[850:2450,1440:3000])
def vid(n,out,box=None,pose=None,al=2.4):
    s=AM();im=cv2.convertScaleAbs(s.img(n),alpha=al,beta=15)
    for e in E:
        if e[:,2].min()<-.6:continue
        uv=s.m.proj(n,s.world(e));cv2.polylines(im,[uv.astype(int)],False,(0,255,0),2,cv2.LINE_AA)
    if box:im=im[box[1]:box[3],box[0]:box[2]]
    cv2.imwrite(out,im)
photo(0,'9a6cff39','v1.jpg')
vid('0049','v2.jpg',(0,1350,2160,3200));vid('0123','v3.jpg',(0,900,2160,2800))
