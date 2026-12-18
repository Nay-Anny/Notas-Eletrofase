from PIL import Image, ImageDraw, ImageFilter
import math,shutil,os
S=1024;K=0.72
def T(p): return ((p[0]-623)*K+512,(p[1]-557)*K+512)
def bez(p0,c,p1,n=24):
    return [((1-t)**2*p0[0]+2*t*(1-t)*c[0]+t*t*p1[0],(1-t)**2*p0[1]+2*t*(1-t)*c[1]+t*t*p1[1]) for t in [i/n for i in range(n+1)]]
def mir(p): return (1246-p[0],p[1])
def shield(top,rt,start,ctrl,bot):
    r=[top,rt]+bez(start,ctrl,bot)
    l=[mir(p) for p in reversed(r[1:-1])]
    return [T(p) for p in r+l]
def new(): return Image.new("L",(S,S),0)
MS=new();d=ImageDraw.Draw(MS)
d.polygon(shield((623,128),(1058,280),(1055,300),(1055,760),(623,1065)),fill=255)
d.polygon(shield((623,208),(985,332),(985,345),(980,690),(623,945)),fill=0)
MR=new();d=ImageDraw.Draw(MR)
C=(623,575);a=math.radians(-17)
def arc(t0,t1):
    n=400
    for i in range(n+1):
        u=i/n;t=math.radians(t0+(t1-t0)*u)
        x=620*math.cos(t);y=185*math.sin(t)
        px=C[0]+x*math.cos(a)-y*math.sin(a);py=C[1]+x*math.sin(a)+y*math.cos(a)
        w=2+40*math.sin(math.pi*u)**0.6
        X,Y=T((px,py));r=w/2*K
        d.ellipse([X-r,Y-r,X+r,Y+r],fill=255)
arc(115,235);arc(-35,98)
MB=new();d=ImageDraw.Draw(MB)
d.polygon([T(p) for p in [(838,52),(330,615),(610,563),(358,1022),(918,415),(648,458)]],fill=255)
MS.paste(0,mask=MR.filter(ImageFilter.MaxFilter(25)))
MS.paste(255,mask=MR)
MS.paste(0,mask=MB.filter(ImageFilter.MaxFilter(31)))
def grad(c1,c2):
    g=Image.new("RGBA",(S,S))
    gd=ImageDraw.Draw(g)
    for y in range(S):
        t=y/S
        gd.line([(0,y),(S,y)],fill=tuple(int(c1[i]+(c2[i]-c1[i])*t) for i in range(3))+(255,))
    return g
im=Image.new("RGBA",(S,S),(0,0,0,255))
im.paste(grad((255,215,50),(215,120,5)),mask=MS)
im.paste(grad((255,240,80),(255,165,0)),mask=MB)
def mask(circle):
    m=Image.new("L",(S,S),0);md=ImageDraw.Draw(m)
    if circle: md.ellipse([0,0,S-1,S-1],fill=255)
    else: md.rounded_rectangle([0,0,S-1,S-1],radius=int(S*0.22),fill=255)
    x=im.copy();x.putalpha(m);return x
r="android/app/src/main/res/"
shutil.rmtree(r+"mipmap-anydpi-v26",ignore_errors=True)
for n2,s in {"mdpi":48,"hdpi":72,"xhdpi":96,"xxhdpi":144,"xxxhdpi":192}.items():
    p=r+"mipmap-"+n2+"/"
    os.makedirs(p,exist_ok=True)
    mask(False).resize((s,s),Image.LANCZOS).save(p+"ic_launcher.png")
    mask(True).resize((s,s),Image.LANCZOS).save(p+"ic_launcher_round.png")
