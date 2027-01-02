"""Scale from the ruler photos. One shared focal length, four camera poses, free x,y for every object point,
z level fixed per point from the video reconstruction. Ruler graduations give the scale."""
import numpy as np,cv2,sys
from scipy.optimize import least_squares
U='/mnt/user-data/uploads/'
ids=['9a6cff39','3aa855e1','134ff337','1aef9f24']
lv=dict(R=18.0,F=15.3,K=18.7,L2=17.0,L3=16.0,O1=15.2,O4=12.0)
P={ # name:(level,u,v) picked in the sharpest photo
'rNWa':('R',773,502.5),'rNWb':('R',1009,505.5),'rNWc':('R',1009,463),'rNEa':('R',1243,509),'rNEb':('R',1243,466.2),'rNEc':('R',1478.7,510.5),
'rSWa':('R',765,1157),'rSWb':('R',1002,1159),'rSWc':('R',1001,1200),'rSEa':('R',1235.7,1160.5),'rSEb':('R',1235.7,1203.7),'rSEc':('R',1475,1162.5),
'k1NE':('K',1442.5,517.5),'k1SE':('K',1436.7,1153),'k1SW':('K',800,1147),
'k2NE':('L2',1432.5,528.7),'k2SE':('L2',1427.5,1144.5),'k2SW':('L2',812.5,1139),
'k3NE':('L3',1417,544),'k3SE':('L3',1412.5,1128),'k3NW':('L3',836,542.5),'k3SW':('L3',829,1122.5),
'dNE':('F',1350,626),'cNE':('F',1393,566),'dSE':('F',1346,1037),'cSE':('F',1388,1105.5),'dNW':('F',898,625.7),'cNW':('F',855.5,560),'dSW':('F',891.7,1033.7),'cSW':('F',850,1101),
'pE1':('F',1374.5,933),'pE2':('F',1374.5,969.5),'pW1':('F',866.7,928),'pW2':('F',866.7,965.5),
'oNE':('O1',1313,567),'oSE':('O1',1308.7,1102.5),'oSW':('O1',932.5,1098),'oNW':('O1',938,563.7),
'iNE':('O4',1300,586),'iSE':('O4',1296,1083),'iSW':('O4',944,1080),'iNW':('O4',949,584.5)}
mm=[(k,880+x/3,395+(95+(150-95)*(9-k)/9)/3) for k,x in zip(range(9,-1,-1),[150,324,498,674,850,1026,1201,1377,1552,1725])]
inch=[(k,x,450+y/2.25) for k,x,y in zip(range(6),[700,698.5,696.7,695,691.7,691],[57,393,730,1068,1408,1748])]
polys={'3aa855e1':[(727,485),(1470,485),(1470,1270),(715,1262)],'134ff337':[(734,470),(1474,470),(1478,1250),(725,1244)],'9a6cff39':[(775,462),(1480,465),(1475,1203),(765,1198)],'1aef9f24':[(690,488),(1412,488),(1408,1240),(683,1232)]}
names=list(P)+[f'm{k}' for k,_,_ in mm]+[f'i{k}' for k,_,_ in inch]
uv0=np.array([P[n][1:] for n in P]+[(x,y) for _,x,y in mm]+[(x,y) for _,x,y in inch],float)
def track():
    g={i:cv2.GaussianBlur(cv2.imread(U+i+'-image.jpg',0),(0,0),.8) for i in ids};obs={ids[0]:uv0}
    for i in ids[1:]:
        H,_=cv2.estimateAffinePartial2D(np.array(polys[ids[0]],np.float32),np.array(polys[i],np.float32))
        for rnd in range(2):
            w=cv2.warpAffine(g[i],cv2.invertAffineTransform(H),(2212,1666),flags=cv2.INTER_CUBIC);out=[];sr=14 if rnd==0 else 7
            for (u,v) in uv0:
                a,b=int(round(u)),int(round(v));r=17
                T=g[ids[0]][b-r:b+r+1,a-r:a+r+1];I=w[b-r-sr:b+r+sr+1,a-r-sr:a+r+sr+1]
                M=cv2.matchTemplate(I,T,cv2.TM_CCOEFF_NORMED);_,val,_,l=cv2.minMaxLoc(M);x,y=l
                dx=dy=0
                if 0<x<M.shape[1]-1 and 0<y<M.shape[0]-1:
                    f=lambda a,b,c:(a-c)/(2*(a-2*b+c));dx=f(M[y,x-1],M[y,x],M[y,x+1]);dy=f(M[y-1,x],M[y,x],M[y+1,x])
                p=H@np.array([u+x+dx-sr,v+y+dy-sr,1]);out.append([*p,val])
            out=np.array(out);ok=out[:,2]>.75
            H,_=cv2.estimateAffinePartial2D(uv0[ok],out[ok,:2],ransacReprojThreshold=5)
        o=out[:,:2].copy();o[out[:,2]<.7]=np.nan;obs[i]=o;print(i,'tracked',(out[:,2]>.7).sum(),'of',len(out))
    return obs
if __name__=='__main__':
    obs=track();np.savez('photo_obs.npz',**obs)
