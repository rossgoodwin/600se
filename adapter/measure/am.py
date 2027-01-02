"""Film-back face in model axes: origin = opening centre, z=0 = film-back seat plane."""
import numpy as np,cv2;from ortho import *
def AM():
    f=np.load('A/frame3.npz');s=Scene('A/txt2','A/im/vid',f['O'],f['X'],f['n'],float(f['S'])*1.017)
    pts=np.array([[40.81,26.75],[-40.48,27.14],[40.36,-30.45],[-40.32,-30.03]])*1.017;c=pts.mean(0)
    v=(pts[0]-pts[1])+(pts[2]-pts[3]);a=np.arctan2(v[1],v[0]);print('rot',np.degrees(a).round(2),'c',c.round(2))
    return Scene('A/txt2','A/im/vid',s.world([*c,11.05])[0],np.cos(a)*s.X+np.sin(a)*s.Y,s.n,s.S)
if __name__=='__main__':
    s=AM()
    def g(n,z,b,fn,res=16,grid=5):cv2.imwrite(fn,s.ortho(n,z,b,res=res,grid=grid),[1,88])
    g('0123',0,(-5,-30,66,62),'m1.jpg',20)
    g('0049',0,(-66,-45,-35,50),'m2.jpg',20)
    g('0134',6.5,(-66,28,10,66),'m3.jpg',24);g('0123',6.5,(-15,28,64,62),'m4.jpg',24)
    g('0035',6.5,(-64,-62,8,-26),'m5.jpg',24);g('0072',6.5,(-8,-62,66,-26),'m6.jpg',24)
