"""Cancún FC · the open corner stands of the Andrés Quintana Roo stadium."""
from math import cos, sin, pi
from art import circle, lit, metal, pavement, seats, turf

PLACE = dict(
    name="Estadio Andrés Quintana Roo",
    at=[-86.83843053, 21.15094701],
    angle=-8.5,
    group="stadium",
    view=[0, 0, 7, 17.48, 60, -51],
    anchor=[0, 0, 3],
    detail=215,
    replace=[[[-74,-76],[-42,-110],[42,-110],[74,-76],[74,76],[42,108],[-42,108],[-74,76]]],
    clear=[[0, 0, 149, 220]],
)
STEEL = metal("394949")
TEAL = "219d9c"
LIME = "ece5d8"
BOWL = seats("516375")


def oval(r):
    return [(r*cos(a), sy + r*sin(a))
            for sy,base in [(44,0),(-44,pi)] for a in (base+i*pi/24 for i in range(25))]


def field(m):
    m.cap(oval(50.9), .12, pavement("c2aea0"))
    m.cap(oval(43.6), .16, turf("527a41"))
    for j in range(12):
        m.box(0,-48.125+8.75*j,.16,68,8.75,.06,turf("618b47" if j%2 else "729450"),bottom=False)
    m.box(0,0,.22,68,.23,.04,LIME,bottom=False)
    for x in (-34,34):
        m.box(x,0,.22,.24,105,.04,LIME,bottom=False)
    n = 32 if m.detail else 16
    outer = circle(0,0,9.35,n)
    m.cap(outer,.26,LIME,[circle(0,0,9.06,n)[::-1]])
    for s in (-1,1):
        m.box(0,s*52.5,.22,68,.22,.04,LIME,bottom=False)
        for d,w in [(16.5,40.32),(5.5,18.32)]:
            m.box(0,s*(52.5-d),.22,w,.23,.04,LIME,bottom=False)
            for x in (-w/2,w/2):
                m.box(x,s*(52.5-d/2),.22,.22,d,.04,LIME,bottom=False)
        m.box(0,s*52.5,2.57,7.5,.18,.18,LIME)
        for x in (-3.66,3.66):
            m.box(x,s*52.5,.22,.18,.18,2.43,LIME)
            if m.detail:
                m.beam((x,s*52.5,2.58),(x,s*54.44,.17),.07,LIME,4)
        if m.detail:
            m.column(0,s*41.5,.23,.28,.04,LIME,8)
            m.box(43,s*18,.16,2.8,12,.37,"54514b")
            m.box(43,s*18,2.6,2.9,12,.17,TEAL)
            for y in (-5.8,0,5.8):
                m.box(44,s*18+y,.35,.16,.16,2.4,STEEL)
    if m.detail:
        for r in (44.15,47.15,50.15):
            m.cap(oval(r),.175,"e7d7cb",[oval(r-.13)[::-1]])


def stand(m, angle, offset, span, depth, high, bays, press=False):
    c, s = cos(angle), sin(angle)

    def p(u,v,z):
        return u*c-(v+offset)*s, u*s+(v+offset)*c, z

    def box(u,v,z,w,d,h,color):
        m.box(*p(u,v,z),w,d,h,color,angle)

    half=span/2
    bay=span/bays
    # Uncovered terraces rise above an open undercroft.
    bottom=2 if press else 1.1
    for i in range(bays):
        l=-half+bay*i
        r=l+bay
        m.quad(p(l,0,bottom),p(r,0,bottom),p(r,depth,high),p(l,depth,high),BOWL)
        if m.detail:
            for j in range(8):
                v=(j+.4)*depth/8
                z=bottom+v*(high-bottom)/depth
                box(l+bay*.5,v,z,bay-1.3,.43,.31,"2d4354" if j%3 else "597881")
            m.beam(p(l,0,bottom+.13),p(l,depth,high+.13),.53,"cfc7bc",4)
            if i%3==1:
                box(l+bay*.5,depth*.65,bottom+(high-bottom)*.65,bay*.38,1.52,1.65,STEEL)
        if i%2==0 or m.detail:
            box(l+.25,depth-.54,0,.6,.75,high,STEEL)
            if m.detail:
                m.beam(p(l+.25,0,bottom-.32),p(l+.25,depth,high-.32),.34,STEEL,4)
                m.beam(p(l+.25,depth-.54,.4),p(l+.25,depth*.3,bottom+(high-bottom)*.3),.2,STEEL,4)
                if i%2==0:
                    m.light(*p(l+bay*.5,depth-1.14,high*.5),6.1,"ffcf8c")
    box(half-.24,depth-.54,0,.61,.76,high,STEEL)
    box(0,.17,bottom-1,span,.47,1,TEAL)
    box(0,depth,high-.73,span,.48,1.72,TEAL)
    box(0,depth,high+.99,span,.48,.28,LIME)
    if press:
        box(0,depth-3.3,0,span-9,7,high-1.1,"304654")
        box(0,depth-2.8,high,span-24,6,4.1,"486472")
        box(0,depth-5.86,high+.5,span-23.5,.45,.48,TEAL)
        box(0,depth-4.4,high+4.1,span-17,10.9,.78,TEAL)
        box(0,depth-5.2,high+4.89,span-18,.48,.26,LIME)
        box(0,depth+4,0,22,8.4,5.44,"61848a")
        box(0,depth+4.4,5.44,23,9.8,.64,TEAL)
        if m.detail:
            for j in range(-14,15):
                box(j*4,depth-5.86,high,.19,.36,4.1,LIME)
                box(j*4,depth+.28,high,.23,.23,4.13,STEEL)
    for u in (-half+5,half-5):
        if span<100:
            continue
        box(u,depth+.9,0,.79,.79,34,STEEL)
        box(u,depth+.9,31.4,6.7,.56,3.7,STEEL)
        box(u,depth+.54,31.64,6.28,.18,3.19,lit("fff4d8"))
        m.light(*p(u,-5,28),34,"fff0d8")
        if m.detail:
            for j in range(4):
                box(u-2.25+j*1.5,depth+.4,31.62,.15,.17,3.22,STEEL)
            box(u,depth+.4,33.2,6.4,.16,.15,STEEL)
            m.beam(p(u-2.7,depth+.9,31.4),p(u,depth+.9,26.3),.21,STEEL,4)
            m.beam(p(u+2.7,depth+.9,31.4),p(u,depth+.9,26.3),.21,STEEL,4)


def build(m):
    field(m)
    stand(m,pi/2,51,146,19.6,13.95,14,True)
    stand(m,-pi/2,52.9,149,19.4,12.8,14)
    stand(m,0,92.9,77,14.3,9.35,6)
    stand(m,pi,91.6,77.1,15.8,8.45,6)
    for x in (-26,26):
        m.box(x,91,0,7.8,1.5,3.9,"2b4749")
    # Circulation remains outside the running lanes and the open corners.
    for side in (-1,1):
        for y in (-43,43):
            x = side*75.4
            m.box(x,y,.01,5.4,21,.17,pavement("c3b6a3"),bottom=False)
            for j in range(12 if m.detail else 6):
                step = 1 if m.detail else 2
                m.box(x,y+step*j-5,.18,3.6,step,step*(j+1)*.45,"a39c8f",bottom=False)
            m.box(side*73.3,y+7,5.57,8.3,2.68,.29,TEAL)
            if m.detail:
                for i in (-1,1):
                    xx=x+i*1.72
                    m.beam((xx,y-5,1.58),(xx,y+6,6.66),.102,STEEL,5)
                    for j in range(4):
                        m.box(xx,y+3.63*j-5,.55+j*1.63,.13,.13,1.2,STEEL)
                m.light(x,y+7,5,8.7,"ffe2ba",True)
        for y in (-23,23):
            m.box(side*73,y,0,6,12,.19,pavement("bcad9c"),bottom=False)
            m.box(side*74,y,3.5,5.2,12,.33,TEAL)
            for j in (-5,0,5):
                m.box(side*74,y+j,0,.44,.44,3.5,LIME)
            if m.detail:
                for j in (-4,-2,2,4):
                    m.box(side*74,y+j,.18,.51,.43,1.1,STEEL)
        if m.detail:
            for j in range(6):
                m.box(-75.5,side*(.7+j*1.4),.24,7,.2,3.7,STEEL)
            for j in range(10):
                y=side*(3+j*6)
                m.beam((-70.6,y,15.7),(-62,y,18.1),.16,LIME,4)
                m.box(-65.8,y,18.82,10,.15,.2,"91c6bf")
