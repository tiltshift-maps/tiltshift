"""Brotherhood Synagogue. The positive Y gable looks out on Gramercy Park."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Brotherhood Synagogue", at=[-73.9853838, 40.73705513],
             group="building", angle=-29.35913, replace=[[0, 0, 2, 2]],
             view=[0, 4, 8, 19.87, 61, -178], detail=52)

X, Y = 10.0695, 14.356
stone = ashlar("dcb994")
trim = "edcfaa"
umber = "997456"
shadow = "584336"
sash = "f3dfbd"
iron = metal("39383a")
clay = brick("b37960")
slate = "4c505a"


def bow(m, wall, s, z, width, rise, band, depth, color, count=12):
    # A shallow segment, with a visible soffit under the projecting moulding.
    n = count if m.detail else 6
    def point(i, h=0, d=depth):
        t = 2*i/n - 1
        return wall.pt(s + width*t/2, z + rise*(1-t*t) + h, d)
    for i in range(n):
        a, b = point(i), point(i+1)
        m.quad(a, b, point(i+1, band), point(i, band), color)
        if m.detail:
            m.quad(point(i, 0, 0), point(i+1, 0, 0), b, a, umber)
            m.quad(point(i, band), point(i+1, band),
                   point(i+1, band, 0), point(i, band, 0), color)


def opening(m, w, s, sill, width, h, pair=False, tall=True):
    spring = sill+h
    rise = (.4 if pair else .22) if tall else 0
    pane = room_window("465662", *w.pt(s, sill))
    w.panel(s, sill-.08, width+.36, h+.12, shadow, .042)
    w.panel(s, sill, width, h, pane, .078)
    if tall:
        n = 8 if m.detail else 4
        for i in range(n):
            def edge(j, high):
                t = j*2/n-1
                return w.pt(s+width*t/2, spring+high*rise*(1-t*t), .078)
            m.quad(edge(i, 0), edge(i+1, 0), edge(i+1, 1), edge(i, 1), pane)
        bow(m, w, s, spring, width+.34, rise, .2, .15, trim, 8)
    w.box(s, sill-.16, width+.56, .31, .15, trim, .075)
    for sign in (-1, 1):
        w.panel(s+sign*(width/2+.055), sill, .11, h, trim, .117)
    if pair:
        w.box(s, sill, .175, .17, h+rise, trim, .09)
    if tall:
        w.panel(s, sill+h*.235, width, .34, "b9b7a5", .098)
    if m.detail:
        bars = 8 if pair else 4
        for j in range(1, bars):
            t = 2*j/bars-1
            if pair and t == 0:
                continue
            w.panel(s+t*width/2, sill, .038, h+rise*(1-t*t), sash, .127)
        rows = 10 if tall else 4
        for j in range(1, rows):
            w.panel(s, sill+h*j/rows, width, .075 if j%3 == 0 else .038, sash, .134)


def entrance(m, w):
    w.panel(X, .48, 3.88, 4.71, shadow)
    w.panel(X, .55, 3.38, 4.31, "976844", .07)
    for side in (-1, 1):
        s = X+side*1.87
        w.box(s, .5, .4, .36, 4.6, trim, .18)
        w.panel(X+side*.67, 1.31, .24, 2.18, glass("302d2b"), .11)
        if m.detail:
            for dx in (.3, 1.08, 1.46):
                w.panel(X+side*dx, .73, .18, 2.89, "ad825b", .1)
            for j in range(4):
                w.box(s, 3.98+j*.25, .27+j*.04, .4+j*.19, .25, stone, .36)
            w.box(X+side*.18, 1.47, .065, .13, .55, iron, .16)
    w.box(X, 3.76, 3.48, .2, .13, umber, .1)
    w.box(X, 4.94, 4.65, 1.12, .23, stone, .55)
    w.box(X, 5.17, 4.92, 1.25, .12, trim, .59)
    for i in range(12):
        def tympanum(j):
            t = j/6-1
            return w.pt(X+2.365*t, 5.29+.67*(1-t*t), 1.03)
        m.tri(w.pt(X,5.29,1.03), tympanum(i+1), tympanum(i), stone)
    bow(m, w, X, 5.29, 4.73, .67, .18, 1.21, trim)
    bow(m, w, X, 5.47, 4.73, .67, .065, 1.24, slate)
    for j in range(4):
        w.box(X, j*.145, 6.4-.22*j, 2.1-.4*j, .145, "c7b29e", 1.05-.2*j)
    for sign in (-1, 1):
        x = sign*2.94
        m.beam((x,Y+.4,1.44),(x,Y+2.04,.94),.045,iron)
        for y,z in ((.4,1.44),(2.04,.94)):
            m.beam((x,Y+y,0),(x,Y+y,z),.04,iron)
    # Two fence runs, separated by the forecourt gate.
    for sign in (-1, 1):
        s = X+sign*6.19
        w.box(s, 0, 7.58, .26, .18, umber, 3.38)
        for z in (.34, 1.47):
            w.box(s, z, 7.58, .07, .065, iron, 3.38)
        n = 32 if m.detail else 12
        for j in range(n+1):
            post = j%(n//4) == 0
            w.box(s+7.58*(j/n-.5), .18, .1 if post else .044, .07,
                  1.62 if post else 1.47, iron, 3.38)


def roof(m):
    def height(x):
        return 18 - abs(x)*4.5/X
    for side in (-1, 1):
        a,b = sorted((0,side*(X+.44)))
        def plane(x1,x2,y1,y2,lift,color):
            m.quad((x1,y1,height(x1)+lift),(x2,y1,height(x2)+lift),
                   (x2,y2,height(x2)+lift),(x1,y2,height(x1)+lift),color)
        plane(a,b,-Y-.45,Y+.63,0,slate)
        for end in (-1,1):
            y = Y+.63 if end>0 else -Y-.45
            u,v = (b,a) if end>0 else (a,b)
            for low, high, col in ((-.5,-.29,umber),(-.29,-.1,trim),(-.1,0,iron)):
                m.quad((u,y,height(u)+low),(v,y,height(v)+low),
                       (v,y,height(v)+high),(u,y,height(u)+high),col)
            plane(a,b,min(y,end*Y),max(y,end*Y),-.5,stone)
        x = side*(X+.22)
        m.box(x,0,12.8,.44,2*Y+.9,.51,stone)
        m.box(x,0,13.16,.6,2*Y+1,.14,trim)
        for y in (11.8,3.15,.65,-2.1,-7.35):
            x = side*1.85
            for width,lift,col in ((1.06,.07,metal("797878")),(.8,.11,glass("323b47"))):
                plane(x-width/2,x+width/2,y-width*.66,y+width*.66,lift,col)
        for y in (-7.8,5.4):
            x = side*8.92
            m.box(x,y,13.55,.76,.84,1.85,brick("845243"))
            m.box(x,y,15.4,.87,.94,.15,"bda896")
            if m.detail:
                m.column(x,y,15.55,.17,.36,iron,8)
                m.column(x,y,15.91,.24,.09,slate,8)
        for y in (8,-3.7):
            m.box(side*6.6,y,14.65,.64,.73,.76,"928a80")
    m.box(5.35,10.25,15.18,1.22,1.25,.84,"935f4c")
    m.box(5.35,10.25,16.02,1.32,1.36,.11,"be8873")


def build(m):
    front = m.wall((X,Y),(-X,Y))
    rear = m.wall((-X,-Y),(X,-Y))
    west = m.wall((-X,Y),(-X,-Y))
    east = m.wall((X,-Y),(X,Y))
    for w in (front,rear,west,east):
        finish = stone if w is front else clay
        w.panel(w.length/2,0,w.length,13.5,finish,0)
        w.box(w.length/2,0,w.length,.18,.47,umber,.045)
        if w in (front,rear):
            m.tri(w.pt(0,13.5), w.pt(w.length,13.5), w.pt(X,18), finish)
        if w is front:
            continue
        w.box(w.length/2,3.76,w.length,.26,.23,trim,.065)
        w.box(w.length/2,12.61,w.length,.27,.2,umber,.085)
        if w is rear:
            bays = [X+d for d in (-7,-3.5,0,3.5,7)]
        else:
            bays = [Y+(i-2.5)*4.69 for i in range(6)]
            w.panel(2.35 if w is west else 2*Y-2.35,.47,4.7,12.31,stone,.024)
        for i,s in enumerate(bays):
            opening(m,w,s,4.88,1.64,6.49)
            if w is west and i==1:
                w.panel(s,.16,2.1,3.18,shadow,.07)
                w.panel(s,1,1.68,1.97,glass("53606a"),.12)
                w.box(s,3.35,2.4,.88,.13,trim,.38)
            else:
                opening(m,w,s,.77,1.62,2.54,tall=False)
    for s in (2.49,2*X-2.49):
        front.panel(s,.48,4.98,12.34,stone,.025)
        front.panel(s,.69,1.99,2.76,umber,.055)
        front.panel(s,.69,1.86,2.66,ashlar("ceaa84"),.09)
        for z,h,d,col in ((3.65,.32,.28,stone),(3.97,.12,.38,trim),
                          (12.05,.47,.31,stone),(12.52,.34,.74,umber),
                          (12.86,.21,1.05,trim),(13.07,.09,1.1,slate)):
            front.box(s,z,5.06+d*.48,d,h,col,d*.5)
        opening(m,front,s,4.97,1.69,6.37)
    bow(m,front,X,13.09,10.65,1.88,.7,.17,trim,20)
    opening(m,front,X,6.69,3.08,6.11,True)
    entrance(m,front)
    roof(m)
