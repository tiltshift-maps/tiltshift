"""Darling Building. Local +X runs down the lot towards Fifth Avenue."""
from art import ashlar, brick, glass, metal, room_window

# CityGML party lines and oblique Broadway edge, Fifth on the BUILDING line.
# North return stops at the Cross Chambers seam.
PLAN = [(-16.776, -5.187), (17.338, -5.16), (17.351, -5.579), (18.881, -5.579),
        (18.8815, 3.225), (16.95, 3.225), (16.95, 3.53), (-19.914, 3.53)]

PLACE = dict(name="Darling Building · 208 Fifth Avenue", group="building",
             at=[-73.98876214, 40.74328492], angle=-28.2544,
             view=[0, -.4, 11, 19.29, 50, -59], replace=[[0, 0, 3, 3]])

buff = ashlar("ccb08c")
trim = "ebd7b6"
base = ashlar("d2cfc2")
iron = metal("28454a")
edge = metal("466467")
shadow = "202e33"


def frontage(m, w, fifth):
    L = w.length
    c = L/2
    # Limestone base with a deep, framed shop and transom lights.
    w.panel(c, 0, L, 9.14, base)
    w.panel(c, 9.14, L, 19.1, buff)
    width = L-1.75
    shop = metal("315558" if fifth else "34383b")
    w.box(c, .08, width, .14, 4.36, shop, .08)
    for j in range(3):
        s = c+(j-1)*width/3
        door = j == (2 if fifth else 1)
        pane = width/3-.23
        w.panel(s, .18 if door else .53, pane, 2.55 if door else 2.2,
                glass("6b8890"), .18)
        w.panel(s, 2.93, pane, .82, glass("32484e"), .18)
        if door:
            w.box(s, .16, .09, .13, 2.65, edge, .21)
            if m.detail:
                for side in (-1, 1):
                    w.box(s+side*.15, 1, .045, .09, .58, "ccb084", .27)
        if m.detail:
            w.box(s, 2.76, pane+.12, .15, .12, edge, .2)
            w.box(s, 4.63, pane-.18, .09, .36, "b1ada1", .06)
    w.box(c, 3.8, width+.12, .44 if fifth else .86, .28, shop, .27)
    for side in (-1, 1):
        x = c+side*(width/2+.16)
        w.box(x, 0, .31, .27, 8.68, "e5ddce", .14)
        w.box(x, 0, .41, .38, .84, "807e76", .18)
        w.box(c+side*(L/2-.62), 9.28, 1.16, .22, 14.54, buff, .13)
        if m.detail:
            for i in range(19):
                z = 9.6+.74*i
                w.box(c+side*(L/2-.62), z, 1.18, .32, .16, trim, .16)
                w.panel(c+side*(L/2-.62), z+.23, .76, .35, "b39879", .255)
    # The four loft rows share one iron frame. Smaller punched openings in attic.
    w.box(c, 9.18, L-2.32, .16, 13.91, iron, .095)
    for row, (z, h) in enumerate([(5.25, 3), (9.42, 2.52), (13.07, 2.5),
                                   (16.72, 2.5), (20.37, 2.48), (24.86, 2.04)]):
        attic = row == 5
        pitch = (width if not row else L-2.56)/3
        span = pitch-(.68 if attic else .26)
        frame = shadow if attic else iron
        for j in range(3):
            s = c+(j-1)*pitch
            tint = room_window(("82999f","627f89","91a5ab")[(row+j*2)%3], *w.pt(s,z+h/2))
            w.panel(s, z-.09, span+.18, h+.18, frame, .19)
            w.panel(s, z, span, h, tint, .22)
            w.panel(s, z+h*(.66 if row == 1 else .51), span, .085, frame, .25)
            if m.detail:
                for side in (-1,1):
                    w.box(s+side*(span/2+.047), z-.08, .09, .15, h+.16, frame, .24)
                w.box(s, z-.14, span+.25, .23, .13, trim if attic else edge, .24)
                if 1 <= row < 4:
                    w.panel(s, z+h+.27, span, .58, edge, .205)
                    w.panel(s, z+h+.36, span-.18, .4, iron, .23)
                    if row >= 2 and j == 1:
                        w.box(s, z-.43, .86, .44, .38, shadow, .33)
                        for k in range(3):
                            w.panel(s, z-.36+k*.093, .78, .03, "798181", .57)
        if attic:
            for j in (-1.5,-.5,.5,1.5):
                w.box(c+j*pitch, 24.5, .4, .26, 2.78, trim, .13)
                w.panel(c+j*pitch, 24.72, .23, 2.36, "b69a79", .28)
    for z, h, depth, color in [(8.49,.25,.29,base),(8.85,.4,.44,trim),
                               (23.1,.4,.35,trim),(24.21,.27,.45,trim),
                               (27.28,.25,.34,trim),(27.53,1.46,.49,iron),
                               (28.99,.28,1.04,shadow),(29.27,.41,1.23,iron),
                               (29.68,.28,1.32,edge)]:
        # Embed each back in the wall. Above the deck the cap returns to
        # the facade line. Consecutive courses meet only at their edges.
        inset = .065 if z < 29.27 else 0
        w.box(c, z, L, depth+inset, h, color, (depth-inset)/2)
    for j in range(11):
        s = .39+j*(L-.78)/10
        w.box(s, 28.24, .31, .94, .74, iron, .5)
        if m.detail:
            w.box(s, 28.71, .42, 1.02, .24, edge, .55)
            w.box(s, 28.13, .23, .62, .22, edge, .42)
    if m.detail:
        for j in range(31):
            s = (j+.5)*L/31
            w.box(s, 27.76, .16, .22, .22, edge, .55)
            w.panel(s, 8.94, .16, .17, "b49b7e", .46)


def build(m):
    m.prism(PLAN, 0, 29.3, brick("b4957c"), cap="dbd9cb")
    frontage(m, m.wall(PLAN[3], PLAN[4]), True)
    frontage(m, m.wall(PLAN[7], PLAN[0]), False)
    for y, end in [(-5.035, -16.78), (3.41, -19.78)]:
        m.box((16.78+end)/2, y, 29.3, 16.78-end, .2, .58, "93867b", top="c6bbaa")
    # CityGML high plane, then smaller plant and two glazed monitors.
    m.box(-4.85, 1.995, 29.3, 4.04, 3.04, 3.3, brick("897263"), top="69655f")
    m.box(1.64, -3.11, 29.3, 6.28, 2.35, 2.13, "999791", top="726f68")
    for x,y,w,d in [(-12.86,.84,3.55,2.18),(8.54,.52,3.88,2.75)]:
        m.box(x,y,29.3,w,d,.42,"897f75",top=glass("93a9ac"))
        for j in range(5):
            m.box(x+w*(j/4-.5),y,29.72,.085,d,.12,"c2bfb4")
    for i in range(3):
        x = -1.76+1.37*i
        m.box(x,1.44,29.3,1.17,1.42,.85,"b4b5ae")
        m.column(x,1.44,30.15,.43,.1,shadow,10)
    # Timber tank raised above the east end on a braced steel stand.
    for x in (12.6,14.8):
        for y in (-2.0,.2):
            m.box(x,y,29.3,.19,.19,2.8,iron)
        if m.detail:
            for a,b in [(-2.0,.2),(.2,-2.0)]:
                m.beam((x,a,29.4),(x,b,32),.065,iron)
    m.box(13.7,-.9,32,3.15,3.15,.22,iron)
    m.column(13.7,-.9,32.22,1.64,3.15,"91725a",20)
    for z in (32.38,33.17,34.36,35.21):
        m.column(13.7,-.9,z,1.68,.092,shadow,20)
    m.column(13.7,-.9,35.37,1.8,.74,metal("716b61"),20,upper=.09)
