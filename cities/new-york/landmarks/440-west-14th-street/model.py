"""Washington and West 14th. Local +Y points up the avenue."""
from art import brick, glass, metal, room_window, standing_seam

PLACE = dict(name="Diane von Furstenberg Headquarters", group="building",
             at=[-74.00739135, 40.74149498], angle=-28.97444,
             replace=[[0, 0, 2, 2]], frame=356, view=[0, 3, 10, 19.04, 45, -137])

X, Y, JOIN = 11.604, 15.505, -4.11
iron = metal("33383c")
bronze = metal("54443e")
terra = brick("aa5643")
stone = "855044"
patina = metal("59807e")


def frontage(m, wall, bays, divisions, posts, door, style):
    length = wall.length
    middle = length / 2
    low = style == "loft"
    ornate = style == "cole"
    height = 14.7 if low else 17.3
    cornice = patina if style == "middle" else bronze

    for a, b in zip(posts, posts[1:]):
        w = b-a-.22
        s = (a+b)/2
        assert w > .8
        paint = room_window("789599", *wall.pt(s, .25))
        wall.panel(s, .22, w, 3.94, paint, .06)
        if m.detail or door == a:
            wall.panel(s, .22, .065, 3.94, iron, .11)
            wall.panel(s, 3.48, w, .10, iron, .12)
        if door == a:
            wall.box(s, .04, w, .35, .18, "b6aaa0", .16)
            for k in (-1, 1):
                wall.box(s+k*.20, 1, .055, .12, .9, "d7c09b", .15)
    for s in posts:
        wall.box(s, 0, .27, .31, 4.35, iron, .12)
        if m.detail:
            for z in (0, 3.92):
                wall.box(s, z, .40, .38, .31, bronze, .14)
    wall.box(middle, 4.15, length, .36, .48, iron, .16)

    for i, s in enumerate(bays):
        w = 1.14 if style == "middle" else 1.36
        for j in range(2 if low else 3):
            z = (5.64+4.15*j) if low else (5.22+3.79*j)
            h = 2.59 if low else 2.44
            assert min(w, h) > .16
            wall.panel(s, z-.08, w+.18, h+.16, "492f2a", .04)
            wall.panel(s, z, w, h, room_window(("53717a","435f6b","607a83")[(i+j)%3],
                                               *wall.pt(s,z)), .085)
            if m.detail:
                wall.box(s, z-.14, w+.26, .28, .14, bronze, .09)
                if not low:
                    wall.box(s, z+h+.04, w+.27, .22, .18, stone, .075)
                    if not ornate:
                        wall.box(s, z+h+.22, w+.43, .29, .09, bronze, .09)
                if ornate and j == 1:
                    wall.panel(s, z-.93, w, .55, "8b4035", .05)
                    wall.panel(s, z-.85, w-.2, .38, "b36049", .09)
        if ornate and m.detail:
            for k in (-.46, 0, .46):
                u = s+k
                m.tri(wall.pt(u-.19,15.52,.08), wall.pt(u+.19,15.52,.08),
                      wall.pt(u,15.96,.08), "77382d")
    for s in divisions:
        wall.box(s, 4.66, .67, .25, 12.48, terra, .09)
        if m.detail:
            for z in (6, 9.45, 13.0):
                wall.panel(s, z, .23, 2.19, "8f4132", .24)
                wall.box(s, z+2.19, .76, .32, .15, stone, .13)
    if low:
        for s in (.68, length-.68):
            wall.box(s, height, 1.36, .47, .32, terra, -.235)
        return
    wall.box(middle, 16.12, length, .39, .82, cornice, .12)
    wall.box(middle, 16.94, length, .83, .36, cornice, .34)
    if m.detail:
        wall.box(middle, 16, length, .45, .12, bronze, .17)
        count = round(length/1.42)
        for i in range(count):
            wall.box(length*(i+.5)/count, 16.18, .21, .42, .74, cornice, .45)


def jewel(m):
    # A skew lattice, compressed into a ridge over the south terrace.
    base = [(-1.54,-12.06),(3.30,-15.505),(10.28,-13.02),
            (7.50,-5.42),(3.01,-2.33),(-1.54,1.23)]
    mid = [(-1.54,-12.06),(3.30,-15.505),(10.28,-13.02),
           (7.50,-5.42),(3.01,-2.33),(-1.54,1.23)]
    base[2] = (8.12,-11.28)
    top = [(-1.54,-11.9),(3.3,-14.3),(8.0,-11.7),
           (5.8,-6.8),(2.6,-3.65),(-1.54,-.25)]
    rings = [[(*p,z) for p in ring] for ring,z in
             ((base,17.3),(mid,20.9),(top,24))]
    ribs = set()

    def facet(a,b,c,i):
        m.tri(a,b,c,glass(("83bbc3","addaDE","729ca9","97c6ca")[i%4]))
        for u,v in ((a,b),(b,c),(c,a)):
            ribs.add(tuple(sorted((u,v))))

    for lower, upper in zip(rings, rings[1:]):
        for i in range(6):
            j = (i+1)%6
            facet(lower[i],lower[j],upper[i],i)
            facet(upper[i],lower[j],upper[j],i+1)
    crown = rings[-1]
    for i in range(6):
        facet(crown[i],crown[(i+1)%6],(2,-8,24),i)
    for a,b in sorted(ribs):
        m.wire(a,b,.065,iron)


def build(m):
    m.box((JOIN-X)/2,0,0,X+JOIN,2*Y,14.7,brick("985444"),top="797675")
    m.box((JOIN+X)/2,0,0,X-JOIN,2*Y,17.3,terra,top="b9afa1")
    east = m.wall((X,-Y),(X,Y))
    frontage(m,east,[1.42,5.6,7.91,11.8,14.19,16.58,18.97,23.04,25.47,29.61],
             [3.43,9.84,20.98,27.52],[.22,3.5,7,10.5,14,17.5,21,24.5,27.5,30.79],24.5,"cole")
    frontage(m,m.wall((X,Y),(3,Y)),[1.32,4.25,7.18],[2.79,5.71],
             [.22,2.94,5.85,8.38],None,"cole")
    frontage(m,m.wall((3,Y),(JOIN,Y)),[1,2.72,4.4,6.11],[],
             [.22,1.53,5.41,6.89],1.53,"middle")
    frontage(m,m.wall((JOIN,Y),(-X,Y)),[1.18,3.36,4.95,6.53],[],
             [.22,2.43,4.78,7.27],None,"loft")

    # One continuous cantilever around the corner.
    d = 2.96
    m.prism([(-X,Y),(X,Y),(X,-Y),(X+d,-Y),(X+d,Y+d),(-X,Y+d)],
            4.57,4.78,iron,cap=metal("65645e"),bottom=True)
    for wall,n in ((east,9),(m.wall((X,Y),(-X,Y)),7)):
        for i in range(n):
            s = (i+.5)*wall.length/n
            m.wire(wall.pt(s,8.48),wall.pt(s,4.77,d-.13),.033,iron)
            if m.detail:
                wall.box(s,4.39,.13,d,.18,iron,d/2)
                wall.box(s,8.35,.23,.2,.26,iron,.08)
        if m.detail:
            for i in range(n*6):
                wall.box((i+.5)*wall.length/(n*6),4.78,.055,d,.04,"90877c",d/2)

    for y in (-12.2,-5.7,5.43,12):
        m.box(X-.36,y,17.3,.72,2.07,1.12,terra)
        m.box(X-.36,y,18.42,.82,2.19,.14,bronze)

    # Set-back studio, planted cap and folded glass south end.
    studio = [(JOIN,1.23),(-1.54,1.23),(3.01,-2.33),(7.5,-5.42),
              (9.44,-5.42),(9.44,11.73),(JOIN,11.73)]
    m.prism(studio,17.3,20.45,"adaba0",cap=False)
    m.prism(studio,20.45,20.9,metal("ded6c4"),cap="777c50")
    for a,b,n in [(studio[4],studio[5],7),(studio[5],studio[6],5)]:
        w=m.wall(a,b)
        span=w.length/n
        for i in range(n):
            s=(i+.5)*span
            w.panel(s,17.41,span-.12,2.95,room_window("76a2aa",*w.pt(s,17.41)),.05)
            if m.detail:
                w.panel(s,17.41,.05,2.95,iron,.09)
    m.box(-2.825,-5.415,17.3,2.57,13.29,3.6,standing_seam("83888a"),top="676361")
    m.prism([(JOIN,-Y),(3.30,-Y),(-1.54,-12.06),(JOIN,-12.06)],
            17.3,20.6,standing_seam("777e80"),cap="77716d")
    jewel(m)
    for y in (-8,-2.3,3.3,9.1):
        m.box(-5.96,y,14.7,2.8,3.65,.37,iron)
        m.box(-5.96,y,15.07,2.46,3.44,1.19,metal("aaa79b"))
        if m.detail:
            for k in (-.79,.79):
                m.column(-5.96,y+k,16.26,.64,.12,iron,12)
                m.column(-5.96,y+k,16.38,.22,.08,"aaa69a",8)
    m.box(-8.3,0,14.7,.92,25,.61,metal("858789"))
    for y in (-8.7,-4.8):
        m.box(-2.77,y,20.9,1.19,2,.54,metal("acaaa2"))
