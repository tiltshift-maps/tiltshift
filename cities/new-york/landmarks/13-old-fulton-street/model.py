"""Fulton Ferry row, middle house. Local x follows Old Fulton toward Front."""
from art import brick, glass, metal, room_window, window

F = -15.2108
L, R = (-3.66937, F), (3.86893, F)
A, B = (-3.68653, 17.37387), (3.85412, 12.937)
D = -.6
C, E = (-3.67706, D), (3.86124, D)

PLACE = dict(name="13 Old Fulton Street", group="building",
             at=[-73.99359507, 40.70292892], angle=-36.544643,
             view=[.1, -13.7, 6.9, 21.05, 63, 26], detail=52,
             replace=[[0, 0, 1.2, 1.2]])

iron = metal("353136")
stone = "c8b8a4"
ivory = "f6ecd5"
green = "255453"
bays = (-2.4, .09, 2.58)
levels = ((4.28, 1.99), (7.26, 1.82), (10.18, 1.54))


def shop(m, w):
    # Four openings, with a separate residential door at the right.
    for s in (.135, 2.03, 3.92, 5.81, 7.405):
        w.box(s, 0, .26, .26, 3.25, "b8afa3", .11)
        if m.detail:
            w.box(s, 3.15, .33, .32, .10, stone, .125)
            w.box(s, .02, .32, .30, .18, "938a82", .12)
    w.box(3.77, 3.25, 7.535, .27, .56, "c8bfb1", .115)
    w.box(3.77, 3.81, 7.535, .37, .14, "ded5c4", .16)
    for i, (s, width) in enumerate(((1.08, 1.63), (2.975, 1.63),
                                    (4.865, 1.63), (6.605, 1.33))):
        door = i % 2
        w.box(s, 0, width, .12, 3.24, green, .045)
        tint = window("887055") if i == 2 else glass(("456269","354447","705b49","435564")[i])
        w.panel(s, .59, width-.18, 1.81, tint, .12)
        w.panel(s, 2.50, width-.18, .63, tint, .12)
        if m.detail:
            w.box(s, 2.4, width-.03, .09, .095, "183938", .14)
            w.box(s, .53, width-.04, .095, .06, "42716a", .14)
            w.panel(s, .10, width-.24, .32, "183e3f", .125)
            w.panel(s, .14, width-.32, .24, "386561", .14)
            if door:
                w.box(s+.44, .94, .055, .09, .52, metal("c19d60"), .16)
                if i == 1:
                    w.box(s, .04, .075, .08, 2.34, green, .136)
            else:
                for dx in (-.24, .24):
                    w.box(s+dx, .59, .04, .05, 2.55, green, .115)
                for z in (1.2, 1.81):
                    w.box(s, z, width-.17, .04, .045, green, .133)


def sash(m, w, rear=False):
    for j, (z, h) in enumerate(levels):
        for i, x in enumerate(bays):
            s = 3.86124-x if rear else x-L[0]
            paint = room_window(("476070", "536971", "394f60")[(i+j)%3], *w.pt(s,z))
            w.box(s, z, 1.07, .09, h, ivory, .03)
            w.panel(s, z+.07, .92, h-.14, paint, .09)
            w.box(s, z-.10, 1.21, .20, .10, stone, .072)
            w.box(s, z+h, 1.22, .13, .17, stone, .044)
            w.box(s, z+h/2-.035, .94, .06, .07, ivory, .096)
            if m.detail:
                for dx in (-.155, .155):
                    w.box(s+dx, z+.07, .026, .04, h-.14, ivory, .09)
                for k in (.26, .74):
                    w.box(s, z+h*k, .93, .047, .025, ivory, .098)


def escape(m):
    # Three staggered landings and two diagonal flights on the street wall.
    for i, (x, (sill, _)) in enumerate(zip(bays, levels)):
        z = sill-.16
        m.box(x, F-.52, z-.085, 2.09, 1.1, .085, iron)
        n = 14 if m.detail else 4
        for k in range(n+1):
            m.box(x-1+2*k/n, F-1.04, z, .04, .04, .87, iron)
        m.box(x, F-1.04, z+.87, 2.07, .06, .055, iron)
        for d in (-1, 1):
            a = x+d
            m.box(a, F-.51, z+.87, .055, 1.05, .055, iron)
            if m.detail:
                for k in range(1, 6):
                    m.box(a, F-.17*k, z, .035, .035, .87, iron)
                m.beam((a,F,z-.47), (a,F-.89,z-.07), .037, iron, 4)
        if i:
            dz = sill-levels[i-1][0]
            for y in (F-.85, F-.22):
                m.beam((x-2.12,y,z-dz), (x-.64,y,z-.04), .073, iron, 4)
            for k in range(1, 12):
                m.box(x-2.12+1.48*k/12, F-.535, z-dz+dz*k/12,
                      .17, .66, .055, iron)


def build(m):
    red = brick("ad5842")
    roof = "d2d0c6"
    m.prism([L,R,E,C], 0, 12.83, red, cap=roof)
    m.prism([C,E,B,A], 0, 4.05, brick("92513f"), cap=roof)
    street = m.wall(L,R)
    shop(m, street)
    sash(m, street)
    sash(m, m.wall(E,C), True)
    escape(m)
    for z, out, h, tint in ((12.18,.13,.12,"aa927b"), (12.3,.22,.29,"e2cfb2"),
                            (12.59,.36,.13,ivory), (12.72,.44,.11,stone)):
        street.box(3.77, z, 7.53, out+.04, h, tint, out/2-.02)
    if m.detail:
        for i in range(24):
            street.box(.2+.31*i, 12.49, .12, .12, .10, ivory, .24)
        for z in (6.86,9.77,11.93):
            for x in (-3.38,3.52):
                for dx,dz in ((.11,.075),(-.11,.075),(0,.13)):
                    m.beam((x-dx,F-.025,z-dz),(x+dx,F-.025,z+dz),.025,iron,4)
    # Flashing, service curb and a bank of small units over the back windows.
    for a,b,h in ((C,L,12.83),(R,E,12.83),(E,C,12.83),
                  (A,C,4.05),(E,B,4.05),(B,A,4.05)):
        w = m.wall(a,b)
        w.box(w.length/2,h,w.length-.10,.14,.17,metal("999690"),-.08)
    m.box(.1,-1.85,12.83,6.74,1.65,.13,metal("787979"))
    for x in (-2.64,-1.48,-.32,.84,2):
        m.box(x,-1.82,12.96,.88,1.04,.55,"b9b9b2")
        m.column(x,-1.82,13.51,.32,.045,iron,10 if m.detail else 5)
        m.column(x,-1.82,13.555,.10,.04,metal("a9abab"),8 if m.detail else 4)
    if m.detail:
        for x,y in ((-2.9,5.2),(-2.9,6.3),(2.38,11)):
            m.column(x,y,4.05,.13,.44,metal("787574"),8)
