from art import brick, ashlar, glass, metal, room_window, rectangle

PLACE = dict(name="11 Waverly Place", group="building",
             at=[-73.99404429, 40.73027852], angle=-32.77,
             replace=[[0, 0, 4, 4]], frame=320, view=[2, -6, 21, 19.08, 38, 5])

red = brick("aa6050")
cream = ashlar("f1d39f")
iron = metal("373842")
slate = metal("446073")
deck = "cec4b1"
west, east, front, back = -9.086, 8.086, -18.92, 21.14
court = [(-4.77, back), (-4.77, 9.66), (west, 9.66)]
plan = [(west, front), (east, front), (east, back)] + court


def build(m):
    # Meet the rear loft below its cornice, then recover the full rear wall.
    ground = plan[:2] + [(east, 20.43), (-2.16, 20.43), (-2.16, back)] + court
    m.prism(ground, 0, 25.9, red, False)
    m.prism(plan, 25.9, 26.4, red, False, bottom=True)
    ledge = [(west, -6.41), (-6.4, -6.41), (-6.4, 9.66), (west, 9.66)]
    m.cap(ledge, 26.4, deck)
    upper = plan[:5] + ledge[2:0:-1] + [ledge[0]]
    m.prism(upper, 26.4, 38.9, red, deck)
    walls = m.walls(upper)
    for w in walls:
        w.box(w.length/2, 38.9, w.length, .24, .85, red, -.12)
    for street, w in enumerate(walls[:2]):
        street_face(m, w, street)
    # The light court opens above the shoulder against number 15.
    for i, count, first in [(2, 6, 7), (3, 5, 0), (5, 7, 7), (7, 5, 7)]:
        w = walls[i]
        for floor in range(first, 11):
            for j in range(count):
                sash(m, w, (j+.5)*w.length/count, 5.05+floor*3.06, 1.04, False)
    roofs(m)
    m.column(east-.27, front+.27, 39.65, .064, 6.6, iron, 6)


def sash(m, w, x, z, width, wide, relief=0):
    assert width > .3
    tint = ("536679", "485665", "647787")[round(x*4+z*3) % 3]
    pane = room_window(tint, *w.pt(x, z))
    if m.detail:
        w.panel(x, z-.07, width+.15, 1.93, iron, relief+.035)
        w.panel(x, z+.84, width, .062, iron, relief+.10)
        w.panel(x, z-.12, width+.24, .112, "e7c79e", relief+.11)
        if wide:
            for sign in (-1, 1):
                w.panel(x+sign*width/5, z, .055, 1.78, iron, relief+.11)
    w.panel(x, z, width, 1.78, pane, relief+.067)


def hood(m, w, x):
    w.box(x, 32.45, 2.53, .23, 6.34, cream, .075)
    w.box(x, 38.79, 2.95, .84, .22, cream, .35)
    m.quad(w.pt(x-1.47, 39, .76), w.pt(x+1.47, 39, .76),
           w.pt(x+1.47, 39.72), w.pt(x-1.47, 39.72), slate)
    for sign in (-1, 1):
        w.box(x+sign*1.68, 38.82, .41, .52, 1.2, red, -.23)
        w.box(x+sign*1.68, 40.02, .47, .6, .1, "deac84", -.23)
    for j in (-1, 0, 1):
        s = x+j*.75
        for z in (32.59, 35.65):
            sash(m, w, s, z, .52, False, .19)
        if m.detail:
            w.panel(s, 34.7, .32, .51, "ad6761", .22)
            w.arch(s, 37.57, .66, .79, "c69d72", .23, 5)
    if m.detail:
        for j in range(5):
            w.box(x+(j-2)*.66, 38.27, .15, .59, .52, cream, .4)


def guard(w, x, z, detail):
    w.box(x, z-.18, 2.15, .52, .09, iron, .24)
    w.box(x, z+.45, 2.15, .06, .065, iron, .46)
    count = 10 if detail else 2
    for j in range(count+1):
        w.box(x-1.01+2.02*j/count, z-.09, .048, .052, .54, iron, .46)


def street_face(m, w, long):
    L = w.length
    centers = [2.08, L/2, L-2.08] if long else [2.08, L-2.08]
    n = 8 if long else 5
    for a, b in zip(centers, centers[1:]):
        for j in range(n):
            x = a+2.73+(b-a-5.46)*j/(n-1)
            for k in range(11):
                z = 5.05+k*3.06
                sash(m, w, x, z, .94, False)
                if j in ((2, 4, 6) if long else (1, 3)) and k < 10:
                    ac(w, x, z, m.detail)
        w.box((a+b)/2, 38.75, b-a-3.8, .18, .83, cream, .035)
    for x in centers:
        hood(m, w, x)
        for k in range(9):
            z = 5.05+k*3.06
            sash(m, w, x, z, 1.94, True)
            if k in (3, 6):
                guard(w, x, z, m.detail)
            if not long or x != centers[0]:
                ac(w, x, z, m.detail)
    for z, h in [(7.45, .53), (31.29, .16), (32.28, .17)]:
        w.box(L/2, z, L, .21, h, cream, .05)
    if m.detail:
        count = round(L/.64)
        for j in range(count):
            x = (j+.5)*L/count
            w.arch(x, 7.39, .53, .34, "b88b69", .18, 5)
        for x in centers + ([] if long else [L/2]):
            width = 1.24 if x in centers else .72
            for sign in (-1, 1):
                w.box(x+width*sign, 4.88, .16, .22, 2.57, cream, .05)
            w.box(x, 6.94, width*2-.16, .19, .51, cream, .05)
    if long:
        for j in range(8):
            shop(m, w, .08+j*4.87, 4.86, j%3)
    else:
        for j, (a, b) in enumerate([(.1, 3.8), (3.84, 7.06), (10.11, 12.37), (12.41, L-.08)]):
            shop(m, w, a, b-a, j)
        entrance(m, w, L/2)


def ac(w, x, z, detail):
    if detail:
        w.box(x, z+.03, .74, .38, .5, iron, .19)
        w.panel(x, z+.15, .62, .28, "50525a", .4)
    else:
        w.panel(x, z+.03, .74, .5, iron, .12)


def shop(m, w, start, span, j):
    x = start+span/2
    assert span > .7
    w.box(x, 0, span, .21, 3.12, ("563734", "383138", "723b34")[j%3], .04)
    w.panel(x, .48, span-.31, 2.4, glass("384858"), .18)
    if m.detail:
        for k in (-1, 0, 1):
            w.panel(x+span*k/4, .48, .08, 2.4, iron, .21)
        w.panel(x, 2.32, span-.31, .09, iron, .22)
    cloth = "686574" if j!=2 else "454958"
    a, b = start, start+span
    m.quad(w.pt(a, 3, 1.15), w.pt(b, 3, 1.15), w.pt(b, 4.26), w.pt(a, 4.26), cloth)
    w.box(x, 2.8, span, .09, .22, cloth, 1.11)


def entrance(m, w, x):
    gold = metal("b18149")
    w.box(x, 0, 2.94, .36, 4.52, cream, .1)
    w.arch(x, 0, 1.93, 3.57, gold, .32)
    w.arch(x, .12, 1.7, 3.38, glass("392f2c"), .36)
    w.box(x, 4.18, 2.6, 2.32, .32, iron, 1.15)
    if m.detail:
        w.panel(x, .12, .09, 2.48, gold, .4)
        for z in (1.02, 2.5):
            w.panel(x, z, 1.72, .095, gold, .41)
        for s in (x-1.15, x+1.15):
            m.beam(w.pt(s, 4.5, 2.2), w.pt(s, 7.3), .028, iron)
            w.box(s, 3.12, .13, .38, .39, iron, .38)
            m.ellipsoid(*w.pt(s, 3.62, .53), .15, .15, .17, "fff2cf", 8, 4)


def roofs(m):
    for x, y, width, depth, z, top in [
            (.4, -.35, 9.55, 23.67, 38.9, 42.4),
            (.61, -8.5, 6.48, 4.62, 42.4, 46.4),
            (.49, -3.35, 6.1, 5.68, 42.4, 48.6)]:
        ring = rectangle(x, y, width, depth)
        m.prism(ring, z, top, ashlar("cc987e"), deck)
        for i, w in enumerate(m.walls(ring)):
            if i%2 or (z==38.9 and i==2) or (top==46.4 and i==0):
                count = int(w.length/2)
                for j in range(count):
                    sash(m, w, (j+.5)*w.length/count, z+.78, .88, False)
    m.prism(rectangle(.49, -3.35, 6.32, 5.9), 48.6, 50.2,
            metal("648981"), roof=rectangle(.49, -3.35, .51, .14))
    for x, y, z in [(1, 16, 38.9), (-2, 17, 38.9), (2, 8, 42.4), (-2, 1, 42.4)]:
        m.box(x, y, z, 1.52, 2.14, .88, metal("918985"))
        if m.detail:
            m.column(x, y, z+.88, .56, .15, iron, 10)
