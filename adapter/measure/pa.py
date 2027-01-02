from oa import A;from track import follow
s=A()
r=lambda n,x,y:(x/12-75,65-y/12)
F={ # name:(ref,x,y,z)   positions read from rectified frame 0049/0134 at z=11.5
'ear screw N':('0049',*r(0,1607,577),12),'ear screw S':('0049',*r(0,1613,932),12),
'rail screw N':('0049',*r(0,147,290),12),'rail screw mid':('0049',*r(0,155,742),12),'rail screw S':('0134',*r(0,153,1192),12),
'tiny screw a':('0134',*r(0,582,198),14),'tiny screw b':('0134',*r(0,660,197),14),
'N bar screw L':('0142',-36.5,58,18),'N bar screw R':('0049',33.5,60,18),'S bar screw L':('0049',*r(0,519,1297),18),'S bar screw R':('0049',*r(0,1328,1286),18),
'open NE':('0049',*r(0,1385,392),11),'open NW':('0049',*r(0,365,410),11),'open SE':('0049',*r(0,1383,1138),11),
'light trap SW cor':('0134',*r(0,308,1152),11),'rib W top':('0049',*r(0,311,411),11),'rib E top':('0049',*r(0,1477,317),11),'rib E top3':('0049',*r(0,1527,317),11),
'rib E bot':('0049',*r(0,1487,1188),11),'felt N corner NE':('0049',*r(0,1368,277),11),
'plate N pt1':('0134',*r(0,497,190),16),'plate N pt2':('0134',*r(0,238,200),16),'plate S p1':('0049',*r(0,1272,1202),16),'plate S p2':('0049',*r(0,1526,1202),16),'plate S p3':('0049',*r(0,683,1212),16),'plate S p4':('0049',*r(0,421,1219),16),
'step E a':('0049',*r(0,1523,213),12),'step E b':('0049',*r(0,1523,165),12),'ear notch':('0049',*r(0,1610,515),12),
'hook NE top':('0049',*r(0,1478,60),18),
}
import sys
for k,v in F.items():
    for rad in(1.5,2.5):
        p,e,n=follow(s,v[1:],v[0],r=rad)
        print(f'{k:18s} r{rad} x{p[0]:7.2f} y{p[1]:7.2f} z{p[2]:6.2f}  err{e:5.1f}px n{n}')
