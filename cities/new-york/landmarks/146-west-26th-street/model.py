"""Mihl Building. Local +Y faces West 26th, +X runs toward Sixth Avenue."""
from art import ashlar, brick, glass, metal, pavers, room_window

PLACE = dict(name="The Mihl Building", at=[-73.99345549, 40.74543366],
             angle=-28.98, group="building", replace=[[0, 0, 4, 4]],
             view=[0, 10, 21, 19.62, 23, -158], detail=52, frame=340)

W, D = 10.609, 13.478
buff = brick("aa8566")
pier = brick("bd9976")
stone = ashlar("d4c9b8")
trim = metal("e2dfd2")
iron = metal("41494a")
zinc = metal("8d9899")


def build(m):
    box = m.box
    box(0, 0, 0, 2*W, 2*D, 32.9, buff, top=pavers("948c83"), bottom=False)
    front = m.wall((W, D), (-W, D))
    rear = m.wall((-W, -D), (W, -D))

    def sash(wall, s, z, w, h, out=0, pale=False):
        assert w > .22 and h > .25
        wall.panel(s, z, w, h, trim if pale else iron, out+.035)
        pane = room_window(("577582", "47616e", "65818a")[int(s*3+z)%3],
                           *wall.pt(s, z))
        wall.panel(s, z+.09, w-.16, h-.18, pane, out+.07)
        if m.detail:
            wall.panel(s, z+h*.49, w-.12, .064, trim if pale else zinc, out+.105)

    # Pale two-storey surround, ribbed transom and central apartment portal.
    front.box(W, 0, 21.18, .22, 7.96, stone, .08)
    for s, w in [(2.42, 4.04), (6.74, 4.08), (14.34, 4.08), (18.74, 4.16)]:
        front.panel(s, .12, w, 3.29, iron, .23)
        for j in (-1, 0, 1):
            t = s+j*w/3
            front.panel(t, .35, w/3-.1, 2.86, glass("394f55"), .27)
            if m.detail:
                front.panel(t, 2.54, w/3-.08, .09, zinc, .31)
        front.box(s, 3.26, w+.09, .56, .32, iron, .37)
        if m.detail:
            for k in range(14):
                front.box(s+(k-6.5)*.27, 3.64, .09, .13, .32, trim, .23)
    front.panel(W, 0, 3.08, 3.68, "504b41", .24)
    for s in (W-.55, W+.55):
        front.panel(s, .1, 1.02, 2.89, glass("33474b"), .28)
        if m.detail:
            front.box(s, .1, .96, .12, .33, zinc, .32)
            front.box(W+(s-W)*.34, 1, .055, .15, .77, trim, .34)
    for s in (W-1.44, W+1.44):
        front.box(s, 0, .34, .54, 3.76, stone, .31)
    front.box(W, 3.41, 3.48, 1.04, .33, stone, .61)
    front.panel(W, 3.04, 2.15, .29, metal("bd965e"), .29)

    for z, depth, h, color in [(4.03,.37,.22,trim), (7.64,.47,.23,stone),
                               (7.87,.68,.15,zinc), (29.19,.43,.24,stone),
                               (29.43,.67,.16,trim), (32.72,.32,.23,stone)]:
        front.box(W, z, 21.19, depth, h, color, depth/2-.02)
    for x in (-10.24, -3.46, 3.46, 10.24):
        front.box(W+x, 8.02, .68, .29, 21.17, pier, .12)
        front.box(W+x, 4.25, .53, .38, 3.39, stone, .16)
        if m.detail:
            front.box(W+x, 7.28, .68, .44, .28, trim, .2)
            front.box(W+x, 28.66, .54, .13, .37, stone, .30)
    for bay in (-6.87, 0, 6.87):
        s = W+bay
        for level in range(7):
            sill = 4.59 if level == 0 else 8.25+(level-1)*3.49
            height = 2.72 if level == 0 else 2.53
            offset = .2 if level == 0 else 0
            for j in range(4):
                t = s+(j-1.5)*1.48
                sash(front, t, sill, 1.475, height, offset, True)
                if m.detail and j < 3:
                    front.box(t+.74, sill, .115, .16, height, trim, offset+.085)
            front.box(s, sill-.15, 6.03, .29, .14, stone, offset+.12)
            if level and m.detail:
                front.box(s, sill+2.55, 5.98, .19, .12, pier, .068)
                if level < 6:
                    front.panel(s, sill+2.8, 5.76, .28, brick("916d54"), .04)
                    front.box(s, sill+2.83, .35, .1, .23, stone, .06)
        for j in range(4):
            t = s+(j-1.5)*1.5
            sash(front, t, 30.03, 1.09, 1.73, pale=True)
            if m.detail:
                front.box(t, 29.9, 1.27, .26, .13, stone, .09)
                front.box(t, 31.8, 1.24, .21, .15, pier, .06)

    # Banded west return visible above the forecourt of 152.
    west = m.wall((-W, D), (-W, -D))
    west.panel(4.26, .1, 7.7, 32.54, brick("c9b498"), .034)
    for i in range(9):
        z = [1.2,4.68,8.29,11.78,15.27,18.76,22.25,25.74,30.03][i]
        h = 2.28 if i < 8 else 1.68
        for t in (4.45, 6.51):
            sash(west, t, z, 1.28, h, .055, True)
        west.panel(4.28, z-.46, 7.76, .32, buff, .075)
        for j in range(10):
            t = W+(j-4.5)*1.91
            sash(rear, t, z, 1.37, h)
            if m.detail:
                rear.box(t, z-.14, 1.55, .23, .13, stone, .082)
    for side in (-1,1):
        box(0, side*(D-.13), 32.9, 2*W, .26, .69, pier, top=stone)
        if side > 0:
            box(W-.13, 0, 32.9, .26, 2*D-.52, .69, pier, top=stone)
        else:
            for a,b in ((-D+.26,-7.02),(9.32,D-.26)):
                box(-W+.13, (a+b)/2, 32.9, .26, b-a, .69, pier, top=stone)

    # Registered CityGML roof, preserving the jogs around the east equipment court.
    ph = [(-W,-7.02),(.89,-7.02),(.89,-3.89),(-.95,-3.89),(-.95,-.20),
          (5.06,-.20),(5.06,9.29),(3.45,9.29),(3.45,9.9),
          (-3.79,9.9),(-3.79,9.32),(-W,9.32)]
    m.prism(ph, 32.9, 37.8, brick("bea58c"), cap=pavers("c5bca6"))
    for a,b,n in [(ph[0],ph[1],6),(ph[5],ph[6],5),(ph[8],ph[9],4),
                  (ph[10],ph[11],4),(ph[11],ph[0],8)]:
        wall = m.wall(a,b)
        for j in range(n):
            sash(wall, (j+.5)*wall.length/n, 33.46, wall.length/n-.22, 3.42)
    for y in (-4.3, .1, 4.5):
        box(-7.33, y, 37.8, 1.66, 2.65, .25, zinc)
        box(-7.33, y, 38.05, 1.39, 2.4, .11, glass("bbd5d9"))
    box(9.24,-3.8,32.9,2.73,4.65,2.5,stone,top=zinc)
    for x,y,z in [(1.55,2,37.8),(-2,2,37.8),(-2,5.3,37.8),
                  (2,-4,32.9),(4.7,-4,32.9),(2,-8.8,32.9)]:
        box(x,y,z,2.3,2.64,1.22,zinc,top=trim)
        if m.detail:
            m.column(x,y,z+1.22,.79,.12,iron,10)
            for k in range(4):
                box(x,y-1.34,z+.2+k*.24,1.95,.09,.09,iron)

    # Cylindrical water tank on a separate framed platform.
    x,y = 7.86,4.72
    for dx in (-1,1):
        for dy in (-1,1):
            box(x+dx,y+dy,32.9,.29,.29,3.2,iron)
    box(x,y,36.1,3.55,3.55,.34,iron)
    m.column(x,y,36.44,1.62,3.85,"977052",16)
    if m.detail:
        for dz in (.19,1,2,3,3.68):
            m.column(x,y,36.44+dz,1.66,.082,iron,16)
    m.column(x,y,40.29,1.75,.79,metal("99765c"),16,.12)
