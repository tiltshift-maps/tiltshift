"""Bridge Street loft. Local west is the street, east is the service end."""
from art import glass, metal, room_window

PLACE = dict(name="397 Bridge Street", at=[-73.98503966, 40.69135151],
             angle=-2.95, group="building", view=[-5, 0, 18, 19.32, 41, 77],
             detail=70, replace=[[0, 0, 3, 3]])

iron = metal("30303a")
edge = metal("50505a")
sash = "252835"
stone = "e4dfd4"
shade = "b3ada6"
shell = "d0c9bd"
deck = "b7b4ad"
levels = [(5.75, 3.49), (10.35, 2.62), (14.0, 2.59), (17.95, 2.52),
          (21.55, 2.52), (25.15, 2.52), (28.75, 2.52), (32.35, 1.92)]


def front(m):
    w = m.wall((-14.105, 6.52), (-14.105, -6.52))
    # Tall transoms, office vestibule to the left, inset shop door on right.
    for s, width in [(1.57, 2.12), (4.32, 3.26), (7.99, 1.86), (10.69, 3.46)]:
        door = s in (1.57, 7.99)
        out = .045 if door else .24
        w.box(s, .06, width, out, 4.50, iron, out/2)
        w.panel(s, .19, width-.15, 2.84, glass("415463") if door else
                room_window("58717a", *w.pt(s, .19)), out+.025)
        w.panel(s, 3.14, width-.15, 1.34, glass("465660"), out+.025)
        w.panel(s, .16, .065, 4.34, sash, out+.045)
        if door and m.detail:
            for d in (-.12, .12):
                w.box(s+d, .83, .04, .13, .94, metal("c0b49f"), .13)
    for s, width in [(.27,.48),(6.505,1.04),(12.72,.54)]:
        w.box(s, 0, width, .34, 4.56, iron, .17)
        if m.detail:
            w.panel(s, .44, width-.18, 3.38, "222530", .36)
    w.box(1.57, 3.12, 2.5, 1.12, .12, edge, .56)
    if m.detail:
        for s in (.54, 2.6):
            m.wire(w.pt(s, 3.22, 1), w.pt(s, 4.4, .09), .022, "46454a")

    # Three courses of projecting ironwork with a deep bracketed crown.
    for z, h, depth, count in [(4.56,1.19,.63,28),(16.59,1.36,.75,17),(35.36,1.75,1.04,12)]:
        w.box(6.52, z, 12.98, .35, h-.19, iron, .175)
        w.box(6.52, z+h-.19, 13.0, depth, .19, edge, depth/2)
        if m.detail:
            for dz, d in [(.09,.43), (h-.32,depth-.08)]:
                w.box(6.52, z+dz, 12.98, d, .095, edge, d/2)
            for j in range(count):
                w.box(.65+11.74*j/(count-1), z+h-.64, .14, depth-.37,
                      .32, iron, .35+(depth-.37)/2)
    for s, width in [(.39,.72),(6.52,1.04),(12.65,.72)]:
        for base, top in [(5.75,16.59),(17.95,34.18)]:
            w.box(s, base, width, .18, top-base, shade, .09)
            n = round((top-base)/.52)
            step = (top-base)/n
            if m.detail:
                for j in range(n):
                    w.box(s, base+j*step, width, .16, step-.054, stone, .26)
            else:
                w.panel(s, base, width, top-base, stone, .28)
        w.box(s, 34.03, width+.06, .42, .21, stone, .21)
        w.box(s, 35.04, .45, .54, 1.79, iron, .27)

    for s in (3.375,9.665):
        for i,(z,h) in enumerate(levels):
            tint = room_window(("526574","465865","566975")[i%3], *w.pt(s,z))
            w.panel(s, z, 5.25, h, tint, .06)
            if i in (0,1,3,4,5,6):
                w.box(s, z+h, 5.25, .17, 1.01, "cdc7be", .085)
                if m.detail:
                    for d in (-1.28,1.28):
                        w.panel(s+d, z+h+.16, 2.4, .66, stone, .19)
            if i:
                w.box(s, z-.12, 5.25, .27, .12, stone, .135)
            if i == 7:
                # Shallow segmental heads with a raised archivolt and key.
                for j in range(12):
                    def point(k, rise, out):
                        t = k/6-1
                        return w.pt(s+2.625*t, z+h+.52*(1-t*t)+rise, out)
                    m.tri(w.pt(s,z+h,.06), point(j+1,0,.06), point(j,0,.06), tint)
                    for rise, out, thick, color in [(.04,.20,.23,stone),(.29,.31,.10,shade)]:
                        m.quad(point(j,rise,out), point(j+1,rise,out),
                               point(j+1,rise+thick,out), point(j,rise+thick,out), color)
                w.box(s,34.72,.42,.39,.54,stone,.195)
            for k in range(1,12):
                if not m.detail and k%4:
                    continue
                extra = .52*(1-(k/6-1)**2) if i==7 else 0
                w.panel(s+(k-6)*.4375,z,.08 if k%4==0 else .031,h+extra,sash,.09)
            for j in ([1,2,3] if m.detail else [2]):
                w.panel(s,z+h*j/4,5.25,.042,sash,.105)


def returns(m):
    for sign in (-1,1):
        w = m.wall((-14.105*-sign, sign*6.52), (14.105*-sign, sign*6.52))
        for i,(z,h) in enumerate(levels[2:],2):
            for j in range(7):
                s = 2.13+3.99*j
                w.panel(s,z-.06,3.19,h+.12,sash,.03)
                tint = room_window("52616a", *w.pt(s,z))
                w.panel(s,z,2.97,h,tint,.055)
                if m.detail:
                    w.panel(s,z,.085,h,iron,.08)
                    w.box(s,z-.11,3.24,.15,.11,shade,.075)
    back = m.wall((14.105,-6.52),(14.105,6.52))
    for z,h in levels:
        for s in (1.84,4.96,8.08,11.2):
            back.panel(s,z,1.85,h,room_window("485964",*back.pt(s,z)),.05)
            if m.detail:
                back.panel(s,z+h*.52,1.85,.08,sash,.08)
                back.box(s,z-.1,2,.21,.1,shade,.105)


def roof(m):
    for y in (-6.42,6.42):
        m.box(0,y,36.44,28.21,.20,.49,shell)
    m.box(14.005,0,36.44,.20,12.64,.49,shell)
    # Two rectangles form the L of the survey's higher roof plane.
    for x,y,a,b in [(-8.38,4.80,7.5,3.43),(-10.81,2.08,2.64,2.01)]:
        m.box(x,y,36.44,a,b,3.26,"aca69d",top="dedbd0")
    for x in (1.25,10.92):
        m.box(x,3.46,36.44,4.29,4.42,.62,edge)
        m.column(x,3.46,37.06,1.84,1.62,"927a61",16)
        m.column(x,3.46,38.68,1.93,.40,"ba9772",16,.17)
        if m.detail:
            for z in (37.28,38.40):
                m.column(x,3.46,z,1.87,.08,iron,16)
            m.column(x,3.46,39.08,.17,.09,edge,10)
    m.box(6.11,3.62,36.44,3.88,3.26,1.18,"e1dacf")
    m.box(6.11,3.62,37.62,2.28,.97,.12,iron)
    if m.detail:
        for y in (2.07,3.48,4.89):
            m.box(-2.89,y,36.44,2.35,1.19,.94,"878888",top="cbc9be")
            for x in (-3.46,-2.32):
                m.column(x,y,37.38,.42,.08,iron,10)
        for x in (-10,-6,-2,2,6,10):
            m.box(x,-2.58,36.44,.055,7.4,.025,"989796")


def build(m):
    # Follow the garage wall, clearing Offerman's shallow trim at the SW corner.
    base = [(-14.105,-6.36),(-13.84,-6.36),(-13.84,-6.515),(9.28,-6.515),
            (14.105,-6.52),(14.105,6.665),(9.62,6.61),(-14.105,6.55)]
    m.prism(base,0,13,shell)
    m.box(0,0,13,28.21,13.04,23.44,shell,top=deck)
    front(m)
    returns(m)
    roof(m)
