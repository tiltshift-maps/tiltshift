"""505–507 W 23rd. Local x runs east along the street."""
from art import ashlar, brick, glass, leaf, metal, room_window

PLACE = dict(name="505–507 West 23rd Street", group="building",
             at=[-74.00439285, 40.74801318], angle=-28.93,
             replace=[[0, 0, 4, 4]], view=[0, -3, 7.1, 20.86, 43, -4])

iron = metal("302e30")
zinc = metal("98a4a0")
ivory = "eee3ce"
sage = "859e8c"


def build(m):
    # West edge follows command 309. East meets the staggered gallery profile.
    ring = [(-6.01, -5.97), (6.60, -5.97), (6.58, -4.08),
            (6.58, 5.98), (-6.06, 5.98)]
    m.prism(ring, 0, 12.81, brick("945445"), "d4cdc0")
    front = m.wall(*ring[:2])
    back = m.wall(ring[-2], ring[-1])
    front.panel(6.30, 3.24, 12.59, 9.12, ashlar("be5e43"), .025)
    front.panel(6.30, 0, 12.59, 3.24, sage, .025)

    def sash(wall, x, z, width, height, sill=True):
        paint = room_window("45606a", *wall.pt(x, z))
        wall.panel(x, z-.07, width+.17, height+.16, "422f2b", .055)
        wall.panel(x, z, width, height, paint, .091)
        if m.detail:
            wall.panel(x, z+height*.48, width, .07, iron, .13)
            for dx in (-width/2, width/2):
                wall.panel(x+dx, z, .055, height, iron, .13)
        if sill:
            wall.box(x, z-.11, width+.27, .22, .11, ivory, .09)

    for i in range(6):
        x = 1.04+2.10*i
        for z in (6.94, 9.99):
            sash(front, x, z, .91, 1.76)
        if i < 3:
            sash(front, x, 3.72, .92, 1.81, False)
        for z in (3.94, 6.94, 9.99):
            sash(back, x, z, .89, 1.66, m.detail)
    for x in (2, 5, 8, 11):
        sash(back, x, .85, 1.25, 1.83, False)
    front.box(9.48, 5.98, 5.59, .24, .17, ivory, .08)
    front.panel(9.48, 3.55, 5.52, 2.38, iron, .06)
    for i in range(4):
        x = 7.44+i*1.36
        front.panel(x, 3.64, 1.28, 2.17,
                    room_window("58737a", *front.pt(x, 3.64)), .10)
        if m.detail:
            front.panel(x, 4.66, 1.28, .055, iron, .14)
    if m.detail:
        front.box(5.24, 6.95, .55, .42, .34, "d5c9b5", .25)
        for j in range(4):
            front.panel(5.24, 7+j*.065, .42, .032, iron, .48)

    # Folding shop windows, central vestibule and narrow service and stair entries.
    for x, width, panes in ((2.33, 3.76, 4), (5.12, 1.26, 2),
                            (7.91, 2.42, 3), (9.99, 1.02, 1), (11.62, 1.05, 1)):
        front.panel(x, .05, width, 2.50, "384842", .07)
        for j in range(panes):
            u = x+width*((j+.5)/panes-.5)
            front.panel(u, .10, width/panes-.09, 2.35, "607764", .11)
            front.panel(u, .51, width/panes-.18, 1.85, glass("34494c"), .15)
            if m.detail:
                front.panel(u, 2.04, width/panes-.16, .065, sage, .19)
                front.panel(u, .93, .045, .36, "dabc81", .20)
    front.box(5.13, 2.59, 2.35, .23, .56, "b7b59c", .12)
    front.box(4.77, 2.98, 9.28, .33, .34, leaf("375637"), .29)
    for x in (4.13, 6.10):
        front.box(x, .13, .31, .36, 2.94, leaf("385933"), .30)
    if m.detail:
        for i in range(67):
            x, z = (.27+i*.20, 3.12) if i < 46 else (
                (4.13, 6.10)[i%2], .39+(i-46)//2*.25)
            front.box(x, z-.09+(i*7%5)*.047, .20, .20, .22,
                      leaf(("547643", "779651", "345431")[i%3]), .48)
            front.box(x+.04, z+(i*3%7)*.036, .105, .095, .105,
                      (ivory, "efa145", "d56a65", "f5cf87", "eedcec")[i%5], .60)

    # Paired pressed-metal cornice panels with a doubled central bracket.
    for z, d, h, color in ((12.26,.24,.55,zinc), (12.18,.32,.09,"ccd0bc"),
                           (12.76,.54,.14,"b5beb0"), (12.90,.65,.09,zinc)):
        front.box(6.3, z, 12.61, d, h, color, d/2)
    for x in (.28,2.25,4.22,6.07,6.53,8.38,10.35,12.32):
        front.box(x, 12.12, .19, .44, .66, zinc, .26)
        if m.detail:
            front.box(x, 12.05, .23, .29, .16, "bec5b6", .20)
            front.box(x, 12.62, .29, .54, .13, "d6dbce", .31)
    if m.detail:
        for x in (1.27,3.24,5.15,7.46,9.36,11.33):
            front.panel(x, 12.37, 1.49, .29, "7b8984", .27)
            front.panel(x, 12.41, 1.41, .21, "acb7ad", .30)

    # Two straight flights climb toward the second bay.
    for z in (3.50, 6.55, 9.60):
        front.box(3.02, z, 3.53, 1.08, .11, iron, .59)
        front.box(3.02, z+1, 3.53, .06, .065, iron, 1.11)
        for i in range(21 if m.detail else 5):
            front.box(1.28+3.48*i/(20 if m.detail else 4), z+.10,
                      .037, .045, .91, iron, 1.11)
        for x in (1.28,4.76):
            front.box(x, z+1, .06, 1.09, .065, iron, .58)
            m.beam(front.pt(x, z-.67), front.pt(x, z, 1.08), .047, iron, 4)
        if z < 9:
            for d in (.29,.87):
                m.beam(front.pt(1.55,z+.11,d), front.pt(3.20,z+3.06,d), .064, iron, 4)
            if m.detail:
                for i in range(13):
                    front.box(1.60+i*.13, z+.22+i*.22, .18, .63, .05, iron, .58)
    # Pale roof with a central division, twin hatches and a service duct.
    for x in (-5.92, .24, 6.46):
        m.box(x, 0, 12.81, .19, 11.94, .17 if x==.24 else .34, "ada49a")
    m.box(.26, 5.87, 12.81, 12.57, .20, .31, "b7a390")
    for x in (-2.88, 3.42):
        m.box(x, .32, 12.81, 1.54, 1.65, .24, "b3a493")
        m.box(x, .32, 13.05, 1.32, 1.43, .14, metal("73665c"))
        if m.detail:
            for y in (-3.1, -1.94, 2.53, 4.31):
                m.box(x, y, 12.81, 5.97, .06, .045, "bcb9b1")
    m.box(5.62, -.47, 12.81, .99, 3.12, .62, metal("ede6d7"))
    m.box(5.62, -.35, 13.43, .65, 1.5, .06, metal("756f66"))
    for y in (2.2, 3, 3.8):
        m.column(-5.28, y, 12.81, .18, .52, zinc, 8)
        m.column(-5.28, y, 13.33, .26, .10, iron, 8)
