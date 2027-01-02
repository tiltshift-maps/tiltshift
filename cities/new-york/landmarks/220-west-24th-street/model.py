"""The 24th Street half of the paired Chelsea apartments."""
from art import brick, glass, leaf, metal, pavers, room_window, warm

PLACE = dict(name="220 West 24th Street", at=[-73.99626654, 40.74500602],
             angle=-29, group="building", replace=[[0, 0, 2, 2]],
             view=[0, 9, 12, 19.91, 45, -158], frame=390, detail=56)

# Clockwise from the east end of the street frontage. Keep the two
# different wing depths, utility notches and the jogs in both courts.
PLAN = [(20.07,13.17),(20.07,4.56),(17,4.56),(17,2.8),(17.68,2.8),
        (17.68,-1.15),(18.14,-1.15),(18.14,-13.07),(1.88,-13.07),
        (1.87,-6.44),(2.58,-6.44),(2.58,-3.36),(-2.73,-3.36),
        (-2.73,-5.92),(-1.93,-5.92),(-1.93,-13.02),(-18.17,-13.02),
        (-18.18,2.69),(-17.24,2.69),(-17.24,4.56),(-20.02,4.56),
        (-20.02,13.03),(-4.37,13.03),(-4.37,7.01),(-2.27,7.01),
        (-2.27,3.16),(2.16,3.16),(2.16,6.99),(4.3,6.99),(4.3,13.16)]
BUFF = brick("cca079")
CREAM = brick("f2eee1")
IRON = metal("37343a")
TRIM = "e0b98c"


def sash(w, s, floor, width, fine, ac=False):
    z = 1.32 if not floor else 4.58 + (floor-1)*3.32
    pane = room_window("405363", *w.pt(s, z))
    if fine:
        w.panel(s, z-.07, width+.16, 2.15, "523f36", .05)
        w.panel(s, z+.96, width+.04, .08, IRON, .135)
        if width > 1.3:
            w.panel(s, z, .09, 2, IRON, .135)
        w.box(s, z-.12, width+.23, .23, .09, "938273", .09)
        if ac:
            w.box(s, z, .75, .46, .44, "bdb6a6", .27)
            w.panel(s, z+.07, .62, .3, "615f5c", .52)
    w.panel(s, z, width, 2, pane, .095)


def escape(m, w):
    s = w.length/2
    for floor in range(5):
        z = 4.04 + floor*3.32
        w.box(s, z, 4.4, .90, .105, IRON, .45)
        w.box(s, z+1, 4.4, .065, .068, IRON, .87)
        # Solid corners and returns stay in both meshes, including the top flight.
        intervals = 20 if m.detail else 6
        for j in range(1, intervals):
            w.panel(s-2.17+j*4.34/intervals, z+.09, .042 if m.detail else .07,
                    .93, IRON, .87)
        for end in (-1, 1):
            corner = s+end*2.17
            w.box(corner, z+.105, .06, .06, .895, IRON, .87)
            w.box(corner, z+1, .06, .838, .068, IRON, .419)
            if m.detail:
                m.beam(w.pt(s+end*2, z-.64), w.pt(s+end*2, z, .83), .045, IRON, 4)
        if floor:
            m.beam(w.pt(s-1.23, z-3.22, .56), w.pt(s+1.23, z, .56), .1, IRON, 4)
            if m.detail:
                for j in range(1, 14):
                    w.box(s-1.23+j*.176, z-3.32+j*.237, .21, .59, .05, IRON, .56)


def build(m):
    ring = PLAN[::-1]
    m.prism(ring, -.35, 3.92, CREAM, cap=False)
    m.prism(ring, 3.92, 21.21, BUFF, cap="a49e94")
    for i, a in enumerate(PLAN):
        w = m.wall(PLAN[(i+1) % len(PLAN)], a)
        s = w.length/2
        w.box(s, 21.21, w.length, .21, .69, BUFF, -.105, top="645c56")
        if i in (0, 20) or w.length < 2:
            continue
        if m.detail:
            w.box(s, 3.78, w.length, .16, .14, "fff8e9", .04)
        if i in (21, 29):
            # Paired single sashes alternate with wider joined lights.
            for j in range(4):
                c = s + (j-1.5)*3.69
                pair = j in (0, 3)
                for side in (-1, 1):
                    w.box(c+side*1.48, 3.92, .31, .27, 16.35, BUFF, .11)
                    if m.detail:
                        w.box(c+side*1.32, 3.92, .115, .35, 16.35, TRIM, .145)
                for f in range(6):
                    for dx in ((-.72, .72) if pair else (0,)):
                        sash(w, c+dx, f, .89 if pair else 1.63, m.detail,
                             f and (i+j*2+f+int(dx*2)) % 5 == 1)
                    if m.detail and 0 < f < 5:
                        z = 6.68+(f-1)*3.32
                        w.panel(c, z, 2.37, 1.06, "b28665")
                        for k in (-3,-2,-1,0,1,2,3):
                            w.box(c+k*.33, z+.06, .135, .12, .94, TRIM, .065)
                w.panel(c, .13, 1.04, .41, IRON)
                if m.detail:
                    w.box(c+1.45, 2.49, .2, .23, .61, IRON, .11)
                    w.panel(c+1.45, 2.58, .12, .42, warm("ffe6b5"), .25)
            continue
        if i in (22, 28, 8, 14):
            escape(m, w)
        if i in (7, 15):
            bays = [1.25, 3.2, 5.72, 7.36, 9.9, 11.55, 14.8]
        elif i in (6, 16):
            bays = [1.4, 3.52, s+.2, w.length-3.6, w.length-1.38]
        elif i in (11, 25):
            bays = [s-1, s+1]
        elif i in (8, 14, 22, 28):
            bays = [s-1.87, s, s+1.87]
        else:
            bays = [s]
        for f in range(6):
            if i in (11,25) and not f:
                w.panel(s, .03, 2.52, 3.03, IRON)
                for dx in (-.54, .54):
                    w.panel(s+dx, .18, .97, 2.65, glass("50625e"), .11)
                    if m.detail:
                        w.box(s+dx*.32, 1, .055, .12, .72, "cda874", .17)
                m.light(*w.pt(s, 2.8, .42), 4, "ffce93")
                continue
            for b in bays:
                sash(w, b, f, 1.52 if i in (23, 27) else .96, m.detail)
        if m.detail and i in (23, 25, 27):
            for k in range(int(w.length/.31)):
                w.box(.2+k*.31, 20.03, .14, .15, 1.45, TRIM, .04)

    m.box(0, 8.04, -.06, 3.78, 9.75, .12, pavers("c6bdb0"))
    for side in (-1, 1):
        m.box(side*2.94, 9.94, -.15, 1.87, 5.46, .46, "95867a")
        for j in range(5):
            m.column(side*2.94, 7.97+j*.98, .31, .78, .78+.13*(j%3), leaf("628453"), 7, .49)

    # Four surveyed headhouses with inward returns on the rear pair.
    for x, y, width, depth, top, arm in [
        (-12.52,3.65,5.24,2.16,24.6,0), (12.14,3.64,5.36,2.42,24.7,0),
        (-12.82,-3.72,5.74,2.32,24.6,1), (12.4,-3.78,5.86,2.3,24.9,-1)]:
        if arm:
            outline = [(x+arm*u, y+v) for u,v in [
                (-width/2,-depth/2),(width/2,-depth/2),(width/2,.98),
                (5.18,.98),(5.18,3.1),(2.76,3.1),(2.76,depth/2),(-width/2,depth/2)]]
            m.prism(outline[::arm], 21.21, top, "958272", cap="d2cbbc")
        else:
            m.box(x, y, 21.21, width, depth, top-21.21, "968476", top="d2cbbc", bottom=False)
        m.box(x, y, top, 2.29, 1.45, .09, IRON)
        m.box(x, y, top+.09, 1.99, 1.18, .08, glass("738480"))
        for dx in (-.54, 0, .54):
            m.box(x+dx, y, top+.17, .065, 1.19, .045, IRON)
    for x,y in [(-16,10),(-9,9),(-11,-10),(-5,-8),(8,11),(16,8),(14,-9),(4,-8)]:
        m.column(x, y, 21.21, .21, 1.19, IRON, 8)
        if m.detail:
            m.column(x, y, 22.4, .34, .22, metal("867b6f"), 8)
