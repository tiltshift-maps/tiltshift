"""Jay Street is on the negative X side. North party line at y=3.061."""
from art import brick, glass, metal, room_window

PLACE = dict(name="387 Jay Street", at=[-73.98706168, 40.69198555],
             angle=-2.627, group="building", replace=[[0, 0, 2, 2]],
             frame=320, view=[-6.25, 0, 6.4, 21.05, 46, 98])


def build(m):
    def block(x0, x1, y0, y1, z0, z1, paint):
        assert x1 > x0 and y1 > y0 and z1 > z0
        m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, paint)

    edge = 3.061
    front = -8.184
    step = 2.74
    ivory = "e4dfd4"
    side = brick("c6b7a3")
    coping = metal("898681")
    steel = metal("444449")
    trim = metal("aaa79f")
    tar = "d3d1c7"
    # Tall shop house and the one-storey back room
    block(-7.94, step, -edge, edge, 0, 12.1, side)
    block(step, 8.184, -edge, edge, 0, 4.7, brick("a48975"))
    for start, end, z in ((front, step, 12.1), (step, 8.184, 4.7)):
        block(start+.14, end-.14, -2.92, 2.92, z, z+.045, tar)
        for y in (-edge, 2.921):
            block(start, end, y, y+.14, z, z+.32, "c2bcb0")
            block(start, end, y, y+.14, z+.32, z+.40, coping)
        block(end-.14, end, -2.921, 2.921, z, z+.32, "b6a79b")
        block(end-.14, end, -2.921, 2.921, z+.32, z+.4, coping)
    block(front, front+.14, -2.921, 2.921, 12.1, 12.42, ivory)
    block(front-.05, front+.17, -2.921, 2.921, 12.42, 12.5, coping)

    # Plain white street wall, unusually wide solid center between sash pockets.
    for lo, hi in ((3.02, 5.1), (7.08, 8.5), (10.48, 12.1)):
        block(front, -7.94, -edge, edge, lo, hi, ivory)
    for z in (5.1, 8.5):
        for a, b in ((-edge, -2.48), (-1.4, 1.4), (2.48, edge)):
            block(front, -7.94, a, b, z, z+1.98, ivory)
        for y in (-1.94, 1.94):
            pane = room_window("43525a", front, y, z)
            block(-8.05, -7.94, y-.54, y+.54, z, z+1.98, steel)
            block(-8.08, -8.05, y-.47, y+.47, z+.08, z+1.9, pane)
            block(-8.115, -8.08, y-.47, y+.47, z+.98, z+1.05, steel)
            if m.detail:
                block(-8.245, -8.06, y-.57, y+.57, z-.07, z, trim)
                for a in (y-.535, y+.475):
                    block(-8.11, -8.05, a, a+.06, z+.02, z+1.96, steel)

    # Separate stair entrance and glazed retail front under two sign boxes.
    block(front, -7.94, -edge, edge, 0, 3.02, steel)
    for i, (a, b) in enumerate(((-2.88, -1.8), (-1.72, -.64), (-.56, .52),
                                (.60, 1.68), (1.84, 2.92))):
        sill = .14 if i in (2, 4) else .38
        block(-8.23, front, a, b, sill, 2.45, glass("31464f"))
        block(-8.23, front, a, b, 2.54, 2.97, glass("59646a"))
        if m.detail:
            block(-8.25, front, a, b, .04, sill, trim)
            block(-8.255, front, a, b, 2.45, 2.54, trim)
            block(-8.26, front, a-.06, a, .04, 2.98, trim)
            if i in (2, 4):
                for h in (1, 1.42):
                    block(-8.34, -8.23, a+.13, a+.18, h, h+.04, trim)
                block(-8.38, -8.34, a+.13, a+.18, .96, 1.5, trim)

    block(-8.46, front, -2.98, 2.99, 3.02, 4.29, metal("77716d"))
    block(-8.51, -8.46, -2.91, .51, 3.09, 4.22, "a29b96")
    block(-8.51, -8.46, .57, 2.92, 3.09, 4.22, "958f89")
    block(-8.35, front, -1.2, 2.94, 4.29, 4.99, metal("27588b"))
    # Folded orange awning with triangular cheeks
    orange = "ed873e"
    a, b = -2.96, 2.96
    for y in (a, b):
        m.tri((-9.04,y,2.96), (-8.46,y,2.96), (-8.46,y,3.24), orange)
    m.quad((-9.04,b,2.96), (-9.04,a,2.96), (-8.46,a,3.24), (-8.46,b,3.24), orange)
    block(-9.04, -8.23, a, b, 2.81, 2.96, orange)
    block(-9.59, -8.34, -2.77, -2.61, 3.27, 3.77, "f1dbc2")
    for h in (6.27, 9.93):
        block(-8.64, front, -2.88, -2.78, h, h+.09, steel)
    block(-8.78, -8.59, -2.95, -2.7, 5.97, 10.47, "f4eee5")
    if m.detail:
        for h in (5.91, 10.47):
            block(-8.81, -8.56, -2.98, -2.67, h, h+.06, trim)
        for y in (-2.55, -1.85, -1.15, -.45, .25, .95, 1.65, 2.35):
            block(-8.935, -8.3, y, y+.045, 2.74, 2.81, steel)

    # Back wall and service equipment on the lower roof.
    for y in (-1.63, 1.63):
        for z in (5.42, 8.82):
            block(step, step+.05, y-.47, y+.47, z, z+1.55, steel)
            block(step+.05, step+.09, y-.395, y+.395, z+.08, z+1.47,
                  room_window("49555a", step, y, z))
            if m.detail:
                block(step+.09, step+.14, y-.39, y+.39, z+.75, z+.81, trim)
    for x, y, z, w, d, h in ((4.9, -.95, 4.745, 2.6, 1.8, 1.16),
                              (6.6, 1.42, 4.745, 1.45, 1.26, .92),
                              (.93, -2, 12.145, 1.15, .86, .43)):
        m.box(x, y, z, w-.14, d-.14, .18, steel)
        m.box(x, y, z+.18, w, d, h, trim)
        m.box(x, y, z+h+.18, w+.08, d+.08, .08, "c6c5bc")
        r = d*.33
        m.column(x, y, z+h+.26, r, .06 if m.detail else .085, steel, 12 if m.detail else 8)
        if m.detail:
            for j in range(-3, 4):
                m.box(x+j*r*.24, y, z+h+.32, .025, r*1.26, .025, coping)
            for j in range(4):
                m.box(x, y-d/2-.025, z+.22+j*h*.2, w*.73, .05, .04, steel)
    block(3.26, 3.99, -.72, -.14, 4.745, 5.45, coping)
    block(step, 3.6, -.72, -.14, 5.45, 5.98, trim)
    for x, y in ((1.9, 2.34), (2.31, 2.34), (1.74, -2.59)):
        m.column(x, y, 12.145, .12, .62, coping, 10)
        m.column(x, y, 12.765, .16, .09, steel, 10)
