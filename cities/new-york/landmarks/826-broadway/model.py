"""Birkmire's 1902 loft at Broadway and East Twelfth Street."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Strand Building", at=[-73.99066946, 40.73322444],
             angle=0, group="building", replace=[[0, 0, 3, 3]],
             view=[-4, 0, 23, 18.8, 38, 65])

# Begin at the north end of the Broadway elevation, walking counterclockwise.
PLAN = [(-23.8144, 15.8088), (-26.3168, 1.807), (15.2483, -21.3984),
        (16.0488, -20.304), (16.4455, -19.7618), (20.9617, 5.5073),
        (22.1534, 12.1748), (14.5761, 13.5293), (13.5149, 7.5912),
        (10.4447, 8.2671), (-23.4028, 15.7182)]
STONE = ashlar("d0b79d")
BUFF = brick("dec8ac")
TRIM = "eed8b9"
SHADE = "997863"
BRONZE = metal("624538")
IRON = metal("453b37")
SASH = "493830"
ROOF = 45.47


def front(m, wall, broadway):
    length = wall.length
    # Allow for the two-light service bay at the east end.
    pitch = (length-1.44)/(2 if broadway else 7.67)
    widths = [pitch]*2 if broadway else [pitch]*7 + [pitch*.67]
    w, p = wall.box, wall.panel
    p(length/2, 0, length, 13.6, STONE, 0)
    for z, h, depth, paint in [
        (5.0, .24, .35, TRIM), (9.02, .3, .39, SHADE), (9.32, .28, .58, TRIM),
        (13.16, .28, .4, SHADE), (13.44, .24, .55, TRIM),
        (32.0, .32, .38, SHADE), (32.32, .32, .62, TRIM),
        (40.05, .26, .49, SHADE), (40.31, .28, .67, TRIM),
        (43.66, .35, .5, BRONZE), (44.01, .65, .64, IRON),
        (44.66, .32, 1.14, BRONZE), (44.98, .19, 1.25, "ab7858"),
        (45.17, .47, 1.34, BRONZE)]:
        w(length/2, z, length, depth+.04, h, paint, depth/2-.02)
        if broadway:
            corner = [PLAN[1], wall.xy(length, depth),
                      (-26.3168-1.11*depth, 1.807-.526*depth),
                      m.wall(PLAN[1], PLAN[2]).xy(0, depth)]
            m.prism(corner, z, z+h, paint, bottom=True)
    if m.detail:
        count = round(length/.78)
        for j in range(count):
            w((j+.5)*length/count, 44.08, .28, .44, .58, "90664f", .84)
        for j in range(1, 22):
            p(length/2, j*.61, length, .055, SHADE, .08)

    start = .72
    for i, span in enumerate(widths):
        s = start+span/2
        lights = 2 if not broadway and i == 7 else 3
        opening = span-1.34
        # Show windows on Broadway, screened shopfronts along Twelfth.
        p(s, .25, opening, 4.55, glass("384343") if broadway else "685043", .12)
        if m.detail:
            for j in range(1, 4):
                p(start+.67+j*opening/4, .26, .10, 3.2, IRON, .18)
            p(s, 2.67, opening, .12, IRON, .19)
            w(s, 0, opening, .25, .34, BRONZE, .15)
        for floor, sill in enumerate([5.6, 9.94, 14.16, 17.84, 21.52, 25.2,
                                       28.88, 33.06, 36.77, 41.02], 2):
            height = 3.04 if floor == 2 else 2.39 if floor == 11 else 2.66
            step = opening/lights
            pane = step-(.51 if floor < 4 else .47)
            for j in range(lights):
                x = s+step*(j-(lights-1)/2)
                tint = room_window("53616a" if (i+floor+j)%3 else "687681", *wall.pt(x, sill))
                if not broadway and i == 7 and floor < 5:
                    tint = IRON
                if m.detail:
                    p(x, sill-.08, pane+.15, height+.18, SASH, .115)
                    p(x, sill+height*.5, pane, .085, SASH, .24)
                    if floor < 4:
                        p(x, sill+height*.73, pane, .075, SASH, .24)
                p(x, sill, pane, height, tint, .18)
            if m.detail:
                w(s, sill-.21, opening+.16, .31, .13, SHADE, .14)
                p(s, sill+height+.12, opening+.09, .12, TRIM, .125)
                if 4 <= floor <= 7 or floor == 9:
                    z = sill+height+.34
                    p(s, z-.13, opening, .26, "c3a689", .07)
                    w(s, z-.18, .39, .24, .36, SHADE, .17)
                    p(s, z-.1, .23, .20, TRIM, .32)
                    if floor == 9:
                        for sign in (-1, 1):
                            p(s+sign*.83, z-.06, 1.1, .13, SHADE, .16)
        start += span

    for s in [.72+sum(widths[:j]) for j in range(len(widths)+1)]:
        w(s, 13.68, 1.27, .18, 18.32, BUFF, .09)
        w(s, 32.64, 1.17, .28, 7.41, STONE, .14)
        if m.detail:
            for z in (8.65, 31.51, 39.58):
                w(s, z, 1.43, .43, .34, TRIM, .21)
                for sign in (-1, 1):
                    w(s+sign*.44, z-.37, .24, .34, .39, STONE, .19)
            for j in range(-2, 3):
                p(s+j*.19, 32.91, .06, 6.23, SHADE, .32)
            p(s, 40.89, 1, 2.51, SHADE, .11)
            p(s, 41, .82, 2.29, TRIM, .17)
            p(s, 42.27, .47, .54, SHADE, .23)

    if broadway:
        # Office entrance left of the store canopy, brass doors and transom.
        p(2.46, 0, 2.46, 4.5, STONE, .26)
        p(2.46, .04, 2.05, 3.08, glass("403732"), .33)
        for x in (1.18, 3.74):
            w(x, 0, .48, .52, 4.41, TRIM, .24)
            w(x, 0, .61, .68, .78, STONE, .33)
        w(2.46, 4.38, 3.5, .8, .37, TRIM, .38)
        p(2.46, .04, .09, 2.4, "bc925c", .4)
        p(2.46, 2.4, 2.05, .11, "bc925c", .4)
        p(10.6, 0, 2.27, 2.83, glass("263034"), .28)
        p(10.6, 0, .1, 2.83, BRONZE, .35)


def canopy(m):
    # The two sloping canvas runs share a mitred hip at the obtuse corner.
    def edge(d):
        return [m.wall(PLAN[0], PLAN[1]).xy(4.18, d),
                (-26.3168-1.11*d, 1.807-.526*d),
                m.wall(PLAN[1], PLAN[2]).xy(47.18, d)]
    a, b = edge(.06), edge(1.89)
    for j in (0, 1):
        m.quad((*a[j], 4.94), (*b[j], 4.23), (*b[j+1], 4.23), (*a[j+1], 4.94), "df3439")
        lip = m.wall(b[j], b[j+1])
        lip.panel(lip.length/2, 3.42, lip.length, .81, "b71e2d", 0)
        m.quad((*a[j], 3.42), (*a[j+1], 3.42), (*b[j+1], 3.42), (*b[j], 3.42), "792530")
    for j in (0, 2):
        m.quad((*a[j], 3.42), (*b[j], 3.42), (*b[j], 4.23), (*a[j], 4.94), "be2630")


def rooftop(m):
    zinc = metal("85817a")
    for ring, z in [
        ([(-2.69, 5.58), (-6.88, 7.95), (-11.38, -.11), (-7.13, -2.49)], 48.5),
        ([(17.5, -.05), (13.93, 1.76), (11.93, -2.3), (15.43, -4.11)], 47.9)]:
        m.prism(ring, ROOF, z, "aca092", "ccc5b9")
        for wall in m.walls(ring):
            wall.box(wall.length/2, z-.1, wall.length, .19, .24, zinc)
    for wall in m.walls(PLAN)[2:]:
        wall.box(wall.length/2, ROOF, wall.length, .24, .54, "b4a696", -.13)
    # Water tank carried on twin rails parallel to Twelfth.
    for y in (-1.65, 1.65):
        m.box(5.8+.49*y, -6+.873*y, 46.69, 8, .31, .3, IRON, -.51)
        for dx in (-2.8, 2.8):
            m.box(5.8+.49*y+.873*dx, -6+.873*y-.49*dx, ROOF,
                  .34, .31, 1.22, IRON, -.51, top=False, bottom=False)
    m.column(5.8, -6, 46.99, 1.91, 4.54, "966e51", 16)
    m.column(5.8, -6, 51.53, 2.04, .94, "835d46", 16, upper=.11)
    if m.detail:
        for z in (47.22, 48.15, 49.08, 50.01, 51.22):
            m.column(5.8, -6, z, 1.96, .09, IRON, 16, cap=False)
    for x, y, count, angle in [(-14, 11.8, 8, -.217), (18, 8.5, 5, 1.394),
                                (16.6, -10, 6, 1.394)]:
        m.box(x, y, ROOF, count*1.03, 2.33, .67, zinc, angle, top=glass("596468"))
        if m.detail:
            from math import cos, sin
            for j in range(count+1):
                d = (j-count/2)*1.03
                m.box(x+d*cos(angle), y+d*sin(angle), 46.14, .095, 2.35, .11, zinc, angle)
    for x, y in [(16.9, 3.64), (1, -4.22), (2.4, -1.65), (9.64, -3.85)]:
        m.box(x, y, ROOF, 1.83, 2.55, 1.34, zinc, -.51, top="dbd6c6")
        m.column(x, y, 46.81, .68, .11, IRON, 10)
    # Low run behind the east end of the Twelfth Street cornice.
    south = m.wall(PLAN[1], PLAN[2])
    for offset in (-1.32, -1.91):
        south.box(40.4, 45.88, 10.3, .18, .19, zinc, offset)
    for s in (35.6, 40.4, 45.2):
        south.box(s, ROOF, .21, 1.18, .41, IRON, -1.61)
    east = m.wall(PLAN[4], PLAN[6])
    for s in (14, 14.66, 16.22):
        east.box(s, 5, .42, .52, 41.45, zinc, .26)
        east.box(s, 46.45, .43, 2.4, .44, zinc, -.68)


def build(m):
    m.cap(PLAN, ROOF, "d4cfc4")
    for wall in m.walls(PLAN)[2:]:
        wall.panel(wall.length/2, 0, wall.length, ROOF, brick("b7a798"), 0)
    for j in (0, 1):
        wall = m.wall(PLAN[j], PLAN[j+1])
        wall.panel(wall.length/2, 13.6, wall.length, ROOF-13.6, BUFF, 0)
        front(m, wall, j == 0)
    canopy(m)
    rooftop(m)
