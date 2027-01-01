"""Greene Street loft. X runs to the viewer's right, Y into the lot."""
from art import brick, glass, metal, room_window

PLACE = dict(name="62–64 Greene Street", at=[-74.00078994, 40.72293955],
             angle=-122.73, group="building", replace=[[0, 0, 3, 4]],
             view=[0, -13, 11.5, 19.92, 38, 115], frame=385, detail=52)

cream, ivory, shade = "dfc9a4", "f6e6c8", "ae926f"
iron = metal("e5d8c2")
sash = "673c36"
front = -14.435


def build(m):
    m.box(0, 0, 0, 14.925, 28.87, 22.86, brick("987461"),
          top="90665a", bottom=False)
    m.box(0, front-.025, 0, 14.92, .07, 22.86, cream)
    for x in (-7.34, 7.34):
        m.box(x, 0, 22.86, .24, 28.87, .44, shade, top=ivory)
    m.box(0, 14.31, 22.86, 14.42, .25, .44, shade, top=ivory)
    for z in (1, 6.4, 10.9, 15, 18.9):
        for x in (-5.7, -3.45, -1.15, 1.15, 3.45, 5.7):
            pane = room_window("45555d", x, 14.43, z)
            m.quad((x+.71, 14.48, z), (x-.71, 14.48, z),
                   (x-.71, 14.48, z+2.76), (x+.71, 14.48, z+2.76), pane)
            if m.detail:
                m.box(x, 14.52, z-.1, 1.66, .22, .12, shade)
                m.box(x, 14.51, z+1.34, 1.44, .07, .08, sash)

    def trim(x, z, w, h, d, paint, offset=0):
        if not m.detail and w < 3:
            y = front-offset-d
            m.quad((x-w/2,y,z), (x+w/2,y,z), (x+w/2,y,z+h), (x-w/2,y,z+h), paint)
        else:
            m.box(x, front-offset-d/2, z, w, d, h, paint)

    trim(0, 0, 14.91, .33, .28, "343130")
    # Outer doors, paired shop lights and a double entrance right of centre.
    bays = (-5.83, -3.39, -1.13, 1.13, 3.39, 5.83)
    for j, x in enumerate(bays):
        door = j in (0, 3, 5)
        sill = .63 if door else 1.04
        trim(x, sill, 1.75, 4.33-sill, .11, room_window("394549", x, front, sill))
        trim(x, sill, .115, 3.46-sill, .17, ivory)
        trim(x, 3.4, 1.83, .14, .18, ivory)
        if m.detail:
            for sign in (-1, 1):
                trim(x+sign*.91, .32, .09, 4.1, .16, ivory)
                trim(x+sign*.43, .4, .71, sill-.46, .15, shade)
                if door:
                    trim(x+sign*.13, .84, .044, .7, .09, metal("b08d56"), .18)
            if door:
                trim(x, .1, 1.95, .13, .64, "403b39")
                trim(x, .23, 1.93, .1, .45, "403b39")
            trim(x, sill-.08, 1.81, .08, .2, ivory)
    trim(1.13, 2.83, 1.82, .12, .2, ivory)
    for i, (low, high) in enumerate(((0, 4.72), (5.65, 9.78), (10.24, 14.24),
                                      (14.7, 18.18), (18.64, 21.97))):
        for x in (-7.16, -4.56, -2.26, 0, 2.26, 4.56, 7.16):
            if abs(x) > 4:
                trim(x, low, .56, high-low, .35, cream)
                if m.detail:
                    for u in (-.17, 0, .17):
                        trim(x+u, low+.58, .055, high-low-.94, .045, ivory, .35)
            else:
                m.column(x, front-.25, low+.22, .197, high-low-.49, ivory,
                         10 if m.detail else 6, upper=.158, cap=False)
            trim(x, low, .52, .27, .47, cream)
            trim(x, high-.28, .56, .28, .49, ivory)
            if m.detail:
                trim(x, low+.27, .49, .09, .44, ivory)
                trim(x, high-.35, .45, .07, .43, shade)
                for u in (-.17, .17):
                    trim(x+u, high-.22, .12, .16, .1, cream, .49)
        trim(0, high, 14.92, .3, .48, cream)
        trim(0, high+.3, 14.92, .16, .62, ivory)
        if i == 0:
            continue
        for j, x in enumerate(bays):
            z = low + (.54 if i == 1 else .27)
            spring = high-.59
            pane = room_window(("4a5d64", "394f5a", "56676a")[(i+j)%3], x, front, z)
            # Segmented arch and its raised archivolt share a shallow curve.
            n = 6 if m.detail else 2
            for k in range(n):
                a, b = 2*k/n-1, 2*(k+1)/n-1
                left, right = x+.86*a, x+.86*b
                za, zb = spring+.235*(1-a*a), spring+.235*(1-b*b)
                y = front-.103
                m.quad((left,y,z), (right,y,z), (right,y,zb), (left,y,za), pane)
                y -= .046
                m.quad((left,y,za), (right,y,zb), (right,y,zb+.1), (left,y,za+.1), sash)
            trim(x, z-.1, 1.89, .1, .24, ivory)
            if m.detail:
                for u in (-.89, .89):
                    trim(x+u, z, .08, spring-z+.08, .155, sash)
                trim(x, z, .045, spring-z+.24, .15, sash)
                trim(x, (z+spring)/2, 1.73, .078, .17, sash)
                trim(x, high-.34, .21, .31, .28, ivory)
                if i == 1:
                    trim(x, low+.07, 1.84, .3, .14, shade)
                    for u in range(-3, 4):
                        trim(x+u*.24, low+.1, .09 if abs(x)>5 else .21, .24, .17, ivory)
    trim(0, 5.18, 14.92, .47, .58, ivory)
    trim(0, 22.43, 14.92, .58, .62, shade)
    trim(0, 23.01, 14.92, .29, .92, ivory)
    if m.detail:
        for j in range(35):
            trim((j-17)*.42, 22.48, .19, .53, .33, cream, .56)
            trim((j-17)*.42, 5.13, .16, .23, .19, shade, .47)
    for k in range(12):
        a, b = (k-6)/6, (k-5)/6
        za, zb = 24.39-1.07*a*a, 24.39-1.07*b*b
        l, r = 2.4*a, 2.4*b
        y = front-.54
        m.quad((l,y,23.3),(r,y,23.3),(r,y,zb),(l,y,za),cream)
        m.quad((l,y,za),(r,y,zb),(r,y+.54,zb),(l,y+.54,za),ivory)
        m.quad((r,y+.54,23.3),(l,y+.54,23.3),(l,y+.54,za),(r,y+.54,zb),cream)
        m.quad((l,y-.04,za-.16),(r,y-.04,zb-.16),(r,y-.04,zb),(l,y-.04,za),ivory)
    escape(m)
    roof(m)


def escape(m):
    for i, (z, top) in enumerate(zip((5.7,10.29,14.75,18.69), (10.29,14.75,18.69,23.37))):
        m.box(-4.95, front-.94, z, 4.65, 1.27, .12, metal("968775"))
        m.box(-4.95, front-1.55, z+1, 4.65, .074, .075, iron)
        for j in range(21 if m.detail else 5):
            x = -7.23+j*(.228 if m.detail else 1.14)
            m.box(x, front-1.55, z+.12, .05, .06, .88, iron)
        side = (-1)**i
        for d in (.68, 1.33):
            m.beam((-4.95-1.98*side,front-d,z+.1),(-4.95+1.98*side,front-d,top),.09,iron,4)
        if m.detail:
            for j in range(1,15):
                m.box(-4.95+(j/15-.5)*3.96*side, front-1, z+(top-z)*j/15,
                      .28, .64, .06, iron)


def roof(m):
    for x in (-3, 3):
        for y in (2, 8.3):
            m.box(x,y,22.86,3.65,3.96,.32,shade)
            for s in (-1,1):
                m.quad((x,y-1.9*s,23.91),(x+1.74*s,y-1.9*s,23.18),
                       (x+1.74*s,y+1.9*s,23.18),(x,y+1.9*s,23.91),glass("56717a"))
                m.tri((x-1.74*s,y-1.9*s,23.18),(x+1.74*s,y-1.9*s,23.18),
                      (x,y-1.9*s,23.91),iron)
                if m.detail:
                    for j in range(-2,3):
                        m.beam((x,y+.94*j,23.92),(x+1.74*s,y+.94*j,23.19),.05,iron,4)
    m.box(-4.8,-3.7,22.86,3.5,3.8,2.12,brick("92614d"),top="594d49")
    m.box(-1.6,-3.7,22.86,2.55,2.3,.94,metal("847974"))
    x,y = 2.6,-3.7
    steel = metal("514744")
    for a in (-1,1):
        for b in (-1,1):
            m.box(x+a,y+b,22.86,.19,.19,1.65,steel)
    m.column(x,y,24.51,1.77,3.69,"a97953",16)
    m.column(x,y,28.2,1.94,.9,metal("bc9974"),16,upper=.12)
    if m.detail:
        for j in range(6):
            m.column(x,y,24.58+j*.68,1.81,.065,steel,16)
