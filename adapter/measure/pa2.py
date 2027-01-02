import numpy as np;from ortho import *;from track import follow
f=np.load('A/frame3.npz');s=Scene('A/txt2','A/im/vid',f['O'],f['X'],f['n'],float(f['S']))
F={'ear scrN':('0123',57.5,11.7),'ear scrS':('0072',58,-18.5),'ear scrN2':('0072',58.5,7.5),
'rail scr N':('0134',-55.2,32.5),'rail scr M':('0134',-55.3,-2.2),'rail scr M2':('0035',-55.8,-2.5),'rail scr S':('0035',-55.8,-36.5),
'tiny a':('0134',-21,38.5),'tiny b':('0134',-15,38.5),'Nbar scrL':('0134',-30,48.5),'Nbar scrR':('0123',31,46.5),'Sbar scrL':('0035',-28.3,-45.7),'Sbar scrR':('0072',31,-45.7),
'open NE':('0123',40.6,27),'open NE49':('0049',None,0),'open NW':('0134',-38.5,22.5),'open SE':('0072',41.5,-33.5),'open SW':('0035',-39.5,-33),
'ribW N':('0134',-43,23),'ribW S':('0035',-43.5,-32.5),'ribE N1':('0123',47.5,32.2),'ribE N3':('0123',51.7,32.2),'ribE S1':('0072',46.3,-38),'ribE S3':('0072',52,-38),
'felt NE':('0123',39.3,35.7),'felt NE in':('0123',39.3,28.5),'felt SW':('0035',-45.3,-33.5),'felt SE':('0072',40.5,-35),'groove NE':('0123',45.3,36),
'body NE':('0123',58,53.5),'body NEin':('0123',59,49),'body NW':('0134',-57.7,37),'step N a':('0123',50,38),'step N b':('0123',50,41.5),'step N c':('0123',58.5,37),
'body SE':('0072',56.5,-54),'body SW':('0035',-57,-50),'S ledge':('0035',-57.5,-43),
'pl N t1':('0123',19,38.8),'pl N t2':('0123',36.5,38.8),'pl N t3':('0123',39.5,42),'pl N t5':('0134',-47,38.8),'pl N t6':('0134',-27.5,38.8),'pl S t1':('0035',-36,-39),'pl S t2':('0035',-16,-39),'pl S t3':('0072',31,-39),
'hook NE':('0123',45.3,53),'hook NW':('0134',-59.5,57.5),'hook SW':('0035',-45.5,-47),'hook SE':('0072',56,-46),
'guide N R':('0123',41.5,43),'guide N Rt':('0123',41.5,50.5),'guide N L':('0134',-40,43),'guide S R':('0072',42.5,-46),'guide S L':('0035',-38.5,-45),'guide S Lb':('0035',-38,-51),
'lever N':('0123',-4,41),'lever S':('0035',-5,-41.5),'ear NE':('0123',60,16),'ear SE':('0072',60,-23)}
if __name__=='__main__':
  for k,v in F.items():
    if v[1] is None:continue
    o=[]
    for z0 in(13,17.5):
      # start on the reference ray at two heights
      R,t,c=s.m.im[v[0]];cam=s.local(-R.T@t)[0];a=(cam[2]-z0)/(cam[2]-17.5);q=cam+(np.array([v[1],v[2],17.5])-cam)*a
      for rad in(1.5,2.5):
        p,e,n=follow(s,q,v[0],r=rad,search=1.8)
        if e<9 and n>=5:o.append((e/np.sqrt(n),*p,n))
    if o:
      o=sorted(o);print(f'{k:11s}',' | '.join(f'{x[1]:6.2f} {x[2]:6.2f} {x[3]:5.2f} ({x[0]*np.sqrt(x[4]):.1f},{x[4]})' for x in o[:3]))
