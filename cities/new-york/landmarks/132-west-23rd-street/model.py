"""The eastern half of the paired loft fronts. Positive y faces 23rd."""
from art import brick, glass, metal, room_window

PLACE = dict(name="132 West 23rd Street", group="building",
             at=[-73.99418485, 40.74319202], angle=-28.982,
             replace=[[0, 0, 2, 3]], frame=320, view=[0, 12.6, 7.4, 20.9, 40, -174])

F, W, STEP = 13.558, 5.527, -2.06
iron = metal("303039")
edge = metal("494955")
sand = "dfb782"
stone = "efce99"
sides = brick("a37c65")
roof = "817f7d"


def build(m):
    box = m.box
    box(0, 0, 0, W, 2*F, 8.2, sides, top=roof)
    box(0, (STEP+F)/2, 8.2, W, F-STEP, 6.33, sides, top=roof)
    # The front is rendered above the iron loft floor.
    def front(x, z, w, h, material, d=.1, start=0):
        assert min(w, h, d) > 0
        box(x, F+start+d/2, z, w, d, h, material)

    front(0, 8.2, W, 6.33, sand, .045)
    front(0, 0, W, 8.2, iron, .07)
    # Recessed central shop door between a pair of display cases.
    for x, w, z, h in [(-.56, 1.48, .45, 2.52), (.68, .91, .06, 2.91),
                       (1.94, 1.46, .45, 2.52), (-2.04, .78, 1.39, 1.13)]:
        front(x, z, w, h, glass("466171"), .045, .07)
        if m.detail:
            front(x, 2.56 if x > -1.5 else 1.93, w, .055, edge, .046, .115)
    for x in [-2.66, -1.47, 2.71]:
        front(x, 0, .105, 3.55, edge, .18, .07)
    front(.67, 3, 4.11, .48, "39363a", .14, .07)
    if m.detail:
        front(-2.04, .29, .73, .84, edge, .06, .07)
        for x in [-2.45, 1.07]:
            front(x, .91, .05, .44, metal("d5a45e"), .09, .115 if x > 0 else .07)
        for x in [-.56, 1.94]:
            front(x, .36, 1.5, .085, edge, .16, .07)
    front(0, 3.55, W, .24, edge, .41)
    # Canted display window, four lights above opaque kick panels
    # and a narrower full-height light over the apartment entrance.
    run = [(2.68, .09), (1.57, .35), (-1.39, .35), (-2.66, .09)]
    bay = [(x, F+y) for x, y in run]
    m.prism([(-2.66, F+.07), (2.68, F+.07)] + bay, 3.79, 7.85, iron)
    for i, (a, b) in enumerate(zip(bay, bay[1:])):
        wall = m.wall(a, b)
        n = 3 if i == 1 else 1
        pitch = wall.length/n
        for j in range(n):
            s = (j+.5)*pitch
            z = 3.94 if i == 2 else 4.62
            assert pitch > .12 and z < 7.6
            wall.panel(s, z, pitch-.08, 7.61-z, glass("688793"), .045)
            wall.box(s, 6.96, pitch, .075, .06, iron, .06)
            if m.detail:
                wall.box(j*pitch+.04, 3.8, .08, .11, 3.94, edge, .045)
                if i != 2:
                    wall.panel(s, 3.88, pitch-.1, .65, "53494a")
                else:
                    wall.box(s, 6.49, pitch, .08, .075, edge, .05)
                    wall.box(s, 3.94, .065, .075, 3.67, iron, .05)
    front(0, 7.85, W, .35, edge, .44)
    front(0, 8.1, W, .1, iron, .53, .045)
    if m.detail:
        for j in range(29):
            front((j-14)*.184, 7.91, .09, .115, iron, .085, .44)

    for z in (8.84, 11.7):
        for x in (-1.35, 1.35):
            front(x, z-.1, 1.54, 1.96, "bd925e", .07, .045)
            front(x, z-.04, 1.28, 1.8, iron, .05, .115)
            front(x, z, 1.12, 1.66, room_window("506377", x, F, z), .035, .165)
            front(x, z+.76, 1.18, .065, edge, .055, .2)
            front(x, z-.15, 1.72, .11, stone, .23, .045)
            front(x, z+1.82, 1.71, .12, stone, .19, .045)
            if m.detail:
                for dx in (-.713, .713):
                    front(x+dx, z-.04, .095, 1.86, stone, .07, .115)
                front(x, z+1.94, 1.82, .055, "be935e", .245, .045)
    front(-1.35, 11.72, .76, .49, "d0ccba", .38, .2)
    if m.detail:
        for j in range(5):
            front(-1.35, 11.81+.066*j, .59, .031, edge, .04, .58)
    for z, h, d, paint in [(13.96,.15,.21,edge), (14.11,.53,.26,iron),
                           (14.64,.14,.51,edge), (14.78,.32,.57,iron)]:
        front(0, z, W, h, paint, d, .045 if z < 14.64 else 0)
    for x in [-2.48, 0, 2.48]:
        front(x, 14.14, .23, .35, edge, .19, .305)
        if m.detail:
            front(x, 14.49, .32, .15, iron, .23, .305)
    if m.detail:
        for z in [14.21, 14.39]:
            front(0, z, W, .055, "57505a", .05, .305)
    escape(m)
    # Rear wall openings at both depths.
    for y, levels in [(-F, (.88, 4.85)), (STEP, (8.88, 11.74))]:
        for z in levels:
            for x in [-1.38, 1.38]:
                box(x, y-.05, z, 1.34, .1, 1.82, iron)
                box(x, y-.12, z+.07, 1.15, .04, 1.65, room_window("516370", x, y, z))
                box(x, y-.11, z-.11, 1.54, .22, .11, stone)
                if m.detail:
                    box(x, y-.15, z+.82, 1.25, .04, .06, edge)
                    box(x, y-.075, z+1.82, 1.55, .15, .14, "bf9878")
    # Low coping and modest service fittings on the two flat roofs.
    for y, end, z in [(-F, STEP, 8.2), (STEP, F, 14.53)]:
        for x in (-W/2+.09, W/2-.09):
            box(x, (y+end)/2, z, .18, end-y, .34, "a39686", top="cbc2b4")
        box(0, y+.09, z, W-.36, .18, .34, "a39686")
        box(-1.74, y+2, z, .94, 1.32, .31, edge)
        box(-1.74, y+2, z+.31, .87, 1.24, .12, "b6b3a9")
        if m.detail:
            m.column(-1.74, y+2, z+.43, .35, .045, iron, 12)
            for j in range(-2, 3):
                box(-1.74+.113*j, y+2, z+.475, .035, .54, .035, "9b9994")
    box(0, F-.13, 14.53, W-.36, .26, .57, iron)


def escape(m):
    # Two flights reverse across the loft glass and the ochre wall.
    def bar(x, y, z, u, v, t, r=.032):
        m.beam((x,F+y,z), (u,F+v,t), r, iron, 4)

    for left, right, z in [(-2.52, 2.58, 8.44), (.49, 2.56, 11.56),
                           (-2.39, -1.19, 3.86)]:
        m.box((left+right)/2, F+.74, z-.13, right-left, 1.4, .13, iron)
        for x in (left+.12, right-.12):
            bar(x, .04, z-.69, x, 1.36, z-.105, .046)
        if z < 4:
            continue
        n = round((right-left)/(.2 if m.detail else .74))
        bar(left,1.4,z+.94,right,1.4,z+.94,.044)
        for j in range(n+1):
            x = left+(right-left)*j/n
            bar(x,1.4,z-.05,x,1.4,z+.94)
        for x in [left, right]:
            bar(x,.04,z+.94,x,1.4,z+.94)
            bar(x,.08,z,x,.08,z+.94)
    for a,b,z,h in [(-1.87,1.83,3.86,8.44), (-1.43,1.36,8.44,11.56)]:
        for y in (.57,1.29):
            bar(a,y,z,b,y,h,.09)
            bar(a,y,z+.84,b,y,h+.84,.038)
            for i in range(6):
                x, t = a+(b-a)*i/5, z+(h-z)*i/5
                bar(x,y,t,x,y,t+.84)
        n = round((h-z)/(.21 if m.detail else .43))
        for j in range(n):
            f = (j+.5)/n
            m.box(a+(b-a)*f,F+.93,z+(h-z)*f,(b-a)/n,.76,.055,iron)
    for x in (-2.36,-1.94):
        bar(x,1.41,3.84,x,1.41,8.76)
    for i in range(13 if m.detail else 7):
        z = 4.07+i*(.34 if m.detail else .68)
        bar(-2.36,1.41,z,-1.94,1.41,z)
