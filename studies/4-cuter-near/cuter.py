"""Near, made cuter: a first round (1 to 7) and a second one (a to d). d became the logo, redrawn in logo/draw.py.

usage: python3 cuter.py      (needs numpy and manifold3d) writes one SVG per version beside this file
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "3-line-reworked"))
from line import *


def flat(top,cheek,chin,rc,rchin,bulge=(0,0,0)):       # Near's face: flat forehead and chin; cheek and chin corners with their own radii; sides may bulge
    m=lambda p:(-p[0],p[1]); f=poly(arc(m(top),top,bulge[2])+arc(top,cheek,bulge[0])[1:]+arc(cheek,chin,bulge[1])[1:]+[m(chin)]+arc(m(chin),m(cheek),bulge[1])[1:]+arc(m(cheek),m(top),bulge[0])[1:-1])
    low=poly([(-28,24),(28,24),(28,99),(-28,99)]); return (rnd(f,rc)-low)+(rnd(f,rchin)^low)
def cute(f,e,mask,eye,n,r=7.4,pu=5.4,hl=((1.7,-1.9,1.9),),w=3.8,gap=2.8,R=51,extra=None,ri=2.5,same=True):
    head=rnd(f+two(e-circ(0,20,46)),.01,ri); x,y=eye
    fill=rnd(off(e,-w-gap)-circ(0,20,R)-poly([(-99,-99),(8,-99),(8,99),(-99,99)]),1.8); hi=X()
    for a,b,c in hl:
        for s in (-1,1): hi=hi+circ(s*x+(a if same else s*a),y+b,c)
    parts=two(mask-circ(x,y,r)+circ(x,y,pu)+fill)+n-hi
    if extra is not None: parts=parts+extra
    return head-off(head,-w)+parts, head-parts
def smile(y,w,d,t=1.7):                               # a w-shaped mouth: two small arcs under the nose
    s=X()
    for q in (arc((-w,y),(0,y),-d),arc((0,y),(w,y),-d)): 
        for a,b in zip(q,q[1:]): s=s+X.batch_hull([circ(*a,t/2),circ(*b,t/2)])
    return s
def bean(y,w,h): return X.circle(1,128).scale((w,h)).translate((0,y))



def first(*a,**k): return cute(*a,same=False,**k)       # round 1: the highlights mirror each other
E1=ear((16,-27),(47,-49),(38,3),(4,6),11.5)
E2=ear((18,-26),(48,-46),(40,3),(4,6),12)
I=[]
F1=flat((22,-32),(54,17),(15,38),9,9)
I.append(('1-soft-cheeks',first(F1,E1,patch((17.5,3),13.5,(45,17.5),55,40),(17.5,3.5),nose(20,7,8.5,2.6))))
F2=flat((22,-31),(54,15),(17,37),11,11,(2,1.5,1.5))
I.append(('2-slight-curves',first(F2,E1,patch((17.5,3),13.5,(45,17),50,40),(17.5,3.5),nose(19.5,6.5,8,2.6))))
I.append(('3-smile',first(F2,E1,patch((17.5,1.5),13.5,(45,15.5),50,40),(17.5,2),nose(17.5,6,7,2.6),extra=smile(27.2,5.2,2.6))))
I.append(('4-wide-set',first(F2,E2,patch((19,3),13.5,(45.5,17),50,40),(19,3.5),nose(17,6,7,2.6),r=7.4,pu=5.9,hl=((1.8,-2.1,2.0),(-2.2,2.2,.9)))))
F5=flat((23,-30),(53,13),(18,34.5),12,12,(2.5,1.5,2))
I.append(('5-short-face',first(F5,E2,patch((18,2.5),13.5,(44,15.5),50,40),(18,3),nose(17,6,7,2.6))))
I.append(('6-short-face-smile',first(F5,E2,patch((18,.5),13.5,(44,13.5),50,40),(18,1),nose(14.5,5.6,6.4,2.5),extra=smile(23.4,5,2.6))))
F7=flat((23,-31),(54,15),(16,38),12,12,(3,2,1.5))
I.append(('7-dot-eyes',first(F7,E2,patch((18,2),14,(45.5,16.5),50,38),(18,2.5),nose(18.5,6.4,7.6,2.6),r=6.2,pu=0.01,hl=())))

# round 2: both eyes catch the light from the same side
E1=ear((16,-27),(47,-49),(38,3),(4,6),11.5)
HL=((-1.7,-1.9,1.9),)
F1=flat((22,-32),(54,16),(14,38),8,8)
I.append(('a-straight',cute(F1,E1,patch((17,2.5),13.2,(43,14.5),50,42),(17,3),nose(18.5,7,8.5,2.8),hl=HL)))
F2=flat((22,-31),(54,15),(15,37.5),10,11,(1.5,1,1))
I.append(('b-little-curve',cute(F2,E1,patch((17,2),13.2,(43,13.8),45,42),(17,2.5),nose(17.5,6.6,8,2.8),hl=HL)))
I.append(('c-smile',cute(F2,E1,patch((17,.5),13.2,(43,12.5),45,42),(17,1),nose(14.5,6,7,2.7),hl=HL,extra=smile(24.6,5.4,2.8,1.9))))
I.append(('d-bigger-eyes',cute(F2,E1,patch((17.5,2),14,(43.5,14),45,42),(17.5,2.4),nose(18,6.2,7.4,2.7),r=8.4,pu=6.3,hl=((-2.0,-2.3,2.2),))))

if __name__ == "__main__":
    for n, (drawing, _) in I: (pathlib.Path(__file__).parent / f"{n}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-60 -52 120 104"><title>Washingbear Workshop, {n}</title><path fill-rule="evenodd" d="{path(drawing)}"/></svg>\n')
