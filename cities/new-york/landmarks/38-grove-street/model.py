"""Grove Street, looking southeast from the Lyceum side."""
from art import brick, glass, metal, room_window

PLACE = dict(name="38 Grove Street", at=[-74.00450852, 40.73258507],
             group="building", angle=23.294, replace=[[0, 0, 1, 1]],
             clear=[[-2.435, 10.796, .45, .45]], frame=320, view=[0, 8.05, 6.4, 20.85, 36, 181])


def build(m):
    iron = metal("242629")
    slate = metal("343740")
    stone, lip = "998073", "b49a86"
    red = brick("b35840")
    front = 8.085
    box = m.box
    box(0, 0, 0, 6.227, 16.17, 2.34, stone, top=False)
    box(0, 0, 2.34, 6.227, 16.17, 11.745, red, top="827974", bottom=False)

    def trim(x, z, width, height, paint, depth, reach, side=1):
        assert min(width, height, depth) > 0
        box(x, side*(front+reach-depth/2), z, width, depth, height, paint)

    def sash(x, z, w, h, side):
        pane = room_window("50616a", x, side*front, z)
        trim(x, z, w, h, iron, .085, .07, side)
        trim(x, z+.075, w-.14, h-.15, pane, .04, .1, side)
        trim(x, z+h*.52, w-.09, .058, slate, .052, .135, side)
        if z > 2:
            trim(x, z+h, w+.21, .18, stone, .21, .2, side)
            if z > 3 or side < 0:
                trim(x, z-.13, w+.19, .13, lip, .24, .22, side)
        if m.detail:
            if z > 2:
                trim(x, z+h+.18, w+.32, .075, lip, .26, .25, side)
            for dx in (-w*.15, w*.15) if z > 3 else (0,):
                trim(x+dx, z+.06, .029, h-.12, iron, .04, .12, side)
            for frac in (.285, .755):
                trim(x, z+h*frac, w-.12, .03, iron, .04, .127, side)

    # Two long parlor lights over the rusticated garden level.
    for x in (0, 1.95):
        sash(x, .42, 1.03, 1.36, 1)
        sash(x, 2.4, 1.07, 3.02, 1)
        for z in (2.44, 3.14):
            trim(x, z, 1.13, .056, iron, .22, .2)
        for j in range(-3, 4):
            trim(x+j*.164, 2.49, .036, .65, iron, .047, .19)
        if m.detail:
            for dx in (-.32, 0, .32):
                m.rail([(x+dx+d, 8.283, z) for d, z in
                        [(0, 2.54), (.15, 2.82), (0, 3.1), (-.15, 2.82)]],
                       .021, iron, 4, True)
    for x in (-1.95, 0, 1.95):
        sash(x, 6.74, 1.01, 2.12, 1)
        sash(x, 10.52, .98, 1.67, 1)
        for z, h in ((.41, 1.46), (2.54, 2.78), (6.72, 2.02), (10.48, 1.68)):
            sash(x, z, 1.1, h, -1)
    trim(0, 2.23, 6.21, .16, lip, .16, .14)
    if m.detail:
        for z in (.33, .96, 1.61):
            trim(1.13, z, 3.93, .036, "675449", .035, .026)

    # Rebuilt stoop and shallow triangular hood with a recessed field.
    door = -1.84
    trim(door, 2.34, 1.41, 3.12, iron, .13, .11)
    trim(door, 4.87, 1.14, .46, glass("94775a"), .06, .15)
    for sign in (-1, 1):
        x = door+sign*.78
        trim(x, 2.34, .23, 3.16, stone, .33, .31)
        trim(x, 5.31, .31, .19, lip, .39, .37)
        if m.detail:
            trim(x, 2.34, .31, .34, lip, .42, .4)
            for z, h in ((2.55, .64), (3.36, 1.35)):
                trim(door+sign*.296, z, .48, h, slate, .045, .145)
                trim(door+sign*.296, z+.06, .37, h-.12, iron, .032, .167)
    trim(door, 5.5, 1.96, .16, lip, .46, .44)
    peak = (door, 8.49, 6.01)
    ends = [(door+s*.98, 8.49, 5.65) for s in (-1, 1)]
    m.tri(ends[1], ends[0], peak, stone)
    for end in ends:
        m.beam(end, peak, .085, lip, 6)
        m.quad(end, peak, (door, 8.08, 6.01), (end[0], 8.08, 5.65), stone)

    box(door, 8.52, 0, 1.92, .89, 2.34, stone)
    for i in range(11):
        y = 8.965+.25*i
        z = (11-i)*.195
        box(door, y+.125, 0, 1.92, .25, z, stone)
        if m.detail:
            box(door, y+.245, z-.04, 1.94, .065, .05, lip)
    for x in (door-.86, door+.86):
        m.rail([(x, 8.3, 3.2), (x, 8.84, 3.2), (x, 11.65, 1.01)], .061, iron)
        box(x, 8.38, 2.33, .09, .09, .89, iron)
        for i in range(0, 11, 1 if m.detail else 2):
            y = 9.06+i*.25
            z = (11-i)*.195
            box(x, y, z-.02, .06, .06, .96, iron)
            if m.detail:
                m.column(x, y, z+.39, .068, .155, iron, 6)
        box(x, 11.64, .14, .14, .14, .98, iron)
    box(1.08, 11.6, 0, 4.02, .23, .16, stone)
    for z in (.24, 1.08):
        box(1.08, 11.6, z, 4.02, .084, .07, iron)
    for j in range(25 if m.detail else 9):
        x = -.9+j*3.96/(24 if m.detail else 8)
        box(x, 11.6, .15, .048, .048, 1.03, iron)
        if m.detail:
            m.column(x, 11.6, .86, .064, .085, iron, 6)

    # Deep painted crown, paired fascia mouldings and projecting brackets.
    trim(0, 13.22, 6.2, .79, slate, .16, .14)
    trim(0, 13.87, 6.22, .215, iron, .55, .53)
    if m.detail:
        trim(0, 13.185, 6.21, .083, iron, .22, .205)
        trim(0, 14.01, 6.225, .087, metal("62636a"), .59, .58)
    for i in range(13):
        x = (i-6)*.49
        trim(x, 13.31, .106, .56, iron, .2, .32)
        if m.detail:
            trim(x, 13.65, .15, .22, slate, .37, .49)
            trim(x, 13.3, .145, .12, slate, .24, .36)

    # Light rear membrane, long lantern housing and separate square plant.
    box(0, -5.68, 14.08, 5.92, 4.53, .06, "c1b8a3")
    for x in (-3.01, 3.01):
        box(x, 0, 14.08, .19, 16.16, .235, "866553")
    box(-.61, .41, 14.08, 1.97, 4.58, .86, "bdb6a7", top="e0dbce")
    box(-.61, .54, 14.94, .82, 1.48, .16, slate, top=glass("475360"))
    box(1.76, 4.33, 14.08, 1.48, 1.55, .69, metal("819489"))
    box(1.76, 4.33, 14.77, 1.27, 1.32, .09, slate)
    for y in (5.54, -2.18):
        box(2.65, y, 14.08, .48, 1.15, 1.14, red)
        box(2.65, y, 15.22, .52, 1.21, .13, stone)
    if m.detail:
        for j in range(7):
            box(1.76, 3.82+j*.17, 14.86, 1.18, .055, .04, metal("96a495"))
        for x in (-.83, -.39):
            box(x, .54, 15.1, .036, 1.45, .04, iron)
