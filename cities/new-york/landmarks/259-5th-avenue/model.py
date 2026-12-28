"""Buchman & Kahn's 261 Fifth Avenue. Local north runs up Fifth."""
from art import ashlar, brass, brick, glass, metal, room_window

PLACE = dict(name="261 Fifth Avenue", at=[-73.98658167, 40.74494394],
             angle=-29.45, group="building", view=[-2, 1, 47, 18.1, 60, 158],
             detail=68, replace=[[0, 0, 3, 3]])

buff = brick("b59780")
trim = "d5bba0"
bronze = metal("534741")
gold = brass("d59b4f")
tile = "927364"
roof = "a9a19a"
stone = ashlar("c2b7aa")


def outline(z):
    # Walk the reentrant southeast corner, the stair down the rear,
    # then the two independently receding portions of each street face.
    east = next(x for h, x in [(42.9, 13.94), (47, 11.6), (56.2, 9.9),
                               (62.5, 7.73), (91, 1.17)] if z < h)
    side = next(y for h, y in [(62.8, 13.94), (70, 12.09), (76.1, 10.45),
                               (84, 8.95), (91, 7.09)] if z < h)
    corner = next((x,y) for h,x,y in [(70,-23.43,13.94), (84,-19.92,10.45),
                                       (91,-18.1,8.95)] if z < h)
    west = next(x for h,x in [(63.5,-23.43), (70,-21.51), (77,-19.62),
                               (84,-18.19), (91,-16.1)] if z < h)
    r = [(19.94,-16.01), (19.94,-9.5), (25.62,-9.5), (25.62,east)]
    if east != side:
        r.extend([(22.03,east), (22.03,side)])
    if side != corner[1]:
        split = -7.6 if z < 70 else -6.8
        r.extend([(split,side), (split,corner[1])])
    r.append(corner)
    if west != corner[0]:
        y = 3.8 if z < 70 else 1.77
        r.extend([(corner[0],y), (west,y)])
    if z < 60:
        r.append((west,-16.01))
    else:
        toe = next(x for h,x in [(63.5,-20.34),(70,-19.12),(77,-16.83),(91,-15.03)] if z<h)
        r.extend([(west,-14.45),(toe,-14.45),(toe,-16.01)])
    return r


def street(w, count, detail):
    step = w.length/count
    # Ground-floor granite, shop transoms and the central recessed dark doors.
    w.panel(w.length/2, 0, w.length, 5.55, stone, .055)
    for i in range(count):
        x = step*(i+.5)
        door = count == 5 and i == 2
        b = step-1.22
        w.panel(x, .1, b, 5.36, bronze, .1)
        w.panel(x, .23, b-.32, 3.12, glass("34434a" if door else "566367"), .145)
        w.panel(x, 3.73, b-.32, 1.38, gold if door else glass("414549"), .145)
        for d in (-1,1):
            w.panel(x+d*b*.19, .2, .13, 4.98, bronze, .19)
        if door or (count == 5 and i == 4):
            w.box(x, 3.34, b+.12, .76, .18, bronze, .42)
        if detail:
            for j in range(3):
                w.box(x, 5.65+j*.32, b, .23, .13, tile, .17)
                w.panel(x, 9.11+j*.32, b, .13, tile, .16)
                if door:
                    w.panel(x, 3.8+j*.48, b, .31, bronze, .22)
            for j in (13.2,17.1):
                for k in range(3):
                    w.panel(x, j+k*.31, b, .19, tile, .13)
    for i in range(count+1):
        x = max(.55,min(w.length-.55,step*i))
        if 0 < i < count:
            w.box(x, 5.48, 1.06, .29, 36.8, buff, .07)
        w.panel(x, 5.45, 1.18, 2.25, gold, .26)
        w.box(x, 6.02, .82, .28, 4.54, tile, .25)
        w.panel(x, 5.84, .36, 5.06, "b49a87", .43)
        # Blue and plum ceramic pendants at the upper three storeys.
        w.panel(x, 43.55, .8, 9.47, "763d42", .18)
        for d in (-1,1):
            w.panel(x+d*.29, 43.03, .19, 10.35, "56889b", .23)
        if detail:
            for j in range(5):
                w.panel(x, 6.37+j*.29, 1.02, .105, gold, .47)
            for j in range(10):
                w.panel(x, 45.5+j*.79, 1.01, .31, "417184", .27)
                w.panel(x, 45.5+j*.79, .35, .31, trim, .32)


def windows(m, w, floor, sill, public):
    length = w.length
    if length < 3.35:
        return
    count = max(1, round(length/(5.7 if public else 4.7)))
    step = length/count
    h = 2.39 if public else 2.12
    width = step*(.78 if public else .64)
    for i in range(count):
        s = step*(i+.5)
        pane = room_window("536875" if (i+floor)%4 else "637987", *w.pt(s,sill))
        w.panel(s,sill,width,h,pane,.085)
        if m.detail:
            w.panel(s,sill-.12,width+.13,.135,bronze,.125)
            if public:
                w.panel(s,sill+1.12,width,.085,bronze,.13)
                for sign in (-1,1):
                    w.panel(s+sign*width*(.27 if floor<=4 else .1667),sill-.05,
                            .17 if floor<12 else .25,h+.1,
                            trim if floor>=12 else bronze,.17)
                if 12 <= floor <= 14:
                    for k in range(3):
                        w.panel(s,sill+h+.15+k*.34,width,.16,tile,.13)
            else:
                w.panel(s,sill,.14,h,bronze,.16)


def build(m):
    levels = [42.9,47,56.2,60,62.5,62.8,63.5,70,76.1,77,84,91]
    base = 0
    for high in levels:
        ring = outline(base)
        m.prism(ring,base,high,buff,cap=roof)
        base = high
    for w in m.walls(outline(0)):
        if w.a[1] == w.b[1] == 13.94:
            street(w,9,m.detail)
        if w.a[0] == w.b[0] == -23.43:
            street(w,5,m.detail)

    # Window rows follow each exposed terrace, omitting blind party walls.
    for floor in range(2,25):
        sill = (6.64+(floor-2)*3.75 if floor <= 16 else
                [63.17,66.78,70.36,73.29,76.83,80.28,84.32,87.83][floor-17])
        for w in m.walls(outline(sill+1.25)):
            x,y = w.xy(w.length/2)
            if (x > 25 and y < 7.6) or (y < -15 and sill < 31):
                continue
            public = w.cs < -.99 or w.sn < -.99
            windows(m,w,floor,sill,public)
            if public and w.length>4 and floor in (14,16,18,20,22,24):
                w.box(w.length/2,sill+2.46,w.length,.34,.23,trim,.1)

    # Interlocking penthouse and service headhouse.
    pent = [(-7.16,-16.01),(3.9,-16.01),(3.9,-5.82),(8.7,-5.82),
            (8.7,-.18),(-7.16,-.18)]
    plant = [(3.9,-10.82),(15.77,-10.82),(15.77,-.18),(8.7,-.18),
             (8.7,-5.82),(3.9,-5.82)]
    m.prism(pent,91,98.2,buff,cap="bfb6aa")
    m.prism(plant,91,100.94,brick("907360"),cap="928f89")
    for w in m.walls(plant):
        w.box(w.length/2,100.94,w.length,.24,.46,trim)
    for x in (10.4,13.7):
        m.box(x,-6.8,100.94,2.43,5.4,.35,metal("bab8b1"))
        if m.detail:
            for y in (-8.14,-5.46):
                m.column(x,y,101.29,.86,.09,bronze,10)
    for w in m.walls(pent)[4:]:
        w.box(w.length/2,97.63,w.length,.34,.41,trim)
    for i in (0,3,4,5):
        windows(m,m.walls(pent)[i],25,92.43,True)
    for w in m.walls(plant)[:3]:
        w.panel(w.length/2,97.5,w.length*.69,2.3,bronze,.08)
        if m.detail:
            for k in range(5):
                w.panel(w.length/2,97.7+k*.42,w.length*.69,.11,tile,.13)
    m.box(-4,-7,98.2,4.2,3.5,.48,trim)
    m.box(-4,-7,98.68,3.68,3,.17,glass("495661"))
    m.box(-13,5,91,9,6,.12,"92745c")
    for x,y in [(-17,5),(-10,7),(-11,3)]:
        m.box(x,y,91.12,1.2,2,.5,metal("adb0ac"))
    if m.detail:
        for x in (-5,-4,-3):
            m.box(x,-7,98.85,.1,3,.09,bronze)
