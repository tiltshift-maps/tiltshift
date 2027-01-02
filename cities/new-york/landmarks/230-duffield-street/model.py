"""Duffield Street, Brooklyn block 145. Local x points out to the street."""
from math import cos, pi, sin
from art import brick, glass, metal, room_window

PLACE = dict(name="230 Duffield Street", at=[-73.98464898, 40.69130528],
             angle=-2.212, group="building", replace=[[0, 0, 4, 4]],
             view=[12.8, -.1, 8.4, 20.82, 39, -87], frame=320, detail=52)

# Match the finished Offerman wall on the 5 mm mesh grid. The rise
# covers the west portion and the low coping continues to the street.
SOUTH_WEST = (1.915,-7.180)
SOUTH_MID = (8.65,-7.215)
SOUTH_EAST = (13.32,-7.240)

# Full photogrammetric bow profiles, south to north.
FRONT = [SOUTH_EAST, (13.326,-6.211), (13.635,-5.654),
         (13.846,-5.053), (13.953,-4.426), (13.953,-3.789),
         (13.846,-3.161), (13.635,-2.561), (13.325,-2.004),
         (13.325,1.416), (13.708,2.077), (13.97,2.795),
         (14.103,3.547), (14.103,4.311), (13.97,5.063),
         (13.708,5.781), (13.325,6.443)]
PLAN = FRONT + [(.789,6.442), (.79,3.101), (-.038,3.101), (-.038,4.958),
                (-15.944,4.958), (-15.944,-4.724), (1.888,-4.723), SOUTH_WEST]
SILL = "a56e59"
IRON = metal("493c38")
CAP = metal("795645")
FRAME = metal("443537")
SHADE = "30292c"
DECK = "858087"


def point(y):
    for (x,a),(u,b) in zip(FRONT, FRONT[1:]):
        if a <= y <= b:
            return x + (u-x)*(y-a)/(b-a), y
    raise ValueError(y)


def band(m, z, height, out, tint):
    line = [(x+out,y) for x,y in FRONT]
    back = [(x-.08,y) for x,y in reversed(FRONT)]
    m.prism(line+back, z, z+height, tint, bottom=True)


def sash(m, w, s, z, width, h, face=False):
    assert width > .45 and h > 1 and width/2 <= min(s, w.length-s)+.001
    paint = room_window("587182", *w.pt(s,z))
    w.panel(s,z,width,h,FRAME,.065)
    w.panel(s,z+.09,width-.16,h-.18,paint,.094)
    if face or m.detail:
        w.box(s,z-.105,width+.22,.27,.105,SILL,.06)
        w.panel(s,z+h*.48,width-.12,.065,FRAME,.121)
    if m.detail:
        w.box(s,z+h,width+.18,.20,.15,SILL if face else "926657",.047)
        for side in (-1,1):
            w.box(s+side*(width/2-.03),z,.066,.19,h,FRAME,.042)
        w.panel(s,z+h-.105,width-.14,.052,"ae9990",.127)
        if face and z > 5:
            # Recessed checker brick beneath the upper openings.
            w.panel(s,z-.62,width,.42,brick("873f33"),.054)
            for row in range(2):
                for col in range(5):
                    w.panel(s+(col-2)*.19+(row-.5)*.084,z-.56+row*.17,
                            .101,.10,"5b3633",.081)


def entry(m):
    w = m.wall(point(-2.004),point(1.416))
    c = w.length/2
    w.box(c,0,2.58,.22,3.34,"775349",.07)
    w.box(c,.035,2.05,.18,2.96,IRON,.15)
    for side in (-1,1):
        w.panel(c+side*.45,.38,.78,1.81,glass("425866"),.261)
        w.box(c+side*1.14,0,.23,.37,3.09,SILL,.12)
        if m.detail:
            w.box(c+side*.105,.93,.04,.09,.48,metal("d5ae77"),.269)
    w.panel(c,2.31,1.74,.42,glass("697b7e"),.27)
    w.box(c,3.07,2.84,.52,.25,"b38167",.18)
    w.box(c,0,2.21,.83,.105,"b4a89a",.38)
    # Short fabric barrel hood over the centre door.
    n = 12 if m.detail else 6
    profile = [(c+1.19*cos(i*pi/n),2.88+.68*sin(i*pi/n)) for i in range(n+1)]
    for (a,z),(b,h) in zip(profile,profile[1:]):
        m.quad(w.pt(a,z,-.02),w.pt(a,z,1.42),w.pt(b,h,1.42),
               w.pt(b,h,-.02),metal("526464"))
        m.tri(w.pt(c,2.87,1.42),w.pt(a,z,1.42),w.pt(b,h,1.42),metal("36494b"))
    w.box(c,2.79,2.4,.12,.11,metal("81938f"),1.39)


def roof(m):
    # Surveyed L-shaped rise on the south side.
    pent = [SOUTH_WEST,SOUTH_MID,(8.65,-3.22),
            (.65,-3.22),(.65,-4.72),(1.888,-4.72)]
    m.prism(pent,16.8,19.74,brick("936356"),cap=False)
    m.prism(pent,19.74,19.9,IRON,"77767a")
    coping = [SOUTH_MID, SOUTH_EAST, (13.32,-7.08), (8.65,-7.055)]
    m.prism(coping,16.8,17.18,"856055")
    for i,w in enumerate(m.walls(PLAN)):
        if i < len(FRONT)-1 or i >= len(PLAN)-2:
            continue
        w.box(w.length/2,16.8,w.length,.16,.38,"856055",-.083)
    for x,y,r in [(-13,1,.24),(-9,-2.5,.21),(-6,2,.27),(-2,-1,.16),
                  (3,4.6,.19),(7,2.8,.31),(10,4.8,.14)]:
        m.column(x,y,16.8,r,.59,metal("9b9990"),8)
        if m.detail:
            m.column(x,y,17.39,r+.07,.11,IRON,8)
    if m.detail:
        w = m.wall(pent[2],pent[3])
        w.box(2.1,16.8,1.14,.14,2.28,IRON)
        w.panel(2.1,16.88,.94,2.06,"726d68",.092)
        for i in range(5):
            w.box(5,17.6+i*.14,1.38,.21,.07,metal("666462"),.026)


def build(m):
    m.prism(PLAN,-.36,3.5,"70534b",cap=False)
    m.prism(PLAN,3.5,16.8,brick("af5642"),DECK)
    for z,h,d,col in [(0,.31,.105,"514445"),(3.41,.17,.18,SILL),
                      (9.81,.13,.13,SILL),(15.97,.18,.18,CAP),
                      (16.56,.19,.42,IRON),(16.75,.17,.55,CAP)]:
        band(m,z,h,d,col)
    for y in (-5.18,-3.05,-.294,2.72,5.12):
        w = m.wall(point(y-.65),point(y+.65))
        for level in range(5):
            if level == 0 and y == -.294:
                continue
            sash(m,w,w.length/2,.84+3.17*level,1.12,1.98,True)
    entry(m)
    for i in range(17):
        y = -6.45+i*.78
        x,_ = point(y)
        m.box(x+.11,y,16.14,.41,.21,.42,IRON)
        if m.detail:
            m.box(x+.155,y,16.43,.47,.29,.12,CAP)
            m.box(x+.046,y,15.86,.21,.18,.18,CAP)
    if m.detail:
        band(m,3.58,.055,.24,"c49a7d")
        band(m,9.94,.065,.19,"d09b79")
        band(m,16.92,.07,.58,IRON)
        for y in (-6.08,-2.04,1.43,6.09):
            x,_ = point(y)
            m.box(x,y,3.64,.28,.2,12.32,brick("984638"))
        for i in range(39):
            y = -6.49+i*.33
            x,_ = point(y)
            m.box(x+.09,y,15.82,.22,.105,.17,CAP)
    # Rear windows and the two long, narrow courts. Blank party walls.
    for a,b,n in [(PLAN[20],PLAN[21],6),(PLAN[21],PLAN[22],4),
                  (PLAN[22],PLAN[23],6)]:
        w = m.wall(a,b)
        for i in range(n):
            for level in range(5):
                sash(m,w,(i+.5)*w.length/n,1+level*3.17,1,1.72)
    roof(m)
