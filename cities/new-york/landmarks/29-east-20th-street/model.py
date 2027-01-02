"""29 East 20th. Local X runs along the row toward Park Avenue South."""
from art import brick, glass, metal, room_window

PLACE = dict(name="29 East 20th Street", at=[-73.98896366, 40.73907354],
             angle=-28.93342, group="building", replace=[[0, 0, 1.6, 1.6]],
             view=[0, -11.65, 7.0, 21.58, 39, 12], frame=335, detail=50)

FRONT, STEP, BACK = -12.875, 4.30, 12.875
BUFF = brick("c9b496")
IRON = metal("393538")
STONE = "aaa296"
CEDAR = "865548"
ZINC = metal("a5aaa9")
TAR = "676462"


def build(m):
    # The back wall of each window recess is part of the structural core.
    def slab(x, a, b, z, w, h, color):
        assert b > a and min(w, h) > 0
        m.box(x, (a+b)/2, z, w, b-a, h, color)

    slab(0, FRONT+.28, STEP, 0, 6.47, 13, brick("96715c"))
    slab(0, STEP, BACK, 0, 6.47, 3.8, brick("966950"))
    bays = (-1.87, -.10, 1.94)
    for floor, sill in enumerate((4.28, 7.45, 10.55)):
        height = (1.92, 1.87, 1.78)[floor]
        bottom = (3.30, 6.20, 9.32)[floor]
        slab(0, FRONT, FRONT+.28, bottom, 6.47, sill-bottom, BUFF)
        start = -3.235
        for i, x in enumerate(bays):
            end = x-.52
            slab((start+end)/2, FRONT, FRONT+.28, sill, end-start, height, BUFF)
            start = x+.52
            pane = room_window(("526574", "465564", "5d707d")[i], x, FRONT, sill)
            slab(x, FRONT+.14, FRONT+.28, sill, 1.04, height, IRON)
            slab(x, FRONT+.09, FRONT+.14, sill+.07, .92, height-.14, pane)
            slab(x, FRONT+.05, FRONT+.09, sill+height*.47, .94, .07, IRON)
            slab(x, FRONT-.085, FRONT+.14, sill-.075, 1.13, .075, STONE)
            if m.detail:
                for side in (-1, 1):
                    slab(x+side*.48, FRONT+.055, FRONT+.14, sill, .04, height, IRON)
                if (floor+i)%3 == 2:
                    slab(x, FRONT+.065, FRONT+.09, sill+height-.48, .91, .39, "978d7e")
            if i == 1 or (floor == 0 and i == 2):
                slab(x, FRONT-.32, FRONT+.09, sill, .68, .39, "d5d1c3")
                slab(x, FRONT-.35, FRONT-.32, sill+.05, .56, .29, "53575a")
                if m.detail:
                    for j in range(6):
                        slab(x, FRONT-.37, FRONT-.35, sill+.07+j*.045, .54, .018, ZINC)
                    for side in (-1, 1):
                        m.beam((x+side*.25, FRONT-.27, sill),
                               (x+side*.25, FRONT, sill-.30), .025, ZINC)
        slab((start+3.235)/2, FRONT, FRONT+.28, sill, 3.235-start, height, BUFF)
        x = bays[1]
        slab(x, FRONT-.046, FRONT, sill-.72, 1, .59, "c1bdb1" if not floor else IRON)
        if floor and m.detail:
            for j in range(12):
                slab(x-.45+j*.082, FRONT-.075, FRONT-.046, sill-.71, .024, .56, ZINC)
    slab(0, FRONT, FRONT+.28, 12.33, 6.47, .67, BUFF)

    # Deep brown shop surround and narrow independent right-hand vestibule.
    slab(0, FRONT, FRONT+.28, 3.05, 6.47, .25, BUFF)
    for a, b in ((-3.235, -2.96), (1.84, 2.03), (3.02, 3.235)):
        slab((a+b)/2, FRONT, FRONT+.28, 0, b-a, 3.05, BUFF)
    slab(-.56, FRONT+.19, FRONT+.28, 0, 4.8, 3.05, CEDAR)
    slab(-.56, FRONT-.12, FRONT+.19, 2.72, 4.8, .33, CEDAR)
    slab(-.56, FRONT-.17, FRONT-.12, 3, 4.86, .06, "af8270")
    for x in (-2.86, .25, 1.74):
        slab(x, FRONT-.04, FRONT+.19, 0, .20, 2.72, CEDAR)
    for j, (x, width) in enumerate(((-2.275,.87), (-1.305,.87), (-.335,.87), (.995,1.19))):
        z = .12 if j == 2 else .42
        slab(x, FRONT+.14, FRONT+.19, z, width, 2.61-z, room_window("364552", x, FRONT, z))
        if m.detail:
            slab(x, FRONT+.10, FRONT+.14, z, .035, 2.61-z, "603e33")
            for k in range(1, 5):
                slab(x, FRONT+.07, FRONT+.14, z+k*(2.61-z)/5, width, .03, "664334")
            if j != 2:
                slab(x, FRONT+.15, FRONT+.19, .07, width-.06, .28, "714438")
    slab(2.525, FRONT+.16, FRONT+.28, 0, .99, 3.05, IRON)
    slab(2.525, FRONT+.11, FRONT+.16, .22, .83, 2.14, glass("43515b"))
    slab(2.525, FRONT-.055, FRONT+.16, 2.86, .99, .13, IRON)
    if m.detail:
        for x in (-.70, 2.84):
            slab(x, FRONT+.045, FRONT+.15, .91, .045, .37, metal("c4af8b"))
        for j in range(3):
            slab(2.525, FRONT+.085, FRONT+.11, .68+j*.09, .82, .018, ZINC)

    for z in (4.5, 7.55, 10.56):
        for x in (-1.95, 0, 1.95):
            slab(x, STEP, STEP+.07, z, 1, 1.73, IRON)
            slab(x, STEP+.07, STEP+.10, z+.08, .86, 1.56, room_window("51616b", x, STEP, z))
            if m.detail:
                slab(x, STEP+.10, STEP+.14, z+.83, .87, .06, IRON)
                slab(x, STEP, STEP+.17, z-.09, 1.12, .09, STONE)

    # Light membrane, shallow parapets, vent stack and raised roof lights.
    for a, b, z, tint in ((FRONT, STEP, 13, "c4c0b4"), (STEP, BACK, 3.8, TAR)):
        slab(0, a, b, z, 6.47, .06, tint)
        for x in (-3.145, 3.145):
            slab(x, a, b, z+.06, .18, .27, STONE)
        for y in (a, b-.18):
            slab(0, y, y+.18, z+.06, 6.11, .27, BUFF)
        if m.detail:
            for j in range(1, 6):
                slab((j-3)*1.02, a+.18, b-.18, z+.06, .035, .018, "a6a398" if z==13 else "79746f")
    for x,y,w,d in ((1.92,-5.2, .96, 2.08), (.56,-6.95,1.25,.86)):
        slab(x, y-d/2, y+d/2, 13.06, w, .32, ZINC)
        slab(x, y-d/2+.065, y+d/2-.065, 13.38, w-.13, .05, glass("564e49"))
        if m.detail:
            slab(x, y-d/2+.05, y+d/2-.05, 13.43, .05, .035, ZINC)
    m.column(-1.46, -3.15, 13.06, .52, .23, TAR)
    m.column(-1.46, -3.15, 13.29, .36, .87, metal("705644"))
    m.column(-1.46, -3.15, 14.16, .42, .12, IRON)
    slab(-1.8, 10, 11.6, 3.86, 1.45, .61, ZINC)
    m.column(-1.8, 10.8, 4.47, .51, .08, IRON)
