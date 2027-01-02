"""The surviving Fulton and Hoyt wings of Namm's."""
from art import circle, ashlar, brick, metal, room_window

PLACE = dict(name="A. I. Namm & Son Department Store", group="building",
             at=[-73.98498963, 40.6902697], angle=-26.59,
             view=[-1, 1, 17, 19.48, 48, 146], replace=[[0, 0, 4, 4]])

# +Y across Fulton. East boundary registered to the side of 460.
plan = [(17.488, 11.817), (-8.289, 11.826), (-10.618, 11.827),
        (-11.431, 11.598), (-12.023, 11.364), (-12.588, 11.072),
        (-13.121, 10.725), (-13.617, 10.325), (-14.069, 9.877),
        (-14.474, 9.386), (-14.828, 8.857), (-15.126, 8.294),
        (-15.366, 7.705), (-16.356, 5.274), (-16.351, -16.21),
        (-9.04, -16.212), (-9.041, -9.855), (17.488, -9.864)]
stone = ashlar("d8c9b3")
trim = "e6d9c2"
shadow = "ac9881"
iron = metal("293137")
bronze = metal("397267")
patina = metal("72aa91")
back = brick("ae8265")


def bay(m, wall, s, width, offset, attic, ornate=False):
    # A single dark reveal ties the four stories together.
    def panel(z, w, h, paint, depth, x=0):
        wall.panel(s+x, z, w, h, paint, offset+depth)

    def pane(z, w, h, depth, divisions, arch=False):
        color = room_window("617786", *wall.pt(s, z))
        panel(z, w, h, color, depth)
        if arch:
            a = wall.pt(s-w/2, z+h, offset+depth)
            b = wall.pt(s+w/2, z+h, offset+depth)
            m.quad(a, b, wall.pt(s+w*.22, z+h+.16, offset+depth),
                   wall.pt(s-w*.22, z+h+.16, offset+depth), color)
        if m.detail:
            panel(z+h*.49, w, .085, iron, depth+.025)
            for j in range(1, divisions):
                panel(z, .045, h, iron, depth+.05, w*(j/divisions-.5))

    panel(9.62, width*.83, 2.73, iron, .04)
    pane(9.72, width*.73, 2.48, .08, 2)
    panel(13.53, width+.16, 14.39, iron, .04)
    for i in range(4):
        z = 13.68+3.91*i
        pane(z, width, 2.19, .08, 3 if width < 1.9 else 4, i == 3)
        if i == 3:
            continue
        panel(z+2.29, width, 1.48, bronze, .09)
        if m.detail:
            for k in (-1, 0, 1):
                panel(z+2.68, width*.26, .84, "284942", .12, k*width*.31)
            for k in (-1, 1):
                panel(z+2.59, .075, 1.03, patina, .15, k*width*.155)
            for h in (2.42, 2.58, 3.59):
                panel(z+h, width, .065, patina, .18)
    panel(13.37, width+.29, .16, trim, .135)
    pane(29.14, width*.77, 1.96, -attic+.06, 3)
    if m.detail:
        panel(31.12, .35, .32, trim, -attic+.08)
        for sign in (-1, 1):
            panel(13.54, .075, 14.32, shadow, .1, sign*(width/2+.115))
    if ornate:
        for sign in (-1, 1):
            wall.box(s+sign*.91, 9.52, .19, .29, 2.91, trim, .1)
        wall.box(s, 12.4, 2.32, .47, .21, shadow, .19)
        m.tri(wall.pt(s-1.16, 12.61, .34), wall.pt(s+1.16, 12.61, .34),
              wall.pt(s, 13.19, .34), trim)
        if m.detail:
            m.wire(wall.pt(s, 12.6, .35), wall.pt(s, 18.6, 2.4), .045, iron)


def rail(m, w, s, length, z, h, out, count):
    a = s-length/2
    m.wire(w.pt(a, z+h, out), w.pt(a+length, z+h, out), .065, iron)
    if m.detail:
        m.wire(w.pt(a, z+.22, out), w.pt(a+length, z+.22, out), .04, iron)
    for i in range(count+1):
        x = a+length*i/count
        m.wire(w.pt(x, z, out), w.pt(x, z+h, out), .042, iron)
        if m.detail and i % 2:
            w.panel(x, z+h*.36, .165, .21, iron, out)


def facade(m, w, groups, count):
    span = w.length/groups
    front = groups == 3
    for g in range(groups):
        mid = (g+.5)*span
        for j in range(count):
            s = mid+(j-(count-1)/2)*(2.73 if front else 3.32)
            bay(m, w, s, 1.66 if front else 2.08, 0, .49,
                front and g == j == 1)
            w.box(s, 32.2, .62, .41, .56, stone, -.64)
        # Broad bronze framed storefronts and multi-light second floor.
        length = span-1.16
        w.panel(mid, .12, length, 7.82, iron, .05)
        for j in range(6):
            x = mid+length*((j+.5)/6-.5)
            for z, h in ((.32, 3.42), (4.96, 2.82)):
                door = z < 1 and j in (2, 3) and g == 1
                paint = room_window("38515e" if door else "577482", *w.pt(x, z))
                w.panel(x, z, length/6-.095, h, paint, .09)
                if m.detail:
                    w.panel(x, z+h-.64, length/6-.095, .075, iron, .13)
                    if door:
                        w.panel(x, 1, .065, .68, trim, .16)
        w.box(mid, 3.87, length+.1, .38, .88, metal("494748"), .13)
        if front:
            w.box(mid, 9.23, 7.18, 1.04, .31, shadow, .47)
            rail(m, w, mid, 7.02, 9.54, 1.03, .89, 22 if m.detail else 12)
            for side in (-1, 1):
                x = mid+side*3.51
                m.wire(w.pt(x, 10.57), w.pt(x, 10.57, .89), .055, iron)
            if m.detail:
                for i in range(9):
                    w.box(mid+(i-4)*.78, 8.94, .32, .64, .29, trim, .27)
        rail(m, w, mid, span-1.06, 28.47, .84, -.13, 17 if m.detail else 8)
        rail(m, w, mid, span-1, 32.2, .54, -.64, 4)
    for j in range(groups+1):
        s = max(.64, min(w.length-.64, j*span))
        w.box(s, 9.57, 1.1, .94, 23.67, stone, -.23)
        w.box(s, 32.72, .78, .9, .81, trim, -.16)
        if front and 0 < j < groups:
            w.box(s, 32.18, .72, .76, 1.75, bronze, -.04)
            for dx in (-.26, 0, .26):
                m.column(*w.xy(s+dx, .22), 33.84, .12,
                         .66 if dx == 0 else .39, patina, 6, .035)
        if m.detail:
            w.panel(s, 13.2, .53, 19.25, trim, .28)
    for z, out, height, color in [(8.75, .1, .18, shadow), (9.04, .13, .15, trim),
                                   (31.71, -.45, .22, trim)]:
        w.box(w.length/2, z, w.length-.04, .32, height, color, out)


def roof(m):
    # Pale membrane over the western part of the roof.
    m.cap([(-15.71, -8.4), (-4.9, -8.4), (-4.9, 11.12),
           (-10.5, 11.12), (-12.9, 9.95), (-14.61, 7.9), (-15.71, 5)], 32.23, "96958e")
    # East lift house with tank and a long stair head over the Hoyt return.
    m.box(15.39, -7.65, 32.2, 4.14, 4.39, 4.6, back, top="ada99f", bottom=False)
    m.box(-12.695, -12.34, 32.2, 7.28, 7.71, 4.3, back, top="696967", bottom=False)
    m.box(-12.38, 1.04, 32.2, 4, 6.1, 4, "aaa392", top="bdbbae", bottom=False)
    x, y = 11.25, -7.37
    m.column(x, y, 32.2, 1.85, .74, iron, 16, cap=False)
    m.column(x, y, 32.94, 1.85, 3.12, "927357", 16, cap=False)
    m.column(x, y, 36.06, 1.95, .68, metal("bbc2c0"), 16, .09)
    m.cap(circle(x, y, 1.95, 16)[::-1], 36.06, iron)
    if m.detail:
        for z in (33, 33.84, 34.68, 35.52):
            m.cap(circle(x, y, 1.88, 16)[::-1], z, iron)
            m.column(x, y, z, 1.88, .075, iron, 16)
    for x, y, width, depth, h in [(5, -4.2, 6.8, 1.85, 1.37), (4, .35, 4.1, 4.3, 2.3),
                                  (10, 4, 5, 3, 1.2), (-5, -5, 2, 2, 1.45)]:
        m.box(x, y, 32.2, width, depth, h, metal("878e89"), bottom=False)
        if m.detail:
            for i in (-1, 0, 1):
                m.column(x+i*width*.3, y, 32.2+h, min(width*.126, .69), .12, iron, 10)
    if m.detail:
        for i in range(4):
            m.box(-14+i*1.22, -13.4, 36.5, .8, 1.36, .26, "bbbab2", bottom=False)
        for i in range(6):
            m.box(15.35, -5.42, 33.8+i*.22, 2.6, .1, .13, iron)


def build(m):
    attic = [(x+(.49 if i in (13, 14) else 0),
              y-(.49 if i <= 2 else 0)) for i, (x, y) in enumerate(plan)]
    for i in range(3, 13):
        x, y = plan[i]
        attic[i] = (x+(-9.8-x)*.072, y+(5-y)*.072)
    for ring, z, top in [(plan, 0, 28.47), (attic, 28.47, 32.2)]:
        for i, w in enumerate(m.walls(ring)):
            m.quad(w.pt(0, z), w.pt(w.length, z), w.pt(w.length, top),
                   w.pt(0, top), stone if i < 14 else back)
        m.cap(ring, top, "787773" if top > 30 else trim)
    facade(m, m.wall(plan[0], plan[2]), 3, 3)
    facade(m, m.wall(plan[13], (-16.352, -8.48)), 2, 2)
    # Three wider bays round the corner, set on chords of the survey arc.
    for i, j in [(2, 6), (6, 11), (11, 13)]:
        w = m.wall(plan[i], plan[j])
        s = w.length/2
        parapet = m.wall(attic[i], attic[j])
        parapet.box(parapet.length/2, 32.2, .56, .43, .56, stone, -.12)
        rail(m, parapet, parapet.length/2, parapet.length, 32.2, .54, -.11, 3)
        bay(m, w, s, w.length*.69, .18, .47)
        for z, h in ((.29, 3.54), (4.8, 3.04)):
            w.panel(s, z, w.length-.14, h, room_window("506978", *w.pt(s, z)), .21)
            w.panel(s, z, .085, h, iron, .24)
        w.panel(s, 3.83, w.length, .97, iron, .22)
        w.panel(s, 8.91, w.length, .23, trim, .23)
        rail(m, w, s, w.length-.24, 28.47, .84, -.1, 6)
    for i, n in [(16, 10), (17, 6)]:
        w = m.wall(plan[i], plan[i+1] if i == 16 else plan[0])
        for k in range(n):
            s = 1.75+k*(w.length-3.5)/(n-1)
            for z in (21.56, 25.47, 29.14):
                w.panel(s, z, 1.46, 2.09, room_window("536470", *w.pt(s, z)), .05)
                if m.detail:
                    w.panel(s, z+1.35, 1.46, .08, iron, .09)
                    w.panel(s, z-.12, 1.64, .12, trim, .09)
    service = m.wall((-16.352, -8.48), plan[14])
    service.panel(3.8, .08, 4.32, 4.24, iron, .09)
    for k in range(8):
        service.panel(3.8, 6.1+3.5*k, 2.94, 1.48, iron, .09)
        if m.detail:
            for j in range(5):
                service.panel(3.8, 6.3+3.5*k+.23*j, 2.92, .075, shadow, .13)
    roof(m)
