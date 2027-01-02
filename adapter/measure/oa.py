import sys,numpy as np,cv2
from ortho import *
def A():
    f=np.load('A/frame.npz');return Scene('A/txt','A/im/vid',f['O'],f['X'],f['n'],float(f['S']))
if __name__=='__main__':
    s=A();Z0=11.5
    for n in sys.argv[2:]:
        b=list(map(float,sys.argv[1].split(',')));cv2.imwrite(f'oA{n}.jpg',s.ortho(n,Z0,b[:4],res=b[4],grid=b[5] if len(b)>5 else 10),[1,85])
        R,t,c=s.m.im[n];print(n,'cam',s.local(-R.T@t).round(0))
