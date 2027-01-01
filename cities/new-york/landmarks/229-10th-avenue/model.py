"""229 Tenth Avenue. Local +X points out to the avenue."""
from art import brick, metal, window, glass

PLACE = dict(name="Taglialatella Galleries", group="building",
             at=[-74.00420123, 40.74821646], angle=-28.905508,
             replace=[[0, 0, 2, 2]], frame=400, view=[13, -.38, 4.45, 21.65, 66, -65],
             detail=52)

# Match 227 through the surveyed party-wall endpoint, then follow the yard.
BACK = [(-15.226, -3.819), (-.758, -3.812)]
# The taller northern neighbor remains on its registered CityGML edge.
NORTH = [(12.477, 3.083), (-5.789, 3.064), (-14.658, 3.092),
         (-15.225, 3.819)]
FRONT = [(15.225, -3.812), (15.226, 3.056)]
CLAY = brick("974831")
IRON = metal("733c32")
FRAME = metal("303439")


def build(m):
    box = m.box
    # Storefront reveal cut into the ground storey behind two brick piers.
    recess = [FRONT[0], (15.225, -3.54), (14.53, -3.54),
              (14.53, 2.79), (15.226, 2.79), FRONT[1]]
    m.prism(BACK + recess + NORTH, 0, 3.57, CLAY, cap=False)
    m.prism(BACK + FRONT + NORTH, 3.57, 8.34, CLAY, cap="aaa59b")
    box(14.88, -.38, 3.51, .72, 6.33, .07, FRAME)
    box(14.87, -.38, 0, .71, 6.33, .09, "b9b3a6")
    for y, width in [(-3.48, .13), (-2.31, .22), (2.73, .13)]:
        box(14.88, y, .09, .74, width, 3.42, FRAME)
    box(14.69, -2.89, .09, .095, .94, 3.42, metal("515357"))
    # One occupied display bay and one light above the landing.
    for i, (y, width) in enumerate([(-1.38, 1.6), (.24, 1.6),
                                    (1.49, .86), (2.30, .73)]):
        tint = window("9aafb0") if i == 1 else glass("69858a")
        box(14.60, y, .12, .06, width, 3.37, tint)
        box(14.65, y, .1, .08, width, .09, FRAME)
        if m.detail:
            box(14.65, y - width/2, .11, .05, .026, 3.37, metal("485959"))
    if m.detail:
        for y in [-2.54, 1.83]:
            box(14.78, y, .98, .09, .042, .51, metal("c2b49b"))
        for y in [2.02, 2.54]:
            for z in [.18, 3.35]:
                box(14.67, y, z, .06, .18, .08, FRAME)

    # Soldier course, deeply framed five-light opening and corbelled head.
    box(15.245, -.38, 3.91, .075, 6.80, .24, "883e2d")
    if m.detail:
        for i in range(68):
            box(15.285, -3.73+i*.1, 3.92, .026, .015, .22, "bb7961")
    box(15.25, -.38, 4.99, .11, 4.44, 2.1, FRAME)
    for i in range(5):
        y = -.38 + (i-2)*.86
        pane = window("95acb1") if i == 3 else glass("65808c")
        box(15.319, y, 5.08, .045, .785, 1.91, pane)
        if m.detail:
            box(15.36, y-.417, 5.025, .065, .055, 2, FRAME)
    box(15.305, -.38, 4.96, .25, 4.5, .09, IRON)
    for i in range(5 if m.detail else 1):
        box(15.25, -.38, 8.28-i*.122, .13, 6.83, .078, "ad5940")

    # Cantilevered escape, horizontal rails, offset ladder and roof return.
    box(15.71, .08, 4.74, 1, 3.89, .13, IRON)
    for y in [-1.83, -.52, .76, 1.99]:
        box(16.17, y, 4.87, .052, .052, 1.03, IRON)
        if m.detail:
            box(15.71, y, 4.65, .95, .067, .09, IRON)
    for z in [5.02, 5.23, 5.44, 5.65, 5.86]:
        box(16.17, .08, z, .046, 3.85, .043, IRON)
        for y in [-1.83, 1.99]:
            box(15.72, y, z, .9, .043, .043, IRON)
    for y in [-.40, .11]:
        box(16.26, y, 4.37, .065, .053, 3.07, IRON)
        m.beam((16.26, y, 5.9), (15.46, y, 8.96), .039, IRON, 6)
        box(15.26, y, 8.93, .42, .055, .06, IRON)
    for i in range(16):
        z = 4.4+i*.29
        box(16.26-max(0, z-5.9)*.8/3.06, -.145, z, .041, .52, .039, IRON)

    # Flat membrane, slim coping and service cluster toward the High Line.
    ring = BACK + FRONT + NORTH
    for a, b in zip(ring, ring[1:] + ring[:1]):
        wall = m.wall(a, b)
        wall.box(wall.length/2, 8.34, wall.length, .135, .19, "82685b", out=-.07)
    if m.detail:
        for x in range(-14, 15, 2):
            box(x, -.38, 8.342, .032, 6.52, .016, "898982")
    for y in [-2.48, .02, 1.93]:
        box(-13.38, y, 8.34, 2.12, 1.27, .13, FRAME)
        box(-13.38, y, 8.47, 1.96, 1.11, .5, metal("b7b7a9"))
        for x in [-13.84, -12.92]:
            m.column(x, y, 8.97, .365, .06, FRAME, 12)
            if m.detail:
                m.column(x, y, 9.03, .105, .03, "91918b", 8)
    box(-10.94, .04, 8.34, 2.95, .63, .29, metal("c5beb1"))
    for y in [-2.52, 1.85]:
        m.column(-9.16, y, 8.34, .17, .72, "81796e", 8)
