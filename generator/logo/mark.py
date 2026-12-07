# H1 Services mark, redrawn from their brush-circle "H1" monogram (740x688 reference grid).
import math, random
from shapely.geometry import Polygon, Point, LineString
from shapely.ops import unary_union
def catmull(pts,n=14):
    P=[pts[0]]+pts+[pts[-1]]; out=[]
    for i in range(1,len(P)-2):
        p0,p1,p2,p3=P[i-1],P[i],P[i+1],P[i+2]
        for j in range(n):
            t=j/n; t2=t*t; t3=t2*t
            out.append(tuple(0.5*((2*p1[k])+(-p0[k]+p2[k])*t+(2*p0[k]-5*p1[k]+4*p2[k]-p3[k])*t2+(-p0[k]+3*p1[k]-3*p2[k]+p3[k])*t3) for k in (0,1)))
    out.append(pts[-1]); return out
def nib(pts,wmax,wmin,ang=-35,taper=(0.35,0.35)):
    c=catmull(pts); L=[];R=[]; n=len(c)
    a0=math.radians(ang)
    for i,(x,y) in enumerate(c):
        x2,y2=c[min(i+1,n-1)]; x1,y1=c[max(i-1,0)]
        th=math.atan2(y2-y1,x2-x1)
        w=wmin+(wmax-wmin)*abs(math.sin(th-a0))
        t=i/(n-1)
        if t<taper[0]*0.3: w*=0.55+0.45*(t/(taper[0]*0.3))
        if t>1-taper[1]*0.3: w*=0.55+0.45*((1-t)/(taper[1]*0.3))
        nx,ny=-math.sin(th),math.cos(th)
        L.append((x+nx*w/2,y+ny*w/2)); R.append((x-nx*w/2,y-ny*w/2))
    p=Polygon(L+R[::-1]).buffer(0.8).buffer(-0.4)
    return p
def letters():
    s=[]
    s.append(nib([(186,192),(212,180),(245,173),(268,170)],18,9,ang=30))          # top-left entry serif
    s.append(nib([(266,172),(258,230),(246,300),(232,365),(214,428)],48,16))       # left stem
    s.append(nib([(170,308),(180,294),(205,290),(250,289),(300,284),(350,276),(386,262)],28,12,ang=60)) # crossbar
    s.append(nib([(410,136),(398,176),(382,232),(368,290),(364,338),(376,370),(402,382),(434,372)],46,16)) # right stem + curl
    s.append(nib([(452,368),(482,352),(526,330)],22,10,ang=60))                     # flag of the 1
    s.append(nib([(528,332),(516,392),(500,458),(486,515),(474,560)],46,16))        # stem of the 1
    s.append(nib([(392,580),(440,573),(492,566),(548,552)],30,13,ang=60))           # base
    return unary_union(s)
def enso(cx=372,cy=348,R=296):
    pts_o=[];pts_i=[]
    a_start=128; span=350
    N=360
    for k in range(N+1):
        t=k/N; a=math.radians(a_start+span*t)   # screen angles, clockwise as y grows down
        w=24+18*math.sin(math.pi*t)
        if t<0.12: w*=0.35+0.65*(t/0.12)
        if t>0.88: w*=0.25+0.75*((1-t)/0.12)
        r=R+6*math.sin(3*a+1)
        pts_o.append((cx+(r+w/2)*math.cos(a),cy+(r+w/2)*math.sin(a))); pts_i.append((cx+(r-w/2)*math.cos(a),cy+(r-w/2)*math.sin(a)))
    ring=Polygon(pts_o+pts_i[::-1]).buffer(0)
    # dry-brush streaks near the start (lower-left)
    random.seed(4); cuts=[]
    for j in range(7):
        off=random.uniform(-12,12); a1=a_start+random.uniform(0,6); a2=a_start+random.uniform(26,60)
        arc=[(cx+(R+off)*math.cos(math.radians(a)),cy+(R+off)*math.sin(math.radians(a))) for a in [a1+(a2-a1)*q/20 for q in range(21)]]
        cuts.append(LineString(arc).buffer(random.uniform(1.6,3.2)))
    ring=ring.difference(unary_union(cuts))
    extra=[]
    for off,a1,a2,wd in [(-22,124,170,3.2),(20,132,176,2.8),(-30,140,160,2)]:
        arc=[(cx+(R+off)*math.cos(math.radians(a)),cy+(R+off)*math.sin(math.radians(a))) for a in [a1+(a2-a1)*q/20 for q in range(21)]]
        extra.append(LineString(arc).buffer(wd))
    return unary_union([ring]+extra)
def path(g):
    out=[]
    polys=[g] if g.geom_type=='Polygon' else list(g.geoms)
    for p in polys:
        for r in [p.exterior,*p.interiors]:
            c=list(r.coords); out.append('M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in c)+'Z')
    return ' '.join(out)
LET=letters().simplify(0.4); RING=enso().simplify(0.4)
VB=(370-345,350-345,690,690)   # square viewBox around the ring
def mark_svg(fill='#111',bg=None,size=None,ring=None):
    x,y,w,h=VB
    b=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}"{f" width={chr(34)}{size}{chr(34)} height={chr(34)}{size}{chr(34)}" if size else ""}>{b}<path fill="{ring or fill}" d="{path(RING)}"/><path fill="{fill}" d="{path(LET)}"/></svg>'
if __name__=='__main__':
    import cairosvg
    from PIL import Image
    cairosvg.svg2png(bytestring=mark_svg('#111','#fff').encode(),write_to='/tmp/m1.png',output_width=690)
    o=Image.open('orig4x.png').convert('RGB'); m=Image.open('/tmp/m1.png').convert('RGB')
    # place original on same grid: orig4x covers crop 740x688 at origin 0,0; viewBox starts at (25,5)
    o2=o.crop((25,5,715,695)).resize((690,690))
    sh=Image.new('RGB',(1400,700),'white'); sh.paste(o2,(0,5)); sh.paste(m,(705,5)); sh.save('/tmp/cmp1.png')
