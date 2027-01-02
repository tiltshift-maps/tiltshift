"""Fernbach's narrow loft on Greene. Local -Y faces the street."""
from math import pi, cos, sin
from art import brick, glass, metal, room_window

PLACE = dict(name="113 Greene Street", at=[-73.99979179, 40.72486485],
             angle=57.738305, group="building", replace=[[0, 0, 2, 2]],
             view=[-.99, -11, 11.5, 20.68, 37, -77], frame=340)

PLAN = [(-3.5419, -15.2532), (2.2919, -15.2532), (2.2935, -7.2869),
        (2.2954, 3.0286), (5.1306, 3.0286), (5.1325, 12.6319),
        (-3.5365, 12.632), (-3.537, 9.7182), (-3.541, -10.6836)]
IRON = metal("292e34")
EDGE = metal("505156")
RED = brick("b55d45")
TERRA = "ce7957"
STONE = "dfb788"
SHADE = "773c32"
FRONT = -15.2532
CX = -.625


def build(m):
    m.prism(PLAN, 0, 24.33, brick("96604c"), cap="bba994")

    # Distances out from the street wall. The brick field sits behind
    # the projecting ironwork and the separate stone string courses.
    def face(x, z, width, height, paint, out, back=-.02):
        m.box(CX+x, FRONT-(out+back)/2, z, width, out-back, height, paint)

    face(0, 5.9, 5.83, 18.41, RED, .055)
    # Store transoms, residential door at left, glazed shop entry and display.
    face(0, 0, 5.82, 5.84, IRON, .08)
    for i, x in enumerate((-1.8, 0, 1.8)):
        face(x, .3, 1.57, 3.1, glass(("384448", "48636a", "627481")[i]), .13, .05)
        face(x, 3.62, 1.57, 1.49, glass("465761"), .13, .05)
        if i != 2:
            face(x, .25, .09, 3.18, EDGE, .18, .09)
            if m.detail:
                face(x, 1, .15, .61, metal("a98d61"), .23, .14)
        if m.detail:
            face(x, 3.45, 1.64, .1, EDGE, .24, .04)
            face(x, .08, 1.66, .16, EDGE, .26)
    for x in (-2.7, -.9, .9, 2.7):
        face(x, 0, .37 if abs(x)>2 else .2, 5.26, IRON, .31)
        if m.detail:
            face(x, .65, .073, 4.1, EDGE, .35, .28)
            for z, w, h in ((0, .42, .55), (4.78, .36, .23), (5.01, .42, .18)):
                face(x, z, w, h, EDGE, .37, .22)
    face(0, 5.23, 5.81, .57, IRON, .35)
    face(0, 5.8, 5.83, .19, EDGE, .53)
    if m.detail:
        for j in range(14):
            face(-2.73+j*.42, 5.57, .16, .23, EDGE, .48, .29)

    # Three loft levels with wide paired middle lights and bolted lintels.
    for floor, z in enumerate((6.12, 10.81, 15.39)):
        h = (3.81, 3.64, 3.24)[floor]
        face(0, z, 4.39, h, IRON, .105, .035)
        for j, (x, width) in enumerate(((-1.57, 1.09), (0, 1.72), (1.57, 1.09))):
            pane = room_window(("536774", "85949a", "637987")[(floor+j)%3], CX+x, FRONT, z)
            face(x, z+.09, width, h-.27, pane, .144, .08)
            face(x, z+h*.5, width+.04, .09, IRON, .19, .1)
        face(0, z+.06, .064, h-.16, IRON, .195, .105)
        for x in (-.945, .945):
            face(x, z, .155, h, EDGE, .217, .08)
            if m.detail:
                face(x, z+.16, .072, h-.48, IRON, .25, .19)
                face(x, z+h-.31, .226, .19, IRON, .26, .16)
        face(0, z+h-.16, 4.44, .19, IRON, .22, .06)
        face(0, z-.13, 4.51, .13, STONE, .25)
        for x in (-2.555, 2.555):
            face(x, z+h-.12, .71, .14, STONE, .09, .03)
        if m.detail:
            for j in range(9):
                face(-2+j*.5, z+h-.108, .075, .075, EDGE, .255, .19)
            if floor:
                face(0, z-.32, 4.42, .19, SHADE, .125, .04)
                for j in range(30):
                    face(-2.1+j*.145, z-.29, .075, .16, TERRA, .18, .11)

    # Arcade of four round heads, with radial brick hoods.
    face(0, 19.54, 5.83, .18, STONE, .21)
    for i in range(4):
        x = (i-1.5)*1.145
        pane = room_window("5c7380", CX+x, FRONT, 19.72)
        face(x, 19.72, .83, 1.68, IRON, .122, .04)
        face(x, 19.78, .7, 1.62, pane, .153, .1)
        face(x, 20.6, .76, .085, IRON, .19, .11)
        n = 10 if m.detail else 6

        def arc(k, r, depth):
            a = pi*k/n
            return (CX+x+r*cos(a), FRONT-depth, 21.4+r*sin(a))

        for j in range(n):
            m.tri(arc(j, 0, .153), arc(j, .35, .153), arc(j+1, .35, .153), pane)
            for r, s, paint in ((.35, .42, IRON), (.42, .56, TERRA)):
                m.quad(arc(j, r, .153), arc(j, s, .153), arc(j+1, s, .153),
                       arc(j+1, r, .153), paint)
            for r in (.35, .56):
                m.quad(arc(j, r, .153), arc(j+1, r, .153),
                       arc(j+1, r, .04), arc(j, r, .04), TERRA)
    for x in (-2.6, 2.6):
        face(x, 21.28, .61, .14, STONE, .12, .025)
    for z, h, paint, out in ((22.48, .15, SHADE, .14), (22.63, .2, TERRA, .26),
                             (22.83, .51, RED, .16), (23.34, .19, SHADE, .32),
                             (23.53, .27, TERRA, .46), (23.8, .17, RED, .34),
                             (23.97, .19, TERRA, .49), (24.16, .17, EDGE, .51)):
        face(0, z, 5.83, h, paint, out)
    for i in range(15):
        x = (i-7)*.38
        face(x, 22.15, .17, .45, RED, .21, .04)
        if m.detail:
            face(x, 22.89, .19, .45, SHADE, .29, .12)
            face(x, 23.16, .23, .18, TERRA, .33, .22)
    for x in (-2.68, 2.68):
        face(x, 22.08, .45, 1.89, RED, .53, .02)
        face(x, 23.97, .46, .54, TERRA, .57)
        if m.detail:
            face(x, 24.08, .24, .29, SHADE, .61, .51)

    # Three exposed elevations around the notch and rear yard.
    def sash(x, y, z, side, direction):
        def layer(w, bottom, h, depth, paint):
            if side:
                m.box(x+direction*(depth/2-.02), y, bottom, depth, w, h, paint)
            else:
                m.box(x, y+direction*(depth/2-.02), bottom, w, depth, h, paint)
        if m.detail or side:
            layer(1.19, z, 2.75, .09, SHADE)
        layer(1, z+.13, 2.43, .125, room_window("546774", x, y, z))
        if m.detail:
            layer(1.22, z-.04, .14, .23, STONE)
            layer(1.03, z+1.33, .087, .18, IRON)
            layer(1.28, z+2.63, .21, .16, TERRA)

    for base in (6.1, 10.79, 15.37, 19.69):
        for y in (-10, -7.83, -5.66, -3.49, -1.32, .85):
            sash(2.294, y, base+.38, True, 1)
        for x in (-2.35, -.5, 1.36, 3.65):
            sash(x, 12.632, base+.38, False, 1)
        for y in (5.3, 8, 10.7):
            sash(5.132, y, base+.38, True, 1)
        sash(3.8, 3.029, base+.38, False, -1)

    escape(m)
    roof(m)


def escape(m):
    for i, z in enumerate((6.1, 10.79, 15.37, 19.69)):
        m.box(2.81, -6.74, z-.13, 1.12, 4, .14, IRON)
        m.box(3.31, -6.74, z+.95, .08, 3.96, .08, IRON)
        count = 14 if m.detail else 5
        for j in range(count+1):
            m.box(3.31, -8.67+j*3.86/count, z, .055, .058, .98, IRON)
        for y in (-8.67, -4.81):
            m.box(2.79, y, z+.95, 1.08, .08, .08, IRON)
            if m.detail:
                m.beam((2.27, y, z-.96), (3.29, y, z-.1), .06, IRON, 4)
                for x in (2.55, 2.84, 3.09):
                    m.box(x, y, z, .05, .05, .98, IRON)
        if i:
            for x in (2.51, 3.08):
                m.beam((x, -8.32, prev-.04), (x, -5.16, z), .076, IRON, 4)
            if m.detail:
                for k in range(1, 14):
                    m.box(2.795, -8.32+3.16*k/14, prev+(z-prev)*k/14-.04,
                          .63, .22, .08, EDGE)
        prev = z


def roof(m):
    for a, b in zip(PLAN, PLAN[1:]+PLAN[:1]):
        m.beam((*a, 24.33), (*b, 24.33), .116, "d2bda7", 4)
    for x, y, w, d, h in ((1.08, -12.7, 1.56, 2.23, .86),
                          (1.47, -2.3, .69, 2.96, .43),
                          (4.06, 7.71, .92, 2.21, .54)):
        m.box(x, y, 24.3, w, d, h, "817970")
        m.box(x, y, 24.3+h, w+.11, d+.11, .11, EDGE)
        for i in (range(5) if m.detail else (2,)):
            m.box(x, y+d*(i-2)*.17, 24.4+h, w*.84, .078, .06, metal("96958c"))
