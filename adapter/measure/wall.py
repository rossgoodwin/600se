import numpy as np;from ortho import *
fa=np.load('A/final.npz');a=Scene('A/txt2','A/im/vid',fa['O'],fa['X'],fa['n'],float(fa['S']))
fb=np.load('B/final.npz');b=Scene('B/txt2','B/im/vid',fb['O'],fb['X'],fb['n'],float(fb['S']))
def org(s,n,ctr,sz=450):
    u,v=s.m.proj(n,s.world(ctr))[0].astype(int);return max(0,u-sz),max(0,v-sz)
def hit(s,n,ctr,uv,plane=None,val=0):
    x0,y0=org(s,n,ctr);o,d=s.m.ray(n,(uv[0]+x0,uv[1]+y0));A=s.local(o)[0];B=s.local(o+d[0])[0];D=B-A;t=(val-A[plane])/D[plane];return A+D*t
S=(-50,-54,10)
for n,top,bot in(('0008',(600,425),(600,620)),('0035',(600,457),(600,565))):
    T=hit(a,n,S,top,2,17.6);print(n,'top edge at z17.6',T.round(1));print('   bottom z on that wall',hit(a,n,S,bot,1,T[1]).round(1))
for n,ctr,top,bot in(('0295',(55,-55,10),(200,372),(200,490)),('0281',(-55,-55,10),(800,440),(800,565))):
    T=hit(b,n,ctr,top,2,17.6);print(n,'top edge at z17.6',T.round(1));print('   bottom z on that wall',hit(b,n,ctr,bot,1,T[1]).round(1))
