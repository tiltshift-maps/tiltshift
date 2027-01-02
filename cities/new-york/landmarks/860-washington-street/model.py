"""860 Washington • glass prism along the High Line."""
from art import glass, metal, room_window, clear_glass

PLACE = dict(name="860 Washington Street", at=[-74.00762263, 40.74127309],
             angle=-28.81572, group="building", replace=[[0, 0, 2, 2]],
             view=[0, 0, 24, 18.94, 49, -39], detail=64)

base = [(-10.324, -16.606), (16.283, -16.606), (16.284, 14.780), (-21.587, 14.779)]
tower = [base[0], base[1], (6.05, 11.91), (6.05, 14.780), base[3]]
silver = metal("c3d2d2")
joint = metal("344958")
stone = "d8d6ce"
shadow = "61747b"


def build(m):
    def curtain(a, b, n, levels, retail=False):
        wall = m.wall(a, b)
        step = wall.length/n
        assert step > 1
        for j, (lo, hi) in enumerate(zip(levels, levels[1:])):
            assert hi-lo > 1
            for i in range(n):
                s = (i+.5)*step
                shades = ("486973", "527682", "60838a") if retail else (
                    "7298ac", "80a4b6", "769bae", "8aabb9", "7096a9")
                tint = shades[(i//2 + j*2 + i*j//6) % len(shades)]
                wall.panel(s, lo+.09, step-.066, hi-lo-.17,
                           room_window(tint, *wall.pt(s, lo)), .052)
                if m.detail and not retail:
                    wall.panel(s, lo+.1, step-.09, .35, glass("688898"), .082)
            if m.detail:
                wall.panel(wall.length/2, hi-.065, wall.length, .058, silver, .09)
        for i in range(1, n):
            if retail or m.detail:
                wall.box(step*i, levels[0], .105 if retail else .055,
                         .19 if retail else .10, levels[-1]-levels[0], silver, .045)
        return wall

    def precast(a, b, z, top, bays):
        w = m.wall(a, b)
        width = w.length/bays
        assert width > .45
        w.panel(w.length/2, z, w.length, top-z, stone, .046)
        for i in range(1, bays):
            w.panel(i*width, z, .07, top-z, "a2aaa9", .084)
            if m.detail and i % 4:
                for d in (-.21, .21):
                    w.panel(i*width+d, z, .046, top-z, "b4b9b4", .084)
        for k in range(1, 8):
            w.panel(w.length/2, z+k*(top-z)/8, w.length, .06, shadow, .101)
        return w

    # Three-level street pavilion and the long suspended entrance canopy.
    podium = 15.6
    m.prism(base, 0, podium, joint, "a8ae9b")
    for i, n in ((0, 10), (1, 11), (3, 12)):
        w = curtain(base[i], base[(i+1)%4], n, [.42, 6.2, 10.9, podium], True)
        w.box(w.length/2, 0, w.length, .25, .42, silver)
        w.panel(w.length/2, 6.1, w.length, .56, metal("82979f"), .156)
    precast(base[2], base[3], 0, podium, 18)
    east = m.wall(base[1], base[2])
    for s in (9.98, 24.25):
        east.box(s, .12, 4.1, .48, 3.54, joint, .12)
        for side in (-1, 1):
            east.panel(s+side*.94, .23, 1.76, 3.21, glass("315261"), .42)
            if m.detail:
                east.box(s+side*.18, .95, .06, .16, 1.26, silver, .45)
        east.box(s, .08, 4.3, 1.08, .14, stone, .48)
    east.box(17.1, 3.66, 23, 3.3, .15, clear_glass("abcbd2"), 1.57)
    east.box(17.1, 3.62, 23.2, .15, .23, silver, 3.19)
    for i in range(13):
        east.box(5.7+1.9*i, 3.8, .105, 3.24, .16, silver, 1.56)
    if m.detail:
        for i in range(8):
            s = 7+i*3
            east.box(s, podium, 2.76, 1.26, .29, "978f80", -1.12)
            for j in range(3):
                m.column(*east.xy(s-.8+j*.8, -1.12), podium+.29,
                         .48, .28+.09*((i+j)%3), ("74805b", "829468")[j%2], 7, upper=.34)

    # Diagonal office plate, pale ribbed core and translucent-looking crown.
    deck = 46.4
    m.prism(tower, podium, deck, joint, "c6c5bc")
    floors = [podium+i*4.4 for i in range(8)]
    for a, b, n, split in ((tower[0], tower[1], 17, 1),
                            (tower[1], tower[2], 15, .83),
                            (tower[4], tower[0], 16, .8114)):
        p = tuple(x+(y-x)*(1-split) for x,y in zip(a,b)) if a == tower[4] else a
        q = tuple(x+(y-x)*split for x,y in zip(a,b)) if a != tower[4] else b
        curtain(p, q, n, floors)
        if p != a:
            precast(a, p, podium, 51, 5)
        if q != b:
            precast(q, b, podium, 51, 4)
        w = m.wall(p, q)
        w.box(w.length/2, deck, w.length, .23, 3.62, glass("88acb7"))
        for i in range(n+1):
            if m.detail or i in (0, n):
                w.box(i*w.length/n, deck, .09, .32, 3.7, silver)
            else:
                w.panel(i*w.length/n, deck, .09, 3.62, silver, .16)
        w.box(w.length/2, 50.02, w.length, .33, .12, joint)
        if m.detail:
            for i in range(n):
                w.panel((i+.5)*w.length/n, 49.22, w.length/n-.14, .58,
                        glass("73959e"), .16)
    precast(tower[2], tower[3], podium, 51, 2)
    north = precast(tower[3], tower[4], podium, 51, 19)
    for s in (3.6, 10.4, 16.9):
        north.panel(s, 20, .69, 25.9, glass("648291"), .143)

    # Stepped mechanical enclosure follows both oblique walls back to the core.
    plant = [(-12.4, -3.7), (1.8, -3.7), (.7, 5.4), (8.386, 5.4),
             tower[2], tower[3], tower[4], (-19.46, 8.86), (-16, 8.86)]
    m.prism(plant, deck, 51, "b5b8b3", "e1ded2")
    m.box(-4.3, 8.2, 51, 5.4, 6.7, 2.04, "b8bab6", top="e8e5d9", bottom=False)
    m.box(-5.5, -10, deck, 6.5, 6.7, 2.65, shadow, top="acb5b3", bottom=False)
    for y in (-11.59, -8.41):
        m.column(-5.5, y, 49.05, 1.51, .27, silver, 14)
        m.column(-5.5, y, 49.32, 1.27, .07, joint, 14)
        if m.detail:
            for i in range(4):
                m.box(-5.5, y, 49.39+i*.025, 2.53, .22, .025, silver, i*.785)
    m.box(5.9, -10.2, deck, 2.6, 6, 2.1, "ced1c8", .344, bottom=False)
    if m.detail:
        for a, b in zip(plant[:2], plant[1:3]):
            wall = m.wall(a, b)
            wall.panel(wall.length/2, 47.3, wall.length-1.5, 2.6, shadow, .06)
            for j in range(9):
                wall.panel(wall.length/2, 47.4+.28*j, wall.length-1.4, .11, silver, .12)
        for i in range(6):
            m.box(5.16+i*.31, -10.2, 48.5, .15, 4.65, .12, shadow, .344, bottom=False)
        for i in range(4):
            m.column(-4+i*.78, -1.6, 51, .21, 1.26, shadow, 8)
        for i in range(10):
            m.box(-19+i*2.25, 13.55, 51, .51, .53, .36, silver, bottom=False)
