"""Livingston offices and connected Red Hook Lane wing. X runs down Livingston."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="Board of Education Building · 131 Livingston Street",
             at=[-73.98845658, 40.69112402], angle=-26.66, group="building",
             view=[8.6, -29, 14, 20.07, 29, 25], frame=320,
             replace=[[0, 0, 1.3, 1.3]],
             buildingCut=[[(-.989,-30.182),(-.39,-30.18),(-.39,-1.49),(-.995,-1.49)]])

rose = brick("a26f62")
common = brick("916455")
trim = "e0c9a8"
shadow = "927968"
iron = metal("434448")
slate = metal("555861")
deck = "b6aa97"
sash = "413b38"


def build(m):
    # Split off the depressed northeast corner and rake the attic back.
    a, b, c = (-.989,-30.182), (18.328,-30.189), (18.387,7.8)
    d, e, f = (18.351,13.21), (11.62,13.21), (11.62,19.255)
    back = [c,d,e,f,(-7.624,19.262),(-7.625,20.513),(-24.371,20.519),
            (-31.51,-.755),(-.996,-.766)]
    plan = [a,b]+back
    m.prism(plan,0,20.1,common,False)
    m.prism([e,d,(18.35,19.252),f],0,21.2,common,deck)
    top = [(-.99,-27.75),(18.332,-27.75)]+back
    for i in range(1,len(plan)):
        j=(i+1)%len(plan)
        m.quad((*plan[i],20.1),(*plan[j],20.1),(*top[j],24.06),(*top[i],24.06),common)
    m.cap(top,24.06,deck)
    m.quad((*a,20.1),(*b,20.1),(*top[1],24.06),(*top[0],24.06),slate)
    # Copings sit inside the outside walls.
    for w in m.walls(top):
        w.box(w.length/2,24.06,w.length,.28,.74,common,-.14)
        w.box(w.length/2,24.8,w.length,.31,.1,trim,-.155)
    front(m,m.wall(a,b))
    # Side street and service elevations. Leave masonry against the towers.
    for u,v,n,levels in [
            (back[6],back[7],5,6),(back[5],back[6],4,6),
            (f,back[4],6,6),(c,d,1,6),
            (d,(18.35,19.252),2,5),((18.35,19.252),f,2,5),
            (back[8],a,7,6),(back[7],back[8],7,6)]:
        w=m.wall(u,v)
        lane=u==back[6]
        pitch=w.length/n
        for i in range(n):
            s=(i+.5)*pitch
            for j in range(levels):
                if u==back[8] and (j<3 or i in (0,1,6)):continue
                if u==back[7] and (i<5 or j<2):continue
                if lane and not j and i in (1,2):continue
                z=[1.05,5.45,9.32,13.2,17.45,21.18][j]
                width=pitch*(.63 if lane else .49)
                h=2.5 if j<4 else 2.04
                pane=room_window("52606a",*w.pt(s,z))
                if m.detail:
                    w.panel(s,z-.09,width+.23,h+.21,sash)
                    w.box(s,z-.16,width+.38,.21,.15,shadow,.08)
                    w.panel(s,z,width,.08,iron,.105)
                    w.panel(s,z,width*.055,h,sash,.105)
                    w.panel(s,z+h*.65,width,.1,sash,.105)
                w.panel(s,z,width,h,pane,.07)
        if lane:
            w.panel(2*pitch,.05,6.4,3.96,iron)
            for k in range(10):
                w.panel(2*pitch,.25+k*.35,6.3,.08,"686563",.08)
            for z in (4.35,16.35,23.63):
                w.box(w.length/2,z,w.length,.23,.32,trim,.07)
            for k in range(1,n):
                w.box(k*pitch,4.68,.62,.17,18.95,rose,.05)
    # Four roof structures on the corrected CityGML faces.
    for x,y,dx,dy,z in [(1,-6.05,3.92,5.54,30.7),
                        (-16.38,1.6,4.48,4.68,27.4),
                        (15,-18.42,5.64,5.25,27.3)]:
        m.box(x,y,24.06,dx,dy,z-24.26,common,bottom=False)
        m.box(x,y,z-.2,dx+.1,dy+.1,.2,slate if x<0 else deck)
        w=m.wall((x-dx/2,y-dy/2),(x+dx/2,y-dy/2))
        w.panel(dx/2,24.3,1.35,2.2,iron)
        if m.detail:
            for k in range(5):
                w.panel(dx/2,25.7+k*.12,1.1,.05,"969188",.08)
    pent=[(-12.62,13.05),(-7.63,13.05),(-7.63,20.51),(-14.4,20.51),(-14.4,15.59)]
    m.prism(pent,24.06,27.7,common,deck)
    for x,y in [(-5,.35),(14,10),(9,-3)]:
        m.box(x,y,24.06,2.6,1.27,.74,metal("858784"))
        for q in (-.63,.63):
            m.column(x+q,y,24.8,.46,.1,iron,8)
    for x,y in [(-24,16),(-10,6),(16,-6),(5,-23)]:
        m.column(x,y,24.06,.23,.8,slate,8)
        m.column(x,y,24.86,.33,.14,iron,8)


def front(m,w):
    L=w.length
    w.panel(L/2,0,L,20.09,rose,.025)
    w.panel(L/2,0,L,4.24,brick("895043"),.06)
    for z,h,depth,color in [(0,.44,.2,shadow),(3.88,.94,.23,trim),
                            (4.82,.18,.5,shadow),(5,.18,.64,trim),
                            (12.05,.37,.24,trim),(12.42,.12,.33,trim),
                            (19.42,.28,.36,shadow),(19.7,.31,1,trim),
                            (20.01,.17,1.19,iron)]:
        w.box(L/2,z,L,depth,h,color,depth*.45)
    for i in range(3):
        s=L*(i+.5)/3
        # Monumental recessed openings with rusticated jambs and spandrels.
        for j,(z,h) in enumerate([(1.02,3.19),(5.25,2.9),(8.95,2.82),
                                  (12.83,2.9),(17.05,1.95),(20.34,2.23)]):
            door=i==2 and j==0
            if door:z,h=.06,4.15
            width=[3.95,3.65,3.65,3.65,3.39,3.72][j]
            out=[.27,.13,.13,.14,.13,.34][j]
            pane=glass("232830") if door else room_window("465964",*w.pt(s,z))
            if j==3:
                w.arch(s,z-.06,width+.68,h+.36,brick("b48168"),.09,16)
                w.arch(s,z,width+.2,h+.1,sash,.13,16)
                w.arch(s,z,width,h,pane,.18,16)
                for k in range(5):
                    ang=pi*(k+.5)/5
                    def vous(r,t):
                        return w.pt(s+r*cos(t),z+h-width/2+r*sin(t),.235)
                    m.quad(vous(1.95,ang-.07),vous(2.39,ang-.045),
                           vous(2.39,ang+.045),vous(1.95,ang+.07),shadow)
            else:
                w.panel(s,z-.05,width+.23,h+.14,sash,out)
                w.panel(s,z,width,h,pane,out+.046)
            for q in (-1,1):
                w.panel(s+q*width*.224,z,.135,h-(.23 if j==3 else 0),sash,out+.105)
            w.panel(s,z+h*.65,width-(.46 if j==3 else 0),.13,sash,out+.11)
            if j in (1,2,3,4):
                w.box(s,z-.19,width+.52,.36,.19,trim,.16)
            if m.detail and j in (1,2,3,4):
                ac=s+(-1 if (j+i)%2 else 1)*width*.36
                az=z+(.27 if j==3 else .04)
                w.box(ac,az,.77,.52,.55,"b6ae98",.41)
                w.panel(ac,az+.09,.6,.33,iron,.69)
            if door:
                w.panel(s,z,.11,2.75,iron,.42)
                for q in (-1,1):
                    # Embed the blocks in masonry and the pulls behind the glass.
                    w.box(s+q*2.38,2.13,.32,.60,.42,trim,.27)
                    w.box(s+q*.14,1,.05,.23,.62,trim,.395)
        for z in (8.18,11.83):
            w.panel(s,z,3.78,.7,"875b4d",.265)
            for k in (-1,0,1):
                w.panel(s+k*1.3,z+.09,1.11,.49,"bd9076",.31)
        for k in (-1,0,1):
            w.box(s+k*1.36,16.54,.34,.32,.35,shadow,.14)
        if m.detail:
            for k in (-1,1):
                for z in (.64,1.45,2.26,3.07):
                    w.panel(s+2.65*k,z,1.05,.085,"573930",.16)
        # Projecting tripartite attic under individual triangular pediments.
        w.box(s,20.18,4.74,2.16,2.73,trim,-.79)
        w.box(s,22.88,5.12,2.46,.2,shadow,-.77)
        for q in (-1,1):
            w.box(s+q*2.15,20.22,.42,.4,2.62,trim,.21)
        for depth in (.45,-1.95):
            m.tri(w.pt(s-2.56,23.08,depth),w.pt(s+2.56,23.08,depth),
                  w.pt(s,24.08,depth),trim)
        for q in (-1,1):
            m.quad(w.pt(s,24.08,.45),w.pt(s+q*2.56,23.08,.45),
                   w.pt(s+q*2.56,23.08,-1.95),w.pt(s,24.08,-1.95),slate)
            m.beam(w.pt(s,24.08,.49),w.pt(s+q*2.61,23.06,.49),.14,trim,4)
        m.tri(w.pt(s-1.7,23.2,.48),w.pt(s+1.7,23.2,.48),w.pt(s,23.84,.48),shadow)
        if m.detail:
            w.box(s,23.2,.32,.16,.37,trim,.5)
    for k in range(17):
        w.box((k+.5)*L/17,19.15,.35,.54,.55,shadow,.27)
    w.box(L/2,20.91,L,.09,.09,iron,1)
    for k in range(49 if m.detail else 13):
        w.panel(.1+k*(L-.2)/(48 if m.detail else 12),20.18,.055,.76,iron,1)
