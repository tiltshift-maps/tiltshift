"""Spring Street loft. Local x follows the shopfront toward Mercer."""
from art import brick, glass, metal, room_window

F = -14.973
R = 11.88
W = 3.715
PLACE = dict(name="119 Spring Street", group="building",
             at=[-74.00004245, 40.72387325], angle=-32.68983,
             view=[0, -15.5, 15.5, 20.48, 34, 21], frame=320, detail=52,
             replace=[[0, 0, 2, 2]])

ivory = "f1e7d5"
stone = "d8cdbd"
shade = "ac9f92"
iron = metal("d9d5c8")
edge = metal("88847c")
roof = "928981"
wall = brick("996859")


def build(m):
    box = m.box
    fine = m.detail

    # Command 293 has a slight dogleg where its high rear tier begins.
    joint = 12.86886

    def west(y):
        slope = -.00364 / 28.58881 if y <= joint else .03230 / 2.84271
        return -3.12078 + (y-joint)*slope

    def east(y):
        return W + .0001 - .000213*y

    def strip(a, b, left, right, z, top, paint, cap=None):
        ys = [a, joint, b] if a < joint < b else [a, b]
        ring = [(right(y), y) for y in ys] + [(left(y), y) for y in reversed(ys)]
        m.prism(ring, z, top, paint, cap or paint)

    # Front reveals are inset behind the plane of the outer piers.
    strip(F+.20, R, west, east, 0, 26.1, wall, roof)
    strip(R, 14.973, west, east, 0, 9.7, wall, roof)
    box(2.21, -12.58, 26.1, 2.98, 4.37, 3.48, brick("947364"))
    box(2.2, -12.58, 29.58, 3.01, 4.43, .12, edge)
    box(2.2, -14.8, 27.65, 1.42, .12, .99, "494849")
    if fine:
        for i in range(6):
            box(2.2, -14.89, 27.71+i*.15, 1.35, .09, .06, edge)

    # Party copings, rear plant and low rooflight.
    for y, depth, z, w, h in [(.76,22.18,26.1,.21,.37), (13.42,3.06,9.7,.19,.29)]:
        box(3.59, y, z, w, depth, h, stone)
        strip(y-depth/2, y+depth/2, lambda v: west(v)+.02,
              lambda v: west(v)+.02+w, z, z+h, stone)
    box(-1.56, -2.7, 26.1, 2.3, 4.7, .23, edge)
    box(-1.56, -2.7, 26.33, 2.09, 4.48, .1, glass("667379"))
    if fine:
        for i in range(6):
            box(-1.56, -4.75+i*.82, 26.43, 2.14, .07, .055, iron)
    for x, y, w in [(-1.75, 8.84, 1.6), (2.27, 9.45, 1.37), (2.3, 6.8, 1.1)]:
        box(x, y, 26.1, w, 1.97, .24, edge)
        box(x, y, 26.34, w-.14, 1.85, .92, metal("b9b6ac"))
        m.column(x, y, 27.26, w*.34, .11, "595656", 10)
        if fine:
            for j in range(5):
                box(x, y-.956, 26.48+j*.135, w-.24, .09, .048, edge)
    for x, y in [(-2.8, 5), (-.53, 8), (3, -.7)]:
        m.column(x, y, 26.1, .18, 1.09, edge, 8)
        m.column(x, y, 27.19, .24, .12, iron, 8)

    # Take up the registered wall offset outside the entrance columns.
    # Keep the original room coordinates as lighting seeds.
    def fit(x):
        return x + max(0, -1.35-x)*(W+west(F))/(W-1.35)

    def face(x, z, w, h, paint, out, back=.23):
        left, right = fit(x-w/2), fit(x+w/2)
        assert right > left and out+back > 0 and h > 0
        box((left+right)/2, F+(back-out)/2, z, right-left, out+back, h, paint)

    def shaft(x, z, h, r):
        y = F-.03
        n = 12 if fine else 6
        m.column(x, y, z, r*1.24, .22, stone, n)
        m.column(x, y, z+.22, r, h-.54, ivory, n, upper=r*.91)
        m.column(x, y, z+h-.32, r*.95, .32, stone, n, upper=r*1.52)
        if fine:
            for dz in (.25, h-.39, h-.31):
                m.column(x, y, z+dz, r*1.13, .055, ivory, n)
            for side in (-1, 1):
                m.beam((x, y-r, z+h-.32), (x+side*r, y-r, z+h-.05),
                       .04, ivory, 5, r2=.085)

    # Three display bays, a central pair of doors above shallow steps.
    for s in (-1, 1):
        face(s*3.42, 0, .58, 4.9, stone, .12)
        if fine:
            for j in range(11):
                face(s*3.42, .1+j*.43, .55, .385, ivory, .19, -.08)
        face(s*2.09, 0, 2.08, .64, stone, .055)
        face(s*2.09, .64, 2.08, 4.26, glass("435963"), -.105)
        shaft(s*1.19, 0, 4.9, .208)
        face(s*.505, .31, .99, 3.06, glass("374751"), -.13)
        if fine:
            for x in (.065, .94):
                face(s*x, .31, .08, 3.06, iron, -.065, .15)
            face(s*.16, 1.18, .043, .85, edge, .01, .12)
            face(s*2.09, .1, 1.57, .43, ivory, .094, -.04)
    face(0, 3.37, 2.08, .15, stone, .015)
    face(0, 3.52, 2.08, 1.38, glass("54616a"), -.13)
    face(0, 0, 1.97, .15, shade, .62)
    face(0, .15, 1.97, .16, stone, .36)
    face(0, 4.9, 7.42, 1.12, stone, .09)
    face(0, 5.04, 6.43, .66, ivory, .13, -.06)

    def cornice(z, crown=False):
        reach = .74 if crown else .43
        face(0, z, 7.43, .19, shade, .23)
        face(0, z+.19, 7.43, .18, ivory, reach)
        if fine:
            face(0, z+.37, 7.41, .07, stone, reach-.07, -.09)
            for j in range(19):
                face((j-9)*.382, z+.02, .14, .17, ivory, reach-.045, -.19)

    for level, (z, end) in enumerate([(6.02,11.09), (11.09,16.02),
                                      (16.02,20.67), (20.67,25.04)]):
        cornice(z)
        sill = z+.68
        h = end-sill-.55
        face(0, z+.37, 7.4, .31, stone, .055)
        face(0, end-.55, 7.42, .55, stone, .105)
        for s in (-1,1):
            face(s*3.44, sill, .54, h, ivory, .14)
            shaft(s*1.087, sill, h, .145)
            if fine:
                face(s*3.44, sill+.24, .27, h-.48, stone, .174, -.10)
                m.beam((fit(s*3.44),F-.16,sill+h/2), (fit(s*3.44),F-.23,sill+h/2),
                       .105, ivory, 8)
                face(s*3.44, end-.55, .55, .22, ivory, .255, -.08)
        for j, x in enumerate((-2.16, 0, 2.16)):
            pane = room_window(("586876","495963","65737a")[(j+level)%3], x,F+.137,sill)
            face(x, sill, 1.96, h, pane, -.137)
            face(x, sill+h*.52, 1.91, .084, stone, -.04, .16)
            if fine:
                for s in (-1,1):
                    face(x+s*.90, sill, .115, h, ivory, .018, .17)
                face(x, sill, .049, h, iron, -.083, .161)
                face(x, end-.66, 1.91, .11, stone, .065)
                face(x, sill, 1.94, .1, ivory, .085)
        escape(m, z+.56, end+.56, level)
    face(0, 25.04, 7.42, .69, stone, .22)
    cornice(25.73, True)
    for j in range(-4,5):
        face(j*.847, 25.13, .27 if j%2 else .38, .59, ivory, .56, -.18)
        if fine:
            face(j*.847, 25.43, .22, .28, stone, .65, -.51)

    # Rear loft windows above the low extension.
    for z in (11.87,16.8,21.45):
        for x in (-2.18,0,2.18):
            box(x, R, z, 1.49, .13, 2.91, room_window("485861",x,R,z))
            if fine:
                box(x, R+.045, z+1.46, 1.5, .12, .09, edge)
                box(x, R, z-.15, 1.77, .35, .15, stone)


def escape(m, z, end, level):
    # White iron galleries over the left two bays, drop ladder on the right.
    box = m.box
    a, b = -3.03, 1.63
    front = F-1.39
    box(-.7,F-.68,z-.1,4.78,1.53,.1,edge)
    box(-.7,front,z+.96,4.74,.075,.075,iron)
    count = 26 if m.detail else 7
    for j in range(count+1):
        box(a+(b-a)*j/count,front,z,.043,.046,.96,iron)
    for x in (a,b):
        box(x,F-.68,z+.97,.062,1.45,.064,iron)
        box(x,F-.75,z,.054,.054,.98,iron)
        m.beam((x,F,z-.86),(x,front,z-.08),.048,edge,4)
    if level<3:
        for y in (F-.49,F-1.07):
            m.beam((-2.52,y,z),(1.07,y,end),.083,iron,4)
            if m.detail:
                m.beam((-2.52,y,z+.85),(1.07,y,end+.85),.032,iron,4)
                for i in range(5):
                    box(-2.52+3.59*i/4,y,z+(end-z)*i/4,.047,.047,.86,iron)
        if m.detail:
            for i in range(1,17):
                box(-2.52+3.59*i/17,F-.78,z+(end-z)*i/17,.245,.62,.047,edge)
    if level==0:
        for x in (1.25,1.83):
            box(x,front-.125,z-.39,.062,.066,end-z+1.39,iron)
            box(min(x,1.73),front-.03,z-.08,.29,.22,.075,iron)
        for i in range(17 if m.detail else 9):
            box(1.54,front-.125,z-.22+i*(.36 if m.detail else .72),.58,.043,.045,iron)
