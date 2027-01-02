"""The pale nine-bay loft between the much taller 64 and red-brick 74."""
from art import brick, metal, room_window

PLACE = dict(name="70–72 Wooster Street", group="building",
             at=[-74.00145657, 40.72341565], angle=-122.74454,
             view=[0, -13.5, 8.1, 20.56, 31, 148], frame=320, detail=60,
             replace=[[0, 0, 2, 2]])

F = -14.408
W = 9.242
cream = brick("e5d9bf")
ivory = "f6ebd5"
buff = "beae96"
iron = metal("373539")
edge = metal("595353")
sash = "f3eddc"
roof = "c8c4b9"


def build(m):
    # The last 4.30 metres have only the shop and mezzanine.
    m.box(0, -2.15, 0, W*2, 24.516, 15.95, cream, top=roof, bottom=False)
    m.box(0, 12.258, 0, W*2, 4.30, 7.8, brick("b59982"),
          top="aaa69f", bottom=False)
    front = m.wall((0, F), (1, F))

    def trim(x, z, w, h, depth, paint):
        assert min(w, h, depth) > 0
        # Open back against masonry. Return fine strips on the long edges.
        front.panel(x, z, w, h, paint, depth)
        a, b = x-w/2, x+w/2
        if w < h or (m.detail and depth > .21):
            for u, d, e in ((a, F, F-depth), (b, F-depth, F)):
                m.quad((u, d, z), (u, e, z), (u, e, z+h), (u, d, z+h), paint)
        if w >= h or (m.detail and depth > .21):
            m.quad((a, F-depth, z+h), (b, F-depth, z+h),
                   (b, F, z+h), (a, F, z+h), paint)
            if depth > .21:
                m.quad((a, F, z), (b, F, z), (b, F-depth, z), (a, F-depth, z), paint)

    def light(x, z, w, h, color, frame, split):
        assert w > .25 and h > .35
        trim(x, z, w, h, .08, iron)
        pane = room_window(color, x, F, z)
        trim(x, z+.08, w-.16, h-.16, .11, pane)
        if m.detail:
            for side in (-1, 1):
                trim(x+side*(w/2-.065), z+.035, .075, h-.07, .16, frame)
            for dz in (.035, h-.105):
                trim(x, z+dz, w-.21, .07, .16, frame)
            if split:
                trim(x, z+.12, .04, h-.24, .14, frame)
        trim(x, z+h*.49, w-.22, .065, .17, frame)

    # Three trios of sash with a taller temple front on the middle axis.
    for i in range(-4, 5):
        x = i*2.01
        for row, (z, h) in enumerate(((7.28, 3.06), (11.74, 2.57))):
            light(x, z, 1.32, h, ("576976", "70808a", "53616a")[(i+row)%3],
                  sash, True)
            trim(x, z-.12, 1.52, .12, .24, buff)
            trim(x, z+h, 1.47, .11, .16, buff)
            if m.detail:
                trim(x, z-.06, 1.55, .06, .265, ivory)
                for side in (-1, 1):
                    trim(x+side*.685, z, .05, h, .13, ivory)
        if i % 3 == 0:
            trim(x, 10.34, 1.76, .25, .31, iron)
            trim(x, 10.59, 2, .11, .44, edge)
            a, b, c = (x-.99, F-.38, 10.7), (x+.99, F-.38, 10.7), (x, F-.38, 11.09)
            m.tri(a, b, c, iron)
            for u, v in ((a, c), (c, b)):
                m.quad(u, v, (v[0], F, v[2]), (u[0], F, u[2]), edge)
                if m.detail:
                    m.beam(u, v, .055, iron, 6)
            for s in (-1, 1):
                trim(x+s*.795, 7.06, .13, 3.28, .22, iron)
                if m.detail:
                    trim(x+s*.795, 10.11, .22, .21, .28, edge)
                    trim(x+s*.795, 7.04, .21, .23, .29, iron)

    # Raised brick crown, corbel table and dark shop entablature.
    for z, h, d, paint in ((14.91, .14, .14, buff), (15.34, .18, .25, ivory),
                           (15.52, .78, .085, cream), (16.30, .1, .23, ivory),
                           (6.36, .48, .3, iron), (6.84, .14, .53, edge)):
        trim(0, z, 18.46, h, d, paint)
    for i in range(-12, 13):
        x = i*.738
        trim(x, 15.52, .26, .78, .21, ivory)
        trim(x, 15, .21, .34, .24, buff)
        trim(x, 6.16, .19, .32, .38, edge)
        if m.detail:
            for j in range(3):
                trim(x, 15.04+j*.1, .23+j*.045, .095, .27+j*.05, ivory)
            trim(x, 6.74, .32, .08, .36, iron)

    # Northern apartment door, paired displays, central three and shop entry.
    for x, w in ((-9.02, .40), (-7.13, .52), (-3.03, .62),
                 (3.03, .62), (7.13, .52), (9.02, .40)):
        trim(x, 0, w, 6.36, .25, cream)
        if m.detail:
            trim(x, 0, w+.035, .84, .285, buff)
            trim(x, .84, w+.05, .09, .32, ivory)
    for x, w in ((-8.10, 1.42), (-5.1, 3.54), (0, 5.44), (5.1, 3.54), (8.10, 1.42)):
        trim(x, 0, w, 6.36, .055, iron)
        n = 1 if w < 2 else 2 if w < 4 else 3
        pitch = w/n
        for j in range(n):
            s = x+(j-(n-1)/2)*pitch
            light(s, 3.32, pitch-.13, 2.94, "636967", iron, True)
            door = n == 1 or (n == 2 and x > 0 and j == 0)
            sill = .14 if door else .61
            trim(s, sill, pitch-.23, 3.13-sill, .10,
                 room_window("404e55", s, F, sill))
            if m.detail:
                if door:
                    trim(s, .12, .085, 3.02, .18, edge)
                    trim(s, 2.47, pitch-.16, .12, .20, iron)
                    for side in (-1, 1):
                        trim(s+.15*side, .92, .045, .48, .21, "baaa89")
                else:
                    trim(s, .5, pitch-.17, .11, .19, edge)
                    for k in range(-4, 5):
                        trim(s+k*.155, .08, .04, .36, .14, edge)
            if j:
                trim(s-pitch/2, 0, .20, 3.25, .225, iron)
                trim(s-pitch/2, 3.34, .105, 2.82, .20, edge)
        trim(x, 3.17, w, .15, .285, edge)
    if m.detail:
        m.box(-6.17, F-.55, 7.29, .83, .58, .44, "aaa79d")
        m.box(-6.17, F-.4, 7.23, .91, .80, .09, edge)
        for j in range(5):
            m.box(-6.17, F-.85, 7.35+j*.06, .68, .04, .03, iron)

    # Rear lights face over the low extension. Party faces stay blind.
    rear = m.wall((0, 10.108), (-1, 10.108))
    for i in range(-3, 4):
        for z in (8.23, 11.96):
            x = i*2.48
            rear.box(x, z, 1.48, .11, 2.35, iron, .055)
            rear.box(x, z+.1, 1.28, .14, 2.15,
                     room_window("5f7076", -x, 10.108, z), .07)
            if m.detail:
                rear.box(x, z+1.13, 1.36, .19, .08, sash, .095)
                rear.box(x, z-.09, 1.65, .37, .11, buff, .11)

    for side in (-1, 1):
        m.box(side*(W-.11), -2.15, 15.95, .22, 24.516, .45, buff, top=ivory)
    for y in (-14.3, 9.998):
        m.box(0, y, 15.95, 2*W-.44, .22, .45, buff, top=ivory)
    m.box(7.38, -8.33, 15.95, 3.27, 5.34, 2.68, brick("a98068"))
    m.box(7.38, -8.33, 18.63, 3.44, 5.52, .17, edge, top="bcbab2")
    m.box(5.71, -7.09, 15.95, .15, 1.13, 2.12, edge)
    for x, y in ((-5.6, -8.3), (-5.6, 5.3), (1.6, 1.4)):
        m.box(x, y, 15.95, 2.6, 2.19, .28, buff)
        m.box(x, y, 16.23, 2.49, 2.08, .11, metal("728286"))
        if m.detail:
            for j in range(-2, 3):
                m.box(x+j*.59, y, 16.34, .06, 2.1, .06, ivory)
    for x in (4.7, 6.35):
        m.box(x, 6, 15.95, 1.45, 2.26, .72, "a19b92", top="ddd7cd")
        for y in (5.5, 6.5):
            m.column(x, y, 16.67, .43, .08, edge, 10)
            if m.detail:
                m.column(x, y, 16.75, .14, .05, buff, 8)
    if m.detail:
        for i in range(-4, 5):
            m.box(i*1.97, 0, 15.95, .035, 19, .03, "b6afa4")
