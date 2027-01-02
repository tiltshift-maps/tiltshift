"""The western end of the Huber row, with its lowered entry and parlor oriel."""
from art import brick, glass, metal, room_window

PLACE = dict(name="361 West 22nd Street", at=[-74.00119214, 40.74577901],
             angle=-28.76154, group="building", frame=320, view=[0, -8.2, 8.45, 21.02, 47, -7],
             replace=[[0, 0, 1.6, 3]])

F = -9.601
R = 9.601
cream = "f2e7cf"
putty = "c9b59e"
shadow = "776458"
iron = metal("38383a")
stucco = "c59686"
roof = "605857"


def build(m):
    b = m.box
    # Collinear intermediate survey vertices coincide with adjoining rear walls.
    outline = [(-2.711, F), (2.710, F), (2.711, R), (-2.709, R),
               (-2.7093, 6.715), (-2.7098, 2.343)]
    m.prism(outline, 0, 15.109, brick("996e5c"), cap=roof)
    for low, high, paint in [(0, 2.63, "a77e6a"), (2.63, 15.109, stucco)]:
        m.quad((-2.71, F-.018, low), (2.71, F-.018, low),
               (2.71, F-.018, high), (-2.71, F-.018, high), paint)

    def front(x, z, w, d, h, color, out=0):
        b(x, F-out-d/2, z, w, d, h, color)

    def sash(x, y, z, h, w, sign, color):
        def layer(width, height, sill, offset, tint, depth=.04):
            b(x, y+sign*offset, sill, width, depth, height, tint)
        layer(w+.14, h+.1, z-.05, .045, shadow)
        layer(w+.085, h+.06, z-.03, .078, cream if sign < 0 else putty)
        layer(w, h, z, .105, color, .025)
        layer(w+.025, .055, z+h/2-.025, .129, cream)
        layer(w+.26, .095, z-.12, .09, putty, .22)
        if m.detail:
            if sign < 0:
                line = y-.13
                for dx in (-w/6, w/6):
                    m.wire((x+dx, line, z), (x+dx, line, z+h), .014, cream)
                for f in (.25, .75):
                    m.wire((x-w/2, line, z+h*f), (x+w/2, line, z+h*f), .014, cream)
            else:
                layer(w+.22, .115, z+h+.05, .065, "ba9580", .15)

    for row, (z, h) in enumerate(((.49, 1.69), (3.15, 2.22), (6.59, 1.94),
                                  (9.63, 1.82), (12.51, 1.47))):
        for col, x in enumerate((-1.76, -.04, 1.68)):
            if row > 1 or col < 2:
                sash(x, F, z, h, .79, -1, room_window("415763", x, F, z))
            sash(x, R, z, h*.91, .88, 1, room_window("475963", x, R, z))

    # Faceted multipane oriel in the old stoop opening.
    x = 1.68
    bay = [(x-.76, F), (x-.51, F-.48), (x+.51, F-.48), (x+.76, F)]
    m.prism(bay, 2.96, 3.16, putty, bottom=True)
    m.prism(bay, 3.16, 5.41, room_window("62747a", x, F, 3.15), cap=False)
    m.prism(bay, 5.41, 5.54, cream)
    for u, v in bay:
        b(u, v, 3.12, .092, .102, 2.32, cream)
    for a, c in zip(bay, bay[1:]):
        m.tri((*a, 5.54), (*c, 5.54), (x, F, 5.86), putty)
        for z in ([3.7, 4.25, 4.82] if m.detail else [4.25]):
            m.wire((*a, z), (*c, z), .025, cream)
    for dx in (-.17, .17):
        m.wire((x+dx, F-.49, 3.16), (x+dx, F-.49, 5.41), .022, cream)
    front(x, 2.78, .95, .29, .18, "ab836e")

    # Garden door with pilasters, projecting hood and low area fence.
    front(x, .03, 1.29, .055, 2.27, "433430")
    front(x, .08, 1.04, .045, 2.14, "603c30", .055)
    for side in (-1, 1):
        front(x+side*.62, .02, .16, .19, 2.22, putty)
        front(x+side*.62, 2.11, .22, .24, .13, cream)
        if m.detail:
            for z, ht in ((.27, .63), (1, 1.04)):
                front(x+side*.218, z, .36, .03, ht, "402d28", .10)
                front(x+side*.218, z+.045, .28, .025, ht-.09, "754e39", .13)
            front(x+side*.81, 1.98, .09, .17, .26, iron)
            front(x+side*.81, 2.02, .11, .09, .16, cream, .17)
    front(x, 2.24, 1.48, .21, .17, putty)
    front(x, 2.41, 1.64, .32, .08, cream)
    front(x, 0, 1.25, .59, .085, "847567")
    front(-.87, 0, 3.56, 1.52, .19, "887568")
    for i in range(7):
        b(-2.56+i*.56, F-1.45, .18, .055, .055, 1.05, iron)
    for z in (.33, 1.13):
        b(-.88, F-1.45, z, 3.4, .052, .047, iron)
    if m.detail:
        for i in range(24):
            u = -2.56+i*.14
            if i % 4:
                m.wire((u, F-1.45, .31), (u, F-1.45, 1.18), .016, iron)
        for u in (-1.76, -.04):
            for j in range(-3, 4):
                m.wire((u+j*.12, F-.19, .43), (u+j*.12, F-.19, 2.21), .016, iron)
            for z in (.56, 1.96):
                front(u, z, .98, .18, .038, iron)

    # Three recessed panels between four scroll-like consoles.
    front(0, 14.21, 5.4, .15, .09, putty)
    front(0, 14.3, 5.39, .105, .47, "b79b83")
    for u in (-1.66, 0, 1.66):
        front(u, 14.365, 1.34, .035, .31, shadow, .105)
        front(u, 14.405, 1.24, .025, .23, putty, .14)
    for u in (-2.49, -.83, .83, 2.49):
        front(u, 14.18, .17, .23, .59, cream)
        front(u, 14.43, .2, .175, .34, putty, .23)
        front(u, 14.63, .24, .14, .14, cream, .405)
    front(0, 14.77, 5.4, .54, .12, putty)
    front(0, 14.89, 5.41, .61, .105, cream)
    front(0, 14.995, 5.41, .63, .114, "927e70")
    if m.detail:
        for i in range(30):
            front(-2.465+.17*i, 14.705, .078, .13, .065, cream, .18)

    # Dark terrace, pale setback room and compact service fittings.
    b(0, -4.73, 15.109, 4.97, 8.76, .09, "795e51")
    for s in (-1, 1):
        b(s*2.61, 0, 15.109, .19, 19.2, .34, "936f60", top=putty)
    for y in (-9.48, 9.48):
        b(0, y, 15.109, 5.02, .19, .32, "96796a", top=putty)
    b(.32, 4.71, 15.109, 4.1, 6.22, 2.45, "a59888")
    b(.32, 4.71, 17.559, 4.26, 6.38, .15, "d5cdbc")
    for u in (-.94, .19, 1.32):
        b(u, 1.55, 15.31, 1.07, .10, 2.09, iron)
        b(u, 1.48, 15.41, .95, .05, 1.9, room_window("56636a", u, 1.6, 15.41))
    b(-.62, 5.82, 17.709, 1.31, 1.58, .16, "817c76", top=glass("78878b"))
    for u in (.88, 1.59):
        b(u, 3.02, 17.709, .62, .81, .39, "bdb6ab")
        m.column(u, 3.02, 18.099, .234, .045, iron, 10)
    for i in range(7):
        b(-2.4+i*.8, -9.14, 15.109, .05, .05, 1.04, iron)
    for z in (15.58, 16.11):
        b(0, -9.14, z, 4.85, .048, .04, iron)
    if m.detail:
        for i in range(1, 24):
            if i % 4:
                u = -2.4+i*.2
                m.wire((u, -9.14, 15.58), (u, -9.14, 16.12), .013, iron)
