"""176 Franklin, looking north from the cobbles."""
from art import brick, metal, glass, room_window

PLACE = dict(name="176 Franklin Street", at=[-74.00923081, 40.71956109],
             angle=-6.91, group="building", replace=[[0, 0, 2, 2]],
             view=[0, -12, 8.4, 21.12, 39, 2])

stone, edge, shade = "d5caba", "eee3d2", "998b80"
iron, reveal, steel = metal("39404b"), "202431", metal("59616b")
front = -12.232


def build(m):
    # Powell turns away into a light court at y=2.30.
    ring = [(-3.757, front), (3.761, front), (3.78, 2.30),
            (3.757, 2.84), (3.757, 12.232), (-3.758, 12.232)]
    m.prism(ring, 0, 15.37, brick("966653"), cap="827f79")
    wall = m.wall((0, front), (1, front))

    def relief(x, z, w, h, paint, depth=.16):
        assert min(w, h, depth) > 0
        wall.box(x, z, w, depth, h, paint, depth/2)

    def panel(x, z, w, h, paint, out):
        assert min(w, h) > 0
        wall.panel(x, z, w, h, paint, out)

    # Paneled cast iron shopfront, freight doors, two display lights,
    # glazed shop door and a separate six-panel residential entrance.
    panel(0, 0, 7.51, 5.12, iron, .025)
    for x in (-3.54, -1.77, 1.77, 3.54):
        relief(x, 0, .235, 5.1, iron, .26)
        for z, h in ((0, .45), (2.64, .14), (4.85, .22)):
            relief(x, z, .33, h, steel, .31)
        if m.detail:
            for z, h in ((.54, .43), (1.11, 1.41), (2.88, 1.4), (4.54, .2)):
                panel(x, z, .138, h, reveal, .272)
            for dx in (-.08, 0, .08):
                relief(x+dx, 4.83, .041, .14, iron, .34)

    panel(-2.65, 0, 1.32, 2.48, reveal, .055)
    for x in (-3.08, -2.65, -2.22):
        relief(x, .03, .405, 2.39, iron, .095)
    relief(2.65, .08, 1.11, 2.38, steel, .09)
    relief(2.65, 0, 1.42, .11, reveal, .43)
    relief(2.65, .11, 1.03, .14, metal("bbab89"), .11)
    if m.detail:
        for x in (2.4, 2.9):
            for z, h in ((.37, .57), (1.08, .81), (2.01, .28)):
                panel(x, z, .36, h, iron, .11)
        relief(2.18, 1.02, .046, .34, metal("d4b780"), .16)
    for x in (-1.04, 0, 1.04):
        sill = .65 if x < 1 else .19
        panel(x, sill, .96, 2.53-sill, room_window("445460", x, front, sill), .09)
        if x < 1:
            relief(x, .55, 1.04, .10, steel, .21)
        else:
            relief(x, 0, 1.06, .15, steel, .36)
            relief(x, 1.07, .96, .05, iron, .14)
    relief(0, 2.58, 6.83, .095, steel, .19)

    # Leaded lights. Clip each diagonal analytically to its own pane.
    def leaded(x, z, w, h):
        panel(x, z, w, h, glass("77787a"), .1)
        if not m.detail:
            return
        for i in range(1, int((w+h)/.34)+1):
            a, b = max(0, i*.34-h), min(w, i*.34)
            if b-a < .05:
                continue
            for sign in (-1, 1):
                def point(t):
                    return wall.pt(x+sign*(t-w/2), z+i*.34-t, .112)
                m.wire(point(a), point(b), .009, "928f89")

    for x, w in ((-1.16, .72), (0, 1.29), (1.16, .72)):
        leaded(x, 2.89, w, .68)
        leaded(x, 3.89, w, .92)
    leaded(2.64, 2.87, 1.32, 1.95)
    relief(0, 3.68, 3.25, .095, steel, .18)
    if m.detail:
        for x in (-1.55, -.73, .73, 1.55):
            m.beam(wall.pt(x, 5, 0), wall.pt(x, 4.89, .37), .066, "c5bfb3", 8)

    # Pale rusticated upper facade with five lights in three openings.
    panel(0, 5.1, 7.51, 10.26, stone, .034)
    for floor, (sill, h) in enumerate(((6.56, 2.49), (10.45, 2.16))):
        for x in (-2.66, 0, 2.66):
            w = 3.05 if x == 0 else .83
            panel(x, sill, w, h, reveal, .064)
            if m.detail:
                for side in (-1, 1):
                    relief(x+side*(w/2+.035), sill, .07, h, shade, .09)
                relief(x, sill+h, w+.17, .07, shade, .12)
        for i, x in enumerate((-2.66, -1.00, 0, 1.00, 2.66)):
            w = .68 if abs(x)>2 else .91
            tint = room_window(("455360", "71828a", "576774")[i%3], x, front, sill)
            panel(x, sill+.095, w, h-.19, tint, .085)
            if m.detail and x != 0 and (floor == 0 or abs(x)>2):
                relief(x, sill+(.81 if x>0 else h-.94), w, .085, iron, .125)
        if m.detail:
            for i in range(1, 7):
                for x in (-3.4, -2, 2, 3.4):
                    panel(x, sill+i*h/7, .66 if abs(x)>3 else .79, .034, shade, .061)
            for x in (-2.66, 0, 2.66):
                relief(x, sill+h+.08, .21, .31, "c5b7a6", .103)
        relief(0, sill-.13, 7.49, .13, edge, .24)

    # Guard at the upper central opening and east sash.
    for x, w, n in ((0, 3.12, 17), (2.66, .86, 5)):
        wall.box(x, 11.20, w, .055, .045, iron, .2)
        for i in range(n+1):
            if m.detail or i in (0, n//2, n):
                u = x+w*(i/n-.5)
                m.wire(wall.pt(u, 10.43, .2), wall.pt(u, 11.21, .2), .017, iron)

    for z, h, d, paint in ((5.1,.11,.34,shade), (5.21,.12,.3,edge),
                            (6.14,.09,.24,shade), (6.23,.17,.32,edge),
                            (10.20,.1,.16,shade), (13.49,.12,.23,edge),
                            (14.39,.13,.23,shade), (14.72,.15,.37,edge),
                            (14.87,.28,.29,stone), (15.15,.22,.48,edge)):
        relief(0,z,7.5,h,paint,d)
    for z in (5.52, 9.49, 13.84):
        for x in (-2.66, 0, 2.66):
            w = 2.98 if x == 0 else .81
            panel(x,z,w,.45,shade,.072)
            relief(x,z+.048,w-.09,.354,edge,.112)
    for x in (-3.4,-1.84,1.84,3.4):
        relief(x,5.37,.2,.62,shade,.135)
        for z, projection in ((14.05, .105), (15.14, .27)):
            m.ellipsoid(x,front-projection,z,.173,.135,.172,stone,8,4)
        if m.detail:
            for z in (5.5,5.72,5.94):
                m.ellipsoid(x,front-.16,z,.115,.12,.103,edge,7,4)
    if m.detail:
        for z,n in ((6.035,62),(13.63,44),(14.52,48)):
            for i in range(n):
                relief(7.38*((i+.5)/n-.5),z,.076,.1 if z<14 else .196,edge,.272)
    # Simplified central keystone and swag, without reproducing carvings.
    relief(0,12.72,.42,.63,edge,.21)
    for sign in (-1,1):
        m.beam(wall.pt(0,13.46,.16),wall.pt(sign*.6,13.17,.14),.08,stone)
        m.ellipsoid(sign*.6,front-.11,13.07,.095,.1,.175,edge,7,4)

    back = m.wall((0,12.232),(-1,12.232))
    for z in (1.1,6.55,10.51):
        for x in (-2.29,0,2.29):
            back.panel(x,z,1.49,2.17,iron,.03)
            back.panel(x,z+.09,1.29,1.98,room_window("596e76",x,12.232,z),.06)
            if m.detail:
                back.box(x,z-.105,1.68,.22,.105,stone,.09)
                back.panel(x,z+.97,1.32,.07,iron,.08)

    # Low roof curbs and service housings in the shaded slot.
    for x in (-3.60,3.60):
        m.box(x,0,15.37,.22,24.44,.26,"ac9d90")
    m.box(0,12.1,15.37,6.97,.21,.26,"ac9d90")
    m.box(-1.88,7.7,15.37,2.63,4.19,1.93,brick("916656"))
    m.box(-1.88,7.7,17.30,2.79,4.34,.14,"aba9a2")
    for y in (-6,-1):
        m.box(.67,y,15.37,2.07,2.64,.22,metal("645f59"))
        m.box(.67,y,15.59,1.89,2.46,.13,glass("8a999a"))
        if m.detail:
            for dy in (-.6,0,.6):
                m.box(.67,y+dy,15.72,1.9,.055,.05,steel)
    for y in (6.5,8):
        m.box(1.42,y,15.37,1.27,1.22,.73,metal("adaaa2"))
        if m.detail:
            m.column(1.42,y,16.1,.42,.075,iron,12)
