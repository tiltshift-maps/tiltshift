"""Scudder row, north-facing entrance on Grove Street."""
from art import brick, glass, metal, room_window

PLACE = dict(name="34 Grove Street", group="building", at=[-74.00464778, 40.73253946],
             angle=23.294, replace=[[0, 0, 1, 1]], view=[0, 5.6, 7.2, 20.52, 51, 147])

F = 8.085
stone = "ba9277"
edge = "dfbf9c"
iron = metal("263234")
wood = "3c3632"
bronze = "4f5047"


def build(m):
    def box(x, y, z, w, d, h, paint):
        assert min(w, d, h) > 0
        m.box(x, y, z, w, d, h, paint)

    def front(x, z, w, h, out, paint, start=-.03):
        box(x, F+(out+start)/2, z, w, out-start, h, paint)

    box(0, 0, 0, 6.518, 16.17, 2.06, "c4a386")
    m.box(0, 0, 2.06, 6.518, 16.17, 11.74, brick("a85d45"), top="d2cabb")
    front(0, 1.95, 6.5, .11, .14, edge)

    def pane(x, s, z, w, h, french=False):
        def trim(dx, dz, width, height, outer, paint, inner=-.02):
            box(x+dx, s*(F+(outer+inner)/2), z+dz, width, outer-inner, height, paint)

        trim(0, 0, w, h, .055, wood)
        trim(0, .075, w-.15, h-.15, .084,
             room_window("49616a" if s == 1 else "5c7176", x, s*F, z), .04)
        trim(0, -.11, w+.16, .11, .19, stone)
        trim(0, h, w+.22, .18, .16, stone)
        if m.detail:
            trim(0, h+.18, w+.32, .065, .215, edge)
            trim(0, .51*h, w-.1, .059, .112, wood, .078)
            for dx in ([0] if french else [-w*.15, w*.15]):
                trim(dx, .06, .041, h-.12, .107, wood, .064)
            for f in (.26, .76):
                trim(0, f*h, w-.12, .033, .104, wood, .072)
        if french:
            for dx in (-.51, .51):
                trim(dx, .03, .055, .81, .27, iron)
            for dz in (.09, .79):
                trim(0, dz, 1.1, .05, .28, iron, .22)
            for i in range(-3, 4, 1 if m.detail else 3):
                trim(i*.135, .12, .035, .69, .266, iron, .23)

    for s in (1, -1):
        for x in (-2.04, 0, 2.04):
            pane(x, s, 10.55, 1.13, 1.83)
            pane(x, s, 6.93, 1.18, 2.22)
            if s < 0 or x >= 0:
                pane(x, s, 2.23, 1.21, 3.03 if s > 0 else 2.55, s > 0)
                pane(x, s, .46, 1.14, .95)

    # Entry reveal, raised panels and fan of stone below the raking mouldings.
    door = -2.04
    front(door, 2.06, 1.51, 3.36, .072, "251f20")
    front(door, 2.11, 1.25, 2.68, .104, "34423e", .05)
    front(door, 4.86, 1.23, .45, .095, glass("455252"), .04)
    for side in (-1, 1):
        x = door+side*.82
        front(x, 2.06, .205, 3.36, .23, stone)
        if m.detail:
            front(x, 2.13, .089, 3.24, .258, edge, .21)
            for z, h in ((2.33, .75), (3.27, 1.32)):
                front(door+side*.29, z, .45, h, .131, "202c29", .09)
                front(door+side*.29, z+.06, .34, h-.12, .15, bronze, .12)
    front(door, 5.42, 1.93, .17, .29, stone)
    front(door, 5.59, 2.11, .09, .37, edge)
    for y in (F, F+.28):
        m.tri((door-1,y,5.68), (door,y,6.01), (door+1,y,5.68), stone)
    for sign in (-1, 1):
        x = door+sign
        m.quad((x,F,5.68), (x,F+.28,5.68), (door,F+.28,6.01), (door,F,6.01), edge)
        m.beam((x,F+.3,5.68), (door,F+.3,6.01), .065, edge, 6)

    # Individual treads, landing and iron balusters.
    front(door, 0, 1.85, 2.06, 1.15, stone)
    for i in range(10):
        y = F+1.15+i*.29
        h = 2.06*(10-i)/11
        box(door, y+.145, 0, 1.85, .29, h, stone)
        if m.detail:
            box(door, y+.17, h-.052, 1.9, .31, .063, edge)
    for x in (door-.84, door+.84):
        def rail(y, z, t, u):
            m.beam((x,F+y,z), (x,F+t,u), .052, iron, 6)
        rail(.18, 2.93, 1.15, 2.93)
        rail(1.15, 2.93, 3.97, 1.11)
        for y in (.23, .67, 1.12):
            front(x, 2.04, .056, .9, y+.032, iron, y-.032)
        for i in range(10):
            y = 1.25+i*.29
            z = 2.93-(y-1.15)*2.06/3.19
            front(x, z-1.06, .053, 1.08, y+.027, iron, y-.027)
            if m.detail:
                for direction in (-1, 1):
                    rail(y, z-.2, y+direction*.105, z-.44)
                    rail(y, z-.68, y+direction*.105, z-.44)
        front(x, .14, .126, 1.03, 4.02, iron, 3.89)
        m.column(x, F+3.955, 1.17, .103, .145, iron, 8, .04)
    for z in (.18, 1.03):
        front(1.02, z, 4.38, .065, 4.01, iron, 3.93)
    for i in range(17):
        front(-1.14+i*.27, 0, .045, 1.07, 4, iron, 3.95)

    # Bracketed cornice and downspout.
    front(0, 12.88, 6.49, .61, .14, bronze)
    front(0, 13.49, 6.51, .19, .49, iron)
    front(0, 13.68, 6.51, .12, .56, "73776b")
    for i in range(10):
        x = -2.97+.66*i
        front(x, 13.04, .16, .45, .34, iron, .11)
        if m.detail:
            front(x, 13.31, .22, .16, .44, bronze, .29)
            front(x, 12.97, .12, .14, .27, iron, .115)
    if m.detail:
        front(3.13, .08, .09, 12.7, .105, bronze)
        front(3.13, 12.56, .21, .32, .18, bronze)

    # Shallow roof curbs, raised lights and small service stacks.
    for x in (-3.16, 3.16):
        box(x, 0, 13.8, .18, 16.16, .31, "b6aa98")
    for y in (-7.98, 7.98, -3.42):
        box(0, y, 13.8, 6.14, .16, .29, "e3d8be")
    for x,y,w,d in ((-.62, .85, 1.15, 4.1), (1.24, 5.52, 1.83, 1.75)):
        box(x, y, 13.8, w, d, .32, bronze)
        box(x, y, 14.12, w-.17, d-.17, .1, glass("acc0c0"))
        if m.detail:
            for dy in (-.3, 0, .3):
                box(x, y+d*dy, 14.19, w-.13, .055, .06, edge)
    for x, y in ((2.61, 2.92), (-2.6, -2.17), (2.58, -6.4)):
        box(x, y, 13.8, .73, 1.06, .85, brick("946a57"))
        box(x, y, 14.65, .86, 1.19, .13, "d0c0aa")
        if m.detail or x < 0:
            for dy in (-.25, .25):
                m.column(x, y+dy, 14.76, .16, .08, iron, 8)
