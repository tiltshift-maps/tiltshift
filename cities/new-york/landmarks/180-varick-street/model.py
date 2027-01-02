"""Varick blockfront, with King at local north."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="180 Varick Street", group="building",
             at=[-74.00513604, 40.72749056], angle=-6.477,
             replace=[[0, 0, 4, 4]], view=[0, 0, 35, 18.08, 49, 136])

X, Y = 14.585, 30.592
BODY = [(-X, -Y), (X, -Y), (X, Y), (-X, Y)]
# Consolidate collinear survey points. The four Varick risers and
# pairs on the cross streets hold their line through the first steps.
def stairs(w, south, north, s_east, n_east):
    return [(-w,-south), (-8.5,-south), (-8.5,-Y), (-3.46,-Y),
            (-3.46,-south), (3.17,-south), (3.17,-Y), (8.24,-Y),
            (8.24,-s_east), (X,-s_east), (X,n_east), (9.2,n_east),
            (9.2,Y), (3.83,Y), (3.83,north), (-3.1,north),
            (-3.1,Y), (-8.12,Y), (-8.12,north), (-w,north),
            (-w,24.1), (-X,24.1), (-X,18.9), (-w,18.9),
            (-w,11.9), (-X,11.9), (-X,7), (-w,7),
            (-w,-6.45), (-X,-6.45), (-X,-11.7), (-w,-11.7),
            (-w,-18.2), (-X,-18.2), (-X,-23.7), (-w,-23.7)]


TIERS = [
    (50.5, stairs(13.54,29.23,29.46,29.23,29.46)),
    (53.6, stairs(12.16,28.08,28.1,26.72,27.04)),
    (57.5, [(-10.92,-26.72),(-4.7,-26.72),(-4.7,-28.08),(4.46,-28.08),
            (4.46,-26.72),(X,-26.72),(X,27.04),(4.46,27.04),(4.46,28.1),(-4.7,28.1),(-4.7,27.04),(-10.92,27.04),
            (-10.92,20.64),(-12.16,20.64),(-12.16,10.7),(-10.92,10.7),
            (-10.92,-10.06),(-12.16,-10.06),(-12.16,-19.8),(-10.92,-19.8)]),
    (61.4, [(-9.9,-25.47),(-4.7,-25.47),(-4.7,-28.08),(4.46,-28.08),
            (4.46,-25.47),(X,-25.47),(X,25.4),(4.46,25.4),(4.46,28.1),
            (-4.7,28.1),(-4.7,25.88),(-9.9,25.88),(-9.9,20.64),
            (-12.16,20.64),(-12.16,10.7),(-9.9,10.7),(-9.9,-10.06),
            (-12.16,-10.06),(-12.16,-19.8),(-9.9,-19.8)]),
    (65.2, [(-12.16,-18.2),(3.5,-18.2),(3.5,-6.4),(-3.04,-6.4),
            (-3.04,1.65),(-6.16,1.65),(-6.16,3.4),(-3.04,3.4),
            (-3.04,7.9),(-.08,7.9),(-.08,6.2),(9.16,6.2),(9.16,-6.4),
            (X,-6.4),(X,24.5),(3.5,24.5),(3.5,28.1),(-2.64,28.1),
            (-2.64,24.5),(-8.46,24.5),(-8.46,18.74),(-12.16,18.74),
            (-12.16,12.4),(-8.46,12.4),(-8.46,-11.7),(-12.16,-11.7)])
]
BUFF = brick("c2a17f")
PIER = brick("dec4a0")
BASE = ashlar("aa9c8c")
CAP = "e3ceb0"
IRON = metal("393d40")
ROOF = "666267"


def shops(w, i, s, pitch, face, detail):
    lobby = face == 3 and i == 8
    freight = (face == 0 and i >= 2) or (face == 2 and i == 2)
    width = pitch - 1.36
    if lobby:
        w.panel(s,0,4.55,8.85,"756455",.06)
        w.panel(s,0,3.92,8.42,IRON,.13)
        w.panel(s,.12,3.58,6.76,glass("33434a"),.19)
        for side in [-1,1]:
            w.box(s+side*2.33,0,.52,.62,9.12,BASE,.21)
            w.box(s+side*2.04,0,.22,.42,8.69,CAP,.19)
            w.panel(s+side*.84,.1,.11,6.72,IRON,.26)
        w.box(s,8.65,4.52,.66,.5,BASE,.24)
        w.box(s,8.24,4.04,.46,.36,CAP,.16)
        w.box(s,4.2,3.78,1.25,.22,IRON,.57)
        return
    w.panel(s,.1,width,5.02,IRON,.07)
    if freight:
        w.panel(s,.18,width-.29,4.6,metal("525354"),.14)
        if detail:
            for j in range(8):
                w.panel(s,.55+j*.52,width-.3,.065,IRON,.2)
        if i == 2:
            w.box(s,4.93,width+.32,1.8,.55,IRON,.83)
    else:
        w.panel(s,.33,width-.26,4.6,glass("425458"),.14)
        w.panel(s,3.3,width,.73,metal("273233"),.21)
        if detail:
            for d in [-1,1]:
                w.panel(s+d*width/6,.28,.105,4.7,IRON,.27)
            w.box(s,5.48,width-.55,.19,.5,"bcae9c",.06)
    w.panel(s,6.47,width,2.31,glass("445560"),.07)
    for d in [-1,1]:
        w.panel(s+d*width/6,6.47,.13,2.31,IRON,.14)


def build(m):
    m.prism(BODY,0,9.52,BASE,False)
    m.prism(BODY,9.52,46.8,BUFF,ROOF)
    for face,w in enumerate(m.walls(BODY)):
        rear = face == 1
        count = 11 if face%2 else 5
        pitch = w.length/count
        if not rear:
            w.box(w.length/2,9.27,w.length,.38,.25,CAP,.12)
            w.box(w.length/2,46.48,w.length,.36,.32,CAP,.13)
        for i in range(count):
            s = pitch*(i+.5)
            if not rear:
                shops(w,i,s,pitch,face,m.detail)
                if i:
                    if not m.detail:
                        w.panel(i*pitch,9.52,.94,36.96,PIER,.2)
                    else:
                        w.box(i*pitch,9.52,.94,.34,36.96,PIER,.11)
                        w.box(i*pitch,44.87,1.15,.47,.4,CAP,.14)
                        for d in [-1,1]:
                            w.panel(i*pitch+.29*d,10,.095,34.8,"b49776",.34)
                w.panel(s,9.58,3.99,36.8,brick("af896b"),.055)
                for d in [-1,1]:
                    w.panel(s+d*.69,9.6,.18,36.75,PIER,.13)
                    if m.detail:
                        w.box(s+d*.69,44.95,.32,.28,1.45,CAP,.12)
            for j in range(10):
                if rear and (j<2 or i in (0,5,6,10)):
                    continue
                z = 9.82+3.64*j
                pane = room_window("465968",*w.pt(s,z))
                if rear:
                    w.panel(s,z,3.45,2.15,pane,.09)
                    if m.detail:
                        for dx in [-.58,.58]:
                            w.panel(s+dx,z,.14,2.15,BUFF,.16)
                        w.panel(s,z+1.13,3.45,.09,IRON,.2)
                        w.panel(s,z-.14,3.6,.14,PIER,.14)
                    continue
                for k in [-1,0,1]:
                    p = s+k*1.38
                    w.panel(p,z,1.14,2.32,pane,.135)
                    if m.detail:
                        w.panel(p,z+1.23,1.14,.102,IRON,.21)
                if m.detail:
                    w.panel(s,z-.16,4.02,.155,"dcc3a1",.205)
                    w.panel(s,z+2.32,3.96,.12,"876d5b",.205)

    z = 46.8
    for top,ring in TIERS:
        m.prism(ring,z,top,BUFF,ROOF)
        for w in m.walls(ring):
            length = w.length
            if top == 65.2 and (w.a in [(-.08,6.2),(9.16,6.2)]):
                continue
            if length < 1.9:
                continue
            w.panel(length/2,top-.26,length,.26,CAP,.08)
            if m.detail and top >= 61.4:
                w.box(length/2,top,length-.16,.24,.28,CAP,-.12)
            n = max(1,round(length/1.76))
            for k in range(n):
                s = (k+.5)*length/n
                pane = room_window("485765",*w.pt(s,z+.45))
                w.panel(s,z+.45,1.06,2.04,pane,.09)
                if m.detail:
                    w.panel(s,z+1.52,1.06,.1,IRON,.16)
                    w.panel(s,z+2.58,.82,.21,"917761",.12)
        z = top

    # High service house and lower stair bulkhead.
    m.box(5.98,-.1,61.4,6.36,12.6,15.7,brick("a48368"),top=ROOF,bottom=False)
    m.box(-3.14,-10.2,65.2,6.4,3,4.9,BUFF,top=ROOF,bottom=False)
    for w in m.walls([(2.8,-6.4),(9.16,-6.4),(9.16,6.2),(2.8,6.2)]):
        w.panel(w.length/2,76.64,w.length,.35,CAP,.09)
        w.panel(w.length/2,72.5,w.length*.58,2.2,IRON,.09)
        if m.detail:
            for d in [-1,1]:
                w.box(w.length/2+d*(w.length/2-.45),65.2,.48,.28,11.44,BUFF,.06)
            for j in range(6):
                w.panel(w.length/2,72.7+j*.33,w.length*.58,.11,"838384",.17)
    for x,y,z in [(11,2,65.2),(11,-2,65.2),(-1,-3,61.4),(-1,1,61.4),
                  (8,-11,61.4),(11,-11,61.4),(-6,16,65.2)]:
        m.box(x,y,z,2.36,3.12,1.46,metal("989996"),top="c5c2b9",bottom=False)
        if m.detail:
            for dy in [-.72,.72]:
                m.column(x,y+dy,z+1.46,.56,.16,IRON,8)
    m.box(-2.8,-21.94,61.4,12.3,6.82,.11,"456891",bottom=False)
    if m.detail:
        m.box(-2.8,-21.94,61.51,9.8,5.4,.06,"617b90",bottom=False)
        for y in [-24.69,-19.19]:
            m.box(-2.8,y,61.51,10,.1,.08,"e1d9c4",bottom=False)
        for x in [-7.75,2.15]:
            m.box(x,-21.94,61.51,.1,5.4,.08,"e1d9c4",bottom=False)
