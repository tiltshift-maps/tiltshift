"""The Williamsburg. The longer eastern half projects at both ends."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="The Williamsburg", at=[-73.96576064, 40.71227456],
             angle=-18.55, group="building", replace=[[0, 0, 4, 4]],
             view=[0, 0, 18.7, 19.27, 60, 78])

PLAN = [(-9.52, 14.41), (-9.524, -14.46), (-1.21, -14.467),
        (-1.212, -16.946), (8.781, -16.957), (8.779, 17.059),
        (-.958, 17.062), (-.962, 14.402)]
WINE = brick("854e49")
IRON = brick("57474a")
TRIM = metal("bcb8ad")
STONE = ashlar("ded2bc")
CAP = metal("716767")


def apartment(wall, s, level, width, seed):
    z = .84 if not level else 4.36 + (level-1)*3.15
    h = 2.10 if width > 1.6 else 2.23
    tone = ("648090", "7793a1", "526d7e", "8c9fa8")[(level*7+seed*3+level*seed)%4]
    pane = room_window(tone, *wall.pt(s, z))
    wall.panel(s, z-.07, width+.14, h+.14, TRIM, .083)
    wall.panel(s, z, width, h, pane, .127)
    if width > 1.6:
        # Mirrored vent panels leave a narrow opening sash on one side.
        sign = 1 if seed % 2 else -1
        vent = s+sign*width*.15
        wall.panel(vent, z, width*.7, .41, metal("625e5b"), .175)
        if wall.model.detail:
            for t in (-.20, .15):
                wall.panel(s+sign*t*width, z, .055, h, TRIM, .212)
            wall.panel(vent, z+.41, width*.7, .055, TRIM, .212)
    if wall.model.detail:
        wall.panel(s, z+h+.06, width+.19, .10, "493939", .14)
        wall.panel(s, z-.105, width+.22, .085, "d1c8bb", .16)


def portal(w):
    mid = w.length/2
    w.panel(mid, 0, 7.13, 6.93, STONE, .055)
    w.box(mid, 6.91, 7.28, .24, .19, STONE, .09)
    w.panel(mid, .03, 5.7, 3.39, "362f2e", .14)
    for side in (-1, 1):
        w.box(mid+side*3.13, 0, .77, .58, 3.52, STONE, .28)
        for dx in (.55, 1.62, 2.39):
            w.panel(mid+side*dx, .11, .96 if dx<2 else .5, 2.83,
                    glass("45616b"), .20)
        if w.model.detail:
            w.box(mid+side*.19, .84, .055, .12, 1, TRIM, .28)
            w.box(mid+side*2.28, 3.37, .065, 1.95, .1, CAP, 1)
    w.box(mid, 3.16, 6.27, 2.13, .19, metal("435250"), 1)
    w.box(mid, 3.355, 6.33, .16, .075, TRIM, 2.01)
    w.panel(mid, 2.99, 5.41, .16, TRIM, .24)


def rooftop(m):
    # Heights from the three planes. Model the centre as a screened plant court.
    roof = "bcb8ae"
    m.box(5.3, 9.15, 36.2, 6.92, 6.74, 3.6, WINE, top=roof, bottom=False)
    m.box(4.56, -.09, 36.2, 8.4, 6.38, 3.23, IRON, top="817d76", bottom=False)
    for x in (.46, 8.66):
        m.box(x, -.09, 39.43, .2, 6.38, 1.97, WINE, top=TRIM)
    for y in (-3.18, 3):
        m.box(4.56, y, 39.43, 8, .2, 1.97, WINE, top=TRIM)
    for x,y,a,b in [(2.35,1.44,2.97,1.9), (6.72,-.96,2.41,3.35),
                    (2.45,-1.87,2.25,1.45)]:
        m.box(x,y,39.43,a,b,1.18,metal("939693"),top="d4d3c8")
        if m.detail:
            m.column(x,y,40.61,.49,.09,metal("535957"),10)
    for x,y in [(6.9,7.64),(6.9,9.53),(6.9,11.37),(-2,-10),(-2,8)]:
        z = 39.8 if x>0 else 36.2
        m.column(x,y,z,.23,.64,CAP,8,cap=TRIM)
    if m.detail:
        for x,y,a,b in [(-2.6,-3,.82,16),(1.8,-7,8,.82),
                        (2.9,-5.29,.82,2.6),(5.8,-8.95,.82,3.07)]:
            m.box(x,y,36.2,a,b,.065,"827e79",bottom=False)
        for i in range(4):
            m.box(8.815,6.81+i*1.5,36.85,.09,1.04,1.82,CAP)


def build(m):
    m.prism(PLAN, 0, 36.2, WINE, cap="bbb7ad")
    walls = m.walls(PLAN)
    for i,w in enumerate(walls):
        L = w.length
        w.box(L/2, 36.2, L, .19, .21, CAP, -.076)
        w.panel(L/2, 0, L, .58, IRON)
        for z in (6.72, 16.17, 25.62, 31.92):
            w.panel(L/2, z, L, .91, IRON, .028)
        if i in (3,5):
            w.box(L/2,35.67,L+.11,.29,.23,TRIM,.04)
            if m.detail:
                for j in range(22):
                    w.panel((j+.5)*L/22,35.02,.24,.58,IRON,.064)
        if i in (0,4):
            n = 8 if i==0 else 9
            bays = [((j+.5)*L/n, 2.05 if i==0 else 1.91) for j in range(n)]
            for j,(s,width) in enumerate(bays):
                w.panel(s, .59, width+.21, 35.56, IRON, .047)
            w.panel(L/2, .6, 1.45, 35.57, IRON, .05)
        elif i in (2,6):
            bays = [(L/2,1.66)]
            w.panel(L/2,.58,L-.12,35.55,IRON,.048)
        else:
            bays = [(L*t, 1.12 if i in (1,7) else 1.36) for t in (.17,.5,.83)]
        if i==0:
            portal(w)
        for j,(s,width) in enumerate(bays):
            for level in range(11):
                if i==0 and not level and j in (3,4):
                    continue
                apartment(w,s,level,width,j+i)
    rooftop(m)
