"""Block 831 lot 7. Local x runs down West 29th toward Broadway."""
from art import circle, brick, metal, room_window

PLACE = dict(name="45–47 West 29th Street", at=[-73.98939303, 40.74660909],
             angle=-29, group="building", replace=[[0, 0, 3, 3]],
             view=[.4, -9, 12, 19.48, 33, 57], detail=52, frame=400)

iron = metal("393838")
sand = "d0b997"
tin = metal("848686")
front = -12.936
left, right = -6.94, 7.788
outline = [(left, front), (right, front), (right, 9.714), (.343, 9.714),
           (.343, 15.555), (left, 15.555)]


def loft(m, wall, x, z, w, h, street):
    color = room_window("506775" if street else "596870", *wall.pt(x, z))
    assert w > .3 and h > 1
    wall.box(x, z, w, .12, h, "463c35", .025)
    wall.panel(x, z+.09, w-.20, h-.19, color, .115)
    if street or m.detail:
        wall.box(x, z-.09, w+.18, .29, .12, sand, .105)
        wall.box(x, z+.05, .105, .10, h-.10, iron, .128)
    if m.detail:
        for y in ([.71, h-.50] if street else [h*.55]):
            wall.box(x, z+y, w-.1, .095, .065, iron, .13)
        if street:
            wall.box(x, z+h, w+.10, .22, .105, "ae8664", .06)


def escape(m):
    # Left two bays, with parallel descending flights and bracketed landings.
    y = front-.99
    for i in range(5):
        z = 5.05+i*3.68
        m.box(-3.28, front-.55, z-.14, 6.85, 1.16, .14, iron)
        m.box(-3.28, front-1.08, z+.95, 6.84, .082, .075, iron)
        n = 31 if m.detail else 6
        for j in range(n+1):
            m.box(-6.64+j*6.72/n, front-1.08, z, .048, .06, .97, iron)
        for x in (-6.64, .08):
            m.box(x, front-.54, z+.95, .068, 1.10, .075, iron)
            if m.detail:
                m.beam((x, front, z-.84), (x, y, z-.1), .049, iron, 4)
        if not i:
            continue
        for dy in (0, .69):
            m.beam((-5.5, y+dy, z-.1), (-1.1, y+dy, z-3.64), .079, iron, 4)
        if m.detail:
            for j in range(1, 17):
                m.box(-5.5+j*4.4/17, y+.345, z-.10-j*.21, .28, .73, .055, iron)


def shops(m, wall):
    for x, w in [(3.24, 5.64), (7.33, 2.10), (11.42, 5.64)]:
        wall.box(x, .04, w, .24, 4.18, iron, .04)
        count = 2 if w < 3 else 4
        pane = w/count
        assert pane > .2
        for j in range(count):
            s = x-w/2+(j+.5)*pane
            wall.panel(s, .23, pane-.12, 3.13, room_window("425560", *wall.pt(s, .23)), .20)
            if m.detail:
                wall.box(s, 2.64, pane-.06, .10, .08, tin, .19)
                if count == 2:
                    wall.box(s+(.34 if j == 0 else -.34), .98, .06, .14, .66, sand, .23)
        wall.box(x, 3.46, w+.06, .47, .66, "66463a" if count == 4 else tin, .155)
        wall.box(x, 3.36, w+.09, .66, .10, iron, .26)
    wall.box(7.36, 4.34, 14.70, .41, .18, sand, .14)


def roof(m):
    for wall in m.walls(outline):
        wall.box(wall.length/2, 23.7, wall.length, .22, .40, "ac947c", -.11)
        if m.detail:
            wall.box(wall.length/2, 24.10, wall.length, .24, .075, tin, -.13)
    m.box(-5.37, 5.23, 23.7, 2.94, 9.29, 2.6, brick("927362"), top="b7b5ab")
    m.prism([(5.38,-6.88),(7.75,-6.88),(7.75,.4),(4.62,.4),
             (4.62,-4.5),(5.38,-4.5)], 23.7, 26, "a69c8d", cap="c4c3bd")
    m.box(6.17, -2.2, 26, 1.38, 1.5, .18, tin)
    for x,y in [(2,2), (2,5.2), (-1.4,-3)]:
        m.box(x, y, 23.7, 1.58, 2.0, .42, tin, top="a8acaa")
        if m.detail:
            for j in range(5):
                m.box(x, y-.72+j*.36, 24.12, 1.25, .15, .05, iron)
    # Tank on steel grillage over the long western bulkhead.
    x,y = -5.12, 7.56
    for dx in (-.89,.89):
        for dy in (-.89,.89):
            m.box(x+dx,y+dy,26.3,.18,.18,1.3,iron)
        if m.detail:
            for s in (-1,1):
                m.beam((x+dx,y+s*.89,26.3),(x+dx,y-s*.89,27.56),.055,iron,4)
    m.box(x,y,27.54,2.57,2.57,.21,iron)
    n = 16 if m.detail else 10
    m.column(x,y,27.75,1.45,3.48,"916c4f",n,cap=False)
    m.cap(circle(x,y,1.49,n,0),27.75,iron)
    for h in ([0,.42,1,1.72,2.5,3.35] if m.detail else [0,3.35]):
        m.column(x,y,27.75+h,1.49,.09,iron,n,cap=False)
    m.column(x,y,31.23,1.56,.66,tin,n,upper=.09)


def build(m):
    # Meet the west service wing up to its roof, recover the full wall above.
    lower = [(-6.91,front), *outline[1:], (left,8.66), (-6.38,8.66),
             (-6.40,6), (-6.37,-6.06), (-6.928,-6.06)]
    body = brick("99725c")
    m.prism(lower, 0, 11.6, body, cap=False)
    m.prism(outline, 11.6, 23.7, body, cap="bcbab0", bottom=True)
    street = m.wall(*outline[:2])
    street.box(7.37, 0, 14.66, .10, 23.7, brick("bb976e"), -.018)
    shops(m, street)
    for i in range(5):
        z = 5.19+3.68*i
        for x in (2.14, 5.62, 9.10, 12.58):
            loft(m, street, x, z, 2.82, 2.72, True)
        for a,b in [(2,3),(4,5),(3,4)]:
            wall = m.wall(outline[a],outline[b])
            for j in range(3):
                loft(m, wall, wall.length*(j+.5)/3, z+.15, 1.28, 2.21, False)
    for z,d,h,c in [(19.31,.24,.13,sand),(23.12,.28,.2,"997756"),(23.55,.45,.15,sand)]:
        street.box(7.36,z,14.70,d,h,c,d*.4)
    escape(m)
    roof(m)
