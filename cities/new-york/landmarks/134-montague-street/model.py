"""134 Montague. Local north faces the street, east is viewer's left."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="134 Montague Street", group="building",
             at=[-73.99401278, 40.69448031], angle=-19.96986,
             replace=[[0, 0, 1.2, 1.2]], view=[0, 10, 8, 20.76, 57, -153])

F = 13.34
stone, edge, shade = "b37b65", "ca9175", "815142"
sash, iron = "312c30", metal("37373b")
roof = "c8c6bc"


def build(m):
    box = m.box
    # Rectify the survey tiers onto the very slightly skewed party lines.
    def west(y):
        return -3.6786 - .000432*y

    def east(y):
        return 3.6781 - .000428*y

    def tier(front, low, high, paint):
        m.prism([(west(-5.23), -5.23), (-.20, -5.23), (-.20, -6.94),
                 (east(-6.94), -6.94), (east(front), front), (west(front), front)],
                low, high, paint, cap=roof)

    m.prism([(west(-13.341), -13.341), (east(-13.341), -13.341),
             (east(-6.94), -6.94), (-.20, -6.94), (-.20, -5.23),
             (west(-5.23), -5.23)], 0, 4.1, brick("906457"), cap="a48a78")
    tier(F, 0, 14.05, brick("9a695a"))
    tier(9.95, 14.05, 16.7, "958d86")

    def front(x, z, w, h, d, color, out=0):
        assert min(w, h, d) > 0
        box(x, F+out+d/2, z, w, d, h, color)

    front(0, 0, 7.34, 13.65, .06, stone)
    if m.detail:
        for i in range(1, 8):
            front(0, .48*i, 7.32, .024, .015, shade, .06)

    # Glazed shop with projecting display cases framing a recessed entrance.
    front(-1.15, .02, 4.06, 3.08, .12, shade, .06)
    for x, width, projection in [(-2.46, 1.14, .48), (-1.15, 1.48, .18),
                                  (.16, 1.14, .48)]:
        base = .06 if projection < .2 else .43
        front(x, .02, width, 2.94, projection, sash, .18)
        face = .18+projection
        front(x, base, width-.17, 2.85-base, .04, glass("476066"), face)
        front(x, 2.28, width-.09, .08, .04, iron, face+.04)
        if m.detail:
            if base > .1:
                front(x, .1, width-.12, .22, .03, iron, face)
                front(x, .37, width+.04, .06, .09, iron, face)
            else:
                front(x, base, .05, 2.22, .05, iron, face+.04)
                for dx in [-.1, .1]:
                    front(x+dx, .78, .032, .55, .09, "bf9669", face+.04)
    front(-1.15, 3.03, 4.19, .12, .29, edge, .06)
    front(-1.15, 3.15, 4.02, .49, .13, shade, .06)
    front(-1.15, 3.64, 4.2, .09, .24, edge, .06)
    if m.detail:
        for x in [-2.7, -1.68, -.62, .4]:
            front(x, 3.52, .08, .08, .32, iron, .19)
            m.column(x, F+.50, 3.42, .115, .13, iron, 8, upper=.06)

    # Timber entry, transom and paired carved consoles.
    front(2.15, 0, 1.94, 3.19, .15, shade, .06)
    front(2.15, .07, 1.51, 2.92, .06, "945130", .21)
    front(2.15, 2.46, 1.39, .43, .04, glass("453d3c"), .27)
    for x in [1.82, 2.48]:
        front(x, .47, .51, 1.76, .04, glass("504540"), .27)
        if m.detail:
            front(x, .17, .48, .21, .04, "673b2a", .27)
    for x in [1.17, 3.13]:
        front(x, 0, .26, 3.16, .24, stone, .06)
        for z, w, d, h in [(2.31,.29,.29,.15),(2.46,.35,.36,.32),
                            (2.78,.39,.48,.26),(3.04,.43,.54,.12)]:
            front(x, z, w, h, d, edge, .06)
        if m.detail:
            for dx in [-.11, 0, .11]:
                front(x+dx, 2.81, .048, .2, .07, shade, .54)
    for z, w, d, h, c in [(3.16,2.32,.46,.29,shade),(3.45,2.46,.52,.12,stone),
                           (3.57,2.56,.64,.16,edge)]:
        front(2.15, z, w, h, d, c, .06)

    # Flat piano nobile openings and two tiers of round-headed sash.
    for row, (z, height) in enumerate([(3.86,2.62),(7.59,1.83),(10.82,1.54)]):
        for x in [-2.28, 0, 2.28]:
            pane = room_window("415464", x, F, z)
            front(x, z, 1.28, height, .095, sash, .06)
            front(x, z+.08, 1.10, height-.08, .035, pane, .155)
            if row:
                n = 12 if m.detail else 6
                def arc(i, r, depth):
                    return (x+r*cos(i*pi/n), F+depth, z+height+r*sin(i*pi/n))
                for i in range(n):
                    m.tri((x,F+.19,z+height), arc(i+1,.55,.19), arc(i,.55,.19), pane)
                    m.quad(arc(i,.55,.19),arc(i+1,.55,.19),
                           arc(i+1,.64,.19),arc(i,.64,.19),sash)
                    m.quad(arc(i,.64,.19),arc(i+1,.64,.19),
                           arc(i+1,.64,.06),arc(i,.64,.06),shade)
                front(x, z-.11, 1.57, .11, .32, shade, .06)
                front(x, z-.04, 1.64, .08, .36, edge, .06)
                if m.detail:
                    front(x, z+height*.52+.065, .046, height*.48+.485, .045, sash, .19)
                    for dx in [-.56,.56]:
                        front(x+dx, z-.25, .15, .14, .2, shade, .06)
            else:
                front(x, z+height-.07, 1.2, .07, .05, sash, .19)
            front(x, z+height*.52, 1.14, .065, .04, sash, .19)
            if m.detail:
                for dx in [-.68,.68]:
                    front(x+dx, z+.05, .08, height-.05, .11, shade, .06)

    for z,h,d,c in [(13.31,.1,.28,shade),(13.41,.48,.19,iron),
                    (13.89,.14,.56,iron),(14.03,.08,.61,"61514a"),
                    (14.11,.13,.68,iron)]:
        front(0,z,7.34,h,d,c,-.08)
    for i in range(8):
        x = -3.36+.96*i
        front(x,13.27,.19,.62,.32,iron,.06)
        front(x,13.64,.25,.25,.42,"50423f",.06)
    if m.detail:
        for i in range(35):
            front(-3.4+.2*i,13.91,.09,.1,.07,"76655a",.48)

    # Rear dogleg, plus set-back penthouse facing the front roof terrace.
    for y, xs in [(-5.23,[-2.58,-1.04]), (-6.94,[.79,2.61]), (9.95,[-2.25,0,2.25])]:
        sign = 1 if y > 0 else -1
        for z in ([14.39] if y > 0 else [4.72,8.04,11.24,14.39]):
            for x in xs:
                box(x,y+sign*.05,z,1.18,.1,1.89,sash)
                box(x,y+sign*.12,z+.09,1,.04,1.71,room_window("536875",x,y,z+.94))
                if m.detail:
                    box(x,y+sign*.16,z+.94,1.04,.04,.055,sash)
                    box(x,y+sign*.11,z-.09,1.31,.22,.09,"b79c84")

    for x in [-3.57,3.57]:
        box(x,2.36,16.7,.18,15.18,.25,"bdb8ad")
        box(x,11.63,14.05,.17,3.36,.28,"99877b")
        box(x,-10.13,4.1,.15,6.41,.24,"876959")
    box(0,9.84,16.7,6.96,.22,.43,roof)
    box(0,-13.23,4.1,6.98,.19,.24,"876959")
    # Bright membrane with a curb light, a raised service run and vent stacks.
    box(-2.04,5.5,16.7,1.83,2.17,.27,iron)
    box(-2.04,5.5,16.97,1.48,1.82,.09,glass("52626b"))
    box(2.28,1.26,16.7,1.43,7.27,.87,"9a9994")
    box(2.28,1.26,17.57,1.56,7.4,.13,"bcbab4")
    for x,y in [(-2.8,-.7),(-1.2,-.52),(2.93,7.4)]:
        m.column(x,y,16.7,.14,.72,iron,8)
        m.column(x,y,17.42,.21,.12,metal("888782"),8)
    for i in range(4):
        x = -2.44+1.59*i
        box(x,-7.95,4.1,1.24,1.28,.72,"76797a")
        box(x,-7.95,4.82,1.32,1.36,.09,"bfbeb6")
        m.column(x,-7.95,4.91,.46,.05,iron,10)
        if m.detail:
            for j in range(4):
                box(x,-8.61,4.24+.12*j,1.08,.04,.054,iron)
    if m.detail:
        for j in range(8):
            box(0,-12.82+j*.47,4.1,6.93,.033,.023,"806356")
