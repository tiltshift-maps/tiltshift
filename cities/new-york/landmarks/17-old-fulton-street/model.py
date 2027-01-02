"""Commercial Row, Old Fulton Street. Local stationing starts at the No. 15 jamb."""
from art import brick, glass, metal, room_window

PLAN = [(-9.54053, -6.49257), (-3.20170, -11.19068),
        (8.33575, 4.39299), (4.76021, 12.82353)]
PLACE = dict(name="17 Old Fulton Street", at=[-73.99348607, 40.70281912],
             group="building", angle=0, frame=320, view=[-5.8, -8, 6.6, 21.20, 63, 34],
             detail=52, replace=[[0, 0, 2, 2]], buildingCut=[PLAN])

iron = metal("352f32")
edge = metal("594945")
chalk = "efdfc9"


def build(m):
    f = m.wall(*PLAN[:2])
    m.prism(PLAN, 0, 12.5, brick("ad5141"), cap=False)
    inner = [(-9.26, -6.45), (-3.24, -10.91), (8.11, 4.42), (4.71, 12.42)]
    m.cap(inner, 12.28, "d9d8cf")
    m.sides(inner[::-1], 12.28, inner[::-1], 12.5, "968579")
    for i in range(4):
        j = (i+1) % 4
        m.quad((*PLAN[i], 12.5), (*PLAN[j], 12.5),
               (*inner[j], 12.5), (*inner[i], 12.5), "b49d89")

    # Dark layered cornice with regularly spaced blocks and end corbels.
    f.box(3.94, 11.93, 7.83, .24, .38, iron, .10)
    f.box(3.94, 12.31, 7.87, .51, .19, edge, .255)
    if m.detail:
        f.box(3.94, 11.86, 7.81, .29, .07, edge, .145)
        for i in range(23):
            f.box(.31+i*.33, 12.11, .135, .15, .20, edge, .295)
        for x in (.19, 2.73, 5.27, 7.69):
            f.box(x, 11.77, .19, .21, .34, iron, .32)

    for floor, sill in enumerate((3.89, 6.85, 9.76)):
        for k, x in enumerate((1.22, 3.91, 6.60)):
            h = (2.22, 1.91, 1.62)[floor]
            w = 1.02 if floor else 1.12
            pane = room_window(("455460", "35424b", "59656a")[k], *f.pt(x, sill))
            f.box(x, sill-.06, w+.19, .10, h+.12, iron, .045)
            f.panel(x, sill, w, h, pane, .105)
            f.box(x, sill+h+.06, w+.41, .20, .17, chalk, .09)
            f.box(x, sill-.16, w+.34, .26, .10, "d6c5ae", .12)
            if m.detail:
                f.box(x, sill+h*.49, w+.04, .052, .058, edge, .117)
                for dx in (-w/2, w/2):
                    f.box(x+dx, sill, .038, .048, h, "aa9784", .11)

    # Shop glazing, two entrance leaves and separate upstairs entrance.
    f.box(3.94, 0, 7.74, .15, 3.35, iron, .065)
    for x, w, z in ((1.44, 2.22, .51), (3.67, 1.88, .51),
                    (5.25, .87, .34), (6.22, .87, .34), (7.29, .85, .68)):
        f.panel(x, z, w, 2.48-z, glass("32474c"), .16)
        if m.detail:
            f.box(x, 2.51, w+.04, .08, .06, edge, .17)
            if w > 1:
                for dx in (-w/6, w/6):
                    f.box(x+dx, z, .053, .08, 1.97, iron, .17)
                for y in (1.05, 1.74):
                    f.box(x, y, w, .055, .055, iron, .218)
                f.box(x, .11, w, .07, .29, edge, .165)
            else:
                f.box(x+.31, .92, .052, .15, .35, "ae9676", .19)
    for x in (.22, 2.64, 4.71, 6.76, 7.8):
        f.box(x, 0, .13, .16, 3.21, edge, .204)
    f.box(3.49, 2.73, 6.58, .25, .53, "251f23", .17)
    red = "c32933"
    f.box(3.49, 2.36, 6.58, .07, .26, red, 1.66)
    canopy = [(.2, 2.60, 1.67), (6.78, 2.60, 1.67),
              (6.78, 2.88, .24), (.2, 2.88, .24)]
    low = [f.pt(*v) for v in canopy]
    high = [f.pt(x, z+.047, d) for x, z, d in canopy]
    m.quad(*high, red)
    m.quad(*reversed(low), red)
    for i in (1, 3):
        j = (i+1) % 4
        m.quad(low[i], low[j], high[j], high[i], red)
    f.box(3.49, 2.62, 6.58, .085, .055, chalk, 1.66)
    escape(m, f)
    roof(m, f)


def escape(m, f):
    def rod(x, z, d, u, v, e, radius=.021):
        m.wire(f.pt(x, z, d), f.pt(u, v, e), radius, iron)

    for level in range(3):
        z = 3.40+level*2.96
        f.box(2.73, z, 5.14, 1.06, .105, iron, .52)
        f.box(2.73, z+1.02, 5.14, .063, .065, iron, 1.02)
        count = 30 if m.detail else 10
        for i in range(count+1):
            x = .19+5.08*i/count
            rod(x, z+.09, 1.02, x, z+1.05, 1.02)
        for x in (.19, 5.27):
            rod(x, z+1.05, 0, x, z+1.05, 1.02, .032)
            if m.detail:
                for i in range(1, 6):
                    rod(x, z+.10, i*.17, x, z+1.05, i*.17)
                rod(x, z-.48, 0, x, z, .88, .04)
        if level < 2:
            for d in (.29, .95):
                m.beam(f.pt(4.37, z+.1, d), f.pt(1.62, z+2.97, d), .064, iron, 4)
                rod(4.37, z+.97, d, 1.62, z+3.84, d, .032)
                for t in (0, .5, 1):
                    x, h = 4.37-2.75*t, z+.1+2.87*t
                    rod(x, h, d, x, h+.87, d)
            if m.detail:
                for step in range(1, 13):
                    t = step/13
                    f.box(4.37-2.75*t, z+.1+2.87*t, .235, .69, .046, edge, .62)


def roof(m, f):
    # Low curbs on the light membrane, services gathered near the skew end.
    for x, y, w, d in ((3.4, 5, .85, 1.18), (2.21, 10, 1.93, 2.03),
                       (4.75, 10.85, 1.37, 1.64)):
        f.box(x, 12.27, w, d, .21, "877f73", -y)
        f.box(x, 12.48, w-.14, d-.14, .07, glass("586664"), -y)
        if m.detail and w > 1:
            f.box(x, 12.55, .061, d-.13, .055, "baafa2", -y)
    for x, y, w, d, h in ((1.82, 16, 2.38, 1.48, .87), (5.86, 15.75, 1.08, 1.53, .65),
                           (2.18, 19.7, 1.51, 2.04, 1.19), (4.61, 17, 1.1, 1.16, .55)):
        f.box(x, 12.26, w, d, h, "ada99c", -y)
        f.box(x, 12.26+h, w+.11, d+.11, .09, "ded9cb", -y)
        m.column(*f.xy(x, -y), 12.35+h, .34, .074, iron, 10 if m.detail else 6)
        if m.detail:
            for k in range(3):
                f.panel(x, 12.43+k*.11, w*.67, .049, iron, -y+d/2+.012)
    f.box(3.5, 12.27, 2.1, .46, .35, metal("938f87"), -15.98)
    for x, y in ((.46, 7.6), (7.24, 13.1), (6.95, 18.44)):
        m.column(*f.xy(x, -y), 12.27, .16, .72, edge, 8)
