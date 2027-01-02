"""West 23rd, looking up the block from the south sidewalk."""
from art import brick, glass, metal, room_window, window

PLACE = dict(name="165 West 23rd Street", at=[-73.99495245, 40.74414408],
             angle=-28.984, group="building", replace=[[0, 0, 1.4, 1.4]],
             view=[0, -16.4, 9.3, 20.55, 54, 22], frame=350)


def build(m):
    box = m.box
    close = m.detail
    rust = metal("944945")
    edge = metal("543d3c")
    sash = metal("302e36")
    alloy = metal("b4b3a9")
    claret = "79403c"
    rose = "b65e57"
    flank = brick("a47761")
    felt = "bebbb3"
    sill = "d3957b"
    f = -17.004
    end = 17.003
    step = 1.14

    def slab(x, y, z, w, d, h, paint, **opts):
        assert min(w, d, h) > .025
        box(x, y, z, w, d, h, paint, **opts)

    # Hold the lower west face against the adjoining surveyed podium.
    m.prism([(-3.42, f+.42), (3.42, f+.42), (3.42, end),
             (-2.89, end), (-2.88, -4.57), (-3.42, -4.57)],
            0, 5.32, flank, cap=False)
    slab(0, (end+f)/2, 5.32, 6.84, end-f, 2.08, flank, top=False)
    m.cap([(-3.42, step), (3.42, step), (3.42, end), (-3.42, end)], 7.4, felt)
    slab(0, (step+f)/2, 7.4, 6.84, step-f, 11.6, flank, top=felt)

    def front(x, z, w, h, color, out, depth):
        slab(x, f-out+depth/2, z, w, depth, h, color)

    # Polished stone piers around inset shop doors, stair entrance and display.
    for lo, hi in [(-3.42, -.98), (1.13, 1.93), (3.08, 3.42)]:
        front((lo+hi)/2, 0, hi-lo, 3.02, claret, 0, .42)
    front(0, 3.02, 6.84, 1.17, claret, 0, .42)
    front(-.28, 3.55, 3.56, .44, "9c3437", .07, .08)
    front(.61, 3.19, 3.93, .23, "90262b", .06, .07)
    front(-2.17, .64, 2.08, 2.25, alloy, .05, .06)
    front(-2.17, .71, 1.96, 2.11, glass("57616a"), .09, .05)
    for x, w, double in [(.075, 2.11, True), (2.505, 1.15, False)]:
        front(x, 0, w, 3.02, "482d2d", -.35, .08)
        front(x, .02, w-.06, 2.45, alloy, -.30, .06)
        n = 2 if double else 1
        for j in range(n):
            mid = x + (j-(n-1)/2)*(w-.10)/n
            width = (w-.10)/n-.07
            paint = window("52646c") if double else glass("364251")
            front(mid, .16, width, 2.23, paint, -.26, .05)
            if close:
                front(mid, 1, width, .065, alloy, -.21, .06)
                front(mid+(.34 if j == 0 else -.34), .91, .05, .51, edge, -.15, .12)
        if close:
            front(x, 2.68, .22, .12, "ffda97", -.23, .13)
    if close:
        front(1.53, 1.05, .65, 1.34, glass("c4a577"), .04, .05)
        for x in (1.38, 1.68):
            front(x, .64, .18, .16, metal("34736b"), .14, .15)

    front(0, 4.19, 6.84, 3.08, "57413f", .025, .395)
    for j, (x, w) in enumerate([(-2.53, 1.02), (-1.15, 1.64), (.55, 1.64), (2.25, 1.64)]):
        front(x, 4.27, w+.055, 2.87, alloy, .071, .06)
        front(x, 4.33, w-.045, 2.76, room_window("7794a0", x, f, 4.33), .11, .05)
    front(3.18, 4.36, .19, 2.55, "a93132", .84, .87)
    front(0, 7.27, 6.84, 1.2, "987069", .04, .08)
    front(0, 8.47, 6.84, 10.53, rose, .04, .06)

    for i in range(3):
        z = 8.56+i*3.32
        for j, x in enumerate((-2.17, 0, 2.17)):
            front(x, z-.08, 1.16, 2.13, sash, .114, .09)
            front(x, z, .98, 1.94, room_window(
                ("456070", "71838b", "56697b")[(j+i)%3], x, f, z), .153, .05)
            front(x, z+.91, 1, .072, sash, .19, .05)
            if close:
                front(x, z-.156, 1.26, .10, sill, .22, .19)
                front(x, z+2.05, 1.23, .08, "9d5049", .145, .12)
            slab(x, step+.025, z, 1.12, .075, 1.89, edge)
            slab(x, step+.079, z+.08, .95, .06, 1.73,
                 room_window("5c737b", x, step, z+.08))
            if close:
                slab(x, step+.12, z+.93, 1, .06, .08, sash)
        slab(-3.46, -2.47, z, .1, .85, 1.55,
             room_window("526473", -3.46, -2.47, z))

    # Iron landings shift from one pair of windows to the other.
    def rod(a, b, size=.035):
        m.beam(a, b, size, rust, 4)

    levels = [4.26, 8.44, 11.76, 15.08]
    for i, z in enumerate(levels):
        left, right = [(-3.12, -1.96), (-.55, 3), (-3, 1.05), (-.55, 3)][i]
        w = right-left
        front((left+right)/2, z-.12, w, .12, rust, 1.11, 1.09)
        count = round(w/(.175 if close else .55))
        for k in range(count+1):
            x = left+w*k/count
            front(x, z-.02, .044, .98, rust, 1.09, .055)
        for h in ([.19,.82,.97] if close else [.97]):
            front((left+right)/2, z+h-.04, w+.05, .055, rust, 1.10, .08)
        for x in (left, right):
            front(x, z+.93, .05, .055, rust, 1.05, 1.03)
            if close:
                rod((x,f-.08,z-.72),(x,f-1,z-.11), .047)
                front(x, z, .045, .94, rust, .56, .05)
    for i, (a,b) in enumerate([(-2.02,.39), (1.78,-.76), (-.76,1.78)]):
        z, top = levels[i:i+2]
        for y in (f-.26, f-.88):
            rod((a,y,z),(b,y,top),.074)
            rod((a,y,z+.86),(b,y,top+.86))
            for x, h in ((a,z),(b,top)):
                rod((x,y,h),(x,y,h+.87))
        n = 15 if close else 6
        for k in range(n):
            t = (k+.5)/n
            slab(a+(b-a)*t, f-.57, z+(top-z)*t, .20, .65, .055, rust)
    for x in (-3.11,-2.65):
        front(x, 4.26, .055, 3.34, rust, 1.18, .13)
    for j in range(10):
        front(-2.88, 4.52+.32*j, .48, .045, rust, 1.17, .06)

    # Low coping, front roof hatch, vent cluster and service wing.
    for lo, hi, h in [(f, step, 19), (step, end, 7.4)]:
        for x in (-3.33,3.33):
            slab(x, (lo+hi)/2, h, .18, hi-lo, .29, "ac8574")
        slab(0, hi-.09, h, 6.48, .18, .29, "ac8574")
    front(0, 18.75, 6.84, .16, edge, .27, .27)
    front(0, 19, 6.48, .29, rose, .04, .24)
    front(0, 19.29, 6.84, .095, metal("796763"), .32, .58)
    slab(-.6, -13.25, 19, 3.18, 2.47, .44, edge)
    slab(-.6, -13.25, 19.44, 3.34, 2.64, .11, "e4e0d3")
    for x,y,h in [(2.21,-3.1,19), (-1.76,-1.07,19), (1.1,13.3,7.4)]:
        slab(x,y,h,1.18,1.53,.61, metal("8c9292"))
        slab(x,y,h+.61,1.24,1.59,.1,alloy)
        if close:
            m.column(x,y,h+.71,.44,.065,sash,12)
            for j in range(-3,4):
                slab(x,y+j*.11,h+.775,.84-abs(j)*.09,.04,.04,alloy)
    for x in (-2.8,2.7):
        m.column(x,-9,19,.15,.72,edge,8)
        m.column(x,-9,19.72,.21,.09,alloy,8)
