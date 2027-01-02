"""Montague at Henry. The long display elevation runs down Henry toward the corner."""
from art import ashlar, metal, glass, room_window

corner = (-12.35, -12.67)
east = (2.22, -17.87)
bend = (-2.91, 13.85)
north = (-.62, 19.64)
# End at the intersection with the rear neighbor's survey edge.
join = (7.820, 16.519)
plan = [corner, east, (11.42, 7.93), (11.67, 8.65), (5.75, 10.92), join, north, bend]

PLACE = dict(name="129–131 Montague Street", at=[-73.99402109, 40.69498674],
             group="building", view=[-4, -7, 4.8, 20.45, 64, 55],
             replace=[[0, 0, 3, 3]],
             buildingCut=[[(-1.09, 18.4), (7.31, 15.17), (7.819, 16.518), (-.619, 19.639)]])

cream = ashlar("e1cda7")
ivory = "f6e4bf"
shadow = "aa906b"
bronze = metal("343635")
green = "245449"
ink = "232831"


def canopy(w, s, span, z, fabric):
    # A folded canvas with a short hanging valance.
    l, r = s-span/2, s+span/2
    def strip(a, b, c, d):
        w.model.quad(w.pt(l, a, b), w.pt(r, a, b), w.pt(r, c, d), w.pt(l, c, d), fabric)
    strip(z-.76, .95, z, .12)
    strip(z-.99, .95, z-.76, .95)
    if w.model.detail:
        for x in (l+.04, r-.04):
            w.model.beam(w.pt(x, z-.78, .10), w.pt(x, z-.78, .95), .045, bronze)


def display(w, s, span, z, height, door=False):
    pane = room_window("40545a" if z > 4 else "587072", *w.pt(s, z))
    w.box(s, z, span, .16, height, bronze, .055)
    w.panel(s, z+.09, span-.18, height-.18, pane, .16)
    if door:
        center = s - span*.12
        for x in (center-.91, center, center+.91):
            w.box(x, z+.06, .075, .09, 2.46, bronze, .17)
        w.box(center, z+2.52, 1.9, .10, .11, bronze, .17)
        if w.model.detail:
            for x in (center-.13, center+.13):
                w.box(x, z+.89, .037, .14, .47, metal("d7be90"), .22)
    elif w.model.detail:
        for x in (s-span*.17, s+span*.17):
            w.box(x, z+.07, .054, .086, height-.14, bronze, .163)
    if w.model.detail:
        w.box(s, z+height-.72, span-.1, .08, .055, bronze, .16)


def elevation(w, front):
    length = w.length
    count = 3 if front else 6
    pitch = (length-.34)/count
    middle = length/2
    # Continuous horizontal courses and deep dentilled cornice.
    for z, h, depth, color in [
        (.02, .31, .13, bronze), (3.95, .18, .22, ivory),
        (5.04, .19, .29, ivory), (7.81, .12, .21, ivory),
        (8.22, .23, .38, shadow), (8.45, .13, .49, ivory),
        (9.46, .12, .28, ivory)
    ]:
        w.box(middle, z, length, depth, h, color, depth/2-.06)
    w.box(middle, 9.04, length, .36, .42, cream, -.13)
    w.box(middle, 9.58, length*.26, .33, .29, cream, -.085)
    w.box(middle, 9.87, length*.24, .39, .11, ivory, -.08)
    for i in range(count):
        s = .17+(i+.5)*pitch
        display(w, s, pitch-.53, 5.24, 2.57)
        canopy(w, s, pitch-.61, 7.73, green)
        if front and i == 1:
            for sign in (-1, 1):
                display(w, s+sign*pitch*.25, pitch*.45, .32, 3.59)
        else:
            door = (front and i != 1) or (not front and i in (0, 3))
            display(w, s, pitch-.54, .035 if door else .32, 3.875 if door else 3.59, door)
        if front or i == count-1:
            canopy(w, s, pitch-.63 if i != 1 else pitch*.45, 3.86,
                   green if front and i == 2 else ink)
    for i in range(count+1):
        s = .17+i*pitch
        w.box(s, .34, .32, .23, 7.44, cream, .037)
        if w.model.detail:
            for dx in (-.113, .113):
                w.box(s+dx, .44, .037, .065, 7.25, ivory, .154)
    if w.model.detail:
        for z in (4.15, 4.97, 8.13, 8.62, 9.36):
            w.box(middle, z, length-.05, .2, .055, shadow, .035)
        for i in range(count*9):
            s = (i+.5)*length/(count*9)
            w.box(s, 8.16, .21, .26, .23, ivory, .23)
            w.panel(s, 3.98, .13, .11, shadow, .19)
        # Recessed parapet fields with raised lozenges and a central tablet.
        for i in range(count*5):
            s = (i+.5)*length/(count*5)
            if abs(s-middle) < length*.125:
                continue
            w.panel(s, 8.76, .78, .53, shadow, .071)
            w.model.quad(*(w.pt(s+x, 9.025+y, .10) for x,y in
                           [(-.35, 0), (0, -.235), (.35, 0), (0, .235)]), ivory)
        w.box(middle, 9.01, length*.16, .16, .65, ivory, .08)
        w.panel(middle, 9.09, length*.16-.2, .49, shadow, .19)
        w.box(middle, 9.13, .42, .19, .41, ivory, .15)


def build(m):
    m.prism(plan, 0, 9.06, cream, cap="c5bba5")
    front = m.wall(corner, east)
    side = m.wall(bend, corner)
    elevation(front, True)
    elevation(side, False)
    for p in (corner, front.xy(front.length-.19, -.2), side.xy(.2, -.2)):
        m.box(*p, 8.55, .43, .43, 1.14, cream, front.angle)
        m.column(*p, 9.68, .18, .29, ivory, 8, upper=.085)
    rear = m.wall(north, bend)
    for s in (1.55, 4.6):
        display(rear, s, 2.4, 5.26, 2.3)
        display(rear, s, 2.4, .35, 3.43)
    for a, b in zip(plan[1:6], plan[2:7]):
        wall = m.wall(a, b)
        wall.box(wall.length/2, 9.02, wall.length, .18, .26, "b6aa94", -.1)
    # Roof curbs, vents and an air handling unit among lighter service runs.
    for x, y, width, depth, h in [
        (4, 4.6, 3.1, 2.25, 1.23), (10, 6, 1.25, 1.6, .79),
        (13, 4, 1.1, 1.65, .67), (2, 12, 1.45, 2, .58),
        (12.3, 10.4, 1.6, 1.4, .72), (6, 23, 1.8, 1.3, .61),
        (9, 14, 3.8, 3, 1.55), (2, 28.6, 1.35, 1.25, .66)
    ]:
        p = front.xy(x, -y)
        m.box(*p, 9.04, width+.2, depth+.2, .19, "82796d", front.angle)
        m.box(*p, 9.23, width, depth, h, metal("989891"), front.angle, top="ded8c8")
        if m.detail or h > 1.5:
            m.column(*p, 9.22+h, .36, .07, bronze, 10)
        if m.detail:
            for j in (-1, 0, 1):
                m.box(*front.xy(x, -y+depth/2), 9.23+h*(.5+.16*j),
                      width*.72, .1, .05, bronze, front.angle)
    if m.detail:
        for x, y, width, depth in [(3, 16, .32, 16), (7, 20, 7.7, .4), (12, 15, .35, 8)]:
            m.box(*front.xy(x, -y), 9.05, width, depth, .32, metal("d4c9b4"), front.angle)
