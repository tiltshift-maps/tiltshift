"""Factory Lofts, looking down the long party wall toward the rear extension."""
from math import cos, sin, pi, ceil
from art import brick, metal, glass, room_window

PLACE = dict(name="Factory Lofts", group="building", at=[-73.96442178, 40.71641208],
             angle=-37.86, view=[0, 4, 12, 19.75, 54, -155], detail=52,
             replace=[[0, 0, 2, 2]])

# Local +Y faces North First. Retain the street skew and unequal back shoulders.
A, B, C, D, E, F, G, H = [
    (7.2067, 12.615), (7.1986, -10.5055), (3.7425, -10.5342),
    (3.766, -13.2512), (-3.6848, -13.3132), (-3.7114, -10.2413),
    (-7.4926, -10.371), (-7.2242, 11.4349)]
plan = [H,G,F,E,D,C,B,A]
iron, zinc, stone = metal("41464a"), metal("b6bec1"), "d5c6aa"
clay, coping = brick("ae5740"), metal("893e32")


def lights(w, s, z, width, height, divisions=2, offset=.055, tint="557788"):
    assert width > .2 and height > .2 and width/divisions > .12
    w.panel(s, z, width, height, iron, offset)
    w.panel(s, z+.075, width-.15, height-.15,
            room_window(tint, *w.pt(s,z)), offset+.035)
    if w.model.detail:
        for i in range(1, divisions):
            w.panel(s+width*(i/divisions-.5), z, .05, height, zinc, offset+.07)
        w.panel(s,z,width,.065,zinc,offset+.075)


def loft(w, s, z, round_head):
    m = w.model
    spring = z + (1.74 if round_head else 2.03)
    rise = .53 if round_head else .17
    pane = room_window("405c71" if s < 7 else "526980", *w.pt(s,z))
    n = 12 if m.detail else 6
    def edge(i, r, h, d):
        a = pi*i/n
        return w.pt(s+r*cos(a),spring+h*sin(a),d)
    w.panel(s,z,1.22,spring-z,iron,.04)
    w.panel(s,z+.04,1.05,spring-z-.04,pane,.08)
    for i in range(n):
        m.tri(w.pt(s,spring,.08),edge(i,.525,rise,.08),edge(i+1,.525,rise,.08),pane)
        for r,h,t,d,color in [(.525,rise,.085,.08,iron),(.61,rise+.085,.23,.065,"bf6345")]:
            m.quad(edge(i,r,h,d), edge(i,r+t,h+t,d),
                   edge(i+1,r+t,h+t,d), edge(i+1,r,h,d), color)
    w.box(s,z-.09,1.34,.26,.105,stone,.085)
    w.panel(s,z+.87,1.09,.065,iron,.112)
    if m.detail:
        w.panel(s,spring-.05,1.13,.055,zinc,.115)
        for side in (-1,1):
            if round_head:
                w.box(s+.73*side,spring-.09,.28,.145,.145,stone,.06)
            for tie in (5.13,9.18):
                w.box(s+side*.61,tie,.14,.12,.14,coping,.06)
                w.box(s+side*.61,tie+.05,.19,.1,.044,iron,.135)


def frontage(w):
    L = w.length
    # Silver infill with two recesses between projecting cheeks.
    w.box(L/2,0,L-.82,.18,4.85,zinc,.07)
    for x in (2.96,4.78,10.52,13.05):
        width = 1.43 if x < 6 else 1.22
        lights(w,x,1.24,width,1.31,2,.19)
        lights(w,x,2.99,width,.81,2,.19,"405462")
    for x,width in ((1.07,.94),(8.68,1.74)):
        w.panel(x,.02,width,3.61,iron,.21)
        w.panel(x,.08,width-.13,2.56,glass("23464a"),.245)
        w.panel(x,2.91,width-.13,.63,glass("34505b"),.245)
        w.box(x,2.66,width+.08,.6,.24,zinc,.41)
        if w.model.detail:
            w.panel(x,.08,.045,2.56,zinc,.29)
            w.box(x-.09,.8,.045,.1,1.45,stone,.31)
    for x in (5.85,7.74,9.65):
        w.box(x,3.04,.085,.49,1.81,iron,.37)
    if w.model.detail:
        for x in (1.78,3.88,5.84,6.8,7.73,9.61,11.43,12.24):
            w.panel(x,0,.025,4.84,"859296",.18)
        w.box(.31,0,.105,.16,14.45,coping,.115)
    for x in (1.14,3.48,5.82,8.64,10.98,13.32):
        loft(w,x,6.28,False)
        loft(w,x,10.15,True)
    for x in (2.31,4.65,7.23,9.81,12.15):
        for j in range(3):
            w.box(x,13.04+j*.12,.32+j*.22+(.45 if x==7.23 else 0),
                  .18,.12,clay,.055)
    for z,h,d,color in ((13.4,.14,.23,"954331"),(13.54,.16,.32,clay),
                        (14.07,.21,.4,clay),(14.28,.13,.55,coping)):
        w.box(L/2,z,L-.08,d,h,color,d*.42)
    if w.model.detail:
        for i in range(69):
            w.box(.25+i*(L-.5)/68,13.7,.094,.28,.37,"b46149",.115)


def guard(w, z):
    n = ceil(w.length/1.65)
    for i in range(n+1):
        w.box(w.length*i/n,z,.065,.065,1.02,iron)
    for h in (.98,.49) if w.model.detail else (.98,):
        w.box(w.length/2,z+h,w.length,.07,.06,iron)


def build(m):
    m.prism(plan,0,14.41,clay,cap="897d71")
    frontage(m.wall(A,H))
    # Fourth floor terrace and fifth floor notch follow different lines.
    left, right = (-7.244,9.85),(7.206,11.03)
    fourth = [left,G,F,E,D,C,B,right]
    p,q,r,t = (3.27,10.71),(3.27,7.11),(-3.76,7.04),(-3.76,10.14)
    fifth = [left,G,F,E,D,C,B,right,p,q,r,t]
    m.prism(fourth,14.41,19.5,"dedbd0",cap="a79784")
    m.prism(fifth,19.5,23.4,"d1d1c9",cap="a39d92")
    for a,b,z,count in ((right,left,15.18,4),(right,p,20,1),(q,r,20,2),(t,left,20,1)):
        w=m.wall(a,b)
        for i in range(count):
            x=(i+.5)*w.length/count
            lights(w,x,z,w.length/count-.59,2.86,3)
            if m.detail:
                w.panel(x,z+2.08,w.length/count-.65,.065,zinc,.15)
    guard(m.wall((7,12.35),(-7,11.21)),14.41)
    guard(m.wall((3.24,10.56),(-3.73,9.99)),19.5)
    # Yard openings and central projection, keeping both party elevations blind.
    for a,b,count in ((G,F,2),(E,D,3),(C,B,2)):
        w=m.wall(a,b)
        for j,z in enumerate((1.12,6.07,10.1,15.23,20.08)):
            for i in range(count):
                x=(i+.5)*w.length/count
                width=w.length/count-.65
                lights(w,x,z,width,2.5 if j>2 else 2.21,2 if j>2 else 1)
                if m.detail and j<3:
                    w.box(x,z-.09,width+.2,.19,.1,stone,.07)
                    w.panel(x,z+1.1,width,.065,iron,.145)
    for a,b in ((F,E),(D,C)):
        w=m.wall(a,b)
        for z in (6.1,10.12,15.3,20.1):
            lights(w,w.length/2,z,.94,2,1)
    for a,b in zip(fifth,fifth[1:]+fifth[:1]):
        w=m.wall(a,b)
        w.box(w.length/2,23.4,w.length,.16,.28,zinc,-.09)
    # Registered stair mass with lower equipment platform occupying its south arm.
    core=[(-2.55,1.57),(-5,1.57),(-4.96,-.93),(-2.15,-.88),
          (-2.14,-3.65),(2.33,-3.58),(2.26,-.94),(3.1,-.92),
          (3.09,.73),(2.43,.77),(2.4,3.45),(-2.55,3.4)]
    m.prism(core,23.4,25.16,"918d83",cap="dad4c4")
    m.box(-.1,2.2,25.16,4.6,2.26,1.34,"cbc9bf",top="807c74")
    for i in range(4):
        for j in range(3):
            x,y=-1.59+i*1.08,-2.94+j*1.28
            m.box(x,y,25.16,.89,1.05,.68,metal("768185"),top="bec2bd")
            if m.detail:
                m.column(x,y,25.84,.34,.055,iron,10)
                m.column(x,y,25.895,.11,.045,zinc,8)
    for x,y in ((-6.31,-8.6),(5.91,-7.91),(-2.53,-12.28),(1.3,-12.28)):
        m.box(x,y,23.4,1.12,.85,.56,zinc,top=iron)
        if m.detail:
            for k in range(4):
                m.box(x,y-.435,23.5+k*.1,.92,.04,.045,iron)
    guard(m.wall((-6.94,-9.88),(-6.84,9.47)),23.4)
    guard(m.wall((6.86,10.63),(6.86,-10.1)),23.4)
