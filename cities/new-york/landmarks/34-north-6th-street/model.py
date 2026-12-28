from art import brick, glass, metal, room_window

# Block axes: x towards Kent, y towards N 6th.
SW = (-31.443, -30.376)
SE = (30.760, -30.381)
NE = (30.749, 30.904)
NW = (-28.713, 30.910)
step = (-28.710, 14.849)
elbow = (-31.452, 14.850)
PLACE = dict(name="Edge Community Apartments – 34 North 6th Street",
             at=[-73.96299305, 40.71972417], group="building", angle=-39.36,
             view=[2, -2, 12, 18.72, 54, 12],
             replace=[[0, 0, 4, 4]],
             buildingCut=[[SW, (-30.68, -30.376), (-30.68, 14.85), elbow],
                          [(-30.68, 14.19), (-28.04, 14.19), (-28.04, 14.849), (-30.68, 14.849)],
                          [step, (-28.04, 14.849), (-28.04, 30.62), (-28.713, 30.62)]])

red, buff = brick("994f40"), brick("e7cda6")
iron, zinc = metal("393941"), metal("abaeaa")
roof = "928e89"


def frontage(m, a, b, height, rows, sections, street):
    w = m.wall(a, b)
    pitch = (height - 5.25) / rows
    scale = w.length / sum(len(pattern) for _, pattern in sections)
    w.box(w.length/2, height-.14, w.length, .42, .14, iron, -.08)
    shop = 0
    start = 0
    for pale, pattern in sections:
        length = scale * len(pattern)
        left = start
        start += length
        center = left + length/2
        w.panel(center, 0, length, height-.14, buff if pale else red, 0)
        w.panel(center, 0, length, .58, iron)
        contrast = "834331" if pale else "ecd2a8"
        if m.detail:
            w.box(left+.17, .55, .34, .24, height-.7, red, .04)
            for j in range(int((height-.8)/.34)):
                w.panel(left+.17, .56+j*.34, .35, .16, "edd5ae", .18)
        # Storefronts group pairs of the narrower residential bays.
        count = round(length/4.7)
        for j in range(count):
            span = length/count
            x = left+(j+.5)*span
            garage = street == "loading" and shop in (0, 1)
            lobby = street == 6 and shop == 2 and rows == 7
            awning = street == 0 and shop >= 8
            w.panel(x, .12, span-.62, 3.65, iron, .05)
            if garage:
                w.panel(x, .14, span-.83, 3.08, "727576" if shop == 3 else "252632", .08)
                if m.detail:
                    for k in range(10):
                        w.panel(x, .3+k*.29, span-.85, .045, iron, .11)
            else:
                w.panel(x, .28, span-.86, 3.34, glass("354953"), .08)
                if m.detail:
                    for k in (-1, 0, 1):
                        w.panel(x+k*(span-.86)/4, .28, .075, 3.34, zinc, .11)
                    w.panel(x, 2.78, span-.86, .1, zinc, .12)
            if lobby or awning:
                w.box(x, 3.15, span-.3, 1.42, .34 if awning else .15, iron, .71)
            shop += 1
        unit = (length-1)/sum(1.45 if p == 'W' else 1 for p in pattern)
        edge = left+.65
        for p in pattern:
            wide = p == 'W'
            advance = unit*(1.45 if wide else 1)
            x = edge+advance/2
            edge += advance
            width = min(2.65, advance*.71) if wide else min(1.24, advance*.46)
            if m.detail:
                for z in (4.38, height-.66):
                    w.panel(x, z, width, .45, contrast, .045)
                    for k in range(int(width/.36)):
                        for r in range(3):
                            w.panel(x-width/2+.09+.36*k+.18*(r%2), z+.15*r,
                                    .18, .15, "ead2ad" if pale else "914937", .074)
            for j in range(rows):
                z = 5.33 + pitch*j
                h = pitch-.69
                pane = room_window("536776" if pale else "617787", *w.pt(x, z))
                if m.detail:
                    w.panel(x, z, width+.19, h+.26, "393337", .034)
                    w.panel(x, z-.07, width+.26, .11, zinc, .09)
                    w.panel(x, z+.46, width, .085, zinc, .1)
                    if wide:
                        for side in (-1, 1):
                            w.panel(x+side*width*.235, z+.06, .073, h+.12, zinc, .1)
                    w.panel(x, z+.06, width*(.43 if wide else .96), .39, iron, .1)
                w.panel(x, z+.06, width, h+.12, pane, .065)


def build(m):
    # Interlocking roofs with a paved central court and open western light well.
    s = (-13.1, -30.3775)
    e = (30.751, 17.39)
    n = (13.26, 30.906)
    t = (-5.58, 30.908)
    low = [s, (-13.1, -25.24), (-31.444, -25.24), SW]
    corner = [e, NE, n, (13.26, 26.87), (26.53, 26.87), (26.53, 17.39)]
    west = [(-31.446, -11.72), (-21.28, -11.72), (-21.28, -2.68),
            (-22.63, -2.68), (-22.63, 5.48), (-21.24, 5.48),
            (-21.24, 14.85), elbow]
    inner = [(-.15, -12.15), (9.44, -12.15), (9.44, -12.48),
             (14.58, -12.48), (14.58, -2.59), (13.91, -2.59),
             (13.91, 4.87), (15.09, 4.87), (15.09, 14.48),
             (9.35, 14.48), (9.35, 13.65), (-.23, 13.65)]
    back = [inner[-1], (-.23, 14.88), (-6.09, 14.88), (-6.09, 5.22),
            (-4.69, 5.22), (-4.69, -2.79), (-5.88, -2.79), (-5.88, -12.15), inner[0]]
    joint = [(-.23, 26.8), (-5.58, 26.8), t]
    high = [low[2], (-.15, -25.24)] + back[::-1] + joint + [NW, step] + west[::-1]
    mid = [s, SE, e] + corner[:1:-1] + joint[::-1] + inner[::-1] + [high[1], low[1]]
    for ring, h, paint in [(low,17.8,roof), (corner,17.6,roof), (high,26.3,"99938c"),
                           (mid,20.7,roof), (inner+back[1:-1],7,"c5af94"), (west,1.2,"77766b")]:
        m.cap(ring, h, paint)

    def faces(path, base, top, windows=False):
        for a,b in zip(path, path[1:]):
            w = m.wall(a,b)
            w.panel(w.length/2, base, w.length, top-base, buff, 0)
            if windows and w.length > 2.5:
                count = round(w.length/3.25)
                for j in range(count):
                    x = (j+.5)*w.length/count
                    for k in range(int((top-base)/2.92)):
                        z = max(base+.18, top-3.14-2.95*k)
                        w.panel(x,z,1.54,2,room_window("576875",*w.pt(x,z)))
            if m.detail:
                w.box(w.length/2, top-.12, w.length, .24, .12, zinc, -.03)

    faces([NW, step, elbow],0,26.3)
    faces([elbow,west[0]],0,1.2)
    faces([west[0],low[2]],0,26.3)
    faces([low[2],SW],0,17.8)
    faces(west[::-1],1.2,26.3,True)
    faces(back[::-1],7,26.3,True)
    faces(inner[::-1],7,20.7,True)
    faces([low[2],low[1]],17.8,26.3,True)
    faces([low[1],high[1]],20.7,26.3,True)
    faces([high[1],inner[0]],20.7,26.3)
    faces([inner[-1]]+joint,20.7,26.3)
    faces([s,low[1]],17.8,20.7)
    faces([e]+corner[:1:-1],17.6,20.7,True)

    # Around the market corner the red end bay turns onto Fifth.
    frontage(m,SW,s,17.8,4,[(False,"nWn"),(True,"nWn")],5)
    frontage(m,s,SE,20.7,5,[(False,"nWnnWnWn"),(True,"WnWn"),(False,"W")],"loading")
    frontage(m,SE,e,20.7,5,[(False,"WnWn"),(True,"WnnW"),(False,"nWnW")],0)
    frontage(m,e,NE,17.6,4,[(True,"WnWn")],1)
    frontage(m,NE,n,17.6,4,[(True,"W"),(False,"WnWn")],6)
    frontage(m,n,t,20.7,5,[(True,"WnnWnW")],6)
    frontage(m,t,NW,26.3,7,[(False,"nWnW"),(True,"WnnW")],6)

    for x,y,w,d,z,h in [(-13.92,18.18,7.34,6.9,26.3,29.6),(-13.84,-16.15,7.36,5.76,26.3,29.4),
                        (19.56,-16.88,4.48,4.68,20.7,24.1),(19.63,19.32,5.78,4.92,20.7,23.9),
                        (19.77,-1.08,6.3,2.57,20.7,26.1),(19.71,3.26,6.14,2.53,20.7,26.1)]:
        m.box(x,y,z,w,d,h-z,"918d83",top="d0cbc1",bottom=False)
        if m.detail:
            m.box(x,y,h-.19,w+.23,d+.23,.17,zinc)
            if h > 27:
                for side in (-1,1):
                    m.box(x+side*1.6,y-d/2-.045,z+.6,1.8,.11,1.55,iron)
                    for i in range(5):
                        m.box(x+side*1.6,y-d/2-.13,z+.72+.3*i,1.76,.1,.07,zinc)
            if h==26.1:
                for i in range(8):
                    m.box(x-2.7+i*.77,y,h-.015,.13,d,.06,"dae6df")
    if m.detail:
        for x,y,z in [(-13,-6,26.3),(-14,8,26.3),(23,10,20.7),(21,-11,20.7),
                      (4,-18,20.7),(2,22,20.7),(-22,23,26.3),(-21,-18,26.3)]:
            m.box(x,y,z,2.4,2,1.32,"bdb6a5",bottom=False)
            for dx in (-.54,.54):
                m.column(x+dx,y,z+1.32,.44,.13,iron,8)
        for x,y,z in [(18,-28,20.7),(25,-23,20.7),(-9,-24,26.3),(25,12,20.7)]:
            for i in range(4):
                m.box(x+i*.77,y,z,.31,.48,1.87,"e7e5db",bottom=False)
