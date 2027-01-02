import numpy as np;from photo_ba import P;from zl import at
pz=np.load('photo_xy.npz',allow_pickle=True);X={n:x for n,x in zip([str(a) for a in pz['names']],pz['X'])}
# levels relative to the cloth used for the ray intersection (mm)
c=np.mean([X[k][:2] for k in('iNE','iSE','iSW','iNW')],0)
a=X['rSEc'][:2]-X['rSWa'][:2]+X['rNEc'][:2]-X['rNWa'][:2];th=np.arctan2(a[1],a[0]);R=np.array([[np.cos(th),np.sin(th)],[-np.sin(th),np.cos(th)]])
def M(p):q=R@(np.asarray(p)[:2]-c);return np.array([q[1],q[0]])  # X=photo up, Y=photo right
if __name__=='__main__':
    for n in X:print(n,M(X[n]).round(2),end='; ')
    print()
    Q={'ear N outline top':(1130,442.5,17.7),'ear N L corner':(1023,455,17.7),'ear N R corner':(1230,457,17.7),'ear N slope Rstart':(1240,463,17.7),
    'pad N left':(1022,470,17.7),'pad N right':(1230,470,17.7),'pad N bottom':(1130,488.5,17.7),'riv N1':(1038.7,467.5,17.7),'riv N2':(1211.7,469,17.7),
    'btnN1 L':(1055,473,21),'btnN1 R':(1114,474,21),'btnN1 B':(1085,475,21),'btnN2 L':(1142,474,21),'btnN2 R':(1196,474.5,21),
    'ear S bottom':(1120,1224,17.7),'ear S L corner':(1027,1222,17.7),'ear S R corner':(1215,1224,17.7),'ear S Rtop':(1235.7,1204,17.7),'ear S Ltop':(1003,1200,17.7),
    'pad S left':(1015,1200,17.7),'pad S right':(1224,1200,17.7),'pad S top':(1120,1179,17.7),'riv S1':(1030,1196,17.7),'riv S2':(1206,1198,17.7),
    'btnS1 L':(1051,1205,21),'btnS1 R':(1107,1205,21),'btnS1 T':(1080,1191,21),'btnS1 B':(1080,1218,21),'btnS2 L':(1134,1205,21),'btnS2 R':(1192,1205,21),
    'rail NW top':(900,461.5,18),'rail NE top':(1350,466.5,18),'rail SW bot':(900,1200,18),'rail SE bot':(1350,1204.5,18),'NEcorner':(1462,467,18),
    'step a':(938,700,14.5),'step b':(941.5,700,14),'step c':(945,700,13),'KC':(889,959.5,14.9),'MAMIYA top':(1356,750,14.9),'MAMIYA bot':(1356,830,14.9),'PRESS top':(1355,857,14.9),'PRESS bot':(1355,921,14.9),'MADE top':(887,743,14.9),'JAPAN bot':(887,917,14.9),
    'disc r':(1350,608.5,14.9),'disc c':(1350,626,14.9)}
    for n,(u,v,z) in Q.items():print(f'{n:20s}',M(at(0,u,v,z)).round(1))
