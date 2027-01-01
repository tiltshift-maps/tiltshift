"""Hatfield row, south end. Local X runs back from Hudson."""
from art import brick, glass, metal, room_window, standing_seam, window

PLACE = dict(name="510 Hudson Street (Employees Only)", group="building",
             at=[-74.00608579, 40.73344281], angle=-6.26,
             replace=[[0, 0, 2, 2]], view=[-4.8, 0, 7.2, 20.75, 62, 114], frame=350)

F, B, R = -8.031, 4.430, 9.344
S, N, J = -3.472, 3.018, -1.285
E, H = 11.65, 15.38
C = (F+B)/2
masonry = brick("a55743")
trim, stone, iron = "f5e9d1", "cfbda4", "273037"
slate = standing_seam("45505a")


def sash(m, w, s, z, h, width=1.04, lintel=True):
    w.panel(s, z-.07, width+.22, h+.14, "493d39", .026)
    w.panel(s, z, width+.12, h+.06, trim, .046)
    pane = room_window("496071", *w.pt(s, z+h*.4))
    if not lintel and w.a[0] < 0 and w.a[1] < 0:
        pane = window("496071")
    w.panel(s, z+.06, width, h-.06, pane, .068)
    w.panel(s, z+h*.51, width, .065, trim, .092)
    w.box(s, z-.12, width+.28, .21, .12, stone, .06)
    if lintel:
        w.box(s, z+h+.08, width+.31, .15, .24, stone, .036)
    if m.detail:
        for d in (-1, 1):
            w.panel(s+d*width/6, z+.06, .028, h-.06, trim, .089)
            w.panel(s, z+h*(.51+d*.23), width, .03, trim, .089)
            if lintel:
                w.box(s+d*(width/2+.034), z, .067, .075, h, trim, .065)
        if lintel:
            w.panel(s, z+h+.125, width+.13, .14, "b49b82", .12)
            w.panel(s, z+h+.15, width+.06, .09, stone, .14)


def shop(m, w):
    # The private entrance takes the southernmost strip.
    w.panel(5.83, .03, 1.12, 3.29, iron)
    w.panel(5.83, 2.62, .91, .54, glass("475560"), .06)
    for s, paint in ((1.29, window("92524b")), (4.03, glass("977359"))):
        w.panel(s, .61, 1.39, 2.5, iron, .05)
        w.panel(s, .7, 1.27, 2.32, paint, .08)
        w.panel(s, .19, .66, .25, "786d60")
        if m.detail:
            for i in range(1, 5):
                w.panel(s, .7+i*.464, 1.28, .036, iron, .11)
            for i in (-1, 1):
                w.panel(s+i*.21, .7, .038, 2.32, iron, .112)
            for i in range(4):
                w.panel(s, .2+i*.065, .66, .025, stone, .06)
    w.panel(2.66, .04, 1.42, 3.12, iron, .025)
    w.panel(2.66, 2.48, 1.22, .52, glass("52463e"), .052)
    for s in (2.33, 2.99):
        w.panel(s, .57, .54, 1.81, glass("594b43"), .063)
        if m.detail:
            for i in (1.13, 1.76):
                w.panel(s, i, .54, .04, iron, .09)
            w.box(s, .14, .51, .04, .31, "353837", .06)
            w.box(s+(.2 if s<2.66 else -.2), .94, .035, .08, .28, "cda660", .095)
    if m.detail:
        for z in (.24, 1.23):
            w.box(5.83, z, .77, .04, .8, "404247", .06)
            w.panel(5.83, z+.05, .67, .7, iron, .09)
        for s in (.24, 5.05):
            m.beam(w.pt(s, 2.12, .02), w.pt(s, 2.88, 1.23), .023, iron)
    cloth = "125455"
    a,b = .12,5.18
    m.quad(w.pt(a,2.86,1.32), w.pt(b,2.86,1.32),
           w.pt(b,3.69,.04), w.pt(a,3.69,.04), cloth)
    w.panel(2.65,2.61,b-a,.26,"0e4045",1.32)
    for s in (a,b):
        m.tri(w.pt(s,2.86,1.32),w.pt(s,3.69,.04),w.pt(s,2.86,.04),cloth)
    if m.detail:
        for i in range(16):
            s = a+(b-a)*(i+.5)/16
            m.quad(w.pt(s-.158,2.61,1.32), w.pt(s-.06,2.56,1.32),
                   w.pt(s+.06,2.56,1.32), w.pt(s+.158,2.61,1.32), "0e4045")


def dormer(m, y):
    x = F+1.32
    end = F+5.31
    lo, hi = y-.7, y+.7
    m.box((x+end)/2,y,12.35,end-x,1.4,1.96,trim)
    sash(m,m.wall((x,hi),(x,lo)),.7,12.62,1.42,.88,False)
    m.tri((x,hi,14.31),(x,lo,14.31),(x,y,14.77),stone)
    for sign in (-1,1):
        edge = y+sign*.81
        m.quad((x-.13,y,14.81),(end,y,14.81),(end,edge,14.31),(x-.13,edge,14.31),slate)
        m.beam((x-.13,y,14.81),(x-.13,edge,14.31),.066,trim,4)


def build(m):
    front = m.wall((F,N),(F,S))
    back = m.wall((B,S),(B,N))
    wing = m.wall((R,J),(R,N))
    ring = [(F,S),(B,S),(B,N),(F,N)]
    m.prism(ring,0,3.94,"efe4d3",cap=False)
    m.prism(ring,3.94,E,masonry,cap=False)
    m.prism([(B,J),(R,J),(R,N),(B,N)],0,8.9,brick("90513f"),cap="58595a")
    shop(m,front)
    for z,h,width,depth,color in [(3.8,.17,6.48,.23,stone),(3.97,.13,6.48,.34,trim),
                                  (11.19,.29,6.48,.23,trim),(11.48,.14,6.48,.45,stone),
                                  (11.62,.1,6.48,.62,trim),(11.72,.09,6.48,.64,iron)]:
        front.box(3.245,z,width,depth,h,color,.045)
    for z,h in ((4.83,2.15),(8.47,1.91)):
        for s in (1.1,3.14,5.31):
            sash(m,front,s,z,h)
        sash(m,back,1.08,z,h)
    for s in (3.23,5.39):
        sash(m,back,s,9.32,1.49)
    for s in (1.09,3.2):
        for z in (1.18,5.25):
            sash(m,wing,s,z,1.93)
    # Blind gable along the break in the row.
    for y in (S,N):
        m.tri((F,y,E),(B,y,E),(C,y,H),masonry)
    for x in (F,B):
        m.quad((x,S,E),(C,S,H),(C,N,H),(x,N,E),slate)
        if m.detail:
            m.beam((x,S,E),(C,S,H),.09,"79655b",4)
    m.box(C,-.227,H-.06,.21,N-S,.13,metal("616666"))
    for y in (-1.77,1.31):
        dormer(m,y)
    # Shallow rear shed and stepped stack.
    m.box(.71,.72,12.41,3.1,3.85,2.34,"6b706c",top="363f45")
    shed = m.wall((2.26,-1.205),(2.26,2.645))
    for s in (.98,2.87):
        sash(m,shed,s,13.13,1.21,.96,False)
    for z,w,d,h,col in [(14.85,.75,1.04,1.05,masonry),(15.9,.92,1.18,.16,stone),
                        (16.06,.85,1.11,.14,"71584a")]:
        m.box(C,-2.81,z,w,d,h,col)
    for x in (B+.07,R-.07):
        m.box(x,.866,8.9,.14,N-J,.32,"887868")
    for y in (J+.07,N-.07):
        m.box((R+B)/2,y,8.9,R-B-.28,.14,.32,"887868")
    m.box(7.36,.51,8.9,2.49,2.68,.23,"978d7c")
    m.box(7.36,.51,9.13,2.24,2.46,.08,glass("384956"))
    if m.detail:
        for x in (6.8,7.36,7.92):
            m.box(x,.51,9.21,.045,2.48,.044,iron)
