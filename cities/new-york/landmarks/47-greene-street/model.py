"""Greene Street. Local X goes toward Broome, Y toward Wooster."""
from art import brick, glass, metal, room_window

PLACE = dict(name="47–49 Greene Street", at=[-74.00200203, 40.72225913],
             group="building", angle=56.895923, replace=[[0, 0, 2, 2]],
             view=[0, -13, 13, 19.85, 46, -79], frame=340)

F = -15.532
iron = metal("302c30")
sash = "203435"
cream = "ead1ac"
sand = "c29d78"
red = brick("b35740")
bay = (-5.75, -3.45, -1.15, 1.15, 3.45, 5.75)


def front(m, x, z, w, h, depth, color):
    assert min(w, h, depth) > 0
    m.box(x, F-depth/2+.01, z, w, depth+.02, h, color)


def windows(m):
    wall = m.wall((0, F), (7, F))
    rear = m.wall((0, 9.52), (-7, 9.52))
    for row, (z, h) in enumerate(((5.52, 3.12), (10.05, 2.78), (14.12, 2.51),
                                  (17.92, 2.24), (21.40, 1.93))):
        front(m, 0, z-.17, 14.64, .17, .23, cream)
        if m.detail:
            front(m, 0, z-.24, 14.58, .07, .16, sand)
        for i, x in enumerate(bay):
            pane = room_window(("55707a", "425965", "63808a")[(row+i*2)%3], x, F, z)
            wall.panel(x, z, 1.42, h, sash, .035)
            wall.panel(x, z+.06, 1.24, h-.15, pane, .067)
            wall.panel(x, z+h*.49, 1.28, .085, sash, .10)
            front(m, x, z+h, 1.63, .23, .15, sand)
            if m.detail:
                front(m, x, z+h+.23, 1.83, .10, .31, cream)
                front(m, x, z+h+.16, 1.72, .07, .23, "dfbe96")
                wall.panel(x, z+.06, .036, h-.15, sash, .11)
                for sign in (-1, 1):
                    front(m, x+sign*.71, z, .075, h, .14, "74382e")
            rz = z+.38
            rear.panel(x, rz, 1.53, h-.21, "483a35")
            rear.panel(x, rz+.11, 1.31, h-.42,
                       room_window("526872", -x, 9.52, rz), .07)
            if m.detail:
                rear.panel(x, rz+h*.38, 1.35, .08, sash, .105)
                rear.box(x, rz-.12, 1.71, .24, .12, sand, .09)
    for side in (-1, 1):
        if m.detail:
            for k in range(46):
                w = .43 if k%2 == 0 else .31
                front(m, side*(7.33-w/2), 5.53+.40*k, w, .37, .17, cream)
        else:
            front(m, side*7.15, 5.52, .36, 18.42, .15, cream)


def shop(m):
    wall = m.wall((0, F), (7, F))
    wall.panel(0, 0, 14.66, 4.82, iron, .025)
    for i, x in enumerate(bay):
        pane = room_window("685d50", x, F, 2.2)
        wall.panel(x, 3.57, 1.83, .88, pane, .06)
        if i in (2, 3):
            wall.panel(x, .91, 1.82, 2.60, pane, .06)
            front(m, x, .73, 1.90, .15, .28, "494446")
        else:
            for side in (-1, 1):
                u = x+.45*side
                wall.panel(u, .90, .73, 2.39, pane, .06)
                if m.detail:
                    wall.panel(u, .25, .70, .46, "484344", .06)
                    front(m, x+.105*side, .93, .04, .41, .125, "b19a78")
            front(m, x, 3.39, 1.89, .11, .18, iron)
        if i in (1, 4):
            front(m, x, 0, 2.14, .17, .95, "534e4b")
            m.wire((x,F,6.1), (x,F-1.63,5.51), .032, iron)
            m.box(x,F-.84,4.3,.055,1.62,1.24,iron)
    for i in range(7):
        x = (i-3)*2.3
        if i in (1,5):
            m.column(x,F-.12,.32,.235,3.95,iron,16 if m.detail else 8,upper=.19)
        else:
            front(m, x, .32, .44, 3.95, .37, iron)
            if m.detail:
                front(m, x, .54, .27, 3.49, .408, "474044")
        front(m, x, 0, .65, .32, .54, iron)
        front(m, x, 4.27, .62, .31, .48, iron)
        if m.detail:
            for z, w in ((.32,.56),(4.18,.51),(4.49,.69)):
                front(m,x,z,w,.085,.53,"544d4e")
    front(m, 0, 4.58, 14.63, .52, .38, iron)
    front(m, 0, 5.10, 14.65, .25, .54, "443d3b")


def escape(m):
    y = F-1.37
    levels = [5.57,10.1,14.17,17.97,21.45,25.90]
    for i,z in enumerate(levels):
        m.box(0,F-.72,z-.10,4.42,1.39,.10,iron)
        m.wire((-2.2,y,z+1), (2.2,y,z+1), .037, iron)
        n = 26 if m.detail else 8
        for j in range(n+1):
            x = 4.4*(j/n-.5)
            m.wire((x,y,z), (x,y,z+1), .018, iron)
        for x in (-2.2,2.2):
            m.wire((x,y,z+1), (x,F,z+1), .033, iron)
            m.wire((x,F,z), (x,F,z+1), .03, iron)
            m.wire((x,F,z-.74), (x,y,z-.06), .04, iron)
        if i == 5:
            break
        rise = levels[i+1]-z
        for v in (y+.11,y+.87):
            m.beam((1.17,v,z),(-1.17,v,z+rise),.068,iron,4)
            m.wire((1.17,v,z+.89),(-1.17,v,z+rise+.89),.032,iron)
        for j in range(16 if m.detail else 8):
            f = (j+.5)/(16 if m.detail else 8)
            x, h = 1.17-2.34*f,z+rise*f
            m.box(x,y+.49,h-.04,.19 if m.detail else .31,.81,.08,iron)
            if j%2 == 0:
                m.wire((x,y+.11,h),(x,y+.11,h+.89),.021,iron)


def roof(m):
    brown = metal("473536")
    front(m,0,23.95,14.65,1.25,.36,brown)
    front(m,0,25.2,14.68,.45,.86,brown)
    front(m,0,25.65,14.69,.25,1.03,"574144")
    for i in range(7):
        x = (i-3)*2.32
        front(m,x,23.86,.42,1.49,.61,brown)
        if m.detail:
            front(m,x,24.88,.49,.39,.93,"584142")
            if i < 6:
                front(m,x+1.16,24.24,1.67,.56,.42,"604848")
                for j in range(4):
                    front(m,x+.45+j*.47,25.02,.18,.24,.81,"382a2c")
    for x in (-7.21,7.21):
        m.box(x,-2.94,24.82,.23,24.88,.79,"997263",top="d8c9b9")
    m.box(0,9.36,24.82,14.15,.26,.59,"ab8772")
    m.box(0,-11.87,24.82,13.91,6.89,.11,"cebeab")
    # Penthouse and mechanical strips around the terrace.
    m.box(-.91,1.4,24.82,6.36,13.7,3.12,"535355",top="645e60")
    m.box(-4.99,-4.55,24.82,3.46,5.74,3.58,"968982",top="d3c9b9")
    face = m.wall((0,-5.45),(3,-5.45))
    for x in (-2.43,-1.18,.07,1.32):
        face.panel(x,25.01,1.10,2.54,room_window("435a66",x,-5.45,25.01))
    m.box(4.91,2.27,24.82,2.41,13.2,1.18,"bbb4a8",top="e0d9c8")
    for j in range(5):
        y = 2.1+j*1.36
        m.box(4.91,y,26,1.42,1.21,.74,"827e77",top="c1bdb6")
        if m.detail:
            m.column(4.91,y,26.74,.45,.08,"49494a",12)
    m.box(.63,-7.49,24.93,3.58,3.52,.39,"736c63")
    ring = [(-1.16,-9.25),(2.42,-9.25),(2.42,-5.73),(-1.16,-5.73)]
    for a,b in zip(ring,ring[1:]+ring[:1]):
        apex = (.63,-7.49,26.96)
        m.tri((*a,25.32),(*b,25.32),apex,glass("698589"))
        m.wire((*a,25.32),apex,.052,iron)
    if m.detail:
        for j in range(3):
            m.box(-5.1,-5.95+j*1.48,28.4,1.48,1.06,.36,"aca79d")
            m.column(-5.1,-5.95+j*1.48,28.76,.36,.07,"5c5954",10)
    else:
        m.box(-5.1,-4.47,28.4,1.48,4.02,.43,"aca79d")


def build(m):
    m.prism([(-7.352,F),(7.345,F),(7.351,9.52),(-7.346,9.52)],
            0,24.82,red,cap="b6aca1")
    m.prism([(-7.346,9.52),(7.351,9.52),(7.352,14.93),(-7.345,14.96)],
            0,6.3,red,cap="c4bcb0")
    windows(m)
    shop(m)
    escape(m)
    roof(m)
