"""425 Broadway, local x runs up Broadway, y into the block."""
from art import brick, glass, metal, room_window

PLACE = dict(name="425 Broadway", group="building", at=[-74.00186416, 40.71988114],
             angle=57.088874, replace=[[0, 0, 3, 4]], frame=320, view=[0, -15, 10, 20.38, 32, -36])

FRONT = -15.367
RING = [(-3.783, FRONT), (3.776, FRONT), (3.783, 15.367),
        (1.096, 15.367), (-3.775, 15.367), (-3.780, -3.872)]
sand, edge, shade = "d9ac8e", "f2d1ad", "a27460"
iron, bronze, black = metal("373338"), metal("524148"), metal("24242c")
roof = "bcb8ae"


def build(m):
    m.prism(RING, 0, 23.60, brick("9c6957"), cap=roof)
    box = m.box

    def front(x, z, w, h, out, paint, inset=-.01):
        assert min(w, h, out-inset) > 0
        box(x, FRONT-(out+inset)/2, z, w, out-inset, h, paint)

    def rod(a, b, r=.023):
        m.wire((a[0], FRONT-a[1], a[2]), (b[0], FRONT-b[1], b[2]), r, "272633")

    # Deep black storefront, separate raised office entry on the left.
    front(0, 0, 7.54, 5.7, .06, black)
    for j, x in enumerate((-2.39, 0, 2.39)):
        front(x, .44, 1.99, 3.95, .09, glass("42505a" if j != 1 else "64717a"), .06)
        if j != 1:
            front(x, .44, .082, 2.62, .15, iron, .09)
            front(x, 3.06, 2, .10, .16, bronze, .08)
            if m.detail:
                for s in (-1, 1):
                    front(x+s*.136, 1.23, .045, .61, .21, "c7ae83", .09)
        # Individual inclined canvas hoods with a straight hanging valance.
        m.prism([(x-1.08, FRONT-1.26), (x+1.08, FRONT-1.26),
                 (x+1.08, FRONT-1.12), (x-1.08, FRONT-1.12)],
                3.19, 4.89, "38353b",
                roof=[(x-1.08, FRONT-.25), (x+1.08, FRONT-.25),
                      (x+1.08, FRONT-.05), (x-1.08, FRONT-.05)], bottom=True)
        front(x, 3.01, 2.16, .18, 1.26, black, 1.12)
        if m.detail:
            for s in (-1, 1):
                rod((x+s, .08, 3.15), (x+s, 1.2, 3.15))
    for k in range(3):
        front(-2.39, k*.145, 2.06, .145, .96-.24*k, "74655e", .05)
    for x in (-3.57, -1.195, 1.195, 3.57):
        m.column(x, FRONT-.14, .48, .18, 4.52, iron, 10, upper=.137)
        front(x, 0, .39, .48, .36, bronze)
        front(x, 5, .41, .24, .37, bronze)
    front(0, 5.24, 7.53, .42, .34, iron)
    front(0, 5.66, 7.54, 17.16, .10, sand)

    for level, (z, rise) in enumerate(((5.75,4.76), (10.51,4.39), (14.90,4.09), (18.99,3.83))):
        front(0, z, 7.54, .17, .43, edge, .09)
        if m.detail:
            front(0, z-.13, 7.52, .13, .32, shade, .09)
            front(0, z+.17, 7.51, .10, .27, sand, .09)
        sill, head = z+.47, z+rise-.55
        for j, x in enumerate((-2.31, 0, 2.31)):
            front(x, sill-.09, 2.06, head-sill+.18, .13, shade, .10)
            front(x, sill, 1.86, head-sill, .16, bronze, .13)
            pane = room_window(("53616a","45525d","62727b")[(level+j)%3], x, FRONT, sill)
            front(x, sill+.1, 1.66, head-sill-.20, .19, pane, .16)
            front(x, sill+.1, .071, head-sill-.2, .225, iron, .19)
            if m.detail:
                front(x, head-(head-sill)*.39, 1.68, .074, .24, iron, .19)
                front(x, sill-.13, 2.04, .13, .33, edge, .13)
                # Chamfered shoulders of the cast surrounds.
                for s in (-1,1):
                    a=x+s*1.03
                    b=x+s*.77
                    m.quad((a, FRONT-.31, head-.24), (b, FRONT-.31, head+.03),
                           (b, FRONT-.31, head+.16), (a, FRONT-.31, head+.16), sand)
                    m.quad((a, FRONT-.31, head-.24), (a, FRONT-.12, head-.24),
                           (b, FRONT-.12, head+.03), (b, FRONT-.31, head+.03), shade)
                front(x, head+.06, 1.54, .1, .30, sand, .10)
        for x in (-3.52,-1.155,1.155,3.52):
            if abs(x)>3:
                front(x, z+.28, .405, rise-.66, .28, sand, .10)
            else:
                m.column(x, FRONT-.19, z+.28, .16, rise-.66, sand,
                         12 if m.detail else 6, upper=.135)
            if m.detail:
                for base, width, h in ((z+.28,.43,.14),(head-.12,.4,.14),(head+.02,.46,.15)):
                    front(x, base, width, h, .395, edge, .10)

        # Four platforms, the top one short. All three flights climb right.
        left = -.80 if level==3 else -2.51
        right = 3.49
        deck = z+.39
        front((left+right)/2, deck-.125, right-left, .125, 1.48, iron, .23)
        for x in (left+.06, right-.06):
            rod((x,.28,deck-.62),(x,1.42,deck-.08),.056)
            rod((x,.28,deck+.99),(x,1.44,deck+.99),.038)
            for d in (.28,.86,1.44):
                rod((x,d,deck-.07),(x,d,deck+1),.032)
        rod((left+.06,1.44,deck+.99),(right-.06,1.44,deck+.99),.046)
        count = 31 if m.detail else 10
        for t in range(1,count):
            x=left+.06+(right-left-.12)*t/count
            rod((x,1.44,deck),(x,1.44,deck+.99),.016 if m.detail else .024)
        if level<3:
            for d in (.54,1.18):
                rod((-1.99,d,deck),(2.36,d,deck+rise),.083)
                rod((-1.99,d,deck+.86),(2.36,d,deck+rise+.86),.03)
                for t in (0,.5,1):
                    x,h=-1.99+4.35*t,deck+rise*t
                    rod((x,d,h),(x,d,h+.86))
            for t in range(1,17):
                x,h=-1.99+4.35*t/17,deck+rise*t/17
                if m.detail:
                    front(x,h-.04,.235,.08,1.22,iron,.5)
                else:
                    rod((x,.54,h),(x,1.18,h),.05)
    for x in (2.73,3.36):
        rod((x,1.5,4.72),(x,1.5,11.82),.04)
    for i in range(22):
        rod((2.73,1.5,4.81+.32*i),(3.36,1.5,4.81+.32*i))

    # Bracketed crown with a split segmental pediment.
    front(0,22.82,7.54,.84,.32,bronze)
    front(0,23.66,7.55,.22,.72,iron)
    front(0,22.68,7.53,.14,.41,iron,.1)
    for x in (-3.48,-1.155,1.155,3.48):
        front(x,22.45,.36,1.21,.56,iron,.09)
        front(x,23.42,.49,.55,.77,bronze,.3)
        if m.detail:
            front(x,23.56,.27,.28,.82,iron,.77)
    if m.detail:
        for i in range(-10,11):
            front(i*.32,23.42,.119,.22,.51,black,.32)
    for s in (-1,1):
        for i in range(5):
            x = 1.93-i*.304
            h = .15+.83*(1-(1-i/5)**2)
            end = .15+.83*(1-(1-(i+1)/5)**2)
            a,b=s*x,s*(x-.304)
            for y in (.17,.52):
                m.quad((a,FRONT-y,23.88),(b,FRONT-y,23.88),
                       (b,FRONT-y,23.88+end),(a,FRONT-y,23.88+h),iron)
            m.quad((a,FRONT-.52,23.88+h),(b,FRONT-.52,23.88+end),
                   (b,FRONT-.17,23.88+end),(a,FRONT-.17,23.88+h),bronze)
            rod((a,.54,23.88+h),(b,.54,23.88+end),.076)
            if i in (0,4):
                u,v=(a,h) if i==0 else (b,end)
                m.quad((u,FRONT-.52,23.88),(u,FRONT-.17,23.88),
                       (u,FRONT-.17,23.88+v),(u,FRONT-.52,23.88+v),iron)

    for x in (-3.66,3.66):
        box(x,0,23.6,.21,30.73,.32,"928276")
    box(0,15.23,23.6,7.1,.23,.32,"928276")
    box(0,-15.20,23.6,7.1,.34,.28,bronze)
    box(0,6.7,23.6,5.6,4.8,1.37,"9b9186",top="b1a99e")
    box(-1.54,7.63,24.97,1.62,1.87,.24,iron,top=glass("657177"))
    for x in (-2.43,-.79,.85,2.49):
        box(x,2.48,23.60,1.19,1.42,.65,"827e77")
        box(x,2.48,24.25,1.28,1.48,.12,"cdc4b3")
        if m.detail:
            m.column(x,2.48,24.37,.43,.055,iron,12)
    box(-2.68,-11.83,23.6,1.29,1.47,1.22,brick("846151"))
    box(-2.68,-11.83,24.82,1.44,1.62,.16,"675955")
    if m.detail:
        for x,y in ((2.92,11.34),(-2.9,12.27),(1.65,-6.2),(-2.3,-1.55)):
            m.column(x,y,23.6,.16,.55,iron,8)
            m.column(x,y,24.15,.24,.11,"afa99e",8)
