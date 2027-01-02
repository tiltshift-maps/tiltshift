"""West 23rd, looking down the lot with west on the right."""
from art import glass, metal, room_window, window

PLACE = dict(name="326 West 23rd Street", at=[-73.99962239, 40.74552333],
             angle=151.69, group="building", replace=[[0, 0, 4, 12]],
             view=[0, -9.9, 8.95, 21.22, 49, -160], frame=320)

F = -9.95
iron = metal("353239")
lead = metal("434958")
edge = metal("262634")
stone = "e7d6bf"


def build(m):
    def block(x, y, z, w, d, h, color):
        assert min(w, d, h) > 0
        m.box(x, y, z, w, d, h, color)

    def front(x, z, w, h, paint, depth=.07, start=0):
        block(x, F-start-depth/2, z, w, depth, h, paint)

    # Segmental heads, with a solid curved soffit on the dormer caps.
    def bow(x, z, width, rise, thickness, depth, out, paint):
        n = 8 if m.detail else 4
        ys = F-out-depth, F-out
        def section(i):
            t = 2*i/n-1
            u, v = x+t*width/2, z+rise*(1-t*t)
            return [(u, y, v+h) for y, h in
                    [(ys[0], 0), (ys[1], 0), (ys[1], thickness), (ys[0], thickness)]]
        a = section(0)
        m.quad(*a[::-1], paint)
        for i in range(1, n+1):
            b = section(i)
            for j in range(4):
                m.quad(a[j-1], a[j], b[j], b[j-1], paint)
            a = b
        m.quad(*a, paint)

    def sash(x, z, w, h, out=0):
        assert w > .16 and h > .25
        occupied = (x, z) in {(0, 7.37), (-1.45, 14.11)}
        pane = (window if occupied else glass)("50616a")
        front(x, z, w, h, iron, .052, out)
        front(x, z+.075, w-.145, h-.125, pane, .032, out+.052)
        bow(x, z+h-.055, w, .095, .085, .11, out, iron)
        front(x, z-.10, w+.15, .10, iron, .18, out)
        front(x, z+h*.49, w-.10, .055, iron, .04, out+.084)
        if m.detail:
            for sign in (-1, 1):
                front(x+sign*(w/2-.032), z, .064, h-.055, edge, .05, out+.052)
            front(x, z-.035, w+.21, .045, lead, .06, out+.18)

    block(.0005, -.0005, 0, 6.645, 19.899, 13.78, stone)
    lower = [(-3.322, F), (3.323, F), (3.323, 9.949), (-3.322, 9.949)]
    upper = [(-3.322, -8.65), (3.323, -8.65)] + lower[2:]
    m.prism(lower, 13.78, 16.67, lead, roof=upper, cap="acaeae")
    for z, h, proj, paint in [(13.53,.12,.13,iron), (13.65,.13,.24,edge),
                              (13.78,.07,.31,lead)]:
        front(0, z, 6.64, h, paint, proj)
    for x in (-1.45, 1.45):
        block(x, -9.28, 13.85, 1.52, 1.58, 2.36, edge)
        sash(x, 14.11, 1.17, 1.82, .12)
        bow(x, 16.18, 1.96, .18, .16, 1.63, -1.24, iron)
        if m.detail:
            bow(x, 16.34, 2.04, .18, .065, 1.7, -1.25, lead)
            for side in (-1, 1):
                front(x+side*.684, 13.85, .13, 2.32, lead, .135, .12)
                front(x+side*.684, 16.06, .21, .12, iron, .19, .12)
    for x in (0, 2.74):
        front(x, 13.85, .61, .29, iron, .32, -.25)
        front(x, 14.14, .69, .065, lead, .40, -.28)

    for row, (z, h) in enumerate(((3.35,2.61), (7.37,2.03), (10.93,1.72))):
        for x in (-2.18, 0, 2.18):
            sash(x, z, 1.05 if not row else .98, h)
            if x and (row or x > 0):
                front(x, z-.63, .73, .48, edge)
                if m.detail:
                    for i in range(5):
                        front(x, z-.58+i*.086, .65, .036, lead, .045, .07)

    # Separate shop display, shop door and apartment entrance.
    for x, w, z, h in [(-2.07,1.72,.43,1.88), (0,1.09,.06,2.25), (2.15,1.48,.06,2.26)]:
        front(x, z, w, h, iron, .06)
        front(x, z+.07, w-.14, h-.14, "513b34", .036, .06)
        front(x, z+(.13 if x < 0 else .76), w-.27, h-(.27 if x < 0 else .91),
              glass("374c56"), .04, .096)
        if m.detail:
            if x:
                front(x, z+.08, .045, h-.16, iron, .05, .136)
            if x >= 0:
                front(x-.29, .22, .35, .47, "392d2b", .035, .096)
                front(x+.27, .22, .35, .47, "392d2b", .035, .096)
                front(x-.38, .89, .045, .32, "bf9863", .055, .136)
    for x, w in [(-2.07,1.88), (0,1.37)]:
        front(x, 2.39, w, .61, iron, .45)
        front(x, 2.44, w-.09, .51, "883e50", .05, .45)
        if m.detail:
            front(x, 2.37, w+.05, .055, "cfb69b", .12, .43)
            front(x, 3, w+.08, .046, lead, .53)
    front(-.87, 1.47, .29, .42, metal("977759"))
    front(2.15, 2.44, .38, .15, iron)
    if m.detail:
        for x in (-3.21, 3.21):
            front(x, .04, .072, 13.49, lead, .085)
        for x in (0, 2.15):
            front(x, 0, 1.56, .06, "978b7e", .34)

    # Yard-facing paired sashes and an iron escape.
    for z in (1, 4.23, 7.53, 10.84, 14.15):
        for x in (-1.54, 1.54):
            block(x, 9.989, z, 1.84, .08, 1.81, iron)
            block(x, 10.049, z+.08, 1.68, .04, 1.65, room_window("566971", x, 9.95, z))
            block(x, 10.089, z+.06, .075, .04, 1.7, iron)
            if m.detail:
                block(x, 10.129, z+.92, 1.76, .04, .06, iron)
                block(x, 10.029, z-.09, 1.99, .16, .09, "aba093")
        if z > 1:
            block(0, 10.56, z-.4, 4.94, 1.24, .11, lead)
            count = 22 if m.detail else 6
            for i in range(count+1):
                block(-2.42+4.84*i/count, 11.12, z-.29, .05, .05, .87, iron)
            block(0, 11.12, z+.58, 4.91, .08, .07, iron)
            for s in (-1, 1):
                block(2.42*s, 10.515, z+.58, .08, 1.13, .07, iron)
            if z == 14.15:
                continue
            for y in (10.36, 10.9):
                m.beam((-1.48,y,z-.39), (1.48,y,z+2.93), .05, iron)
            if m.detail:
                for i in range(1, 15):
                    block(-1.48+2.96*i/15, 10.63, z-.39+3.32*i/15, .24, .57, .046, iron)

    for x in (-3.22, 3.22):
        block(x, .66, 16.67, .18, 18.55, .20, "827e77")
    block(0, 9.84, 16.67, 6.25, .18, .20, "827e77")
    for x,y,w,d,h in [(-1.38,-6.71,2.52,3.25,.21), (-1.46,7.54,2.51,2.38,.94)]:
        block(x, y, 16.67, w, d, h, "777774")
        block(x, y, 16.67+h, w+.12, d+.12, .1, lead)
        if m.detail:
            for i in (-1,0,1):
                block(x+i*.76, y, 16.77+h, .68, d-.2, .045, "555f66")
    for x,y in [(2.59,-4), (2.59,1.83), (-.34,.44)]:
        m.column(x,y,16.67,.2,.51,lead,8)
        m.column(x,y,17.18,.28,.09,iron,8)
