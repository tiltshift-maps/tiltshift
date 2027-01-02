"""96 Christopher. Coordinates follow the skew street rather than squaring the lot."""
from art import brick, glass, metal, window

PLACE = dict(name="96 Christopher Street", at=[-74.0045701, 40.73318317],
             group="building", view=[-4.58, 9.0, 10.9, 21.14, 27, -178],
             frame=320, replace=[[0, 0, 1.6, 1.6]])


def build(m):
    east, west = (-1.8788, 11.37), (-7.555, 10.222)
    sw, se = (2.1776, -11.9237), (7.3773, -9.6316)
    bend = (-1.242, -4.153)
    left, right = (-.515, -5.79), (4.675, -3.50)
    red = brick("b7594e")
    brown, edge, shadow = "603c35", "8e5c49", "392c2b"
    iron = metal("343838")
    m.prism([left, right, east, west, bend], 0, 14.1, red, cap="cdc8bb")
    m.prism([sw, se, right, left], 0, 3.5, brick("916250"), cap="958f83")
    front, rear = m.wall(east, west), m.wall(left, right)
    w = front.length

    # Straight lintels and slender divided sash in painted surrounds.
    for face in (front, rear):
        for floor, z in enumerate((4.64, 7.91, 11.08)):
            h = (2.02, 1.91, 1.78)[floor]
            for i in range(3):
                x = face.length * (.169 + .331*i)
                occupied = ((0, 1), (2, 2)) if face is front else ((1, 0), (2, 1))
                material = window if (floor, i) in occupied else glass
                pane = material(("64818a", "526775", "758791")[(i+floor)%3])
                face.panel(x, z-.055, 1.11, h+.11, shadow, .032)
                face.panel(x, z, .94, h, pane, .062)
                face.box(x, z-.16, 1.23, .22, .14, edge, .075)
                face.box(x, z+h+.028, 1.30, .15, .205, edge, .055)
                face.panel(x, z+h*.48, .98, .063, brown, .09)
                if m.detail:
                    for j in (-1, 1):
                        face.box(x+j*.51, z-.02, .079, .105, h+.045, brown, .06)
                        face.panel(x+j*.158, z, .027, h, brown, .083)
                    for f in (.24, .74):
                        face.panel(x, z+h*f, .94, .031, brown, .082)
                    face.box(x, z+h+.233, 1.34, .19, .048, "a37359", .07)
                if face is front and (floor, i) in ((0, 2), (2, 1)):
                    face.box(x, z, .68, .39, .35, "c6bdb1", .23)
                    face.panel(x, z+.055, .55, .23, "6a6961", .44)

    # Storefront joinery, recessed doors and forward display case.
    b, p = front.box, front.panel
    b(w/2, 0, w-.035, .14, 3.78, brown, .055)
    for x in (.12, 3.17, 4.46, w-.14):
        b(x, .05, .21, .31, 3.55, shadow, .15)
        b(x, .02, .25, .36, .38, edge, .17)
        if m.detail:
            b(x, .42, .124, .12, 2.96, brown, .28)
            b(x, 3.38, .27, .37, .14, edge, .17)
    b(1.64, .08, 2.86, .48, .69, shadow, .33)
    b(1.64, .77, 2.9, .53, .095, edge, .347)
    b(1.64, .865, 2.84, .44, 2.49, glass("406067"), .34)
    for x in (.25, 1.64, 3.03):
        b(x, .85, .075, .15, 2.52, brown, .55)
    b(1.64, 3.35, 2.94, .62, .23, brown, .29)
    if m.detail:
        for x in (.43, .55, 2.72, 2.84):
            p(x, .89, .092, 2.44, "28574c", .58)
        for x in (.94, 2.34):
            p(x, .16, 1.21, .52, brown, .59)
        m.beam(front.pt(2.26, 0, .68), front.pt(2.26, .53, .68), .067, edge)
        m.beam(front.pt(2.26, .51, .68), front.pt(2.26, .51, .51), .067, edge)
    for x in (3.815, 5.07):
        b(x, .01, 1.03, .53, .19, "988274", .29)
        p(x, .2, .99, 2.94, shadow, .16)
        p(x, .24, .88, 2.45, brown, .19)
        p(x, .69, .72, 1.86, glass("4e6268"), .22)
        if m.detail:
            b(x-.36, 1.12, .055, .1, .29, metal("c59f64"), .25)
            if x > 4:
                for j in range(1, 6):
                    p(x, .69+j*.31, .73, .043, brown, .25)
                p(x, .69, .04, 1.86, brown, .245)
    b(3.815, 2.72, .94, .25, .49, "a09787", .21)
    p(3.815, 2.79, .76, .34, "474944", .36)
    if m.detail:
        for i in range(5):
            p(3.815, 2.81+i*.065, .73, .022, "bcb8ad", .38)
    for z, d, h, color in ((3.58,.49,.18,shadow),(3.76,.31,.29,brown),
                           (4.05,.43,.09,edge),(4.14,.52,.085,brown)):
        b(w/2, z, w-.045, d, h, color, d/2-.025)
    green = "236253"
    for s in (1, -1):
        x = 5.07+s*.68
        m.tri(front.pt(x,3.55,.21), front.pt(x,2.94,1.13),
              front.pt(x,2.94,.21), green)
    m.quad(front.pt(4.39,2.94,1.13), front.pt(5.75,2.94,1.13),
           front.pt(5.75,3.55,.21), front.pt(4.39,3.55,.21), "307965")
    b(5.07, 2.74, 1.36, .053, .21, green, 1.12)

    # Paneled frieze and four projecting consoles.
    for z, d, h, color in ((13.49,.23,.11,brown),(13.60,.32,.09,edge),
                           (13.69,.25,.61,brown),(14.30,.47,.18,edge),
                           (14.48,.66,.16,brown),(14.64,.69,.09,shadow)):
        b(w/2, z, w-.055, d, h, color, d/2-.085)
    for i in range(4):
        x = .23+i*(w-.46)/3
        b(x, 13.62, .225, .47, .73, edge, .205)
        b(x, 14.09, .315, .61, .26, brown, .26)
        if m.detail:
            b(x, 14.31, .36, .67, .085, edge, .28)
            if i < 3:
                p(x+.89, 13.80, 1.31, .395, shadow, .18)
                p(x+.89, 13.85, 1.22, .30, edge, .2)

    # Only the landing portion above this storefront.
    for z in (4.35, 7.62, 10.79):
        b(.88, z, 1.70, 1.02, .094, iron, .49)
        b(.88, z+.98, 1.71, .06, .064, iron, .97)
        for x in (.06, 1.70):
            b(x, z+.98, .056, .98, .064, iron, .49)
            for t in (.06, .97):
                b(x, z+.07, .056, .056, .935, iron, t)
            m.beam(front.pt(x,z-.62), front.pt(x,z+.02,.93), .038, iron)
        n = 12 if m.detail else 4
        for j in range(1,n):
            b(.06+1.64*j/n, z+.08, .036, .04, .91, iron, .97)
        if m.detail:
            for j in range(1,6):
                b(1.70, z+.08, .036, .04, .91, iron, .06+j*.15)
    for x in (.30,.78):
        b(x, 3.61, .048, .058, 7.22, iron, 1.016)
    for j in range(23):
        b(.54, 3.72+.31*j, .49, .044, .044, iron, 1.03)

    # Low returns, roof hatch and a narrow vent bank.
    for a,c in ((west,bend),(right,east),(left,right),(sw,se),(se,right),(left,sw)):
        wall = m.wall(a,c)
        z = 3.5 if sw in (a,c) or se in (a,c) else 14.1
        wall.box(wall.length/2, z, wall.length, .14, .21, "ad9180", -.085)
    for x,y,d,col in ((4.49,3.1,2.02,"46494a"),(1.25,4.8,2.9,"88938f")):
        rear.box(x,14.1,1.06,d,.22,"786e64",-y)
        rear.box(x,14.32,.88,d-.17,.17,col,-y)
        if m.detail:
            for j in range(1,5):
                rear.box(x,14.49,.91,.049,.038,"cbc5b7",-y+d*(j/5-.5))
    back = m.wall(sw,se)
    for x in (1.1,2.84,4.57):
        back.panel(x,.66,1.22,2.08,shadow)
        back.panel(x,.73,1.06,1.94,glass("51656a"),.065)
