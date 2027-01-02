import cv2,glob,os,shutil,numpy as np
fs=sorted(glob.glob('v/*.jpg'))
def sh(f):
    g=cv2.imread(f,0);return cv2.Laplacian(cv2.resize(g,None,fx=.5,fy=.5),cv2.CV_64F).var()
for seg,a,b in(('A',3,168),('B',268,379)):
    os.makedirs(f'{seg}/im/vid',exist_ok=True)
    for i in range(a,b,3 if seg=='A' else 2):
        g=[f for f in fs if i<=int(f[2:6])<i+(3 if seg=='A' else 2)]
        if g: f=max(g,key=sh); shutil.copy(f,f'{seg}/im/vid')
U='/mnt/user-data/uploads/'
polys={'3aa855e1':[(727,485),(1470,485),(1470,1270),(715,1262)],'134ff337':[(734,470),(1474,470),(1478,1250),(725,1244)],
'9a6cff39':[(775,462),(1480,465),(1475,1203),(765,1198)],'1aef9f24':[(690,488),(1412,488),(1408,1240),(683,1232)]}
holes={'3aa855e1':[(908,606),(1290,606),(1285,1142),(900,1140)],'134ff337':[(912,590),(1297,590),(1297,1124),(908,1122)],
'9a6cff39':[(945,580),(1308,580),(1300,1087),(938,1083)],'1aef9f24':[(868,604),(1236,604),(1230,1120),(860,1118)]}
os.makedirs('B/im/pho',exist_ok=True);os.makedirs('B/mask/pho',exist_ok=True);os.makedirs('B/mask/vid',exist_ok=True)
os.makedirs('C/im',exist_ok=True)
for k in polys:
    im=cv2.imread(U+k+'-image.jpg');cv2.imwrite(f'B/im/pho/{k}.jpg',im,[1,97]);cv2.imwrite(f'C/im/{k}.jpg',im,[1,97])
    m=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(m,[np.array(polys[k])],255);cv2.fillPoly(m,[np.array(holes[k])],0)
    cv2.imwrite(f'B/mask/pho/{k}.jpg.png',m)
for f in glob.glob('B/im/vid/*'):
    cv2.imwrite('B/mask/vid/'+os.path.basename(f)+'.png',np.full((3840,2160),255,np.uint8))
