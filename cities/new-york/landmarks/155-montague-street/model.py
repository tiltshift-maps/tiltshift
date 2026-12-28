"""Montague Street, looking up from the south. Local y follows the party walls."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="155 Montague Street", group="building",
             at=[-73.99312533, 40.69472372], angle=-19.60991,
             view=[0, -12, 8.9, 20.68, 65, 8],
             replace=[[0, 0, 1, 1]],
             buildingCut=[[(-3.81,-13.60),(-3.34,-13.60),
                           (-3.34,12.90),(-3.81,12.90)]])

F, B = -13.60, 1.78
stone, sill, reveal = "c89378", "ac745c", "775043"
iron, cream, copper = metal("373439"), "f4e1c4", metal("64877b")
slate, edging = "dad6ca", "b7afa4"


def build(m):
    box = m.box
    # The lower store carries all the way through to the yard.
    box(0, 0, 0, 7.62, 27.2, 4.7, brick("986353"), top=edging)
    box(0, (F+B)/2, 4.7, 7.62, B-F, 9.67, brick("a26a56"))
    box(0, F+.04, 0, 7.62, .12, 14.37, stone)
    box(0, (F+B+1.32)/2, 14.37, 7.62, B-F-1.32, 2.23,
        brick("985d4d"), top=slate)

    def front(x,z,w,h,paint,projection,depth=.075):
        box(x,F-projection+depth/2,z,w,depth,h,paint)

    def arch(x,y,z,r,paint,trim,rise=1):
        def p(t,d,off):
            return x+d*cos(t),y-off,z+rise*d*sin(t)
        n = 16 if m.detail else 8
        for j in range(n):
            a,b = j*pi/n,(j+1)*pi/n
            m.tri((x,y,z),p(a,r,0),p(b,r,0),paint)
            m.quad(p(a,r,.02),p(a,r+.083,.02),p(b,r+.083,.02),p(b,r,.02),trim)

    def sash(x,y,z,w,h,frame,side=-1):
        def part(dx,dz,width,height,col,d):
            box(x+dx,y+side*d,z+dz,width,.065,height,col)
        part(0,-.04,w+.14,h+.12,reveal,.05)
        part(0,0,w,h,frame,.09)
        part(0,.08,w-.14,h-.16,room_window("567688",x,y-side*1.1,z+h/2),.13)
        part(0,h*.5,w-.10,.063,frame,.17)
        part(0,-.08,w+.27,.115,sill,.155)
        if m.detail:
            part(0,h-.09,w-.12,.054,"d0c0a7",.17)
            part(0,.065,w-.12,.045,"c6b8aa",.17)

    bays = (-2.43,0,2.43)
    for z,h in [(7.05,2.29),(10.77,2.04)]:
        for x in bays:
            sash(x,F,z,1.04,h,cream)
    if m.detail:
        for i in range(1,25):
            front(0,.57*i,7.6,.013,"b7846b",.031,.016)
        for x,z in [(-2.43,7.14),(0,10.86)]:
            front(x,z,.76,.345,edging,.47,.32)
            for k in range(4):
                front(x,z+.06+k*.068,.64,.027,"6d6a67",.49,.03)

    # Steep warm tile apron with three projecting hooded dormers.
    def slope(a,b,x,r,paint,off=0):
        def pt(u,t):
            return u,F+1.32*t-off,14.37+2.23*t
        m.quad(pt(x,a),pt(r,a),pt(r,b),pt(x,b),paint)
    slope(0,1,-3.81,3.81,"ab5647")
    for side in [-1,1]:
        x = 3.81*side
        m.tri((x,F,14.37),(x,F+1.32,14.37),(x,F+1.32,16.6),sill)
        slope(0,1,x-.16 if side>0 else x,x if side>0 else x+.16,stone,.04)
    if m.detail:
        for j in range(11):
            slope(j/11,j/11+.014,-3.65,3.65,"864333",.018)
            for k in range(21):
                x = -3.62+k*.345+.17*(j%2)
                slope(j/11,(j+1)/11,x,x+.017,"c97960",.021)
    front(0,14.12,7.62,.19,reveal,.23,.26)
    front(0,14.31,7.62,.13,copper,.36,.42)
    for x in bays:
        box(x,F+.72,14.40,1.29,1.33,2.00,"d1c2aa")
        sash(x,F+.05,14.54,.93,1.66,cream)
        arch(x,F-.10,16.2,.48,"819699",cream,.36)
        for j in range(8):
            a,b = (j-4)*.18,(j-3)*.18
            za,zb = 16.70-.36*a*a,16.70-.36*b*b
            m.quad((x+a,F-.19,16.39),(x+b,F-.19,16.39),
                   (x+b,F-.19,zb),(x+a,F-.19,za),"dec6a1")
            for y,dy,col in [(F-.20,F+1.36,"675253"),(F-.20,F-.26,cream)]:
                m.quad((x+a,y,za),(x+b,y,zb),(x+b,dy,zb),(x+a,dy,za),col)
            m.quad((x+a,F-.26,za-.13),(x+b,F-.26,zb-.13),
                   (x+b,F-.26,zb),(x+a,F-.26,za),cream)

    # Raised salon, large central fanlight and gridded side lights.
    front(-1.17,2.78,4.45,1.99,iron,.11)
    for x,w in [(-2.62,1.06),(-1.17,1.65),(.28,1.06)]:
        pane = room_window("48707a",x,F,2.87)
        front(x,2.87,w,1.79,pane,.155)
        if x == -1.17:
            arch(x,F-.16,4.76,.855,pane,iron)
            if m.detail:
                for j in range(1,6):
                    a = j*pi/6
                    m.beam((x,F-.2,4.76),(x+.86*cos(a),F-.2,4.76+.86*sin(a)),.021,iron,5)
        elif m.detail:
            for dx in [-.178,.178]:
                front(x+dx,2.87,.035,1.79,iron,.2)
            for j in range(1,5):
                front(x,2.87+.358*j,w,.035,iron,.2)
    front(-1.17,2.65,4.65,.14,sill,.35,.38)
    front(1.52,3.42,.79,.73,"dedbd3",.18,.2)
    front(2.66,2.34,1.52,2.27,reveal,.08)
    arch(2.66,F-.105,4.58,.75,glass("354248"),sill)
    front(2.66,2.4,1.24,2.15,cream,.135)
    front(2.66,2.44,1.03,1.94,"d1ae86",.17)
    front(2.66,3.10,.72,1.04,glass("716655"),.21)
    front(2.66,2.57,.73,.36,"b89473",.21)
    front(-1.21,.04,4.29,2.06,iron,.11)
    for x,w in [(-2.03,2.34),(.06,1.33)]:
        front(x,.12,w,1.83,glass("405864"),.16)
        front(x,1.65,w,.06,iron,.205)
    front(-1.21,2.08,4.44,.41,"e7ded4",.33,.36)
    # Brownstone stoop with separate landing and paired iron rails.
    box(2.64,F-.63,0,2.09,1.26,2.4,sill)
    for i in range(12):
        y,h = F-1.39-i*.245,2.2-i*.2
        box(2.64,y,0,2.09,.25,h,sill)
        if m.detail:
            box(2.64,y-.02,h-.05,2.13,.27,.055,"d5a788")
    for x in (1.62,3.66):
        for y,z,t,u in [(F,3.21,F-1.26,3.21),(F-1.26,3.21,F-4.2,.81)]:
            m.beam((x,y,z),(x,t,u),.05,iron,6)
            count = (8 if y==F else 18) if m.detail else 3
            for j in range(count+1):
                f=j/count
                box(x,y+(t-y)*f,z+(u-z)*f-.92,.045,.045,.92,iron)
    if m.detail:
        for z in (2.82,3.12):
            front(-1.17,z,4.5,.039,iron,.37)
        for j in range(26):
            front(-3.38+.176*j,2.78,.028,.37,iron,.37,.04)

    for z in (6.85,10.38,13.95):
        for x in bays:
            sash(x,B,z,1.04,1.77,"c7b099",1)
    for x in bays:
        sash(x,13.60,1.25,1.15,1.91,"8c7565",1)

    # Low coping, flush roof lights, duct curb and individual vents.
    for y0,y1,h in [(F+1.32,B,16.6),(B,13.60,4.7)]:
        for x in [-3.73,3.73]:
            box(x,(y0+y1)/2,h,.16,y1-y0,.34,stone)
        box(0,y1-.08,h,7.30,.16,.27,edging)
    for x,y,w,d in [(1.91,-8.3,.83,2.03),(-1.78,-3.45,1.32,1.22)]:
        box(x,y,16.6,w,d,.18,"827c73")
        box(x,y,16.78,w-.15,d-.15,.09,glass("66737a"))
        if m.detail:
            box(x,y,16.87,.052,d,.05,edging)
            box(x,y,16.87,w,.05,.05,edging)
    box(-2.62,-6.3,16.6,1.13,1.76,.32,"aaa59b")
    for x,y in [(.65,-5),(2,-5.44),(2.33,-1),(-2,-9)]:
        m.column(x,y,16.6,.135,.33,metal("807870"),8)
    box(1.6,5.8,4.7,1.52,1.2,.76,"9e9993")
    m.column(1.6,5.8,5.46,.42,.06,"5c5954",10)
    box(1.6,8.35,4.7,.45,4,.33,"c5beb0")
