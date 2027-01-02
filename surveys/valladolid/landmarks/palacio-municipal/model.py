"""Palacio Municipal de Valladolid · arcades of Calle 40."""
from math import sin, cos, pi
from art import glass, lit, metal, pavers

PLACE = dict(
    name="Palacio Municipal de Valladolid",
    at=[-88.20101225,20.68996065], angle=2.3, group="building",
    view=[0,-3,6.2,19.01,64,107], detail=144,
    replace=[[0,0,17,65],[21,-26.5,29,11],[17,20,22,10]],
    clear=[[0,0,18.5,65.2],[21,-26.5,29,11],[17,20,22,10]],
)
OCHRE="ebcb80"
TRIM="f7e8c9"
STONE="c4ac8a"
SHADE="b7874e"
IRON=metal("423836")
DOOR=glass("393336")
BAY=3.56
SOUTH=-32.04
CENTRE=SOUTH+5.5*BAY


def arch(m,y,z,upper):
    # Curved soffit, exterior trim and the back face of the arcade.
    r=(BAY-.46)*.5
    n=8 if m.detail else 4
    x=-8.36
    spring=z+2.89
    crown=z+5.52
    def edge(i,radius,xx):
        a=i*pi/n
        return xx,y+radius*cos(a),spring+radius*sin(a)
    for i in range(n):
        a,b=edge(i,r,x),edge(i+1,r,x)
        c,d=edge(i,r,x+.78),edge(i+1,r,x+.78)
        m.quad(a,b,(x,b[1],crown),(x,a[1],crown),OCHRE)
        m.quad(a,b,d,c,STONE)
        if m.detail:
            m.quad(c,d,(c[0],d[1],crown),(c[0],c[1],crown),SHADE)
            m.quad(edge(i,r,x-.04),edge(i+1,r,x-.04),
                   edge(i+1,r+.15,x-.04),edge(i,r+.15,x-.04),TRIM)
    col=y-BAY*.5
    m.box(-7.97,col,z,.78,.46,5.52,STONE if not upper else OCHRE)
    m.box(-7.97,col,spring-.22,.96,.66,.25,TRIM)
    m.box(-7.97,col,z,.9,.59,.44,STONE)
    m.box(-4.56,y,z+.16,.17,1.76,3.38,DOOR)
    if upper:
        m.box(-7.96,y,z,.72,BAY,.88,OCHRE)
    if m.detail:
        m.box(-4.65,y,z+.2,.13,.09,3.32,IRON)
        m.box(-4.65,y,z+3.16,.13,1.78,.09,TRIM)
        m.box(-6.4,y,z+4.54,.18,.16,.94,IRON)
        m.column(-6.4,y,z+4.03,.19,.54,lit("ffda8b"),5,upper=.27)
        m.column(-6.4,y,z+4.57,.31,.26,IRON,5,upper=.08)
        if not upper:
            m.light(-6.41,y,z+3.8,4.32,"ffd28c",True)


def balcony(m,y,k):
    w=2.52 if k==5 else 1.88
    m.box(-8.41,y,5.73,.29,w+.4,3.82,TRIM)
    m.box(-8.6,y,5.86,.22,w,3.55,DOOR)
    m.box(-8.67,y,5.48,1.28,w+.64,.29,STONE)
    m.box(-9.27,y,6.64,.11,w+.55,.12,IRON)
    m.box(-8.51,y,9.56,.64,w+.69,.18,TRIM)
    if m.detail:
        m.box(-8.77,y,5.87,.09,.085,3.61,IRON)
        m.box(-8.77,y,8.68,.09,w,.094,IRON)
        for s in (-1,1):
            m.box(-8.96,y+s*(w+.52)/2,6.64,.73,.1,.1,IRON)
        for i in range(10):
            m.box(-9.28,y+(i/9-.5)*(w+.49),5.61,.065,.067,1.04,IRON)
        if k!=5:
            m.quad((-8.61,y-w*.66,9.74),(-8.61,y+w*.66,9.74),
                   (-8.61,y+.48,10.45),(-8.61,y-.48,10.45),TRIM)
            m.box(-8.5,y,10.44,.55,1.22,.16,STONE)
        m.box(-8.41,y,11.53,.15,2.94,.64,TRIM)


def build(m):
    m.box(1.99,0,0,12.98,64.08,12.62,OCHRE,bottom=False,top="bfa993")
    m.box(-6.48,0,.01,4.6,64.08,.16,pavers("af7851"),bottom=False)
    m.box(-6.4,0,5.3,4.03,64.08,.31,STONE)
    m.box(-6.42,CENTRE,5.52,3.89,11*BAY,7.15,OCHRE,top="c4b49c")
    m.box(-6.41,19.58,11.05,4.07,24.92,1.58,OCHRE,top="bfa993")
    for i in range(18):
        y=SOUTH+(i+.5)*BAY
        arch(m,y,0,False)
        if i<11:
            balcony(m,y,i)
        else:
            arch(m,y,5.52,True)
    m.box(-7.97,31.81,0,.81,.46,11.07,STONE)
    # Raised central door with paired jambs and a small flagstaff.
    for s in (-1,1):
        m.box(-8.55,CENTRE+s*1.69,5.56,.46,.32,7.92,STONE)
        m.box(-8.52,CENTRE+s*1.69,9.57,.62,.52,.3,TRIM)
    m.box(-8.51,CENTRE,9.88,.47,3.15,2.29,TRIM)
    m.box(-8.27,CENTRE,12.23,.93,4.21,1.42,OCHRE)
    m.box(-8.45,CENTRE,13.62,1.22,4.44,.27,STONE)
    m.column(-8.27,CENTRE,13.89,.074,4.68,IRON,6)
    m.box(-8.39,0,12.39,.45,64.16,.29,TRIM)
    m.box(-8.35,0,11.15,.31,64.16,.13,STONE)
    # Lower courtyard wings remain attached to the street block.
    for y,w,d,h in [(-26.48,27.6,11.11,9.72),(19.34,17,9.8,9.12)]:
        m.box(8.48+w/2,y,0,w,d,h,"dfba74",bottom=False,top="c8ae8c")
        for side in (-1,1):
            m.box(8.48+w/2,y+d*.49*side,h,w,.36,.48,TRIM)
            for j in range(1,round(w/3.92)):
                for z in (1.15,5.77):
                    m.box(8.49+3.84*j,y+side*d*.5,z,1.43,.17,2.43,DOOR)
    if m.detail:
        for y in range(-17,14,4):
            for z in (1.42,6.91):
                m.box(8.53,y,z,.21,1.59,2.56,DOOR)
                m.box(8.63,y,z-.16,.55,1.77,.18,TRIM)
        for s in (-1,1):
            for x in (-2,2,6):
                for z in (1.24,6.41):
                    m.box(x,s*32.08,z,1.53,.16,2.82,DOOR)
                    m.box(x,s*32.15,z+2.82,1.86,.32,.24,TRIM)
        for i in range(6):
            m.box(3.91,7.6+i*2.45,12.64,1.42,1.52,.71,"aca498")
