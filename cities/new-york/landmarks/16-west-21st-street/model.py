"""16W21. Positive local Y faces 21st Street."""
from art import glass, metal, room_window

PLACE = dict(name="16 West 21st Street", at=[-73.99175839, 40.74059111],
             group="building", angle=-28.91, replace=[[0, 0, 2, 2]],
             view=[.1, 9.5, 29, 20.15, 21, 206])

white = "f3f6f4"
opal = "dfe9e9"
bronze = metal("c4ac8a")
silver = metal("b6c2c6")
shadow = "39454c"
roof = "797975"


def build(m):
    def box(x, y, z, w, d, h, paint, **kw):
        assert min(w, d, h) > 0
        m.box(x, y, z, w, d, h, paint, **kw)

    # Registered CityGML breaks. Interpolate surveyed edges at each step.
    def west(y):
        return -3.679 + .006*(y+8.722)/17.489

    def east(y):
        return 3.679 + .007*(y+8.725)/17.404

    def edge(y):
        return 3.874 + .009*(y+15.297)/25.432

    def tier(back, front, base, top, cap):
        l, r = back
        a, b = front
        m.prism([(west(l), l), (east(r), r), (east(b), b), (west(a), a)],
                base, top, "b2aaa1", cap=cap)
        # Close the narrow eastern seam up to the adjacent footprint.
        m.prism([(east(r), r), (edge(r), r), (edge(b), b), (east(b), b)],
                base, top, "b2aaa1", cap=cap)

    tier((-8.722, -8.725), (8.767, 8.679), 0, 38.9, "988e81")
    tier((-5.89,)*2, (8.767, 8.679), 38.9, 45.5, roof)
    tier((5.53,)*2, (8.767, 8.679), 45.5, 45.7, "938d82")
    tier((-1.8,)*2, (5.53,)*2, 45.5, 48.3, roof)
    box(1.91, 1.12, 48.3, 3.55, 3.24, 3.1, "858681", top="b6b8b1")

    # Street screen. The two full-height piers at the lobby cross the first band.
    box(.1, 9.04, 0, 7.5, .8, 45.6, shadow)
    for x in (-3.438, 3.638):
        box(x, 9.416, 0, .46, 1.427, 45.67, white)
    levels = [0] + [3.84 + i*3.5 for i in range(12)] + [45.1]
    for i, (z, top) in enumerate(zip(levels, levels[1:])):
        crown = i == 12
        count = 5 if crown else 3
        step = 6.5/count
        band = .64 if i < 4 else .51
        h = top-z-band
        radius = .162 if crown else .238
        for j in range(count+1):
            x = .1 + (j-count/2)*step
            m.column(x, 9.81, z, radius, top-z if i == 0 else h,
                     white, 14 if m.detail else 7, cap=False)
            if not i and m.detail:
                m.column(x, 9.81, 0, radius+.018, .135, silver)
        for j in range(count):
            x = .1 + (j-(count-1)/2)*step
            w = step-2*radius+.04
            assert w > .3 and h > 1
            pane = room_window(("52707f", "627987", "425d70")[(i*2+j)%3], x, 9.5, z)
            if not i:
                pane = glass("889fa4" if j == 0 else "334954")
                box(x, 9.76, h, step-.36, .64, band, opal)
            box(x, 9.476, z+.05, step-.05, .1, h-.07, pane)
            if m.detail or not i:
                for sign in (-1, 1):
                    box(x+sign*w/2, 9.56, z, .065, .28, h, silver)
                if not crown:
                    box(x, 9.56, z+h*(.78 if i < 2 else .5), w-.065, .12, .077, silver)
                box(x, 9.57, z, w-.065, .17, .074, silver)
                if i == 0 and j == 1:
                    for dx in (-.56, .56):
                        box(x+dx, 9.595, .08, .09, .15, 2.42, silver)
                    box(x-.42, 9.71, 1, .047, .18, .69, bronze)
                    box(x-.718, 9.62, 1.15, .18, .14, .46, metal("848889"))
                if i == 0 and j == 0:
                    box(x, 9.55, 2.57, w-.12, .1, .59, shadow)
                    for k in range(6):
                        box(x, 9.62, 2.6+k*.095, w-.13, .085, .038, silver)
                    box(x+.53, 9.56, .08, .08, .17, 2.4, silver)
                    box(x+.69, 9.558, .09, .22, .12, 1.1, silver)
        if i:
            span = 7.55 if i in (1, 2, 11, 12) else 6.72
            box(.1, 9.785, z+h, span, .75, band, opal)
            if m.detail:
                box(.1, 10.16, top-.067, span+.015, .117, .063, bronze)
                for dx in (-step/2, step/2):
                    box(.1+dx, 10.16, z+h+.02, .023, .045, band-.1, "aebbbb")
    for k in range(3):
        box(.1, 9.48, 45.1+k*.2, 7.55, 1.48+.15*k, .2,
            white if k != 1 else silver)

    # Rear openings, terrace doors and the recessed top floor.
    def lights(y, z, h, sign):
        for j, x in enumerate((-2.1, .1, 2.3)):
            box(x, y, z, 1.84, .14, h, room_window("506571", x, y, z))
            if m.detail:
                box(x, y+sign*.08, z, .07, .08, h, shadow)
                box(x, y+sign*.085, z+h*.7, 1.82, .08, .06, silver)
                box(x, y+sign*.06, z-.09, 1.96, .26, .09, silver)

    for i, z in enumerate(levels[:-2]):
        lights(-8.75 if i < 11 else -5.92, z+.44, 2.52, -1)
    lights(-5.92, 42.53, 2.42, -1)
    lights(5.56, 45.81, 2.23, 1)
    lights(-1.83, 45.62, 2.18, -1)
    for y, z in ((-8.57, 38.9), (8.48, 45.7), (-5.74, 45.5)):
        box(.1, y, z+.96, 7.32, .085, .08, silver)
        for k in range(9):
            box(.1+(k-4)*.9, y, z, .06, .06, .96, shadow)
        if m.detail:
            box(.1, y, z+.13, 7.3, .07, .05, silver)

    # Rooftop service groups with individual fan covers and louvres.
    for x, y, z in ((-2.51, 2.6, 48.3), (-1.17, 2.6, 48.3),
                    (-2.51, .14, 48.3), (2.6, -3.42, 45.5)):
        box(x, y, z, 1.18, 2.02, .22, shadow)
        box(x, y, z+.22, 1.1, 1.93, .84, silver)
        for dy in (-.46, .46):
            m.column(x, y+dy, z+1.06, .38, .1, shadow, 12 if m.detail else 6)
            if m.detail:
                m.column(x, y+dy, z+1.16, .11, .05, silver, 8)
        if m.detail:
            for k in range(5):
                box(x, y+.97, z+.33+k*.13, .96, .05, .062, shadow)
    box(1.15, 2.77, 48.38, 1.16, .14, 2.17, shadow)
    box(2.82, 2.76, 49.5, 1.17, .15, .93, shadow)
    if m.detail:
        for k in range(7):
            box(2.82, 2.83, 49.56+k*.12, 1.15, .08, .057, silver)
