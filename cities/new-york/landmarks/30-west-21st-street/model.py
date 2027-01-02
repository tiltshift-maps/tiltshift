"""Buchman & Fox loft, south side of West 21st. Local +Y faces the street."""
from art import ashlar, brick, metal, room_window

PLACE = dict(name="30 West 21st Street", group="building",
             at=[-73.9923664, 40.74082016], angle=-28.93,
             frame=365, replace=[[0, 0, 3, 3]], view=[0, 3, 24, 19.04, 31, 170])

cream = ashlar("e7d5b9")
buff = brick("dac5a5")
edge = "f5e5ca"
shadow = "af9373"
bronze = metal("644333")
iron = metal("302f33")
rust = brick("9c6451")
zinc = metal("898986")


def build(m):
    # The west return follows the slight skew of the adjoining generated wall.
    m.prism([(-7.34, -12.72), (7.336, -12.72), (7.336, 12.46),
             (-7.30, 12.46), (-7.36, -6.4)], 0, 46.84, rust, cap="b6aea2")
    front = m.wall((0, 12.46), (-1, 12.46))

    def relief(x, z, w, h, depth, paint):
        assert min(w, h, depth) > 0
        # Start mouldings just behind the visible face of the substrate.
        inset = 0 if w >= 14.6 or depth <= .225 else .15
        front.box(x, z, w, depth-inset, h, paint, (depth+inset)/2)

    def sash(wall, x, z, w, h, out, split=.5, twin=False):
        assert w > .3 and h > .4 and out > 0
        paint = room_window("527181", *wall.pt(x, z))
        wall.panel(x, z, w, h, iron, out)
        wall.panel(x, z+.11, w-.20, h-.22, paint, out+.04)
        if m.detail:
            wall.panel(x, z+split*h, w-.20, .085, iron, out+.075)
            if twin:
                wall.panel(x, z+.11, .085, h-.22, iron, out+.08)

    # The stone base has two segmental heads flanking a steel shopfront.
    relief(0, 0, 14.60, 9.6, .17, cream)
    for side in (-1, 1):
        x = side*5.32
        for dx in (-1.48, 1.48):
            relief(x+dx, 0, .88, 5.49, .32, cream)
            relief(x+dx, 0, .89, .86, .37, "443a36")
            relief(x+dx, 4.19, .32, 1.03, .53, shadow)
            relief(x+dx, 5.13, .49, .21, .61, edge)
        sash(front, x, .08, 2.08, 3.96, .24, .68, True)
        for j in range(-4, 4):
            def head(k, rise):
                return front.pt(x+.26*k, 4.04+.34*(1-(k/4)**2)+rise, .35)
            m.quad(head(j, 0), head(j+1, 0), head(j+1, .22), head(j, .22), shadow)
            m.quad(front.pt(x+.26*j, 4, .25), front.pt(x+.26*(j+1), 4, .25),
                       head(j+1, 0), head(j, 0), iron)
        relief(x, 4.32, .44, .62, .47, edge)
        relief(x, 5.36, 3.85, .21, .67, cream)
        sash(front, x, 5.65, 2.02, 3.38, .23, .73, True)
    relief(0, 0, 7.7, 5.53, .21, iron)
    for x in (-2.88, -1.44, 0, 1.44, 2.88):
        sash(front, x, .15, 1.44, 4.45, .26, .71, x == 0)
        if m.detail:
            relief(x+.68, .12, .10, 4.59, .39, iron)
    for x in (-2.72, 0, 2.72):
        sash(front, x, 5.58, 2.68, 3.45, .24, .73, x == 0)
    relief(0, 9.18, 14.61, .49, .49, cream)
    relief(0, 9.67, 14.61, .15, .62, edge)

    # Seven tiers of bronze-framed loft glazing between the coursed piers.
    relief(0, 9.82, 14.60, 25.06, .18, buff)
    relief(0, 9.82, 7.54, 24.56, .225, bronze)
    for i in range(7):
        z = 9.82 + i*3.54
        for side in (-1, 1):
            x = side*5.44
            sash(front, x, z+.38, 1.76, 2.52, .23)
            relief(x, z+.21, 2.05, .17, .45, cream)
            if m.detail:
                for dx in (-.84, .84):
                    relief(x+dx, z+.07, .22, .14, .37, shadow)
                for j in range(7):
                    front.panel(x, z+.05+j*.50, 3.57, .052, shadow, .21)
            if not i:
                relief(x, z+2.90, 2.28, .21, .46, cream)
                relief(x, z+2.84, .43, .43, .53, edge)
        for x in (-2.76, -.92, .92, 2.76):
            sash(front, x, z+.16, 1.77, 2.93, .27)
        for x in (-1.84, 0, 1.84):
            relief(x, z+.04, .16, 3.13, .42, bronze)
            if m.detail:
                relief(x, z+2.97, .26, .18, .49, shadow)
        if i < 6:
            relief(0, z+3.18, 7.56, .28, .43, bronze)
            relief(0, z+3.46, 7.59, .10, .54, "a2764c")
            if m.detail:
                for k in range(-16, 17):
                    front.panel(k*.22, z+3.2, .065, .21, "986944", .475)
        if i:
            relief(0, z+.56, 7.53, .07, .55, iron)
            for k in range(-16, 17, 1 if m.detail else 8):
                front.panel(k*.225, z+.14, .056, .42, iron, .52)

    # Cartouche, five openings per floor and two deep bracket tables.
    relief(0, 34.88, 14.6, 11.96, .22, cream)
    relief(0, 34.39, 14.61, .31, .54, edge)
    relief(0, 34.12, 1.94, .44, .59, cream)
    m.ellipsoid(0, 13.03, 34.42, .59, .33, .53, shadow, 10, 5)
    for i in range(3):
        z = 34.88 + i*3.93
        for j in range(-2, 3):
            x = j*2.76
            sash(front, x, z+.43, 1.75, 2.58, .28)
            relief(x, z+.26, 1.99, .17, .48, edge)
            if i == 1:
                relief(x, z+2.93, .45, .43, .49, shadow)
                relief(x, z+3.38, 1.88, .22, .37, edge)
        if i != 1:
            for j in range(6):
                x = (j-2.5)*2.76
                relief(x, z+1.16, .56, 2.24, .58, cream)
                relief(x, z+2.37, .48, 1.03, .83, edge)
                relief(x, z+3.11, .68, .29, 1.02, cream)
                if m.detail:
                    relief(x, z+1.04, .69, .21, .68, shadow)
                    relief(x, z+1.39, .27, 1.09, .66, edge)
                    relief(x, z+2.67, .31, .25, .91, shadow)
            relief(0, z+3.40, 14.61, .35, 1.19, cream)
            relief(0, z+3.75, 14.61, .17, 1.33, edge)
            if m.detail:
                for j in range(-27, 28):
                    front.panel(j*.26, z+3.28, .12, .12, edge, 1.13)

    rear = m.wall((0, -12.72), (1, -12.72))
    west = m.wall((-7.36, -6.4), (-7.34, -12.72))
    for i in range(12):
        z = ([1, 5.99][i] if i < 2 else
             10.27+(i-2)*3.54 if i < 9 else 35.31+(i-9)*3.93)
        for x in (-5.74, -3.58, -1.42, 1.42, 3.58, 5.74):
            sash(rear, x, z, 1.3, 2.36, .045)
            if m.detail:
                rear.panel(x, z-.12, 1.55, .12, shadow, .11)
        for x in (1.59, 4.32):
            sash(west, x, z, 1.27, 2.36, .045)
    roof(m)


def roof(m):
    for x in (-7.12, 7.16):
        m.box(x, 0, 46.84, .32, 25.44, .96, cream)
    for y in (-12.56, 12.56):
        m.box(.02, y, 46.84, 13.96, .32, .96, cream)
    m.box(5.96, 4.08, 46.84, 2.64, 8.70, 3.26, rust, top=zinc)
    m.box(5.69, -8.85, 46.84, 2.46, 6.27, 2.27, cream, top=zinc)
    m.box(2.73, -8.56, 46.84, 1.71, 4.57, .63, zinc, top=edge)
    for x in (2.72, 4.08, 5.44):
        m.box(x, -.81, 46.84, 1.23, .93, .93, zinc)
        m.column(x, -.81, 47.77, .33, .12, iron, 8)
    # Small round service tank on an enclosed base.
    x, y = 5.30, -3.88
    m.box(x, y, 46.84, 2.85, 2.93, 1.83, iron)
    m.column(x, y, 48.67, 1.38, 2.93, "967457", 16)
    m.column(x, y, 51.60, 1.41, .53, "726355", 16, upper=.14)
    if m.detail:
        for z in (48.79, 49.45, 50.47, 51.46):
            m.column(x, y, z, 1.41, .075, iron, 16)
        for i in range(4):
            m.box(5.96, 1.15+i*1.89, 50.10, 1.84, 1.44, .18, iron, top=zinc)
        for x in (-5.48, -3.4, -1.32):
            m.box(x, 9.67, 46.84, 1.76, 1.09, .87, zinc, top="d5d6cb")
