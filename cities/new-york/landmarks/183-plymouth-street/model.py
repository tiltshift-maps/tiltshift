"""Arbuckle stable, later Brillo warehouse, converted by Alloy."""
from art import brick, metal, glass, room_window

PLACE = dict(name="185 Plymouth Street", group="building",
             at=[-73.98585864, 40.70405669], angle=-2.69385,
             replace=[[0, 0, 4, 5]], frame=360, view=[0, -24, 13, 20.05, 34, -6])

X, Y = 6.754, 28.895
masonry = brick("918881")
iron = metal("353a42")
edge = metal("adaeaa")
stone = "bcb5a9"
roof = "dedbd1"
deck = "a48670"


def opening(m, wall, s, z, w, h, door=False):
    # Shallow segmental heads with a dark reveal and projecting stone stool.
    tint = room_window("506677", *wall.pt(s, z)) if not door else glass("394852")
    rise = .09*w
    wall.panel(s, z, w, h, iron)
    wall.panel(s, z+.08, w-.15, h-.08, tint, .065)
    if not door:
        wall.box(s, z-.105, w+.17, .29, .12, stone, .09)
    if not m.detail:
        return
    for i in range(6):
        def arc(j, dz):
            t = j/3-1
            return wall.pt(s+t*w/2, z+h+rise*(1-t*t)+dz, .08)
        m.quad(arc(i, -.02), arc(i+1, -.02), arc(i+1, .065), arc(i, .065), iron)
        m.tri(wall.pt(s, z+h-.03, .071), arc(i, 0), arc(i+1, 0), tint)
    for j in range(1, 4 if door else 3):
        wall.panel(s+w*(j/(4 if door else 3)-.5), z, .05 if door else .03, h, iron, .10)
    for j in ([.84] if door else [.22, .5, .78]):
        wall.panel(s, z+h*j, w, .11 if j == .5 else .038, iron, .115)
    if not door:
        for dz in (.19, h-.21):
            wall.box(s+w/2+.08, z+dz, .11, .22, .06, iron, .1)


def street(m, north):
    d = 1 if north else -1
    a = m.wall((d*X, d*Y), (-d*X, d*Y))
    for z, h in [(5.6, 3.05), (10.05, 2.97), (14.83, 1.86)]:
        for i in range(5):
            s = X+(i-2)*2.34
            if not north and i == 4 and z == 10.05:
                a.box(s, 9.88, 1.56, .86, 3.76, iron, .41)
                a.panel(s, 10, 1.37, 3.52, room_window("415969", *a.pt(s, z)), .88)
            else:
                opening(m, a, s, z, 1.22, h)
    if north:
        opening(m, a, X, .05, 8.9, 3.92, True)
        a.box(X, 4.55, 9.25, .3, .23, iron)
    else:
        opening(m, a, X, .055, 3.82, 3.55, True)
        opening(m, a, 11.38, 1.68, 1.97, 1.92)
        a.panel(1.04, .08, 1.15, 2.46, iron)
        for sign in (-1, 1):
            a.box(X+2.19*sign, 0, .61, .18, 1.02, "605b58")
            if m.detail:
                a.box(X+.12*sign, 1, .052, .13, .62, edge, .16)
                a.box(X+1.95*sign, 0, .11, .34, 3.56, "595354", .1)
    a.box(X, 17.64, 2*X, .21, .23, masonry, .07)
    a.box(X, 17.87, 2*X, .32, 1.12, masonry, .08)
    a.box(X, 18.99, 2*X, .48, .1, stone)
    a.box(X, 19.09, 4.72, .4, .13, stone)
    if m.detail:
        for j in range(46):
            a.box((j+.5)*2*X/46, 17.54, .17, .24, .16, masonry, .06)


def glazing(m, a, z, h, n):
    pitch = a.length/n
    for i in range(n):
        s = (i+.5)*pitch
        a.panel(s, z+.12, pitch-.085, h-.24,
                room_window(("4d7182", "537c90", "618698")[i%3], *a.pt(s, z)), .045)
        if m.detail:
            a.panel(s, z+h-.72, pitch, .055, iron, .075)
    a.box(a.length/2, z+h-.13, a.length, .25, .13, edge)


def build(m):
    # Retain the continuous ground floor below the open court.
    south, north = -3.94, 7.55
    m.box(0, 0, 0, 2*X, 2*Y, 5.6, masonry, top="aba49a", bottom=False)
    for y0, y1 in [(-Y, south), (north, Y)]:
        m.box(0, (y0+y1)/2, 5.6, 2*X, y1-y0, 13.4, masonry, top=deck)
    street(m, False)
    street(m, True)
    # Narrow residual masonry on both flanks of the light well.
    for x, width in [(-X+.265, .53), (X-.51, 1.02)]:
        m.box(x, (north+south)/2, 5.6, width, north-south, 14.4, masonry, top=stone)
    for d, y in [(1, south), (-1, north)]:
        face = m.wall((d*5.68-.23, y), (-d*5.68-.23, y))
        face.panel(5.68, 5.61, 11.36, 13.36, iron, .02)
        for z, h in [(5.62, 4.53), (10.15, 4.5), (14.65, 4.35)]:
            glazing(m, face, z, h, 10)
        face.box(5.68, 18.97, 11.36, .32, .18, iron)
        for x in (-3.7, 3.7):
            m.box(x, y+d*1.42, 5.6, 2, 1.3, .41, deck)
            m.box(x, y+d*1.42, 6, 1.78, 1.16, .66, "61734a")
    for y in (-24, -20, -16, -12, -8, 12, 16, 20, 24):
        opening(m, m.wall((X, -Y), (X, Y)), Y+y, 14.8, 1.22, 1.86)
    if m.detail:
        for x in (-4, 4):
            m.box(x, 1.9, 5.61, 1.8, 4.2, .08, deck)

    # Plymouth duplex. The top storey sits to the west of the lower terrace.
    def loft(x0, x1, y0, y1, z, top, cap):
        m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, iron, top=cap)
        for a, b in [((x0,y0),(x1,y0)), ((x1,y1),(x0,y1))]:
            glazing(m, m.wall(a,b), z, top-z, round((x1-x0)/1.48))

    loft(-6.44, 6.44, -24.61, -8.6, 19, 23, roof)
    loft(-6.44, -.08, -27.84, -8.6, 23, 25.7, deck)
    m.box(-3.26, -26.23, 22.72, 6.36, 3.24, .28, edge)
    for x in (-6.4, -.12):
        m.box(x, -27.96, 23, .12, .46, 2.7, edge)
    m.box(-3.26, -27.96, 25.57, 6.46, .46, .13, edge)
    glazing(m, m.wall((-.08,-27.84),(-.08,-8.6)), 23, 2.7, 12)
    m.box(3, -15.9, 23, 3.3, 11.7, .08, deck, angle=-.12)
    for x in (-6.61, 6.61):
        for y0,y1 in [(-Y+.25, south), (north, Y-.25)]:
            m.box(x, (y0+y1)/2, 19, .28, y1-y0, .7, masonry, top=stone)
    if m.detail:
        for j in range(34):
            m.box(-3.26, -27.54+j*.55, 25.705, 5.79, .033, .025, "785e51")
        for y in (-25.8, -12.1):
            m.box(-3.24, y, 25.73, 2.7, 1.24, .29, "b6aa97", top="c7bbaa")
        for x in (-5.5, 4.9):
            m.box(x, -25.53, 19, 1.65, .64, .49, iron, top="65784a")
    # John Street has a folded glazed prow facing the river.
    prow = [(6.5,28.55), (-1.85,26.15), (-1.85,28.55), (-6.5,27.12)]
    ring = [(-6.5,9.05), (6.5,9.05)] + prow
    m.prism(ring, 19, 23.7, iron, cap=roof)
    for a, b in zip(prow, prow[1:]):
        wall = m.wall(a,b)
        glazing(m, wall, 19, 4.7, round(wall.length/1.45))
    glazing(m, m.wall(*ring[:2]), 19, 4.7, 9)
    m.prism([(-6.5,11.93),(-1.55,11.93),*prow[2:]], 23.7, 26.2, iron, cap=roof)
    glazing(m, m.wall(*prow[2:]), 23.7, 2.5, 3)
    glazing(m, m.wall((-6.5,11.93),(-1.55,11.93)), 23.7, 2.5, 4)
    for x,y in [(1,12),(4.5,17),(1.6,22)]:
        m.box(x,y,23.7,1.22,1.32,.73,edge,top=iron)
    for x in (-5.5,-4.25,-3):
        m.box(x,24,26.2,1.08,1.92,.78,edge)
        for y in (23.58,24.42):
            m.column(x,y,26.98,.37,.055,iron,8 if m.detail else 4)
    for x,y,z,length in [(-6.22,-18,25.7,18),(-.36,-18,25.7,18),
                          (6.22,-16.5,23,15),(5.7,17.9,23.7,16)]:
        m.box(x,y,z+.87,.06,length,.07,iron)
        for j in range(9):
            m.box(x,y+length*(j/8-.5),z,.05,.05,.87,iron)
