"""Broadway and Broome. Local x runs down Broome towards Broadway."""
from art import brick, glass, metal, room_window

# Survey vertices in street axes, starting at the west end of the shop row.
A, B, C = (-13.056, -3.919), (17.755, -3.919), (17.758, 1.564)
D, E, F = (-2.880, 1.559), (-2.881, 6.452), (-13.062, 6.451)
PLAN = [A, B, C, D, E, F]
PLACE = dict(name="489 Broadway", at=[-74.00005873, 40.72205199],
             angle=-33.51, group="building", view=[2, -1, 11.5, 19.82, 41, -18],
             detail=52, replace=[[0, 0, 1, 1]],
             buildingCut=[
                 [(-2.88, .75), (17.757, .75), C, D],
                 [(-12.4, 5.64), (-2.881, 5.64), E, (-12.4, 6.451)],
                 [A, (-12.4, -3.919), (-12.4, 6.451), F]])

CREAM = "f5eddf"
STONE = "d6c7ae"
IRON = metal("313338")
SASH = "283338"


def upper(m, w, s, ornate, index):
    for level, (z, h) in enumerate([(5.65, 2.95), (9.86, 2.67),
                                    (13.81, 2.48), (17.48, 1.74)]):
        width = 1.18 if ornate else 1.12
        pane = room_window(("435763", "536670", "39505c")[(index+level)%3],
                           *w.pt(s, z))
        w.panel(s, z-.08, width+.18, h+.16, SASH, .09)
        if ornate:
            # Shallow camber, with a keystone beneath the projecting hood.
            spring = z+h-.14
            w.panel(s, z, width, h-.14, pane, .12)
            for k in range(6):
                def edge(j):
                    t = j/3-1
                    return w.pt(s+t*width/2, spring+.14*(1-t*t), .12)
                m.tri(w.pt(s, spring, .12), edge(k+1), edge(k), pane)
            for side in (-1, 1):
                w.box(s+side*.72, z-.1, .13, .19, h+.27, CREAM, .1)
            w.box(s, z+h+.13, 1.78, .39, .13, STONE, .15)
            w.box(s, z+h+.26, 1.91, .44, .08, CREAM, .17)
            if m.detail:
                w.box(s, z+h-.02, .21, .18, .24, CREAM, .18)
                for j in (-.59, .59):
                    w.box(s+j, z-.37, .16, .19, .23, STONE, .13)
        else:
            w.panel(s, z, width, h, pane, .13)
            w.box(s, z+h+.05, 1.43, .18, .25, STONE, .06)
        w.box(s, z-.16, width+.41, .34, .14, CREAM if ornate else STONE, .1)
        w.panel(s, z+h*.49, width, .079, SASH, .17)
        if m.detail:
            w.panel(s, z, .045, h-.12, SASH, .17)
            if (index, level) in [(2, 1), (6, 2), (8, 0), (10, 1), (12, 0)]:
                w.box(s, z, .72, .46, .38, "c5c0b4", .27)
                for dz in (.09, .17, .25):
                    w.panel(s, z+dz, .59, .04, "545453", .52)


def street(m, w, divisions, doors, shades):
    L = w.length
    w.panel(L/2, 0, L, 4.64, "394145", .04)
    for j, s in enumerate(divisions):
        w.box(s, 0, .23, .35, 4.32, CREAM, .09)
        if m.detail:
            for z, size, h in [(0, .39, .52), (.52, .32, .12),
                               (3.92, .34, .23), (4.15, .43, .12)]:
                w.box(s, z, size, .43, h, STONE, .11)
        if not j:
            continue
        x = (divisions[j-1]+s)/2
        span = s-divisions[j-1]-.34
        sill = .26 if j in doors else .89
        w.panel(x, sill, span, 3.24-sill, room_window("465963", *w.pt(x,sill)), .09)
        w.panel(x, 3.37, span, .65, glass("524f49"), .09)
        if j in doors:
            w.box(x, 0, span, .48, .19, STONE, .24)
            w.panel(x, sill, .1, 3, SASH, .14)
            if m.detail:
                for dx in (-.13, .13):
                    w.box(x+dx, 1.12, .035, .12, .51, "c5ac79", .17)
        elif m.detail:
            w.panel(x, .13, span-.13, .58, "51585b", .1)
            w.box(x, .79, span+.06, .23, .09, SASH, .12)
        if j in shades:
            a, b = x-span/2-.1, x+span/2+.1
            m.quad(w.pt(a, 3.08, 1.13), w.pt(b, 3.08, 1.13),
                   w.pt(b, 3.87, .16), w.pt(a, 3.87, .16), "fff9ed")
            w.box(x, 2.88, b-a, .06, .21, CREAM, 1.12)
    for z, d, h, tint in [(4.24,.45,.51,CREAM),(4.75,.66,.13,STONE),
                           (4.88,.82,.12,CREAM),(20,.39,.43,IRON),
                           (20.43,.93,.19,IRON),(20.62,1.14,.24,"25292c")]:
        w.box(L/2,z,L,d,h,tint,.1)
    if m.detail:
        for i in range(round(L/.44)):
            w.box((i+.5)*.44,4.58,.17,.21,.17,CREAM,.38)
        for i in range(round(L/.83)):
            w.box((i+.5)*.83,19.91,.18,.44,.52,IRON,.33)


def escape(m, w):
    # Two runs with landings across the western bays.
    for z in (5.24, 9.45, 13.4, 17.07):
        w.box(6.75,z,10.86,1.09,.12,IRON,.57)
        for h in (.3, 1.04):
            w.box(6.75,z+h,10.86,.062,.06,IRON,1.09)
        for j in range(55 if m.detail else 14):
            w.box(1.38+10.74*j/(54 if m.detail else 13),z+.1,.038,.05,.94,IRON,1.08)
        for x in (3.35, 9.58):
            rise = {5.24:4.21,9.45:3.95,13.4:3.67,17.07:3.86}[z]
            dx = 1.25 if z < 17 else .44
            for offset in (-.34,.34):
                m.beam(w.pt(x+offset,z,.99), w.pt(x+offset+dx,z+rise,.99),.049,IRON,4)
            if m.detail:
                for j in range(1,14):
                    w.box(x+dx*j/14,z+rise*j/14,.7,.14,.046,IRON,.99)


def build(m):
    m.prism(PLAN, 0, 20.86, brick("a85743"), cap="ada392")
    side, front = m.wall(A,B), m.wall(B,C)
    for wall, width in [(side,2.65),(front,front.length)]:
        wall.panel(wall.length-width/2, 5, width, 15, CREAM, .04)
    m.box(17.755,-3.919,5,.19,.19,15,CREAM)
    street(m,side,[.2,2.3,4.6,6.8,9,11.3,13.8,16.6,19.4,22.2,25,27.8,30.61],
           (1,4,5),range(7,13))
    street(m,front,[.18,2.41,5.3],(1,),(1,2))
    for i,x in enumerate([1.48,4.36,7.23,10.1,12.97,15.84,18.71,21.58,24.45,27.03,29.47]):
        upper(m,side,x,i==10,i)
    for i,x in enumerate([1.42,4.03]):
        upper(m,front,x,True,i+11)
    escape(m,side)
    for w in m.walls(PLAN):
        w.box(w.length/2,20.86,w.length,.18,.34,"928576",-.1)
    # Low curbs and a compact stair cover on the broader western leg.
    for x,y in [(13,-1.4),(6,-1.4),(-7,2)]:
        m.box(x,y,20.86,1.85,1.48,.27,IRON)
        m.box(x,y,21.13,1.61,1.23,.09,glass("66777a"))
        if m.detail:
            m.box(x,y,21.22,.06,1.24,.05,IRON)
    m.box(-9.7,-1,20.86,3.4,3.1,1.91,brick("925442"))
    m.box(-9.7,-1,22.77,3.58,3.28,.15,"81796d")
    for x in (-4.8,-.8,9.3):
        m.box(x,-2.91,20.86,.83,.83,.72,"786958")
        m.box(x,-2.91,21.58,.96,.96,.11,"c6baa3")
