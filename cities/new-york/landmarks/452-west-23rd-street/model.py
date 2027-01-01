"""Schwerin's western house, with the parlor doorway converted to a window."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="452 West 23rd Street", at=[-74.00348015, 40.74715583],
             group="building", angle=-29.05, frame=320, view=[0, 6.5, 10, 20.6, 50, -158],
             detail=65, replace=[[0, 0, 1.2, 1.2]],
             buildingCut=[[-3.62, .71, .60, 15.36]])

F = 9.087
W = -3.923
E = 4.031
C = (W + E) / 2
stone = ashlar("ad8771")
trim = "bf9980"
shade = "785647"
iron = metal("393939")
frame = "514540"
roof = "d8d3c6"


def build(m):
    # The east seam follows the three surveyed faces of 450. Return to
    # the footprint line behind its party wall, above the garden wing.
    plan = [(W, -6.98), (3.469, -6.98), (3.469, -6.808),
            (4.0, -6.808), (4.042, -2.245), (4.019, 3.461),
            (4.025, 6.539), (E, 8.33), (E, F), (W, F)]
    m.prism(plan, 0, 18.62, brick("996854"), cap=roof)
    m.prism([(.523,-11.564),(3.467,-11.565),(3.469,-6.98),(.524,-6.98)],
            0, 11.3, brick("996854"), cap="b6afa1")

    def front(x, z, width, h, depth, paint, out=0):
        m.box(x, F+out+depth/2, z, width, depth, h, paint)

    front(C, 0, E-W, 3.13, .035, shade)
    front(C, 3.13, E-W, 15.49, .035, stone)
    for j in range(7):
        front(C, j*.44, E-W, .405, .06, "9c7460", .035)
    front(C, 3.04, E-W, .17, .22, trim)
    front(C, 0, E-W, .26, .17, "896654")

    def hood(x, z, w, reach):
        front(x, z, w, .19, reach*.7, shade)
        front(x, z+.19, w+.16, .12, reach, trim)
        if m.detail:
            front(x, z+.09, w+.08, .065, reach*.83, "ac8066")
            front(x, z+.31, w+.22, .05, reach+.035, "d1ab90")

    bays = [C-2.46, C, C+2.46]
    door = bays[2]
    for floor, (sill, h) in enumerate(((.61,2.05),(3.47,3.36),(7.97,2.81),
                                       (11.9,2.23),(15.23,1.78))):
        for i, x in enumerate(bays):
            if not floor and i == 2:
                continue
            portal = floor == 1 and i == 2
            z = 4.16 if portal else sill
            high = sill+h
            w = 1.37 if portal else 1.16
            front(x, z-.09, w+.24, high-z+.21, .135, frame)
            pane = room_window(("455763","52636a","394c57")[(i+floor)%3], x, F, z)
            front(x, z, w, high-z, .028, pane, .14)
            front(x, z-.15, w+.41, .14, .29, trim)
            if floor and not portal:
                hood(x, high+.11, w+.31, .36)
            if m.detail:
                front(x, (high+z)/2, w, .064, .045, frame, .17)
                if floor > 1 or portal:
                    front(x, z, .058, high-z, .045, frame, .17)
                for side in (-1, 1):
                    front(x+side*(w/2+.108), z-.02, .083, high-z+.115,
                          .204, trim if floor else shade)
                if not floor:
                    for k in range(-3,4):
                        front(x+k*.15,z,.025,high-z,.03,iron,.22)
            if floor == 1 and not portal:
                # Flared guards in front of the two long parlor lights.
                for level, d in ((z,.31),(z+.67,.44),(z+.81,.37)):
                    front(x, level, 1.48, .05, .052, iron, d)
                if m.detail:
                    for k in range(-5,6):
                        a=x+k*.14
                        m.beam((a,F+.34,z),(a,F+.47,z+.69),.021,iron,4)
                        m.beam((a,F+.47,z+.69),(a,F+.40,z+.84),.021,iron,4)

    front(door, 0, 1.78, 3.62, .17, "362c2b")
    front(door, 2.78, 1.56, .61, .03, glass("37444a"), .18)
    front(door, 3.55, 2.29, .43, .39, shade)
    front(door, 3.91, 2.47, .14, .5, trim)
    for side in (-1, 1):
        x = door + side*.973
        front(x, 0, .35, 3.62, .34, trim)
        front(x, 0, .42, .55, .41, shade)
        front(x, 3.33, .45, .21, .46, trim)
        front(x, 4.05, .18, 2.97, .25, trim)
        front(x, 6.53, .29, .62, .43, shade)
        front(x, 6.88, .39, .34, .56, trim)
        a = door+side*.39
        front(a, .76, .56, 1.82, .035, glass("465055"), .18)
        front(a, .16, .57, .44, .05, "564038", .18)
        if m.detail:
            front(a, .82, .035, 1.73, .04, frame, .22)
            front(door+side*.088,1.03,.039,.35,.065,metal("c29964"),.2)
            for k in range(4):
                front(x, 6.44+k*.13,.23,.105,.32+k*.075,trim)
    hood(door, 7.14, 2.23, .66)
    front(door, .01, 2.29, .11, .52, "93847a")

    # Paired console brackets and recessed rectangular frieze panels.
    front(C, 17.62, E-W, .14, .29, "795748")
    front(C, 17.76, E-W, .81, .24, "644b40")
    front(C, 18.48, E-W, .19, .55, "926d54")
    front(C, 18.67, E-W, .23, .72, "61483c")
    front(C, 18.90, E-W, .10, .78, "ad8670")
    for x in bays:
        front(x,17.9,1.64,.47,.06,"926d54",.24)
        front(x,17.97,1.49,.33,.04,"59473f",.30)
    for k in range(4):
        for dx in (-.145,.145):
            x = C+(k-1.5)*2.46+dx
            front(x,17.58,.18,.97,.44,"a07a62")
            front(x,18.17,.2,.38,.64,"ae886c")
            if m.detail:
                front(x,17.49,.15,.17,.35,"84624e")
                front(x,18.04,.18,.17,.54,"96715b")

    # Rear sash groups, staggered where the lower return meets the main wall.
    for y, xs, levels in [(-6.98,[-2.76,-.49,2.04],5),(-11.565,[1.995],3)]:
        for j,z in enumerate((.72,4.08,8.02,11.92,15.21)[:levels]):
            for x in xs:
                if y == -6.98 and x > 0 and j < 3:
                    continue
                h = (1.83,2.5,2.42,2.1,1.76)[j]
                m.box(x,y-.05,z-.08,1.32,.12,h+.16,frame)
                m.box(x,y-.13,z,1.13,.045,h,room_window("495965",x,y,z))
                m.box(x,y-.12,z-.14,1.53,.27,.14,"b29d87")
                if m.detail:
                    m.box(x,y-.17,z+h*.5,1.16,.05,.068,frame)
                    m.box(x,y-.09,z+h+.06,1.56,.21,.21,shade)
    for z in (.74,4.04,8.03):
        m.box(.465,-9.31,z, .14,1.18,2.13,frame)
        m.box(.38,-9.31,z+.08,.045,1.02,1.96,room_window("40525e",.52,-9.31,z))

    # Low coping, pale membrane, small glazed curbs and flues.
    m.box(C,F-.11,18.62,E-W,.22,.38,"a59788")
    m.box(C,-6.88,18.62,7.94,.2,.32,"a59788")
    for x in (W+.1,3.88):
        m.box(x,1.05,18.62,.18,15.68,.34,"b0a496")
    for x,y,w,d in ((-.86,5.4,1.98,1.62),(2.52,-.57,1.17,2.14)):
        m.box(x,y,18.62,w,d,.24,metal("89877f"))
        m.box(x,y,18.86,w-.18,d-.18,.093,glass("677682"))
        if m.detail:
            for k in (-1,0,1):
                m.box(x+k*w*.22,y,18.953,.045,d-.12,.04,"d4d3c8")
    for x,y in ((-2.84,3.7),(-2.85,1.83),(-2.9,-2.91),(.69,-4.69)):
        m.box(x,y,18.62,.52,.51,.29,"967f6b")
        m.box(x,y,18.91,.61,.6,.09,"71685d")
    if m.detail:
        for i in range(8):
            m.box(.03,-5.85+i*1.94,18.622,7.55,.035,.017,"bab6ab")
