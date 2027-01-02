"""Jardine loft on Mercer. Local -Y faces the street."""
from art import brick, metal, glass, room_window

PLAN = [(-3.8046, -12.703), (3.799, -12.703),
        (3.8042, 12.7029), (-3.7996, 12.7029)]
PLACE = dict(name="121 Mercer Street", at=[-73.99925334, 40.72419176],
             angle=57.321685, group="building", frame=320, view=[0, -12.7, 16, 21.45, 27, -49],
             replace=[[0, 0, 2, 2]])


def build(m):
    iron = metal("ac9c8c")
    lip = metal("d5c6ae")
    shade = metal("706057")
    rail = metal("574d48")
    sash = "8b7c70"
    front = -12.703
    m.prism(PLAN, 0, 24.09, brick("977260"), cap="d1c9ba")

    def face(x, z, w, h, out, depth, paint):
        m.box(x, front-out+depth/2, z, w, depth, h, paint)

    # Recessed glazing in the iron grid. Two pairs of doors under high transoms.
    face(0, 0, 7.57, 23.85, .05, .08, iron)
    levels = [0, 5.7, 10.65, 15.26, 19.65, 24.09]
    for i, (base, ceiling) in enumerate(zip(levels, levels[1:])):
        sill = base + (.36 if i else .12)
        head = ceiling - (.85 if i == 4 else .67)
        h = head-sill
        for j, x in enumerate((-2.26, 0, 2.26)):
            door = not i and j < 2
            face(x, sill, 1.91, h, .10, .07, shade)
            pane = room_window(("53616a", "45535c", "59666a")[(j+i)%3], x, front, sill)
            face(x, sill+.09, 1.72, h-.18, .14, .06, pane)
            bar = 3.4 if not i else sill+h*.54
            face(x, bar, 1.8, .115, .20, .08, sash)
            if door:
                face(x, .12, 1.8, 1.16, .19, .07, shade)
                face(x, .12, .11, 3.28, .22, .10, iron)
                if m.detail:
                    for side in (-1, 1):
                        face(x+side*.46, .32, .64, .74, .21, .04, sash)
                        face(x+side*.13, 1.36, .045, .55, .24, .12, lip)
                        for k in range(3):
                            face(x+side*(.22+k*.19), 1.29, .032, 2.1, .18, .06, rail)
            if m.detail:
                for side in (-1, 1):
                    face(x+side*.89, sill, .085, h, .205, .12, iron)
                face(x, head-.11, 1.83, .12, .22, .14, lip)
                face(x, sill-.05, 1.95, .14, .26, .2, lip)
                face(x, bar+.115, .055, head-bar-.14, .18, .06, sash)
        for x in (-3.51, -1.13, 1.13, 3.51):
            outer = abs(x)>3
            w = .53 if outer else .39
            foot = base+.33
            if outer:
                face(x, base, w, head-base, .26, .24, iron)
                if m.detail:
                    for side in (-1, 1):
                        face(x+side*.154, foot, .058, head-foot-.19, .302, .07, lip)
                    if not i:
                        for k in range(8):
                            face(x, .44+k*.56, .55, .5, .32, .09, iron)
            else:
                m.column(x, front-.16, foot, .195, head-foot, iron,
                         12 if m.detail else 6, upper=.157)
            face(x, base, w+.035, .33, .38, .37, shade)
            face(x, head-.19, w+.04, .23, .39, .38, lip)
            if m.detail:
                face(x, foot, w+.02, .095, .395, .38, lip)
                face(x, head-.32, w, .10, .375, .36, shade)
                for k in (-1, 0, 1):
                    face(x+k*.128, head-.165, .075, .18, .435, .065, iron)
        # Frieze, modillions and projecting drip edge.
        crown = i == 4
        reach = .85 if crown else (.64 if not i else .46)
        face(0, head+.04, 7.56, ceiling-head-.22, .32, .30, iron)
        face(0, ceiling-.18, 7.58, .18, reach, reach-.02, lip)
        if m.detail:
            face(0, head+.04, 7.59, .09, .43, .19, shade)
            face(0, ceiling-.29, 7.57, .11, reach-.055, .20, iron)
            count = 15 if crown else 24
            for k in range(count):
                face((k-(count-1)/2)*7.15/count, head+.13, .145 if crown else .10,
                     ceiling-head-.42, reach-.09, reach-.35, lip)

    # Central escape with staggered vertical ladders and side returns.
    for i, z in enumerate(levels[1:-1]):
        face(0, z, 2.08, .105, 1.24, 1.22, rail)
        face(0, z+1.02, 2.08, .065, 1.24, .078, rail)
        n = 14 if m.detail else 6
        for k in range(n+1):
            face(-1+2*k/n, z+.105, .045, .915, 1.228, .052, rail)
        for x in (-1, 1):
            face(x, z+1.02, .065, .065, 1.162, .91, rail)
            face(x, z+.105, .055, .915, .33, .065, rail)
            if m.detail:
                for k in range(1, 6):
                    face(x, z+.105, .036, .915, .33+k*.14, .04, rail)
        x = .38*(-1)**i
        rise = levels[i+2]-z
        for dx in (-.25, .25):
            face(x+dx, z, .06, rise, 1.28, .09, rail)
        for k in range(1, round(rise/(.3 if m.detail else .59))):
            face(x, z+k*rise/round(rise/(.3 if m.detail else .59)), .45, .046, 1.26, .05, rail)
        if i == 3:
            for dx in (-.25, .25):
                face(x+dx, 24.01, .06, .08, 1.19, .42, rail)

    # Plain rear brick elevation and sash openings.
    for base, ceiling in zip(levels, levels[1:]):
        for x in (-2.24, 0, 2.24):
            h = ceiling-base-1.68
            m.box(x, 12.72, base+.82, 1.55, .09, h, shade)
            m.box(x, 12.78, base+.92, 1.34, .06, h-.2,
                  room_window("52616a", x, 12.7, base+.92))
            if m.detail:
                m.box(x, 12.81, base+.82+h*.5, 1.46, .08, .095, iron)
                m.box(x, 12.76, base+.72, 1.73, .24, .13, lip)

    # Pale membrane with three dark roof lights and a small rear service cluster.
    for side in (-1, 1):
        m.box(side*3.67, 0, 24.09, .22, 25.37, .30, "ae9884")
        m.box(0, side*12.56, 24.09, 7.12, .22, .30, "ae9884")
    for x, y in ((-1.9, -7.85), (.93, -1.68), (.93, 4.26)):
        m.box(x, y, 24.09, 2.27, 2.19, .24, shade)
        m.box(x, y, 24.33, 2.08, 2, .095, glass("51565d"))
        if m.detail:
            for dx in (-.52, 0, .52):
                m.box(x+dx, y, 24.425, .047, 2, .055, iron)
    m.box(-2.42, 10.72, 24.09, 1.68, 2.36, .62, iron)
    for y in (10.18, 11.26):
        m.column(-2.42, y, 24.71, .42, .09, rail, 10)
    for x in (-1.12, -.45):
        m.column(x, 11.67, 24.09, .17, .86, shade, 8)
