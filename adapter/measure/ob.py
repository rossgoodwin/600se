import sys,numpy as np,cv2,os
from ortho import *
def B():
    f=np.load('B/frame.npz');return Scene('B/txt','B/im/vid',f['O'],f['X'],f['n'],float(f['S']))
if __name__=='__main__':
    s=B();b=list(map(float,sys.argv[1].split(',')))
    for n in sys.argv[2:]:
        cv2.imwrite(f'oB{n}.jpg',s.ortho(n,b[6],b[:4],res=b[4],grid=b[5]),[1,85]);R,t,c=s.m.im[n];print(n,'cam',s.local(-R.T@t).round(0))
