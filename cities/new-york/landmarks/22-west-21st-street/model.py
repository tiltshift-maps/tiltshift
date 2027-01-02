"""Maynicke & Franke loft, facing local north on West 21st."""
from art import brick, glass, metal, room_window

PLACE = dict(name="22 West 21st Street", group="building",
             at=[-73.99213042, 40.74072097], angle=-28.93,
             replace=[[0, 0, 4, 4]], view=[0, 11.8, 30, 19.04, 23, -146])

IRON = metal("383337")
BUFF = brick("be9476")
CLAY = "e4c49f"
LIP = "c89f7c"
DECK = "dbd8cc"
X, Y = 15.438, 12.717


def build(m):
    m.box(0, 0, 0, 2*X, 2*Y, 47.8, brick("985f4c"), top=DECK)
    street = m.wall((X, Y), (-X, Y))
    yard = m.wall((-X, -Y), (X, -Y))

    def trim(s, z, w, h, paint, reach=.2):
        street.box(X+s, z, w, reach+.04+reach*.35, h, paint, (reach*.65-.04)/2)

    # Masonry fields and uninterrupted piers. The shop level has granite feet.
    trim(0, 0, 2*X-.02, 13.98, "aa9077", .055)
    trim(0, 13.98, 2*X-.02, 28.76, BUFF, .055)
    trim(0, 42.74, 2*X-.02, 4.45, CLAY, .055)
    for i in range(6):
        s = (i-2.5)*5.92
        trim(s, 0, 1.24, 1.21, "a29788", .33)
        trim(s, 1.21, 1.22, .16, CLAY, .36)
        if m.detail:
            for j in range(20):
                trim(s, 1.37+j*.61, 1.16, .543, "ddc8ae", .295)
            trim(s, 13.5, 1.22, .22, CLAY, .39)
        else:
            trim(s, 1.37, 1.16, 12.35, "ddc8ae", .29)
        trim(s, 14.05, 1.03, 20.56, brick("c99f81"), .19)
        trim(s, 34.95, 1.03, 7.38, brick("c99f81"), .19)
        for z in (34.4, 42.15):
            trim(s, z-.55, .58, .61, LIP, .31)
            trim(s, z-.22, .96, .27, CLAY, .42)
            if m.detail:
                for side in (-.29, .29):
                    trim(s+side, z-.45, .18, .22, CLAY, .36)
        for side in (-.29, .29):
            trim(s+side, 45.65, .29, 1.05, IRON, .58)
            trim(s+side, 46.25, .38, .46, metal("514340"), .91)

    for z in (13.72, 34.53, 42.37):
        trim(0, z, 30.86, .32, CLAY, .52)
        if m.detail:
            trim(0, z+.32, 30.86, .105, LIP, .63)
            for k in range(98):
                trim((k-48.5)*.31, z-.135, .155, .135, "e1bb94", .275)
    trim(0, 46.68, 30.86, .48, IRON, 1.04)
    trim(0, 47.16, 30.86, .64, metal("4d4040"), 1.19)
    if m.detail:
        trim(0, 47.45, 30.83, .14, metal("695653"), 1.27)
        for k in range(40):
            trim((k-19.5)*.74, 46.42, .29, .26, IRON, .78)

    for bay in range(5):
        s = (bay-2)*5.92
        u = X+s
        # Lobby in the easternmost bay, iron lintels and shop transoms elsewhere.
        trim(s, .02, 4.78, 13.52, IRON, .104)
        street.panel(u, .12, 4.42, 4.06, glass("927f68" if not bay else "516168"), .15)
        for dx in (-1.1, 0, 1.1):
            trim(s+dx, .05, .115, 4.18 if dx else 2.85, IRON, .224)
        trim(s, 2.86, 2.16, .14, IRON, .25)
        trim(s, 4.13, 4.68, .16, IRON, .26)
        for dx in (-1.72, 1.72):
            trim(s+dx, 0, 1.08, .42, IRON, .27)
        if m.detail:
            for dx in (-.15, .15):
                trim(s+dx, .87, .055, .83, metal("b6a786"), .34)
            for z in (4.53, 8.97):
                for dx in (-1.5, 0, 1.5):
                    trim(s+dx, z, 1.34, .53, metal("564b47"), .16)
                    trim(s+dx, z+.07, 1.19, .39, IRON, .205)
        for floor in range(2, 13):
            low = floor <= 3
            arch = floor == 9
            z = {2: 5.29, 3: 9.74, 12: 43.1}.get(floor, 14.48+3.54*(floor-4))
            h = 3.25 if low else 2.32 if arch else 2.53
            w = 4.39 if low else 4.55
            ink = room_window(("475667", "556474", "526072")[(bay+floor)%3],
                              *street.pt(u, z))
            if not low:
                trim(s, z-.1, 4.85, h+.25, IRON, .118)
                if m.detail:
                    trim(s, z-.18, 4.88, .14, LIP, .254)
                else:
                    street.panel(u, z-.18, 4.88, .14, LIP, .2)
            street.panel(u, z, w, h, ink, .16)
            if arch:
                for j in range(6):
                    a, b = (j-3)/3, (j-2)/3
                    def head(t, dz, out):
                        return street.pt(u+t*w/2, z+h+.44*(1-t*t)+dz, out)
                    m.quad(street.pt(u+a*w/2, z+h, .16),
                           street.pt(u+b*w/2, z+h, .16),
                           head(b, 0, .16), head(a, 0, .16), ink)
                    m.quad(head(a, 0, .18), head(b, 0, .18),
                           head(b, .15, .18), head(a, .15, .18), IRON)
                trim(s, 34.01, .48, .52, CLAY, .36)
            for dx in (-.79, .79):
                if m.detail:
                    trim(s+dx, z-.02, .17, h+(.43 if arch else .04), IRON, .214)
                else:
                    street.panel(u+dx, z, .17, h+(.4 if arch else 0), IRON, .21)
            if m.detail and not low:
                street.panel(u, z+h*.48, w, .095, IRON, .204)
                if not arch:
                    trim(s, z+h+.16, 4.72, .09, "af8667", .14)
            if bay == 4 and floor in (7, 8):
                trim(s, z, 1.36, 1.04, metal("453f3f"), .87 if floor == 8 else .26)

    for floor in range(12):
        z = 1+floor*4.43 if floor < 3 else 14.5+(floor-3)*3.54
        for bay in range(6):
            u = X+(bay-2.5)*4.94
            yard.panel(u, z-.09, 3.63, 2.54, IRON, .05)
            yard.panel(u, z, 3.4, 2.33, room_window("52636a", *yard.pt(u, z)), .095)
            if m.detail:
                for dx in (-.58, .58):
                    yard.panel(u+dx, z, .12, 2.33, IRON, .14)
                yard.panel(u, z+1.12, 3.4, .11, IRON, .15)
                yard.box(u, z-.16, 3.8, .28, .14, "b69a82", .07)
    rooftop(m)


def rooftop(m):
    # Relative CityGML roof tiers registered back to the footprint.
    for sign, end, back, height in ((1, 6.51, -1.74, 50.5), (-1, 7.27, -2.08, 50.7)):
        ring = [(sign*x, y) for x, y in [(12.65, back), (X, back), (X, end),
                                          (11.64, end), (11.64, 2.25), (12.65, 2.25)]]
        m.prism(ring[::sign], 47.8, height, "a99a8c", cap=DECK)
    m.box(6.48, -.16, 47.8, 9.74, 3.52, 3.5, "ac9c8b", top=DECK)
    for s in (-1, 1):
        m.box(0, s*12.58, 47.8, 30.86, .25, .44, "baa899")
    for x, y in [(-7, 4), (6, 4), (-6, -5), (6, -5), (0, -.8)]:
        m.box(x, y, 47.8, 3.15, 1.96, .49, "998c80")
        m.box(x, y, 48.29, 2.88, 1.72, .17, glass("849398"))
        if m.detail:
            for dx in (-.94, 0, .94):
                m.box(x+dx, y, 48.46, .087, 1.86, .08, DECK)
    for x in (-6.6, -5.25):
        m.box(x, 8.4, 47.8, 1.16, 1.54, .88, "aba79e")
        m.column(x, 8.4, 48.68, .43, .14, IRON, 8)
    # Steel trestle supporting the western tank, with a continuous underside.
    x, y = -6.45, -.54
    for a in (-1.61, 1.61):
        for b in (-1.61, 1.61):
            m.box(x+a, y+b, 47.8, .25, .25, 2.8, IRON)
        if m.detail:
            m.beam((x+a, y-1.61, 47.86), (x+a, y+1.61, 50.55), .09, IRON)
            m.beam((x-1.61, y+a, 47.86), (x+1.61, y+a, 50.55), .09, IRON)
    m.box(x, y, 50.6, 4.54, 4.54, .33, IRON)
    n = 16 if m.detail else 10
    m.column(x, y, 50.93, 2.13, 4.05, "a37b5c", n, cap=False)
    for z in (51.12, 52.39, 53.65, 54.8):
        m.column(x, y, z, 2.18, .1, IRON, n, cap=False)
    m.column(x, y, 54.98, 2.24, .92, "bd9271", n, upper=.12)
