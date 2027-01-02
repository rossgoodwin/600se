import cv2,numpy as np
from oa import A;from ob import B
def prof(o,res):
    """white stripe centres along rows: return centres (mm) per row band"""
    hsv=cv2.cvtColor(o,cv2.COLOR_BGR2HSV);w=((hsv[...,1]<95)&(hsv[...,2]>95)).astype(np.float32);w[o.sum(2)==0]=0
    return w
def raw(s,n,z,box,res):
    return s.ortho(n,z,box,res=res,grid=0)
a=A();b=B()
cv2.imwrite('sa.jpg',a.ortho('0049',0,(-120,-75,120,130),res=5,grid=10));cv2.imwrite('sb.jpg',b.ortho('0318',0,(-120,-75,120,130),res=5,grid=10))
