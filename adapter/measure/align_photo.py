"""Carry the local axes over to the square-pixel models, then set mm scale by matching the cloth to the ruler photo's cloth."""
import numpy as np,cv2,os,subprocess
from ortho import *;from scipy.spatial.transform import Rotation as Ro
import importlib
pz=np.load('photo_xy.npz',allow_pickle=True);f=1570.;U='/mnt/user-data/uploads/'
def photo_ortho(i,name,box,res,z=0):
    c=pz['cams'][i];x0,y0,x1,y1=box;W,H=int((x1-x0)*res),int((y1-y0)*res)
    u,v=np.meshgrid(x0+(np.arange(W)+.5)/res,y1-(np.arange(H)+.5)/res);X=np.c_[u.ravel(),v.ravel(),np.full(W*H,float(z))]
    Y=(X-np.r_[c[3:5],0])@Ro.from_rotvec(c[:3]).as_matrix().T;D=c[5];px=1106+f*Y[:,0]/(D-Y[:,2]);py=833-f*Y[:,1]/(D-Y[:,2])
    return cv2.remap(cv2.imread(U+name+'-image.jpg'),px.astype(np.float32).reshape(H,W),py.astype(np.float32).reshape(H,W),1)
