import numpy as np,cv2;from scipy.spatial.transform import Rotation as Ro
pz=np.load('photo_xy.npz',allow_pickle=True);f=float(pz['f']);f=1570.;C=pz['cams']
def ray(i,u,v):
    c=C[i];x=(u-1106)/f;y=-(v-833)/f
    R=Ro.from_rotvec(c[:3]).as_matrix();o=np.array([c[3],c[4],0])+R.T@np.array([0,0,c[5]]);d=R.T@np.array([x,y,-1.]);return o,d
def at(i,u,v,z):o,d=ray(i,u,v);return o+d*(z-o[2])/d[2]
def zvert(i,top,low,ax,zt=11.5):
    X=at(i,*top,zt)[ax];o,d=ray(i,*low);return (o+d*(X-o[ax])/d[ax])[2]
if __name__=='__main__':
    print([C[i].round(3) for i in range(4)])
    print('ph4 E wall',zvert(0,(1297.5,800),(1275,800),0),zvert(0,(1300,600),(1278,600),0))
    U='/mnt/user-data/uploads/'
    import cv2
    v=[]
    for k,(x,y) in(('3aa855e1',(1180,700)),('134ff337',(1180,700)),('1aef9f24',(1120,700))):
        c=cv2.imread(U+k+'-image.jpg')[y:y+110,x:x+150];c=cv2.convertScaleAbs(cv2.resize(c,None,fx=4,fy=4,interpolation=3),alpha=1.6,beta=10)
        for a in range(0,150,10):cv2.line(c,(a*4,0),(a*4,440),(0,255,255),1);cv2.putText(c,str(x+a),(a*4+1,10 if a%20 else 24),0,.35,(0,255,0),1)
        v.append(c)
    cv2.imwrite('ew.jpg',np.hstack(v))
