import numpy as np
from ob import B;from track import follow
import sys
if len(sys.argv)>1:
    fb=np.load("B/final.npz");import numpy as np;from ortho import Scene;s=Scene("B/txt2","B/im/vid",fb["O"],fb["X"],fb["n"],float(fb["S"]));so=B()
else: s=B()
F={'hole a':('0318',11.5,46.2),'hole b':('0318',18,46.2),'disc NE':('0318',30.5,40.7),'cdisc NE':('0318',42,49),
'rail EN in-S':('0318',50,21.7),'rail EN out-S':('0318',57.5,21.7),'rail EN in-N':('0318',50,65.8),'rail ES in':('0318',50,-20),
'btn E top':('0318',53,14.8),'btn E top r':('0318',57.8,14.8),'btn E2':('0318',53,0),'btn E2r':('0318',57.8,0),'btn E2b':('0318',53,-12.3),
'foot pad N':('0318',56.5,19.6),'foot pad S':('0318',56.8,-15),'foot corner':('0318',61,18),
'open NE':('0318',39.8,31.5),'open SE':('0318',39.8,-31),'step NE in':('0318',42,34.5),'rim NE':('0318',48.3,57.7),'rim NE2':('0318',45,54),
'disc SE':('0295',30.5,-39),'cdisc SE':('0295',41.5,-45.3),'rail ES in2':('0295',51,-16),'rail ES out2':('0295',59.3,-16),'rim SE':('0295',46.5,-51),'open SE2':('0295',39.5,-31.5),'rail corner SE':('0295',50.5,-59),
'btn lower':('0295',55,-1.5),'btn up':('0295',55,14.3),
'disc SW':('0281',-41,-37.5),'cdisc SW':('0281',-52.5,-45),'rail WS in':('0281',-60.5,-14.5),'rail WS out':('0281',-68.3,-14.5),'open SW':('0281',-50,-31),'btn W':('0281',-64,1),'btn W2':('0281',-64,17.5),'pad W':('0281',-68,-9.5),
'cdisc NW':('0340',-53.5,48.5),'disc NW':('0340',-42,43),'hole a2':('0340',13,46),'hole b2':('0340',19.5,46),'rim NW':('0340',-59.5,57),'rim NW2':('0340',-57.3,52.5),'body NW':('0340',-64,64),'open N':('0340',-49,32),'M':('0340',-18,42.5),'S':('0340',10.5,42.3)}

if __name__=='__main__':
  for k,v in F.items():
    o=[]
    for z0 in(12,17.5):
      X=so.world([v[1],v[2],13]);uv=so.m.proj(v[0],X)   # same pixel, old model
      c,d=s.m.ray(v[0],uv);C=s.local(c)[0];D=s.local(c+d[0])[0]-C;q=C+D*(z0-C[2])/D[2]
      for rad in(1.5,2.5):
        p,e,n=follow(s,q,v[0],r=rad,search=2)
        if e<9 and n>=5:o.append((e/np.sqrt(n),*p,n))
    o=sorted(o)
    if o:print(f'{k:13s}',' | '.join(f'{x[1]:6.2f} {x[2]:6.2f} {x[3]:5.2f} ({x[0]*np.sqrt(x[4]):.1f},{x[4]})' for x in o[:3]))
