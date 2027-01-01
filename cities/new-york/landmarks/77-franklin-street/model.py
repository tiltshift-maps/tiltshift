"""77 Franklin Street, Manhattan. Wall stations run east to west on Franklin."""
from math import cos, sin, pi
from art import ashlar, brick, metal, glass, room_window

NE = (7.52462, 8.28613)
NW = (2.63300, 11.21039)
SW = (-7.65496, -8.02696)
SE = (-2.20103, -10.94560)
plan = [NE, NW, SW, SE]
PLACE = dict(name="77 Franklin Street", at=[-74.00453258, 40.71771963],
             group="building", angle=0, frame=320, view=[5.1, 9.8, 10.1, 20.85, 48, -119],
             replace=[[0, 0, 1.4, 2]], buildingCut=[plan])

iron = metal("29292e")
edge = metal("45434a")
ochre = ashlar("c69567")
sand = "deb385"
shade = "896046"
lip = "edc597"


def build(m):
    front, west, rear, east = m.walls(plan)
    c = front.length/2
    bays = [c-1.7, c, c+1.7]
    m.prism(plan, 0, 18.11, brick("975e4c"), cap="858487")
    front.panel(c, 4.8, 5.69, 13.3, ochre, .018)

    # Fluted iron storefront, separate service entry, transomed gallery doors.
    front.panel(c, 0, 5.69, 4.82, iron, .024)
    for s in (c, c+1.7):
        front.panel(s, .34 if s == c+1.7 else .13, 1.47,
                    3.88 if s == c+1.7 else 4.09, glass("a1937e"), .06)
    front.panel(c-1.7, .12, 1.32, 3.9, "17191f", .06)
    front.box(c, 0, 1.66, .52, .13, "928e89", .23)
    front.box(c, .13, .075, .09, 2.54, iron, .1)
    front.box(c, 2.66, 1.62, .14, .14, iron, .1)
    front.box(c+.85, 3.52, 3.42, .12, .08, edge, .1)
    for s in (.18, 2, 3.7, 5.52):
        front.box(s, 0, .28, .23, 4.49, iron, .12)
        if m.detail:
            for z, w, h in ((.03,.35,.32),(3.44,.36,.13),(4.16,.46,.19),(4.35,.55,.14)):
                front.box(s, z, w, .31, h, edge, .14)
            for dx in (-.09, .09):
                front.panel(s+dx, .36, .035, 3.08, edge, .245)
            for sign in (-1,1):
                if .45 < s+sign*.38 < 5.24:
                    m.tri(front.pt(s,3.81,.18),front.pt(s+.51*sign,4.25,.18),
                          front.pt(s,4.25,.18), iron)
    if m.detail:
        for x in (-.09,.09):
            front.box(c+x, 1.14, .029, .09, .4, "ccb685", .17)
        for x in (-.29,.29):
            for z in (.37,1.42):
                front.panel(bays[0]+x,z,.48,.94,edge,.08)
        front.box(1.94,3.69,.09,.56,.5,"dfdcd3",.49)
        for i in range(16):
            front.box(.23+.35*i,4.73,.105,.28,.09,edge,.19)
    for z, d, h, paint in ((4.4,.29,.33,iron),(4.82,.45,.12,edge),
                           (5,.21,.14,sand),(12.8,.15,.12,sand),
                           (16.52,.19,.14,sand),(17.27,.26,.1,lip),
                           (17.4,.45,.33,iron),(17.74,.68,.18,edge),
                           (17.93,.75,.15,iron)):
        front.box(c,z,5.68,d,h,paint,d*.46)

    # Recessed round heads below a shallow eyebrow, square outer top surrounds.
    for level,(z,h) in enumerate(((5.72,2.91),(9.92,2.62),(13.85,2.13))):
        top = z+h
        for i,s in enumerate(bays):
            pane = room_window(("50525a","434751","646263")[i], *front.pt(s,z))
            if level == 2:
                front.panel(s,z,1.45,h+.12,shade,.041)
                front.box(s,top+.11,1.5,.18,.11,lip,.09)
            front.arch(s,z,1.44,h+.1,shade,.058)
            front.arch(s,z,1.34,h+.045,sand,.077)
            front.arch(s,z,1.13,h-.06,iron,.099)
            front.arch(s,z+.06,.98,h-.19,pane,.12)
            front.panel(s,z+h*.48,1.04,.068,edge,.147)
            front.box(s,z-.12,1.46,.25,.12,sand,.115)
            if m.detail:
                for dx in (-.64,.64):
                    front.box(s+dx,z,.078,.15,h-.59,lip,.1)
                    front.box(s+dx,top-.64,.18,.2,.091,sand,.115)
                def arc(r,j):
                    a = pi*j/10
                    return front.pt(s+r*cos(a),top-.615+r*sin(a),.17)
                for j in range(10):
                    m.quad(arc(.72,j),arc(.72,j+1),arc(.64,j+1),arc(.64,j),lip)
                if level < 2:
                    for j in range(-3,3):
                        def hood(k):
                            return front.pt(s+.25*k,top+.27-.018*k*k,.14)
                        m.beam(hood(j),hood(j+1),.05,shade,4)
                for dx in (-.48,.48):
                    front.box(s+dx,z-.34,.17,.2,.22,shade,.08)
        balcony(m,front,z-.08,level)

    for s in (.2,.59,1.85,2.22,3.48,3.85,5.11,5.5):
        front.box(s,16.77,.215,.42,.61,sand,.21)
        front.box(s,17.08,.25,.56,.22,shade,.28)
        if m.detail:
            front.box(s,17.12,.19,.12,.15,lip,.58)
    for s in (.14,5.55):
        front.box(s,16.5,.275,.66,1.86,edge,.26)
        front.box(s,18.36,.26,.6,.1,iron,.26)

    # Yard elevation. No openings on the party lines.
    for z in (1.28,5.91,10.04,13.99):
        for s in (1.19,3.09,4.99):
            rear.panel(s,z,1.18,2.19,"472f2a")
            rear.panel(s,z+.09,1,2,room_window("52606a",*rear.pt(s,z)),.064)
            if m.detail:
                rear.panel(s,z+1.07,1.03,.085,iron,.084)
                rear.box(s,z-.09,1.32,.19,.105,"bb997c",.075)
    for wall in (west,east,rear):
        wall.box(wall.length/2,18.11,wall.length-.08,.18,.24,"aca39a",-.1)
    west.box(10.42,18.11,2.16,1.23,.18,iron,-2.47)
    west.box(10.42,18.29,1.96,1.04,.07,glass("343f48"),-2.47)
    if m.detail:
        for s in (9.95,10.42,10.89):
            west.box(s,18.36,.044,1.06,.045,edge,-2.47)
        for s in (4.4,5.15,5.9):
            west.box(s,18.11,.23,1.22,.12,"656164",-4.45)


def balcony(m,w,z,level):
    left, right = .32,5.38
    w.box(2.85,z,5.06,1.01,.115,iron,.51)
    w.box(2.85,z+1.07,5.1,.065,.067,iron,1)
    for s in (left,right):
        w.box(s,z+1.07,.06,.95,.065,iron,.51)
    count = 29 if m.detail else 8
    for j in range(count+1):
        w.box(left+5.06*j/count,z+.115,.032,.038,.96,iron,1)
    if m.detail:
        w.box(2.85,z+.245,5.05,.052,.044,edge,1)
        for s in (left,right):
            for j in range(1,6):
                w.box(s,z+.115,.03,.04,.96,iron,j*.17)
        for s in (.38,1.36,2.34,3.32,4.3,5.28):
            m.beam(w.pt(s,z-.46,.05),w.pt(s,z,.88),.047,iron,4)
    if level < 2:
        rise = (4.2,3.93)[level]
        for out in (.44,1.05):
            m.beam(w.pt(4.17,z+.1,out),w.pt(1.46,z+rise,out),.063,iron,4)
        if m.detail:
            for j in range(1,15):
                w.box(4.17-2.71*j/15,z+.09+(rise-.09)*j/15,.19,.62,.048,edge,.745)
