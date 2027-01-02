"""San Servacio · twin open bell towers above the north portal."""
from math import pi, sin, cos, tau
from art import metal, glass, pavers

PLACE = dict(
    name="Iglesia de San Servacio",
    at=[-88.20192410,20.68918387], angle=1.55, group="building",
    view=[0,7,12,18.91,65,151], detail=168,
    replace=[[0,1,23,59],[0,-11,32,20],[-2,-26,23,12]],
    clear=[[0,4,45,72]],
)
ASHLAR="c8ae8d"
STONE="dbc4a2"
TRIM="e9d8b9"
UMBER="91664c"
DARK="48372b"
WHITE="f3eada"


def cross(m,x,y,z,h):
    m.box(x,y,z,.09,.09,h,metal("4a3932"))
    m.box(x,y,z+h*.6,h*.61,.09,.097,metal("4a3932"))


def gate(m,x,y,z,w,h,col):
    m.box(x,y,z,w,.18,h-w/2,col)
    n=10 if m.detail else 5
    for j in range(n):
        def point(i):
            return (x+w*.5*cos(pi*i/n),y+.092,z+h-w*.5+w*.5*sin(pi*i/n))
        m.tri((x,y+.092,z+h-w*.5),point(j),point(j+1),col)


def tower(m,x):
    y=24.91
    m.box(x,y,0,5.51,6.12,19.66,ASHLAR,bottom=False)
    m.box(x,y,19.66,5.94,6.54,.49,STONE)
    # Four open arches on each level, joined by solid stone corners.
    for k in range(2):
        z=20.15+k*5.55
        r=2.44-k*.16
        for i in range(4):
            a=i*pi/2
            def point(u,v,t):
                return (x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),z+t)
            m.box(*point((r+.83)*.5,(r+.83)*.5,0),r-.83,r-.83,5.12,STONE)
            n=7 if m.detail else 3
            for j in range(n):
                def arch(t):
                    return .84*cos(t*pi/n),3.06+.98*sin(t*pi/n)
                l,b=arch(j)
                u,v=arch(j+1)
                m.quad(point(l,r,b),point(u,r,v),point(u,r,5.12),point(l,r,5.12),TRIM)
                if m.detail:
                    m.quad(point(l,r,b),point(l,r-.62,b),point(u,r-.62,v),point(u,r,v),UMBER)
                    m.quad(point(l,r-.62,b),point(u,r-.62,v),point(u,r-.62,5.12),point(l,r-.62,5.12),ASHLAR)
            if m.detail:
                for side in (-1,1):
                    m.box(*point(side*1.73,r,.27),.41,.34,4.6,TRIM,a)
                    m.box(*point(side*1.73,r,4.56),.61,.48,.32,STONE,a)
                m.box(*point(0,r,4.97),2*r+.24,.35,.22,STONE,a)
                m.box(*point(0,r,.02),1.76,.57,.42,STONE,a)
        m.box(x,y,z+5.12,2*r+.73,2*r+.73,.43,TRIM)
        m.column(x,y,z+1.13,.68,1.39,metal("70513b"),10,upper=.32)
        m.column(x,y,z+2.52,.107,2.6,DARK,6)
        m.light(x,y,z+2.96,4.35,"ffd188",True)
    m.box(x,y,31.25,4.92,4.92,.38,UMBER)
    m.column(x,y,31.63,2.13,1.44,"927b65",8,upper=.58)
    cross(m,x,y,33.07,1.34)
    if m.detail:
        for a in (-1,1):
            for b in (-1,1):
                m.column(x+a*2.14,y+b*2.14,31.63,.22,.73,STONE,5,upper=.05)
        for z in (4.5,10,15.5):
            m.box(x,y+3.08,z,.17,.1,.99,DARK)


def build(m):
    m.box(0,1,0,18.6,50,17.78,STONE,bottom=False)
    m.box(0,-10.5,0,29.1,17.66,18.48,ASHLAR,bottom=False)
    m.box(0,-25.43,0,20,11.76,10.64,ASHLAR,bottom=False,top="b69c88")
    m.box(0,-21.68,10.64,19.4,4.2,6.08,ASHLAR)
    m.box(0,-21.95,16.72,13.2,3.65,1.5,STONE)
    # Shallow vault enclosed by the parapets, then white crossing lantern.
    n=16 if m.detail else 7
    for j in range(n):
        def vault(i,y):
            return 8.92*cos(i*pi/n),y,17.78+2.35*sin(i*pi/n)
        m.quad(vault(j,-2),vault(j,24),vault(j+1,24),vault(j+1,-2),"b19881")
    m.column(0,-10.5,18.48,8.18,3.5,WHITE,12)
    m.column(0,-10.5,21.85,8.38,.41,TRIM,12)
    m.dome(0,-10.5,22.26,7.77,3.36,WHITE,24 if m.detail else 12,6 if m.detail else 3)
    m.column(0,-10.5,25.5,.94,1.67,STONE,8)
    m.dome(0,-10.5,27.17,.93,.85,WHITE,8,3)
    cross(m,0,-10.5,28,1.02)
    for side in (-1,1):
        tower(m,side*8.42)
        m.box(side*9.22,10.06,17.78,.46,24.2,1.58,STONE)
        m.box(side*9.22,10.06,19.36,.65,24.2,.24,TRIM)
        m.box(side*14.5,-10.5,18.42,.49,17.7,.45,STONE)
        m.box(side*5,-31.36,3.12,2.72,.12,3.82,glass("554438"))
        for y in (-18.3,-3.1):
            m.box(side*14.7,y,0,1.44,1.94,17.97,STONE,bottom=False)
        for y in (2,10,18):
            m.box(side*9.59,y,0,.73,1.04,17.9,ASHLAR,bottom=False)
            if m.detail:
                m.box(side*9.33,y+3,13.1,.24,1.22,2.21,glass("725842"))
        if m.detail:
            for j in range(16):
                y=.02+j*1.36
                m.box(side*9.46,y,18.17,.12,.68,.86,UMBER)
                m.column(side*9.21,y,19.6,.17,.58,TRIM,5,upper=.03)
            for y in (-14.7,-6.3):
                m.box(side*14.55,y,12.95,.24,1.47,3.66,glass("604c3b"))
                m.box(side*14.7,y,12.77,.46,1.89,.18,TRIM)
    for i in range(12):
        a=i*tau/12
        x,y=8.01*cos(a),-10.5+8.01*sin(a)
        m.column(x,y,22.26,.21,.71,WHITE,5,upper=.07)
        if m.detail:
            m.box(x,y,19.37,.24,1.12,1.94,glass("776853"),a)
    m.box(0,24.77,0,11.79,3.83,19.33,STONE,bottom=False)
    m.box(0,24.77,19.33,12.06,4.19,.58,TRIM)
    gate(m,0,26.82,.21,3.5,6.69,DARK)
    m.box(0,26.86,9.52,2.23,.24,2.8,glass("3d4544"))
    for s in (-1,1):
        for x in (2.27,3.14):
            m.column(s*x,27.02,.14,.29,7.47,UMBER,8)
            m.box(s*x,27.02,7.51,.87,.81,.5,ASHLAR)
        m.column(s*2.09,27.02,8.39,.25,5.06,UMBER,8)
        m.light(s*4.9,28.5,2,9,"ffce8d",True)
    for z,w in [(7.93,8.27),(8.37,7.8),(13.46,5.94),(13.8,6.32)]:
        m.box(0,26.96,z,w,1.03,.32,"a78362")
    m.box(0,24.63,19.91,4.16,3.32,3.21,"8a7764")
    m.box(0,24.63,23.12,3.03,3.04,.49,UMBER)
    m.beam((0,26.36,21.67),(0,26.53,21.67),1.06,"3e5760",16)
    m.beam((0,26.54,21.67),(0,26.6,21.67),.82,"ecd7aa",16)
    for i in range(16):
        def rim(r,j):
            return (r*cos(tau*j/16),26.61,21.67+r*sin(tau*j/16))
        m.tri((0,26.61,21.67),rim(.82,i),rim(.82,i+1),"ecd7aa")
        m.quad(rim(.82,i),rim(1.06,i),rim(1.06,i+1),rim(.82,i+1),"3e5760")
    if m.detail:
        m.box(0,26.67,21.65,.084,.08,.67,DARK)
        m.box(-.24,26.67,21.61,.54,.08,.08,DARK)
        for j in range(23):
            m.box((j-11)*.49,26.42,19.91,.13,.16,.93,UMBER)
        m.box(0,26.42,20.84,11.84,.3,.18,UMBER)
        for j in range(11):
            a=(j+.5)*pi/11
            m.box(1.98*cos(a),27,5.15+1.98*sin(a),.44,.49,.48,ASHLAR)
        for s in (-1,1):
            m.tree(15*s,32.1,0,15.05+s*.89,"palm")
            m.tree(20*s,27.31,0,12.15-s*.86,"palm")
    m.box(0,32,.01,42,8,.14,pavers("d6bd9e"),bottom=False)
    for s in (-1,1):
        m.box(s*12,35.75,.14,18,.71,1.13,"bd7634")
        for j in range(5):
            x=s*(3+4.5*j)
            m.box(x,35.75,.14,.93,1,2.19,"c88642")
            m.column(x,35.75,2.33,.6,.63,WHITE,4,upper=.1)
