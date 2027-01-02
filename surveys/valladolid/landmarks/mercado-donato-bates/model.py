"""Donato Bates Herrera · arcaded market hall, connecting passages and east annex."""
from math import cos, sin, pi, tau
from art import glass, lit, metal, pavers

PLACE = dict(
    name="Mercado Municipal Donato Bates Herrera",
    at=[-88.19507083,20.69252584], angle=-1.1, group="building",
    view=[-8,0,4,18.22,58,51], detail=169,
    replace=[[-36,0,39,96],[17,-15,69,66],[33,17,43,15],[1,19,11,13]],
    clear=[[-35,0,41,98],[16,-10,70,71]],
)
GOLD="da9a39"
LIME="fff0d0"
IRON=metal("535e5e")
PALE="d7c8ae"
SHADE="5a453c"
ROOF="bba38b"


def arcade(m,x,y,a,count,span):
    c,s=cos(a),sin(a)
    pitch=span/count
    def p(u,v,z):
        return x+c*u-s*v,y+s*u+c*v,z
    def box(u,v,z,w,d,h,col):
        m.box(*p(u,v,z),w,d,h,col,a,bottom=False)
    box(0,1.6,.04,span,3.9,.15,pavers("bfa58a"))
    box(0,1.62,5.52,span,4.14,.31,LIME)
    box(0,0,5.82,span,.58,.64,GOLD)
    box(0,0,6.46,span,.74,.13,LIME)
    box(0,3.14,.17,span,.35,5.35,SHADE)
    n=7 if m.detail else 3
    r=pitch*.5-.25
    for j in range(count):
        u=(j+.5)*pitch-span/2
        box(u-pitch*.5,.01,.18,.5,.62,5.37,GOLD)
        for i in range(n):
            def rim(k,rad,v):
                return p(u+rad*cos(k*pi/n),v,2.21+rad*sin(k*pi/n))
            l,h=rim(i,r,-.27),rim(i+1,r,-.27)
            m.quad(l,h,(*h[:2],5.57),(*l[:2],5.57),GOLD)
            m.quad(l,h,rim(i+1,r,.36),rim(i,r,.36),LIME)
            if m.detail:
                m.quad(rim(i,r,-.29),rim(i+1,r,-.29),rim(i+1,r+.18,-.29),rim(i,r+.18,-.29),LIME)
        if m.detail:
            box(u-pitch*.5,.01,2.03,.62,.78,.22,LIME)
            box(u-pitch*.5,.01,.18,.69,.72,.59,PALE)
            box(u,2.84,.16,pitch-.25,.36,3.12,glass("3c4b48"))
            box(u,2.14,.19,pitch-.63,1,.97,"97694e")
            box(u,2.14,1.16,pitch-.52,1.14,.15,PALE)
            box(u,2.42,3.42,pitch-.63,.14,.13,lit("ffdf9c"))
            if j%2==0:
                m.light(*p(u,1.41,3.66),6.22,"ffcc8c",True)
            if j%3!=1:
                for k,col in enumerate(["c44530","e9b853","82a851"]):
                    box(u+(k-1)*.95,2.08,1.32,.82,.77,.36,col)
    box(span/2,.01,.18,.5,.62,5.37,GOLD)


def stalls(m):
    for i,y in enumerate((-37,-31,-22,-9,-4,5,16,21,34,41)):
        x=-54.2+(i%2)*.32
        m.column(x,y,.21,.067,2.62,IRON,6)
        for j in range(8):
            def p(k):
                return x+1.87*cos(k*tau/8),y+1.87*sin(k*tau/8),2.37
            color=("b13b33","418187","e9af40","536c9b")[i%4] if j%2 else "ffe0a2"
            m.tri((x,y,2.91),p(j),p(j+1),color)
            m.quad(p(j),p(j+1),(*p(j+1)[:2],2.18),(*p(j)[:2],2.18),color)
        m.box(x,y,.17,1.47,2.37,.82,"99614b")
        for k,col in enumerate(["7d9b41","df9336","b75430"]):
            m.box(x-.14,y+.76*(k-1),.99,.82,.61,.26,col)


def build(m):
    arcade(m,-53.8,0,-pi/2,19,92.8)
    arcade(m,-35.52,-46.4,0,8,36.56)
    m.box(-33.76,1.46,.04,33.64,90.25,5.98,GOLD,top="cfb99c",bottom=False)
    # Raised high bay over the western market.
    m.box(-33.1,3.38,6.01,21.83,73.67,2.42,glass("657273"),bottom=False)
    for side in (-1,1):
        x=-33.1+side*11.48
        m.quad((x,-34,8.43),(x,40.75,8.43),(-33.1,40.75,10.92),(-33.1,-34,10.92),ROOF)
        y=3.375+side*37.375
        m.tri((-44.58,y,8.43),(-21.62,y,8.43),(-33.1,y,10.92),GOLD)
        m.box(-33.1,y,6.01,22.21,.32,2.42,GOLD)
        if m.detail:
            for i in range(17):
                yy=-33.4+i*4.59
                m.beam((x,yy,8.47),(-33.1,yy,10.99),.064,"97877b",4)
                m.box(-33.1+side*10.94,yy,6.02,.29,.25,2.43,LIME)
    # The lower east hall is crossed by two covered passages.
    for y in (-31,-1,16):
        m.box(-7.69,y,5.03,19.13,7.57,.57,PALE)
        for x in (-12,-5):
            for s in (-1,1):
                m.box(x,y+s*3.56,0,.41,.41,5.03,IRON)
        m.light(-7.7,y,4.72,10,"ffe1a4",True)
    for x,w,d,y in [(9,24,56,-6),(29,16,56,-6),(45,16,56,-6)]:
        if x==29:
            d,y=32,6
        m.box(x,y,0,w-.46,d,6.14,PALE,top="d9d1bd",bottom=False)
        m.box(x,y,6.15,w,d+.34,.42,"ece0ca")
        m.box(x,y,6.57,2.44,d,.39,glass("98aead"))
        for side in (-1,1):
            yy=y+side*d*.5
            m.box(x,yy,0,w-.75,.16,4.44,glass("6a716a"))
            m.box(x,yy+side*.88,4.48,w+.05,2.1,.37,LIME)
            for i in range(5):
                m.box(x+(i-2)*w*.235,yy+side*1.43,0,.46,.46,4.54,PALE)
        if m.detail:
            for i in range(int(d/5)):
                m.box(x,y-d/2+2.5+i*5,6.57,w,.11,.08,"ada591")
    if m.detail:
        stalls(m)
        for y in (-40,0,36):
            for i in range(2):
                m.box(-22-i*3.03,y,6.03,1.71,1.25,1,"9e9586")
