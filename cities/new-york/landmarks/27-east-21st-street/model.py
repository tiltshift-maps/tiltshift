"""27 East 21st Street. Local right follows the street toward Park Avenue."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="27 East 21st Street", at=[-73.98862988, 40.73970701],
             group="building", angle=-29.45, replace=[[0, 0, 2, 2]],
             view=[0, -6, 19, 19.65, 34, -7])

F, B = -13.429, 13.575
clay = brick("a58b79")
buff = brick("c1ab91")
stone = ashlar("ddc9ae")
trim = "ead7b9"
shadow = "796555"
sash = metal("453f3a")
zinc = metal("596063")
roof = "aaa39a"


def opening(m, wall, x, z, w, h, arch=False, frame=trim):
    pane = room_window("485966", *wall.pt(x, z))
    if arch:
        wall.arch(x, z-.07, w+.16, h+.15, frame, .055, 7)
        wall.arch(x, z, w, h, pane, .09, 7)
    else:
        wall.panel(x, z-.07, w+.14, h+.14, frame, .052)
        wall.panel(x, z, w, h, pane, .09)
    if m.detail:
        wall.panel(x, z+h*.48, w, .072, sash, .13)
        wall.box(x, z-.11, w+.15, .19, .105, frame, .09)


def facade(m):
    w = m.wall((0, F), (1, F))
    # Clad the two-story base and the pale upper arcade.
    w.panel(0, 0, 7.28, 8.35, stone, .025)
    w.panel(0, 24.85, 7.28, 7.85, buff, .025)
    for x in (-2.32, 0, 2.32):
        opening(m, w, x, .28, 1.82, 3.42, frame=sash)
        opening(m, w, x, 4.54, 1.55, 2.84, x == 0, shadow)
        if m.detail:
            w.panel(x, 2.79, 1.82, .14, sash, .155)
            w.panel(x, .28, .085, 3.42, sash, .155)
            w.box(x, .05, 1.91, .24, .24, shadow, .12)
        for j in range(7):
            z = 8.64 + j*3.30
            for dx in (-.5, .5):
                opening(m, w, x+dx, z, .845, 2.25 if j<5 else 2.39, j>=5)
            if j<5:
                w.box(x, z+2.27, 2, .19, .18, stone, .085)
            elif m.detail:
                for dx in (-.5, .5):
                    w.box(x+dx, z+2.35, .17, .18, .23, trim, .09)
        # Three raised attic fronts above the arched pairs
        w.box(x, 32.55, 1.89, 1.52, 1.45, stone, -.69)
        for dx in (-.39,.39):
            w.panel(x+dx, 32.85, .65, .84,
                    room_window("465760", *w.pt(x+dx, 32.85)), .11)
        w.box(x, 33.92, 2.05, 1.76, .19, zinc, -.69)
        if m.detail:
            w.box(x, 33.79, 1.98, .32, .13, shadow, .08)
    for x in (-3.46,-1.16,1.16,3.46):
        w.box(x, 0, .35, .37, 4.03, stone, .11)
        w.box(x, 8.12, .31, .38, 16.65, clay, .093)
        for z in (3.67,8.18,24.34):
            w.box(x, z, .48, .48, .22, stone, .135)
            if m.detail:
                w.box(x, z+.21, .57, .54, .105, trim, .15)
                w.box(x, z-.115, .405, .44, .12, shadow, .125)
        if m.detail:
            w.box(x, .05, .45, .46, .51, shadow, .12)
            w.panel(x, 8.6, .085, 15.49, "bba189", .31)
    for z,d,h,c in ((4,.31,.2,shadow),(7.74,.39,.26,shadow),(8,.57,.2,stone),
                    (24.68,.42,.26,stone),(28.06,.24,.14,stone),
                    (31.47,.39,.19,stone),(32.55,.4,.18,trim)):
        w.box(0, z, 7.29, d, h, c, d*.45)
    if m.detail:
        for i in range(31):
            w.box((i-15)*.23, 7.69, .12, .27, .24, trim, .27)
        for i in range(7):
            for x in (-3.29, 3.29, -1.16, 1.16):
                w.panel(x, 4.55+i*.46, .58, .036, shadow, .068)
        for i in (-1,0,1):
            w.box(i*.22, 7.33+abs(i)*.08, .2, .35, .41-abs(i)*.09, stone, .17)
    # Short shop hoods only. Keep the temporary dining enclosure off the map.
    for x in (-2.32,0,2.32):
        w.box(x, 3.12, 1.98, .82, .23, "543239", .44)
        w.box(x, 2.94, 1.98, .08, .2, "6a4040", .82)


def build(m):
    # Interpolate the west contact along the adjoining roof sections.
    outline = [(-3.65,F),(3.652,F),(3.647,B),(-3.614,B),
               (-3.668,4.774),(-1.727,4.774),(-1.725,-3.204),(-3.634,-3.204)]
    m.prism(outline, 0, 32.7, clay, roof)
    m.prism([(-3.649,-11.96),(3.652,-11.96),(3.65,.30),(-1.726,.30),
             (-1.725,-3.204),(-3.634,-3.204)], 32.7, 36, buff, "ccc6b9")
    # Recessed flashing above the attic caps.
    m.box(0,-12.285,32.7,7.28,.67,1.42,zinc,bottom=False)
    m.quad((-3.64,-12.62,34.12),(3.64,-12.62,34.12),
           (3.64,-11.96,36),(-3.64,-11.96,36),zinc)
    facade(m)
    rear = m.wall((0,B),(-1,B))
    court = m.wall((-1.727,4.774),(-1.725,-3.204))
    east = m.wall(outline[1],outline[2])
    for j in range(9):
        z = 1.3+j*3.48
        for x in (-2.7,-1.36,0,1.36,2.7):
            opening(m,rear,x,z,.9,2.09,frame=shadow)
        for x in (1.35,3,5.25,6.82):
            opening(m,court,x,z,.81,2.03,frame=shadow)
        if j>=5:
            for x in (4.6,6.25,11.8,17.45,19.1,24.4):
                opening(m,east,x,z+.43,.83,1.96,frame=shadow)
    for x in (-3.48,3.48):
        m.box(x,8.99,32.7,.21,9.17,.39,buff,bottom=False)
    m.box(0,B-.12,32.7,7.23,.22,.44,stone,bottom=False)
    # Long raised roof monitor, with faceted ends and a glazed ridge
    curb = [(-.10,-10.4),(3.55,-10.4),(3.55,-2.84),(-.21,-2.84),
            (-.29,-8.43),(-.10,-8.43)]
    m.prism(curb,36,37.19,zinc,"656565")
    for left,right in ((-.1,1.73),(1.73,3.55)):
        zl,zr = (37.2,38.7) if left<0 else (38.7,37.2)
        m.quad((left,-10.4,zl),(right,-10.4,zr),(right,-2.84,zr),
               (left,-2.84,zl),glass("52646b"))
    for y,d in ((-10.4,1),(-2.84,-1)):
        m.tri((1.73-1.83*d,y,37.19),(1.73+1.82*d,y,37.19),(1.73,y,38.7),zinc)
    if m.detail:
        for i in range(1,8):
            y = -10.4+i*.945
            for x in (-.1,3.55):
                m.beam((x,y,37.21),(1.73,y,38.64),.05,metal("989692"))
    for x,y,z in ((-.55,2.1,32.7),(1.45,2.1,32.7),(-2.17,-4.39,36)):
        m.box(x,y,z,1.43,1.72,.26,zinc,bottom=False)
        m.box(x,y,z+.26,1.28,1.57,1.04,metal("b5b5ac"),bottom=False)
        if m.detail:
            m.column(x,y,z+1.3,.46,.085,zinc,10)
    m.box(-2.45,10.24,32.7,.82,1.18,1.73,clay,bottom=False)
    m.box(-2.45,10.24,34.43,.99,1.34,.16,stone,bottom=False)
