"""Flatiron Hotel, northwest corner of Broadway and West 26th."""
from art import ashlar, brick, glass, metal, room_window

# Counterclockwise, with a short faceted radius around the corner room.
west = (-15.99, 2.92)
rear = (-13.15, 8.04)
nose = (8.43, -10.61)
turn = (10.20, -9.59)
north = (12.03, 3.45)
outline = [west, nose, (8.86, -10.62), (9.27, -10.52), (9.93, -10.05),
           turn, north, (-10.98, 7.65), rear]
PLACE = dict(name="Flatiron Hotel", at=[-73.98924043, 40.74403994],
             group="building", view=[-2, -3, 18.8, 19.47, 46, 88],
             replace=[[0, 0, 1, 1]],
             buildingCut=[[(-15.38, 4.01972), (-15.24, 3.96),
                           (-13.02, 8.00), rear]])

brown = brick("786553")
rib = brick("907c66")
cream = ashlar("e3d6c2")
ivory = "f6e7ce"
frame = metal("533336")
shadow = "3c3030"
steel = metal("373337")


def elevation(m, w, groups, corner=False, hotel=False):
    # Bridge the radius with a flat surround for the single diagonal sash.
    L = w.length
    if corner:
        w.box(L/2, 0, L, .35, 4.55, steel, .155)
        w.box(L/2, 4.55, L, .35, 4.2, cream, .155)
        w.box(L/2, 8.75, L, .35, 24.95, rib, .155)
    face = .33 if corner else 0
    def band(z, h, d, tint):
        w.box(L/2, z, L, d, h, tint, face+d*.42)

    band(4.48, .15, .14, steel)
    band(8.48, .14, .21, "b6a18c")
    band(8.62, .17, .31, ivory)
    band(33.54, .18, .15, rib)
    if m.detail:
        for j in range(1, 9):
            w.panel(L/2, 4.55+j*.44, L, .028, "ab9987", face+.016)
        for j in range(int(L/.21)):
            w.panel(.1+j*.21, 8.51, .115, .09, ivory, face+.202)

    pier = .51 if not corner else .31
    stride = (L-pier*(len(groups)+1))/sum(groups)
    start = pier
    axes = [pier/2]
    for g, count in enumerate(groups):
        width = stride*count
        mid = start+width/2
        entry = hotel and g == 0
        # Black transom grid. A deep portal occupies the westernmost shop bay.
        w.panel(mid, .16, width+.3, 4.23, steel, face+.045)
        for j in range(count):
            s = start+(j+.5)*stride
            w.panel(s, .23, stride-.07, 2.77, glass("30434a"), face+.086)
            w.panel(s, 3.15, stride-.07, 1.12, glass("405158"), face+.085)
            if m.detail:
                w.panel(s, .25, stride-.14, .14, "90745a", face+.12)
        if entry:
            w.box(mid, 0, 3.15, .34, 3.42, steel, .13)
            for side in (-1, 1):
                w.panel(mid+side*.62, .1, 1.16, 2.83, glass("53656a"), .32)
                w.box(mid+side*.14, .9, .05, .09, .85, "c29c6e", .39)
            w.box(mid, 3.23, 4.1, 1.58, .21, steel, .73)
        elif not corner and (not hotel or g >= 2):
            for y, z, d, h in ((.26, 3.11, .48, .13), (.71, 2.97, .44, .17)):
                w.box(mid, z, width+.26, d, h, "cd8b79", y)
        for level in range(2, 10):
            low = level < 4
            z = (5.47 if level == 2 else 8.91) if low else 12.53+(level-4)*3.5
            h = 2.54 if low else 2.42
            if low:
                w.panel(mid, z-.09, width+.07, h+.18, frame, face+.046)
            for j in range(count):
                s = start+(j+.5)*stride
                a = stride-(.105 if low else .34)
                tint = room_window(("536473","405263","657481")[(j+level+g)%3], *w.pt(s,z))
                if not low:
                    w.panel(s, z-.065, a+.17, h+.19, shadow, face+.052)
                w.panel(s, z, a, h, tint, face+.09)
                if m.detail:
                    w.panel(s, z+h*(.72 if low else .49), a+.04, .09, frame, face+.125)
                    w.panel(s, z-.07, a+.14, .074, "d6c6af", face+.13)
                    if not low and not corner:
                        # Recessed paired coffers, diamond course above the third floor.
                        w.panel(s, z-.95, a+.16, .71, "564537", .042)
                        for side in (-1,1):
                            w.panel(s+side*a*.26, z-.89, a*.49, .59, rib, .069)
                        if level == 4:
                            m.quad(*(w.pt(s+x,z-.59+y,.105) for x,y in
                                     [(0,-.18),(.24,0),(0,.18),(-.24,0)]), "ad9677")
        start += width+pier
        axes.append(start-pier/2)
    for s in axes:
        w.box(s, 8.8, pier*.85, .17, 24.92, rib, face+.08)
        w.box(s, 29.84, pier, .24, .22, cream, face+.13)
        for k in range(3):
            w.box(s, 33.67+k*.22, pier*(1-.28*k), .25, .22, ivory, face+.1)
        if m.detail:
            w.box(s, 29.99, .12, .15, 3.91, cream, face+.24)
    if not corner:
        for j in range(round(L/.58)):
            w.box((j+.5)*L/round(L/.58), 33.3, .105, .14, .56, cream, .12)


def roof(m):
    # Survey roof vertices translated west .14 and north .91, snapped at party wall.
    a,b,c = (-9.91,7.45), (-10.79,2.50), (3.03,-5.12)
    d,e,f = (5.71,-.50), (6.59,4.44), (-5.85,6.71)
    inner = [(-9.35,7.35), (-10.16,2.81), (2.84,-4.25), (4.34,-1.87),
             (-3.66,2.13), (-3.47,2.94), (-6.41,3.50), f]
    m.prism([a,b,c,d,e],33.7,38.6,brick("89715d"),"494546")
    m.prism([f,inner[6],inner[5],inner[4],(4.84,-2.12),d,e],
            38.6,41.3,"83776a","ada89c")
    m.prism([a,b,c,(4.84,-2.12),inner[3],inner[2],inner[1],inner[0]],
            38.6,41.3,rib,"b7a998")
    for w,n in [(m.wall(b,c),9),(m.wall(c,d),3),(m.wall(d,e),3)]:
        for j in range(n):
            s = (j+.5)*w.length/n
            w.panel(s,34.14,1.35,3.38,steel)
            w.panel(s,34.31,1.19,3.02,room_window("475765",*w.pt(s,34.31)),.08)
            if m.detail:
                w.panel(s,36.46,1.25,.08,steel,.12)
    # Narrow service court and plant on the higher roof.
    for x,y in [(-7.7,4.9),(-5.2,2.9),(-3.1,1.4),(-1.6,.58),(-.1,-.23),(1.4,-1.04)]:
        m.box(x,y,38.6,1.13,.95,1.12,metal("b7b8b0"),-.49)
        if m.detail:
            m.column(x,y,39.73,.36,.06,"4d5354",8)
    for j in range(4):
        m.box(-3.6+j*2.52,4.85-j*.46,41.3,1.96,1.14,.53,metal("908e86"),-.18)
        for t in (-.45,.45):
            m.column(-3.6+j*2.52+t,4.85-j*.46-t*.18,41.84,.38,.07,"454546",8)
    # Pale segmented terrace cover along Broadway.
    for j in range(5):
        m.box(8.02+j*.302,-6.47+j*2.16,36.32,3.9,2.13,.17,"eee2c9",-.14)
        for x in (-1.8,1.8):
            m.box(8.02+j*.302+x,-6.47+j*2.16-x*.14,33.7,.085,.085,2.62,steel)
    for p,q in zip(outline,outline[1:]+outline[:1]):
        w = m.wall(p,q)
        w.box(w.length/2,33.7,w.length,.13,.36,brown,-.08)


def build(m):
    m.prism(outline,0,4.55,steel,False)
    m.prism(outline,4.55,8.75,cream,False)
    m.prism(outline,8.75,33.7,brown,"716965")
    elevation(m,m.wall(west,nose),[4,4,4,4],hotel=True)
    elevation(m,m.wall(nose,turn),[1],corner=True)
    elevation(m,m.wall(turn,north),[3,3,1])
    roof(m)
