"""Gramercy rowhouse. Local south faces East 19th Street."""
from art import brick, glass, metal, room_window

PLACE = dict(name="141 East 19th Street", group="building",
             at=[-73.98546821, 40.73678273], angle=-28.57,
             view=[0, -6.6, 8.1, 20.45, 58, 17],
             replace=[[0, 0, 2, 2]])

F = -8.038
R = 8.038
IRON = metal("303239")
LEAD = metal("51545a")
WALL = "ebe6d9"
STONE = "c9bfb1"
ROOF = "776f69"


def build(m):
    def block(x, y, z, w, d, h, color, **kw):
        assert min(w, d, h) > 0
        m.box(x, y, z, w, d, h, color, **kw)

    # CityGML breaks about 2 m from the garden. Carry the lower
    # garden roof across and step back the studio above the cornice.
    block(0, 0, 0, 6.038, 16.076, 13.4, brick("af8a74"), top=ROOF, bottom=False)
    block(0, -1, 13.4, 6.038, 14.076, .62, WALL, top=ROOF, bottom=False)
    block(0, F-.025, 0, 6.03, .05, 2.68, STONE, bottom=False)
    block(0, F-.025, 2.68, 6.03, .05, 11.12, WALL, bottom=False)
    block(0, F-.08, 2.62, 6, .16, .14, "ded6c8")

    def sash(x, y, z, w, h, back=False, bars=2):
        side = 1 if back else -1
        def strip(offset, level, width, height, distance, depth, paint):
            block(x+offset, y+side*distance, z+level, width, depth, height, paint)
        pane = room_window("506576", x, y, z)
        strip(0, -.08, w+.16, h+.16, .038, .1, IRON)
        strip(0, 0, w, h, .095, .045, pane)
        if m.detail:
            for k in range(bars):
                strip(w*((k+1)/(bars+1)-.5), 0, .029, h, .13, .04, LEAD)
            for t in (.25, .5, .75):
                strip(0, h*t, w, .065 if t == .5 else .028, .15, .042, IRON)
        if not back:
            strip(0, -.14, w+.29, .115, .106, .24, STONE)
            strip(0, h+.055, w+.26, .15, .085, .19, IRON)
            if m.detail:
                strip(0, h+.205, w+.39, .065, .128, .28, LEAD)

    def railing(x, y, z, w, h, count):
        block(x, y, z+h, w+.06, .067, .055, IRON)
        block(x, y, z+.06, w+.04, .053, .05, IRON)
        for k in range(count+1):
            block(x+w*(k/count-.5), y, z, .032, .04, h, IRON)

    # Decreasing sash heights, iron guards and planted window boxes.
    for x in (-1.91, 0, 1.91):
        for level, (z, h) in enumerate(((3.33, 2.54), (7.33, 2.08), (10.94, 1.69))):
            sash(x, F-.05, z, 1.05, h)
            if level == 2:
                continue
            block(x, F-.25, z-.08, 1.27, .43, .22, IRON)
            railing(x, F-.45, z, 1.19, .79, 9 if m.detail else 4)
            if level == 0 and m.detail:
                railing(x, F-.25, z, 1.08, h-.04, 5)
            block(x, F-.32, z+.13, 1.13, .28, .19, "496335")
            if m.detail:
                for k in range(5):
                    u = x+(k-2)*.219
                    block(u, F-.42, z+.16, .18, .19, .22+.06*(k%2), "628046")
                    block(u, F-.48, z+.34+.06*(k%2), .10, .09, .11, "c05661")

    # Garden-level entry behind the iron area fence.
    for x in (-1.91, 0):
        sash(x, F-.05, .58, .94, 1.44)
    block(1.91, F-.12, 0, 1.48, .18, 2.48, IRON)
    block(1.91, F-.225, .08, 1.17, .08, 2.24, "543e32")
    block(1.91, F-.28, 1.91, 1.04, .06, .33, glass("64747a"))
    if m.detail:
        for x in (1.65, 2.17):
            block(x, F-.28, .23, .41, .05, .59, "745340")
            block(x, F-.28, .93, .41, .05, .83, glass("344049"))
        block(2.34, F-.34, .89, .05, .08, .25, "c19b52")
    railing(-.88, F-1.0, 0, 4.1, 1.46, 24 if m.detail else 10)
    for x in (-2.93, 1.17, 2.76):
        block(x, F-1, 0, .102, .10, 1.65, IRON)
        block(x, F-.51, 1.46, .067, .98, .06, IRON)

    for z, d, h, color in ((13.49, .31, .28, IRON), (13.77, .64, .15, LEAD),
                           (13.92, .72, .10, IRON)):
        block(0, F-d/2, z, 6.01, d, h, color)
    if m.detail:
        for i in range(13):
            block((i-6)*.463, F-.31, 13.54, .13, .44, .23, LEAD)

    # A recessed roof room with a projecting street monitor.
    block(0, 0, 14.02, 5.78, 12.076, 2.67, "87817d", top=ROOF, bottom=False)
    block(0, -7.038, 14.02, 6.038, 2, .09, LEAD, bottom=False)
    block(0, -6.969, 14.11, 3.76, 1.862, 2.16, WALL, bottom=False)
    block(0, -6.98, 16.27, 4.07, 2.22, .21, IRON)
    for x in (-1.11, 0, 1.11):
        sash(x, -7.9, 14.52, .94, 1.25, False, 1)
    for x in (-2.95, 2.95):
        block(x, -1, 14.02, .136, 14.076, .36, STONE, bottom=False)
    block(0, 0, 16.69, 5.88, 12.18, .21, "575458", top=ROOF)
    for x in (-1.86, 0, 1.86):
        sash(x, R, 7.22, 1.08, 2.08, True)
        sash(x, R, 10.68, 1.08, 1.85, True)
    for k in range(6):
        for z, h, y in ((.39, 2.06, R), (3.24, 2.68, R), (14.28, 2.21, 6.038)):
            sash((k-2.5)*.92, y, z, .75, h, True, 1)

    # Dark glazed roof light, narrow service curb and rear condensers.
    block(-1.12, -1.81, 16.9, 2.15, 2.96, .16, LEAD, bottom=False)
    block(-1.12, -1.81, 17.06, 1.98, 2.78, .09, glass("53737e"), bottom=False)
    if m.detail:
        for y in (-2.5, -1.81, -1.12):
            block(-1.12, y, 17.15, 2, .05, .045, IRON, bottom=False)
    block(2.39, .85, 16.9, .47, 6.7, .26, "938c80", bottom=False)
    for x in (-1.83, -.47, 1.26):
        block(x, 4.78, 16.9, 1.1, 1.32, .78, "bdb7a9", bottom=False)
        if m.detail:
            m.column(x, 4.78, 17.68, .4, .06, IRON, 12)
            for i in range(4):
                block(x, 4.11, 17.06+i*.12, .88, .05, .06, LEAD)
    if not m.detail:
        for x in (-1.83, -.47, 1.26):
            block(x, 4.78, 17.68, .66, .66, .06, IRON, bottom=False)
