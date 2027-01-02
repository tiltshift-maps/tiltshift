"""Fulton Mall, between the wide modern clinic and the curved crown at 465."""
from art import brick, glass, metal, window, room_window

PLACE = dict(name="463 Fulton Street", at=[-73.98659905, 40.69137992],
             angle=-27.16, group="building", replace=[[0, 0, 2, 2]],
             view=[0, -8.75, 8.75, 21.04, 55, 21], frame=320)


def build(m):
    left, right = -2.725, 2.743
    red, wine = brick("b26b52"), brick("8f3940")
    flank = brick("936652")
    zinc, bronze = metal("858789"), metal("534c42")
    ivory, shadow = "e6dfcc", "443632"
    fine = m.detail

    def block(a, b, front, back, low, high, paint, cap=None):
        assert b > a and back > front and high > low
        m.box((a+b)/2, (front+back)/2, low, b-a, back-front, high-low, paint, top=cap)

    def strip(x, width, y, depth, z, height, paint):
        block(x-width/2, x+width/2, y, y+depth, z, z+height, paint)

    # Registered roof faces. Leave real recesses for the shop and sash.
    for start, end, height, roof in ((-8.68, 2, 13.8, "dedbd0"),
                                      (2, 6.15, 7.9, "bdbab0"),
                                      (6.15, 8.895, 4.8, "a39e91")):
        if start < 0:
            block(left, right, start, end, -.45, 12.08, flank)
            m.prism([(-2.65,start), (right,start), (right,end), (left,end),
                     (left,-8.47), (-2.65,-8.47)], 12.08, 12.25, flank)
            block(left, right, start, end, 12.25, height, flank, roof)
        else:
            block(left, right, start, end, -.45, height, flank, roof)
        for a in (left+.01, right-.16):
            block(a, a+.15, start, end, height, height+.16, "aba49a", "e3dfd2")
        block(left+.16, right-.16, end-.14, end, height, height+.13, "93877a")
    # Narrow relief where the 461 parapet cap crosses the west face.
    # The recessed backing above is set back separately from the street skin.
    centers = (-1.79, 0, 1.79)
    for z, top, tint in ((3.18, 5.28, wine), (6.87, 7.97, wine),
                         (9.92, 11.04, red), (12.94, 13.95, red)):
        block(left, right, -8.895, -8.68, z, top, tint)
    for level, (z, top, tint) in enumerate(((5.28, 6.87, wine),
                                             (7.97, 9.92, red), (11.04, 12.94, red))):
        h = top-z
        for a, b in ((left, -2.23), (-1.35, -.44), (.44, 1.35), (2.23, right)):
            if a == left and level == 2:
                for low, high, edge in ((z, 12.08, left), (12.08, 12.25, -2.65), (12.25, top, left)):
                    block(edge, b, -8.895, -8.68, low, high, tint)
            else:
                block(a, b, -8.895, -8.68, z, top, tint)
        for i, x in enumerate(centers):
            strip(x, .97, -8.99, .30, z-.085, .085, "af9180" if level else ivory)
            if level:
                # Filled openings with staggered CMU joints and segmental heads.
                strip(x, .88, -8.84, .16, z, h, "d2c7b7" if fine else "999188")
                if fine:
                    for row in range(7):
                        edges = (-.44, -.21, .22, .44) if row % 2 else (-.44, 0, .44)
                        for j, (a, b) in enumerate(zip(edges, edges[1:])):
                            block(x+a+.012, x+b-.012, -8.86, -8.84,
                                  z+row*h/7+.013, z+(row+1)*h/7-.013,
                                  ("948d84", "a59c90", "938f89")[(i+row+j)%3])
            else:
                pane = window("596574") if i == 1 else glass(("47525b","536472","495662")[i])
                strip(x, .88, -8.76, .08, z, h, pane)
                for dx in (-.39, .39):
                    strip(x+dx, .10, -8.85, .09, z, h, ivory)
                for dz in (0, .72, h-.08):
                    strip(x, .68, -8.84, .08, z+dz, .08, ivory)
                if fine:
                    for dx in (-.116, .116):
                        strip(x+dx, .026, -8.8, .04, z+.8, h-.88, "bfb9aa")
            count = 9 if fine else 3
            for j in range(count):
                def point(k, outer):
                    t = 2*k/count-1
                    return (x+t*(.53 if outer else .44), -8.92,
                            top-.035+.10*(1-t*t)+outer*.17)
                m.quad(point(j,0), point(j+1,0), point(j+1,1), point(j,1),
                       ("bc765b" if j%2 else "a65c44") if level else "813236")
                a, b = point(j,1), point(j+1,1)
                m.quad(a, b, (b[0], -8.895, b[2]), (a[0], -8.895, a[2]), tint)
    block(-2.70, 2.72, -8.98, -8.63, 13.95, 14.04, zinc)
    block(-2.69, 2.71, -9.0, -8.89, 4.83, 5.2, "a69388")

    # Recessed double entrance flanked by deeper, square display vitrines.
    for sign in (-1, 1):
        x = sign*1.73
        strip(x, 1.66, -8.91, .23, -.25, .48, bronze)
        strip(x, 1.66, -8.88, .20, .23, 2.95, glass("42555b"))
        for offset in (-.79, .79):
            strip(x+offset, .08, -8.95, .07, .23, 2.95, bronze)
        strip(sign*2.64, .16, -8.93, .25, -.28, 3.46, shadow)
        strip(sign*.45, .90, -8.71, .03, .04, 2.25, glass("344044"))
        strip(sign*.45, .9, -8.78, .10, -.22, .26, zinc)
        if fine:
            for z in (.58, 1.12, 1.66, 2.65):
                strip(x, 1.58, -8.92, .04, z, .04, "ac956c")
            strip(sign*.12, .035, -8.81, .1, .84, .52, "c7b896")
    for x in (-.86, 0, .86):
        strip(x, .065, -8.76, .05, .04, 2.25, bronze)
    strip(0, 1.8, -8.76, .08, 2.29, .095, bronze)
    strip(0, 1.8, -8.73, .05, 2.385, .795, glass("68645b"))
    strip(0, 5.38, -9.24, .345, 3.18, 1.65, metal("105342"))
    if fine:
        for z in (3.19, 4.76):
            strip(0, 5.36, -9.27, .03, z, .05, metal("b4a27c"))
        for x in (-1.7, 1.7):
            strip(x, 1.5, -9.05, .15, 3.10, .08, bronze)

    # Back elevations above the two progressively lower service roofs.
    for y, z in ((2, 8.58), (2, 11.52), (6.15, 5.54)):
        for x in (-1.43, .16, 1.63):
            strip(x, .82, y, .06, z, 1.51, room_window("495460", x, y, z+.755))
            strip(x, .96, y, .14, z-.09, .09, "bc9e84")
            if fine:
                strip(x, .82, y+.06, .04, z+.76, .06, bronze)
                strip(x, .96, y, .09, z+1.51, .16, "825341")
    block(-1.86, -.75, 8.895, 8.99, .02, 2.56, bronze)
    # Low penetrations on the pale roof, no tall plant.
    for x, y, radius in ((-1.67, -1.15, .12), (-1.32, -1.46, .09),
                         (.83, -4.4, .105), (1.79, -2.06, .13)):
        m.column(x, y, 13.8, radius, .39, zinc, 8)
        m.column(x, y, 14.19, radius+.05, .06, bronze, 8)
    block(-1.95, -1.18, 4.62, 5.56, 7.9, 8.22, zinc, "ddd9c8")
