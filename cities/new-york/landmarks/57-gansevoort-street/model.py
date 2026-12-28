"""Gansevoort loft, after conversion to RH Guesthouse."""
from art import brick, metal, glass, clear_glass, room_window, leaf, warm

PLACE = dict(name="RH Guesthouse New York", at=[-74.00709736, 40.73955531],
             group="building", angle=0, view=[3,-2,10,20.04,58,-23],
             replace=[[0,0,3,3]])

# Street from west to east, radiused end, oblique lot line, west return.
PLAN = [(-12.204,-6.194),(19.654,-5.985),(19.996,-5.861),(20.319,-5.634),
        (20.550,-5.362),(20.670,-5.155),(20.763,-4.873),(20.796,-4.530),
        (18.794,-3.421),(2.569,5.564),(-3.954,9.176),(-12.305,9.122),
        (-12.253,1.173)]
IRON = metal("29282b")
EDGE = metal("595253")
WALL = brick("986750")


def sash(m, w, s, z, h, offset=0):
    pane = room_window("567181", *w.pt(s,z))
    w.panel(s,z,1.07,h,IRON,.035+offset)
    w.panel(s,z+.09,.91,h-.18,pane,.075+offset)
    w.panel(s,z+h*.49,.95,.093,IRON,.115+offset)
    if m.detail:
        w.box(s,z-.09,1.23,.23,.1,"a48e7a",offset+.065)
        w.box(s,z+h,1.19,.16,.23,"786357",offset+.025)
        w.panel(s,z+.07,.045,h-.14,IRON,.12+offset)
        for f in (.27,.75):
            w.panel(s,z+f*h,.95,.04,IRON,.115+offset)


def gallery(m,w):
    # Cast iron dining room behind a finer glazed terrace enclosure.
    for i in range(15):
        s = 1.1+i*2.1
        door = i in (0,7,14)
        z = .15 if door else .56
        w.panel(s,z,1.83,3.57-z,room_window("664e40",*w.pt(s,z)),.06)
        w.panel(s,2.78,1.86,.11,IRON,.11)
        w.panel(s,z,.07,2.78-z,IRON,.11)
        if m.detail:
            for a in (-.55,.55):
                w.panel(s+a,z,.043,3.57-z,IRON,.11)
            w.box(s-.97,3.34,.31,.28,.26,EDGE,.1)
            if door:
                for a in (-.13,.13):
                    w.box(s+a,.95,.04,.09,.7,"c8a16a",.14)

    for i in range(15):
        s = .4+i*2.16
        w.box(s,.06,.16,.18,3.43,IRON,2.68)
        if i != 14 and i != 7:
            w.box(s+1.08,.07,2.01,.14,.59,IRON,2.68)
            if m.detail:
                w.box(s+1.08,.47,1.91,.32,.23,IRON,2.9)
                w.box(s+1.08,.70,1.79,.26,.16,leaf("526136"),2.9)
            w.panel(s+1.08,.66,2,2.14,clear_glass("a18f80"),2.68)
            w.box(s+1.08,2.78,2.02,.1,.07,IRON,2.68)
        if m.detail:
            w.box(s,2.86,.25,.28,.14,EDGE,2.68)
            w.box(s,3.45,.08,2.83,.1,IRON,1.38)
            if i<14:
                w.box(s+1.08,2.64,.18,.18,.41,warm("ffc779"),2.26)
                w.box(s+1.08,3.05,.24,.24,.09,IRON,2.26)
                w.box(s+1.08,3.14,.045,.045,.32,IRON,2.26)
    w.box(15.52,3.52,30.56,2.79,.06,clear_glass("819296"),1.45)
    w.box(15.52,3.47,30.65,.14,.18,IRON,2.85)
    for i in range(8):
        s = .4+i*4.32
        m.beam(w.pt(s,3.59,2.85),w.pt(s,6.81,.06),.043,IRON,4)


def terrace(m):
    # Narrow pool deck and shallow second basin in the nose.
    m.box(-.45,-3.93,19.01,11.98,2.94,.22,"e9dac2")
    m.box(-.45,-3.93,19.23,11.58,2.58,.05,"66b9bc")
    tip = [(14.95,-5.36),(19.37,-5.33),(19.78,-4.81),(15,-2.23)]
    m.prism(tip,19.01,19.23,"ded2b9","7cbcc0")
    for i in range(7):
        x = -9.8+i*3.54
        m.box(x,-.82,19.01,2.31,1.78,.27,"887666")
        m.box(x,-.82,19.28,2.21,1.72,.13,"f2e4c9")
        if m.detail:
            m.box(x,-.21,19.41,1.93,.36,.14,"fff1d8")
    for x,y in [(-10.1,-3.9),(-7.9,-3.9),(7.5,-3.9),(10.5,-3.9),(13,-3.9)]:
        m.box(x,y,19.01,1.14,1.14,.65,"695648")
        m.column(x,y,19.66,.08,1.26,"70533e",6)
        m.box(x,y,20.75,1.39,1.39,.85,leaf("718344"))
    # Service yard on the broad side of the wedge
    yard = [(-11.93,.74),(9.92,.89),(-4.17,8.64),(-11.98,8.58)]
    m.prism(yard,19.01,19.42,EDGE,"665f5c")
    for wall in m.walls(yard):
        wall.box(wall.length/2,19.42,wall.length,.14,1.12,EDGE)
    m.box(-5.15,4.38,19.42,4.6,5.5,2.53,"87776e",top="aca297")
    m.box(-4.87,4.88,21.95,3.05,2.85,.44,"cec5b7")
    for x,y,a,b in [(-10.53,4.5,1.74,5.6),(-8.58,3.6,1.41,3.97),
                    (-.91,3.35,2.62,3.44),(2.93,2.07,4.33,1.44)]:
        m.box(x,y,19.42,a,b,1.48,"9b9690",top="ccc7bd")
        if m.detail:
            for k in (-.24,.24):
                xx,yy = (x+a*k,y) if a>b else (x,y+b*k)
                m.column(xx,yy,20.9,.52,.09,IRON,10)
                m.column(xx,yy,20.99,.19,.05,EDGE,6)


def build(m):
    m.prism(PLAN,0,4.04,IRON,cap=False)
    m.prism(PLAN,4.04,18.5,WALL,cap=False)
    m.prism(PLAN,18.5,19.01,IRON,"d9c9ae")
    front = m.wall(*PLAN[:2])
    gallery(m,front)
    if m.detail:
        for z in (7.13,10.48,13.84):
            front.panel(front.length/2,z,front.length,.71,brick("a8806a"),.024)
    for z,h in [(4.29,2.55),(7.99,2.07),(11.35,2.07),(14.71,2.07)]:
        for i in range(17):
            sash(m,front,1.03+i*1.865,z,h)
        sash(m,m.wall(PLAN[1],PLAN[7]),.89,z,h,.24)
    # Stepped fascias wrap the curve in short facets.
    for w in [m.wall(a,b) for a,b in zip(PLAN[:7],PLAN[1:8])]:
        for z,d,h,t in [(3.67,.26,.37,IRON),(4.04,.34,.12,EDGE),
                        (17.23,.19,.16,EDGE),(17.39,.21,1.17,IRON),
                        (18.56,.52,.26,EDGE),(18.82,.6,.19,IRON)]:
            w.box(w.length/2,z,w.length+(.14 if w.length<1 else 0),d,h,t,d*.46)
    if m.detail:
        for z in (17.56,18.13,18.39):
            front.box(15.93,z,31.86,.34,.066,EDGE,.14)
        for i in range(18):
            s = .17+i*1.85
            front.box(s,17.45,.19,.34,1.14,IRON,.31)
            front.box(s,18.28,.31,.45,.31,EDGE,.31)
        for i in range(87):
            front.box(.18+i*.366,18.38,.13,.16,.19,"75685d",.33)
    for w in m.walls(PLAN):
        w.box(w.length/2,19.01,w.length,.13,.42,IRON,-.08)
    terrace(m)
