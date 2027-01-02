"""Two surviving floors of Zobel's store and loft, seen from East 17th."""
from art import brick, metal, glass, window, room_window

PLACE = dict(name="3 East 17th Street", group="building",
             at=[-73.99159106, 40.73787765], angle=-28.899415,
             replace=[[0, 0, 3, 6]],
             view=[0, -10.7, 3.5, 21.5, 28, 31], frame=400)

F = -12.204
W = 3.952
stone, trim, base = "d7c7af", "f3e6cf", "ad9e8d"
iron = metal("282e34")
zinc = metal("797b79")


def build(m):
    # Front modules use depth measured inward from the building line.
    def front(x, depth, z, w, d, h, color):
        m.box(x, F+depth+d/2, z, w, d, h, color)

    # CityGML 182 and the low wing of 184 share the first bend.
    bends = (-4.1265, 11.4263)

    def west(y):
        if y < bends[0]:
            return -3.4007 - .002783*(y-bends[0])
        if y < bends[1]:
            return -3.4007 - .001196*(y-bends[0])
        return -3.4193 + .00802*(y-bends[1])

    def fitted(a, b, right, z, h, paint, inset=0, cap=None):
        ys = [a, *(y for y in bends if a < y < b), b]
        left = [(west(y)+inset, y) for y in ys]
        edge = ([(right, a), (right, b)] if right is not None
                else [(x+.17, y) for x, y in left])
        m.prism(edge + left[::-1], z, z+h, paint, cap=cap, bottom=True)

    fitted(F+.92, -F, W, 0, 8.135, brick("977969"), cap="665f59")
    for sign in (-1, 1):
        if sign < 0:
            x = (west(F)-2.472)/2
            fitted(F, F+.92, -2.472, 0, .86, base)
            fitted(F, F+.92, -2.472, .86, 6.57, stone)
            front(x, -.04, .82, -2.492-west(F), .04, .08, trim)
        else:
            x = 3.212
            front(x, 0, 0, 1.48, .92, .86, base)
            front(x, 0, .86, 1.48, .92, 6.57, stone)
            front(x, -.04, .82, 1.46, .04, .08, trim)
        # Pendant cartouches, reduced to a stepped leaf and shield.
        front(x, -.12, 7.13, .74, .12, .24, trim)
        front(x, -.11, 6.67, .43, .11, .46, base)
        if m.detail:
            for i, width in enumerate((.13, .21, .31, .39)):
                front(x, -.14, 6.23+i*.11, width, .14, .11, trim)
            for side in (-1, 1):
                front(x+side*.287, -.14, 6.87, .13, .14, .26, trim)
            front(x, -.17, 6.76, .29, .06, .32, trim)
            front(x, -.20, 6.82, .18, .03, .20, stone)
        # Doors sit back on either side of the projecting display.
        dx = sign*1.82
        front(dx, .56, 0, 1.304, .36, 3.38, iron)
        front(dx, .53, .33, 1.06, .03, 2.31, glass("485863"))
        front(dx, .53, 2.75, 1.06, .03, .51, glass("71808a"))
        if m.detail:
            front(sign*1.44, .47, .92, .036, .06, 1.26, zinc)
            front(dx, .02, 0, 1.30, .54, .055, base)
            front(dx, .02, 3.31, 1.304, .54, .07, iron)
    front(0, .06, 0, 2.336, .86, 3.38, iron)
    front(0, .018, .48, 2.11, .042, 2.49, window("72888d"))
    if m.detail:
        for z in (.18, .39, 3.05):
            front(0, .009, z, 2.30, .051, .05, metal("444444"))
        for side in (-1, 1):
            front(side*1.181, .15, .51, .026, .31, 2.43, glass("475059"))

    front(0, .16, 3.38, 4.944, .76, 1.02, stone)
    front(0, .12, 4.40, 4.944, .80, 2.68, iron)
    for i, x in enumerate((-1.62, 0, 1.62)):
        tint = room_window(("526773", "637987", "455964")[i], x, F+.20, 4.5)
        front(x, .08, 4.50, 1.49, .04, 2.46, tint)
    if m.detail:
        for x in (-2.43, -.81, .81, 2.43):
            front(x, .025, 4.43, .08, .095, 2.60, iron)
    front(0, 0, 7.08, 4.944, .92, .35, stone)
    # Projecting cloth and hanging valance, no lettering.
    y = F-.93
    for a, b, z, h in ((y, F+.16, 3.13, 4.52), (y, y+.035, 2.85, 3.13)):
        m.quad((-2.54,a,z), (2.54,a,z), (2.54,b,h), (-2.54,b,h), "b3a99c")
    if m.detail:
        for x in (-2.46, 2.46):
            m.beam((x, y, 3.13), (x, F+.2, 3.19), .025, iron)
        front(0, -.95, 2.84, 5.08, .055, .035, "dbd1ba")
    for z, depth, h, paint in ((7.43,.17,.13,trim), (7.56,.09,.33,stone),
                                (7.89,.25,.12,base), (8.01,.39,.125,trim)):
        fitted(F-depth, F+.92, W, z, h, paint)

    # Low coping, modest service plant and vent stacks on the shaded roof.
    fitted(F, -F, None, 8.135, .24, base)
    m.box(W-.085, 0, 8.135, .17, 24.408, .24, base)
    fitted(-F-.168, -F, W-.17, 8.135, .24, base, inset=.17)
    fitted(F, F+.168, W-.17, 8.135, .24, trim, inset=.17)
    for x, y in ((-1.75, 6.8), (.65, 9.35)):
        m.box(x, y, 8.135, 1.52, 2.10, .16, "504d49")
        m.box(x, y, 8.295, 1.32, 1.89, .66 if m.detail else .745, zinc)
        if m.detail:
            m.column(x, y+.24, 8.955, .47, .045, iron, 12)
            m.column(x, y+.24, 9, .17, .04, zinc, 8)
            for i in range(4):
                m.box(x, y-.96, 8.4+i*.13, 1.1, .03, .055, iron)
    for x, y in ((2.9, 1.7), (-2.95, -5.7)):
        m.column(x, y, 8.135, .135, .55, zinc, 8)
        m.column(x, y, 8.685, .21, .1, iron, 8)
    for x in (-2.35, 0, 2.35):
        for z in (1.1, 5.25):
            m.box(x, 12.24, z, 1.26, .072, 1.96, iron)
            m.box(x, 12.30, z+.1, 1.06, .048, 1.74, room_window("55666a", x, 12.3, z))
            if m.detail:
                m.box(x, 12.31, z-.11, 1.5, .212, .11, base)
                m.box(x, 12.35, z+1, 1.08, .052, .07, iron)
