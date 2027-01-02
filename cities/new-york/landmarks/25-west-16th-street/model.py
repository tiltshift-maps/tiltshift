"""Garden entry walk-up between the deep commercial block and the Thorn house."""
from math import cos, sin, pi
from art import room_window, glass, metal, brick

PLACE = dict(name="25 West 16th Street", at=[-73.99432285, 40.73823482],
             angle=-29.091765, group="building", replace=[[0, 0, 2, 3]],
             view=[0, -8.9, 8.3, 20.85, 32, 28], detail=48, frame=320)

W, D = 4.03, 7.6105
CLAY, EDGE = "ce795e", "ad5841"
IRON, IVORY = metal("343639"), "f2e3c9"
ROWS = ((3.4, 2.68), (7.7, 2.19), (11.4, 1.93), (14.5, 1.74))


def build(m):
    # Recessed front skin. Leave the rear wall in brick.
    m.box(0, .10, 0, 2*W, 2*D-.20, 17.5, brick("955f4c"), top="d7d4c7")
    front = m.wall((-W, -D), (W, -D))
    rear = m.wall((W, D), (-W, D))

    def render(left, right, z, h):
        assert right > left and h > 0
        front.box(W+(left+right)/2, z, right-left, .20, h, CLAY, -.10)

    def sash(wall, x, z, w, h, paired=False):
        s = W+x
        face = -.125 if wall is front else .045
        paint = room_window("496069" if paired else "415660", *wall.pt(s, z))
        assert w > (.5 if paired else .28) and h > .35
        if not m.detail and wall is rear:
            wall.box(s, z, w, .06, h, paint, .03)
            return
        wall.box(s, z, w, .075, h, IRON, face-.0375)
        wall.box(s, z+.085, w-.16, .028, h-.17, paint, face+.014)
        if paired:
            wall.box(s, z+.01, .155, .095, h-.02, "505554", face+.0475)
        if m.detail:
            wall.box(s, z+h*.49, w-.10, .046, .055, IRON, face+.05)
            wall.box(s, z+h-.16, w-.12, .035, .09, "67635b", face+.039)
        if wall is front:
            wall.box(s, z-.08, w+.16, .26, .08, EDGE, -.03)
        else:
            wall.box(s, z-.10, w+.19, .16, .10, "bb9982", .08)

    bottom = 0
    for floor, (z, h) in enumerate(ROWS):
        render(-W, W, bottom, z-bottom)
        left = -W
        for x, w in [(-2.5, 1.18), (0, 1.96), (2.5, 1.18)]:
            render(left, x-w/2, z, h)
            left = x+w/2
            sash(front, x, z, w, h, x == 0)
            sash(rear, x, z, 1.13, h*.90)
        render(left, W, z, h)
        bottom = z+h
        if floor < 3:
            for x in ([-.49, .49] if floor < 2 else [-.49]):
                s = W+x
                front.box(s, z+.01, .64, .48, .37, "d2cec0", .085)
                front.box(s, z+.05, .54, .036, .27, metal("535759"), .343)
                if m.detail:
                    for k in range(4):
                        front.box(s, z+.09+k*.055, .5, .025, .019, "969792", .37)
                    front.box(s, z-.24, .072, .28, .25, "c2bdb0", .14)
        if m.detail and floor == 1:
            for x in (-2.5, 2.5):
                for j in range(4):
                    front.box(W+x, z+.05+j*.102, 1.18, .04, .025, IRON, -.03)
                for j in (-.32, .32):
                    front.box(W+x+j, z, .03, .04, .49, IRON, -.03)
    render(-W, W, bottom, 17.5-bottom)
    front.box(W, 2.91, 2*W, .045, .055, "bc654b", .0225)

    # Garden level. Central gate and the separate cream hood on the right.
    for x in (-2.5, 0):
        sash(rear, x, .5, 1.14, 1.78)
        s = W+x
        front.box(s, .44, 1.24, .065, 1.86, IRON, .0325)
        front.box(s, .5, 1.10, .04, 1.72, room_window("384b51", x, -D, .5), .085)
        for i in range(-3, 4, 1 if m.detail else 2):
            front.box(s+i*.161, .46, .034, .09, 1.82, IRON, .11)
    sash(rear, 2.5, .5, 1.14, 1.78)
    door = W+2.54
    front.box(door, 0, 1.43, .14, 2.17, "583b2d", .07)
    for dx in (-.77, .77):
        front.box(door+dx, 0, .17, .27, 2.19, IVORY, .135)
    front.box(door, 2.16, 1.82, .58, .11, IVORY, .29)
    front.box(door, .76, .86, .048, 1.18, glass("354247"), .164)
    if m.detail:
        for dx in (-.33, .33):
            front.box(door+dx, .13, .51, .05, .47, "79503b", .165)
        front.box(door-.54, .84, .07, .10, .31, metal("d1a468"), .19)
        for dx in (-.77, .77):
            for z in (.06, 1.99):
                front.box(door+dx, z, .24, .33, .115, "d7c6aa", .165)
        # Shallow ribs running back over the hood.
        for i in range(1, 12):
            a = pi*i/12
            front.box(door+.87*cos(a), 2.26+.426*sin(a), .032, .49, .045, "cab897", .245)
        for x in (-2.5, 0):
            for z in (.69, 1.44, 2.07):
                front.box(W+x, z, 1.17, .045, .045, IRON, .161)
    # Shallow segmental pediment and projecting lip.
    def arch(i, r, out):
        a = pi*i/12
        return front.pt(door+r*cos(a), 2.27+.49*r*sin(a), out)
    for i in range(12):
        m.tri(front.pt(door, 2.27, .46), arch(i,.87,.46), arch(i+1,.87,.46), "dfcba8")
        m.quad(arch(i,.87,0), arch(i,.87,.55), arch(i+1,.87,.55), arch(i+1,.87,0), IVORY)
        m.quad(arch(i,.78,.55), arch(i,.87,.55), arch(i+1,.87,.55), arch(i+1,.78,.55), IVORY)
    for x in (1.47, 3.60):
        front.box(W+x, 1.72, .14, .22, .34, IRON, .11)
        front.box(W+x, 1.79, .12, .10, .19, "ffcc80", .25)

    sand = brick("bf9070")
    for x in (-3.74, -.78, .78, 3.74):
        m.box(x, -D-1.81, 0, .31, .32, 1.61, sand)
        m.box(x, -D-1.81, 1.61, .38, .39, .10, "e1d6c1")
    for x in (-3.74, 3.74):
        m.box(x, -D-.825, 0, .25, 1.65, .61, sand)
    for a,b in [(-3.585,-.935), (-.625,.625), (.935,1.58)]:
        s, w = W+(a+b)/2, b-a
        base = .06 if a == -.625 else .58
        if base > .1:
            front.box(s, 0, w, .26, .48, sand, 1.81)
            front.box(s, .48, w, .31, .10, "d9cfba", 1.81)
        n = round(w/(.155 if m.detail else .32))
        for i in range(n):
            front.box(W+a+(i+.5)*w/n, base, .038, .045, 1.55-base, IRON, 1.81)
        for z in (base+.08, 1.37):
            front.box(s, z, w, .06, .055, IRON, 1.81)

    # Light membrane, narrow coping, raised dark roof light and small flues.
    for y in (-D+.10, D-.10):
        m.box(0, y, 17.5, 2*W, .20, .22, CLAY, top="e1c8b4")
    for x in (-W+.09, W-.09):
        m.box(x, 0, 17.5, .18, 2*D-.4, .18, "b69581")
    m.box(-1.1, 2.35, 17.5, 1.88, 2.21, .27, "a7a498")
    m.box(-1.1, 2.35, 17.77, 1.68, 2.01, .13, glass("546066"))
    m.box(3.0, -.78, 17.5, .87, 1.91, .34, "b8b6aa", top="98998f")
    for x,y in ((-2.86,3.33), (2.58,4.65), (-2.7,-4.95)):
        m.column(x,y,17.5,.18,.61,metal("858582"),8)
        m.column(x,y,18.11,.22,.08,"525153",8)
    if m.detail:
        for x in (-1.94,-1.1,-.26):
            m.box(x,2.35,17.9,.061,2.05,.06,"d1cec5")
        for y in (1.35,2.35,3.35):
            m.box(-1.1,y,17.89,1.72,.045,.045,"d1cec5")
