"""Line, redrawn by rule: every straight line lies at a multiple of 15 degrees, every curve is part of a circle, and the gaps around the mask are as wide as the line.

Same 108 unit wide face and same kind of outlines as in first.py (closed SVG paths, filled even-odd, x to the right and y down). Outline 0 is the outer edge and outline 1 the inner edge of the line around the head.
usage: python3 geometric.py                  writes plain, muzzle, stripe and bold.svg beside this file
"""
import math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "1-first-versions"))
from first import both, circle

R3 = math.sqrt(3)


def arcs(pts, off=0):                      # polygon with rounded corners (x, y, radius), y down, clockwise on screen; off moves the outline outward
    n=len(pts); e=[]
    for (x,y,_),(a,b,_) in zip(pts,pts[1:]+pts[:1]):
        l=math.hypot(a-x,b-y); d=((a-x)/l,(b-y)/l); e.append((x+off*d[1],y-off*d[0],*d))
    out=[]
    for i in range(n):
        x,y,ux,uy=e[i-1]; X,Y,vx,vy=e[i]; c=ux*vy-uy*vx; t=((X-x)*vy-(Y-y)*vx)/c; px,py=x+t*ux,y+t*uy
        r=pts[i][2]+(off if c>0 else -off); r=max(r,0); turn=math.acos(max(-1,min(1,ux*vx+uy*vy))); k=r*math.tan(turn/2); s=1 if c>0 else -1
        m=max(1,math.ceil(turn/(math.pi/2)-1e-9)); a0=(px-k*ux,py-k*uy); cx,cy=a0[0]-s*r*uy,a0[1]+s*r*ux; out.append(("M" if not out else "L")+f"{a0[0]:.4f},{a0[1]:.4f}")
        if r>1e-6:
            th=math.atan2(a0[1]-cy,a0[0]-cx); q=s*turn/m; h=4/3*math.tan(q/4)
            for j in range(m):
                a,b=th+j*q,th+(j+1)*q; p=[(cx+r*(math.cos(a)-h*math.sin(a)),cy+r*(math.sin(a)+h*math.cos(a))),(cx+r*(math.cos(b)+h*math.sin(b)),cy+r*(math.sin(b)-h*math.cos(b))),(cx+r*math.cos(b),cy+r*math.sin(b))]
                out.append("C"+" ".join(f"{x:.4f},{y:.4f}" for x,y in p))
    return " ".join(out)+" Z"


def sym(right): return right+[(-x,y,r) for x,y,r in reversed(right)]


def drop(cx,cy,r,deg,c=1.0):               # circle with one square corner, which points toward deg (0 right, 90 down)
    a=math.radians(deg-45); u=(math.cos(a),math.sin(a)); v=(-u[1],u[0])
    return arcs([(cx+r*(i*u[0]+j*v[0]),cy+r*(i*u[1]+j*v[1]),c if (i,j)==(1,1) else r*.9999) for i,j in ((1,-1),(1,1),(-1,1),(-1,-1))])


def meet(p,a,q,b):                          # crossing of two lines through p and q at angles a and b (degrees, up is positive)
    ux,uy,vx,vy=math.cos(math.radians(a)),-math.sin(math.radians(a)),math.cos(math.radians(b)),-math.sin(math.radians(b)); c=ux*vy-uy*vx
    t=((q[0]-p[0])*vy-(q[1]-p[1])*vx)/c; return p[0]+t*ux,p[1]+t*uy


def head(cheek=(54,17),top=-30,ear=(37,-32,11),out=75,inn=45,chin=10,rc=4,side=-60,jaw=30):
    X,Y,r=ear; o=(X+r*math.sin(math.radians(out)),Y+r*math.cos(math.radians(out))); i=(X-r*math.sin(math.radians(inn)),Y-r*math.cos(math.radians(inn)))   # touching points of both ear edges
    base=meet(i,inn,(0,top),0); tip=meet(i,inn,o,out); temple=meet(o,out,cheek,side); c=cheek[1]+(cheek[0]-chin)*math.tan(math.radians(jaw))
    return sym([(*base,3),(*tip,r*.99999),(*temple,3),(*cheek,rc),(chin,c,6)])


def tear(cx,cy,r,a,b,c=1.5):                 # circle with two tangents at angles a and b (degrees, up positive) that meet in a corner on the outer side
    A,B=math.radians(a),math.radians(b); p=(cx+r*math.sin(A),cy+r*math.cos(A)); q=(cx+r*math.sin(B),cy+r*math.cos(B))
    if p[1]>cy: p=(cx-r*math.sin(A),cy-r*math.cos(A))
    if q[1]<cy: q=(cx-r*math.sin(B),cy-r*math.cos(B))
    K=meet(p,a,q,b); d=math.hypot(K[0]-cx,K[1]-cy); n=((cx-K[0])/d,(cy-K[1])/d); w=(cx+n[0]*r,cy+n[1]*r); x=meet(p,a,w,-math.degrees(math.atan2(n[0],-n[1]))); y=meet(q,b,w,-math.degrees(math.atan2(n[0],-n[1])))
    return arcs([(*x,r*.9999),(*K,c),(*y,r*.9999)])


def arc(cx,cy,r,a,b,first=False):            # circular arc from angle a to b (degrees, 0 right, 90 down)
    m=max(1,math.ceil(abs(b-a)/90-1e-9)); q=math.radians(b-a)/m; h=4/3*math.tan(q/4); th=math.radians(a); P=lambda u,v=0:(cx+r*(math.cos(u)-v*math.sin(u)),cy+r*(math.sin(u)+v*math.cos(u)))
    s=("M" if first else "L")+"%.4f,%.4f"%P(th)
    for j in range(m): A,B=th+j*q,th+(j+1)*q; s+=" C"+" ".join("%.4f,%.4f"%p for p in (P(A,h),P(B,-h),P(B)))
    return s


def cross(ax,ay,ra,bx,by,rb):                # both crossings of two circles
    d=math.hypot(bx-ax,by-ay); a=(d*d+ra*ra-rb*rb)/(2*d); h=math.sqrt(ra*ra-a*a); ux,uy=(bx-ax)/d,(by-ay)/d
    return (ax+a*ux-h*uy,ay+a*uy+h*ux),(ax+a*ux+h*uy,ay+a*uy-h*ux)


def bitten(cx,cy,r,mx,my,mr,c=1.5,f=1.0):    # tear with edges at -60 and 0 degrees, minus the muzzle circle, all corners rounded
    deg=lambda x,y:math.degrees(math.atan2(y,x)); bottom=cy+r
    kc=(cx+r*R3-c*R3,bottom-c)               # outer corner
    p=min(cross(cx,cy,r-f,mx,my,mr+f),key=lambda q:q[0]); a=deg(p[0]-cx,p[1]-cy)%360; b=deg(mx-p[0],my-p[1])      # inner tip, between eye circle and muzzle circle
    qy=bottom-f; qx=mx+math.sqrt((mr+f)**2-(qy-my)**2); e=deg(mx-qx,my-qy)%360                                    # lower corner, between muzzle circle and bottom edge
    return arc(cx,cy,r,a,330,True)+" "+arc(*kc,c,-30,90)+" "+arc(qx,qy,f,90,e)+" "+arc(mx,my,mr,e-180,b-180 if b-180>-180 else b+180)+" "+arc(*p,f,b,a-360 if a>180 else a)+" Z"


def wedge(y0,y1,w,r): return arcs([(-w,y0,r),(w,y0,r),(0.6,y1,.6),(-.6,y1,.6)])


def tri(y,h,r): a=h/R3; return arcs([(-a,y,r),(a,y,r),(0,y+h,r)])


def ring(x,y,*rs): return [circle(x,y,r) for r in rs]


CHEEK=(54,17); LOW=14.0
def mask(w,r=None):                          # eye circle: one line weight away from the cheek line, and from the other eye unless r is given; bottom edge at LOW
    s=R3/2
    if r is None: r=((CHEEK[0]-w/2)*s-(CHEEK[1]-LOW)/2-1.5*w)/(1.5+s)
    cy=LOW-r; cx=CHEEK[0]-(r+1.5*w+(CHEEK[1]-cy)/2)/s; return cx,cy,r
V = {}


def face(name,w,H,*rest): V[name]=[arcs(H,w/2),arcs(H,-w/2),*rest]
def eye(x,y,hl=1,k=1): return ring(x,y,6.6*k,4*k)+([circle(x,y-1.9*k,1.3*k)] if hl else [])
H = head()
def ears(w): return drop(37,-32,11-1.5*w,135)
M=mask(4)
face('plain',4,H,*both(ears(4),tear(*M,-60,0),*eye(*M[:2])),tri(20,14,2.4))
face('muzzle',4,H,*both(ears(4),bitten(*M,0,27,24),*eye(*M[:2])),tri(19,14,2.4))
N=mask(4,14.4)
face('stripe',4,H,*both(ears(4),bitten(*N,0,27,24),*eye(*N[:2])),tri(19,14,2.4),wedge(-24,-3,4,1.5))
B=mask(5.5)
face('bold',5.5,H,*both(drop(37,-32,4.2,135),bitten(*B,0,27,24),*eye(*B[:2],0,.95)),tri(18.4,15,2.4))


if __name__ == "__main__":
    for n, d in V.items(): (pathlib.Path(__file__).parent / f"{n}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-60 -50 120 98"><title>Washingbear Workshop, line, {n}</title><path fill-rule="evenodd" d="{" ".join(d)}"/></svg>\n')
