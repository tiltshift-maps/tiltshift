"""227 Tenth Avenue. Local +X faces the avenue, +Y runs uptown."""
from art import brick, glass, metal, room_window

PLACE = dict(name="227 Tenth Avenue", at=[-74.00416987, 40.74812491],
             angle=-28.90565, group="building", replace=[[0, 0, 3, 3]],
             frame=365, view=[1.5, 0, 9.8, 20.55, 47, -46], detail=58)

iron = metal("28272a")
bronze = metal("544337")
gold = metal("d3a45c")
cream = brick("f1e4c9")
trim = "b78962"
shadow = "362d2a"
stone = "bcb2a2"


def storefront(m, f):
    f.box(3.8, 0, 7.56, .13, 4.18, iron, .055)
    # Raised restaurant threshold and separate apartment entrance.
    for s, width in ((1.04, 1.52), (6.83, 1.12)):
        for i in range(3):
            depth = 1.19 - i*.30
            f.box(s, .16*i, width, depth, .16, stone, depth/2)
        f.panel(s, .48, width-.14, 2.44, "ab6a3d", .15)
        f.panel(s, 1.18, width-.33, 1.59, glass("38434a"), .18)
        if m.detail:
            for sign in (-1, 1):
                f.panel(s+sign*width*.19, .61, width*.30, .43, "854629", .19)
            f.box(s+.32, 1.05, .06, .09, .32, gold, .22)
    for i in range(4):
        s = 2.43 + i
        f.panel(s, 1, .93, 1.92, room_window("405461", *f.pt(s, 1)), .16)
        if m.detail:
            f.panel(s, .25, .85, .53, "443b35", .15)
            f.panel(s, .32, .7, .4, iron, .19)
    for s,w in ((1.04,1.33),(2.43,.9),(3.43,.9),(4.43,.9),(5.43,.9),(6.83,.87)):
        f.panel(s, 3.03, w, .61, glass("596065"), .16)
    for s in (.14, 1.86, 6.09, 7.46):
        f.box(s, .05, .24, .28, 3.76, iron, .18)
        for z in (.35, 2.86, 3.67):
            f.box(s, z, .29, .34, .09, gold, .19)
        if m.detail:
            for d in (-.07, 0, .07):
                f.panel(s+d, .51, .024, 2.30, "726557", .33)
            f.panel(s, 3, .15, .55, gold, .33)
    f.box(3.8, 3.8, 7.58, .39, .4, iron, .18)
    f.box(3.8, 4.18, 7.59, .52, .1, bronze, .23)
    if m.detail:
        f.box(3.94, .24, 4, .38, .28, iron, .45)
        for s in (1.87, 6.11):
            f.box(s, .33, .06, 1, .91, iron, .74)
            f.box(s, 1.23, .08, 1.07, .07, bronze, .74)


def escape(m, f):
    for k in range(3):
        z = 4.31 + k*3.57
        f.box(3.8, z, 3.63, .97, .095, iron, .52)
        f.box(3.8, z+.95, 3.63, .06, .055, iron, .99)
        for j in range(19 if m.detail else 7):
            s = 2.02 + j*3.56/(18 if m.detail else 6)
            f.box(s, z+.09, .032, .038, .86, iron, .99)
        for s in (2.02, 5.58):
            f.box(s, z+.95, .05, .94, .055, iron, .52)
            if m.detail:
                for d in (.2, .45, .7):
                    f.box(s, z+.09, .04, .04, .86, iron, d)
                m.beam(f.pt(s, z-.52, .06), f.pt(s, z, .92), .045, iron)
        if m.detail:
            f.box(3.8, z+.78, 3.6, .045, .035, iron, .99)
    for s in (3.57, 4.03):
        f.box(s, 4.36, .045, .055, 8.18, iron, 1.06)
    for j in range(26 if m.detail else 13):
        f.box(3.8, 4.48+j*(.31 if m.detail else .62), .46, .05, .035, iron, 1.07)


def cornice(m, f):
    for z, h, depth, color in ((14.99,.11,.22,bronze),(15.1,.74,.16,trim),
                                (15.84,.39,.27,bronze),(16.23,.14,.42,trim),
                                (16.37,.13,.59,bronze)):
        f.box(3.8, z, 7.6, depth, h, color, depth/2)
    for j in range(4):
        s = .95+j*1.9
        f.panel(s, 15.21, 1.63, .51, bronze, .18)
        f.panel(s, 15.27, 1.51, .39, "bc936e", .21)
        if m.detail:
            for k in range(10):
                f.box(s-.765+k*.17, 15.87, .093, .12, .33, trim, .3)
    for s in (.1, 1.9, 3.8, 5.7, 7.5):
        f.box(s, 14.92, .18, .32, 1.35, bronze, .19)
        if m.detail:
            for z in (14.93, 15.66, 16.09):
                f.box(s, z, .2, .44, .12, trim, .24)


def roof(m):
    # Northern enclosure registered to the footprint. Keep the coping at 18.7.
    m.box(-.41, 2.8, 16.5, 11.24, 2, 2.08, "d9d4c7", bottom=False)
    m.box(-.41, 2.8, 18.58, 11.24, 2, .12, "f5f1df", bottom=False)
    for y in (-3.71, 3.71):
        m.box(0, y, 16.5, 15.98, .17, .23, stone, bottom=False)
    for x in (-7.9, 7.9):
        m.box(x, 0, 16.5, .17, 7.43, .23, stone, bottom=False)
    for x,y,w,d in ((4.9,-.93,1.15,2.45), (1.66,-.65,.88,1.07),
                    (-6.43,-.9,1.06,1.38)):
        m.box(x,y,16.5,w,d,.42,metal("897f73"),bottom=False)
        m.box(x,y,16.92,w-.14,d-.14,.1,metal("cac6b9"),bottom=False)
        if m.detail:
            m.column(x,y,17.02,.32,.055,iron,10)
    if m.detail:
        m.box(3.22,-1.95,16.5,2.22,.24,.21,stone)
        for x in (-5.94,-5.19,-4.39):
            m.column(x,-2.82,16.5,.19,.96,bronze,8)
            m.column(x,-2.82,17.46,.25,.11,stone,8)


def build(m):
    ring = [(-7.992,-3.8),(-4.461,-3.8),(7.992,-3.8),(7.992,3.8),(-7.992,3.8)]
    m.prism(ring, 0, 16.5, brick("b19982"), cap="958e85")
    front = m.wall(ring[2],ring[3])
    rear = m.wall(ring[4],ring[0])
    front.panel(3.8, 4.15, 7.6, 10.86, cream, .028)
    for k in range(3):
        z = 4.58+k*3.57
        for j,s in enumerate((1.06, 2.88, 4.72, 6.54)):
            front.panel(s, z-.06, 1.05, 2.47, shadow, .055)
            pane = room_window(("455462","5b6469","384654")[(j+k)%3], *front.pt(s,z+1.3))
            front.panel(s, z+.04, .86, 2.26, pane, .09)
            front.box(s, z+2.4, 1.19, .15, .25, trim, .094)
            front.box(s, z-.13, 1.15, .22, .1, bronze, .123)
            if m.detail:
                front.panel(s,z+1.13,.93,.066,iron,.12)
                if k<2:
                    front.panel(s,z+2.75,1.09,.54,"d9c7aa",.056)
                    front.panel(s,z+2.8,1,.46,cream,.086)
            rear.panel(s,z,1,2.17,shadow)
            rear.panel(s,z+.08,.85,2,room_window("414e54",*rear.pt(s,z)),.075)
            if m.detail:
                rear.box(s,z-.1,1.12,.17,.1,stone,.08)
                rear.panel(s,z+1,.9,.06,iron,.1)
    rear.panel(2,.1,1.32,2.5,iron)
    rear.panel(5.4,1.22,2,1.32,glass("424743"))
    storefront(m,front)
    escape(m,front)
    cornice(m,front)
    roof(m)
