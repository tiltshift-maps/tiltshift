"""Joseph B. Thomas House. Local X follows East 19th Street."""
from art import ashlar, brick, glass, metal, room_window, shingle

PLACE = dict(name="Joseph B. Thomas House", at=[-73.98567003, 40.73688558],
             angle=-28.56665, group="building", replace=[[0, 0, 1, 1]],
             view=[0, -8.7, 8.8, 20.25, 58, 22], frame=350)

L, R, F = -3.4405, 3.3968, -9.9212
stone = ashlar("d2bfa5")
edge = "ead8b8"
wall = brick("996655")
iron = metal("323639")
lead = metal("57726a")
roof = "bfbab0"


def build(m):
    rear = [(R, 9.646), (2.644, 10.292), (.499, 10.292), (-.186, 9.646), (L, 9.646)]
    outline = [(L, F), (R, F)] + rear
    m.prism(outline, 0, 2.74, stone, cap=False)
    m.prism(outline, 2.74, 11.3, wall, cap=False)
    step = [(R, 7.6), (-.82, 7.64), (L, 5.93)]
    m.cap(step + rear, 11.3, roof)
    m.prism([(L, F), (R, F)] + step, 11.3, 12.22, wall, cap=False)
    # Short slate slope behind the shaped parapet.
    back = -6.64
    m.prism([(L, back), (R, back)] + step, 12.22, 15.57, wall, cap=roof)
    for x in (L, R):
        m.tri((x, F, 12.22), (x, back, 12.22), (x, back, 15.57), wall)
    m.quad((L, F, 12.22), (R, F, 12.22), (R, back, 15.57),
           (L, back, 15.57), shingle("5a5655"))

    half = [(.72, 17.66), (.72, 16.64), (1.68, 15.33), (2.27, 15.33),
            (2.27, 14.24), (2.89, 13.36), (3.29, 13.36), (3.29, 12.22)]
    crest = [(-x, z) for x, z in reversed(half)] + half
    for (x, z), (u, h) in zip(crest, crest[1:]):
        if u > x:
            for y in (F, F+.32):
                m.quad((x, y, 12.22), (u, y, 12.22), (u, y, h), (x, y, z), wall)
        m.quad((x, F, z), (u, F, h), (u, F+.32, h), (x, F+.32, z), stone)
        m.beam((x, F, z), (u, F, h), .14, stone, 8)
        if m.detail:
            m.beam((x, F-.126, z), (u, F-.126, h), .031, edge, 5)

    def face(x, z, w, h, color, depth=.14, out=.055):
        assert min(w, h, depth) > 0
        m.box(x, F-out, z, w, depth, h, color)

    # Intersect diagonal leading with each pane, terminating in the stone jambs.
    def lattice(x, z, w, h, n):
        pitch = w/n
        for sign in (-1, 1):
            for i in range(-n+1, int(h/pitch)+1):
                a, b = max(0, -i*pitch), min(w, h-i*pitch)
                if b-a > .04:
                    def point(s):
                        return (x+sign*(s-w/2), F-.084, z+i*pitch+s)
                    m.wire(point(a), point(b), .011, "b3b7ac")

    def lights(x, z, width, height, count, gothic=False, cross=False):
        pitch = width/count
        w = pitch-.095
        assert w > .25 and height > w/2
        tint = room_window("47616c" if gothic else "718b97", x, F, z)
        face(x, z, width, height, "393330", .046, .018)
        for j in range(count):
            c = x-width/2+pitch*(j+.5)
            pane = m.wall((c-w/2, F), (c+w/2, F))
            if gothic:
                pane.arch(w/2, z, w, height, tint, .06)
                if m.detail:
                    for side in (-1, 1):
                        m.beam((c+side*w/2, F-.09, z+height-.20),
                               (c, F-.09, z+height), .032, edge, 5)
            else:
                pane.panel(w/2, z, w, height, tint, .06)
            if m.detail:
                lattice(c, z, w, height-(.19 if gothic else 0), 3)
                if cross:
                    face(c, z+height*.62, w, .07, iron, .105, .09)
        for i in range(count+1):
            face(x-width/2+i*pitch, z, .125 if i in (0, count) else .095,
                 height, stone, .21, .082)
        face(x, z-.12, width+.18, .12, stone, .24, .092)
        face(x, z+height, width+.18, .16, stone, .22, .09)
        if m.detail:
            face(x, z+height+.16, width+.31, .065, edge, .29, .11)
            for side in (-1, 1):
                face(x+side*(width/2+.119), z+height-.17, .09, .33, edge, .2, .08)

    lights(-2.05, 3.16, 1.08, 1.33, 1)
    lights(1.03, 2.8, 3.54, 1.72, 6, gothic=True)
    lights(-2.05, 7.02, .78, 1.6, 1, cross=True)
    lights(1.03, 6.56, 2.4, 2.06, 3, cross=True)
    lights(-2.05, 10.28, .78, 1.62, 1)
    lights(1.03, 10.28, 2.4, 1.62, 3)
    lights(0, 13.25, 1.56, 1.65, 2)
    face(0, 16.03, .82, 1.01, stone)
    face(0, 16.13, .64, .81, "ab9278", .07, .14)

    # Street level pointed portal, basement grilles and planted area walls.
    face(2.02, 0, 1.99, 2.21, stone)
    face(2.02, 0, 1.4, 1.53, "241e1b", .08, .151)
    for side in (-1, 1):
        face(2.02+side*.81, 0, .22, 2.04, edge, .28, .10)
        pts = [(2.02+side*dx, F-.18, z) for dx, z in
               ((.70, 1.53), (.61, 1.72), (.36, 1.88), (0, 1.98))]
        for a, b in zip(pts, pts[1:]):
            m.tri((2.02, F-.18, 1.5), a, b, "241e1b")
            m.beam(a, b, .062, edge, 6)
        m.tri((2.02, F-.18, 1.5), pts[0], (2.02, F-.18, 1.53), "241e1b")
    face(2.02, 2.1, 2.12, .13, edge, .32, .144)
    for x in (-2.06, -.04):
        face(x, .1, 1.18, 1.65, iron, .10, .04)
        face(x, 1.75, 1.5, .15, edge)
        if m.detail:
            for i in range(7):
                face(x+(i-3)*.15, .1, .043, 1.65, lead, .10, .106)
    for x, w in ((-2, 2.78), (.83, .54), (3.21, .28)):
        face(x, 0, w, .64, wall, .32, 1.06)
        face(x, .64, w+.06, .1, stone, .39, 1.06)
        face(x, .74, w, .23, iron, .28, 1.06)
        if m.detail:
            for i in range(int(w/.25)):
                face(x-w/2+.13+.25*i, .97, .235, .09+.04*(i%3), "63724b", .24, 1.06)
    for x in (-3.27, 3.21):
        face(x, 0, .24, .66, wall, .94, .46)
    for s in (-1, 1):
        x = s*2.98
        face(x, 11.25, .32, .39, lead, .29, .128)
        path = [(x, 11.3), (x, 4.92), (3.27*s, 4.67), (3.27*s, .53)]
        for a, b in zip(path, path[1:]):
            m.beam((a[0], F-.097, a[1]), (b[0], F-.097, b[1]), .072, lead, 7)
        if m.detail:
            for z in (5, 8, 10.6):
                face(x, z, .18, .05, iron, .22, .094)
    if m.detail:
        for i in range(9):
            face(-2.59+i*.135, 3.05, .033, 1.6, iron, .12, .19)
        for z in (3.08, 4.55):
            face(-2.05, z, 1.22, .055, iron, .3, .15)

    # Rear canted bay, upper setback and west light court.
    def sash(a, b, n, floors):
        plane = m.wall(a, b)
        w = min(1.06, plane.length/n-.26)
        assert w > .28
        for i in range(n):
            c = plane.length*(i+.5)/n
            for z in floors:
                plane.box(c, z, w, .08, 1.79, room_window("58717b", *plane.pt(c, z)), .024)
                plane.box(c, z-.1, w+.15, .21, .1, stone, .064)
                if m.detail:
                    plane.box(c, z+.93, w, .11, .06, edge, .074)
                    plane.box(c, z, .055, .13, 1.79, edge, .074)
    for a, b, n in zip(rear, rear[1:], (1, 2, 1, 2)):
        sash(a, b, n, (.72, 4.12, 7.92))
    sash(step[0], step[1], 3, (12.36,))
    sash(step[1], step[2], 2, (12.36,))
    sash((L, 5.3), (L, -1.9), 2, (1, 4.45, 8.14, 12.23))
    for x in (L+.11, R-.11):
        m.box(x, -.4, 15.57, .19, 12.44, .24, wall, top=stone)
    for y in (-4.95, -2.12):
        m.box(1, y, 15.57, 1.85, 2.22, .22, lead)
        m.box(1, y, 15.79, 1.66, 2, .12, glass("80969c"))
        if m.detail:
            for x in (.58, 1, 1.42):
                m.box(x, y, 15.91, .055, 2, .05, stone)
    m.box(-2.32, .95, 15.57, 1.43, 3.48, .73, "706a61", top="989386")
    for x, y in ((-2.55, 3.34), (-.45, 2.1)):
        m.box(x, y, 15.57, .82, .82, 1.25, wall)
        m.box(x, y, 16.82, .92, .92, .16, stone)
        if m.detail:
            m.column(x, y, 16.98, .23, .24, iron, 8)
    m.box(1.35, 8.53, 11.3, 2.52, 1.43, .18, glass("859999"))
