"""Water Street counting house. Local north is across Water Street."""
from art import brick, glass, metal, room_window

PLACE = dict(name="66 Water Street", at=[-73.99141157, 40.70304526],
             angle=-2.55, group="building", replace=[[0, 0, 3, 3]],
             view=[1, 17, 10, 20.38, 47, 171], frame=390)

W, E, N = -12.39, 14.66, 18.30
MAIN = [(W, -11.19), (4.37, -11.19), (4.37, -21.30), (12.07, -21.30),
        (12.07, -10.06), (E, -10.06), (E, N), (W, N)]
LOW = [(-20.07, -21.43), (-10.46, -21.43), (-10.46, -11.19), (-20.07, -11.19)]
IRON = metal("383b3c")
EDGE = metal("676865")
STONE = "c39b78"
SASH = "292a2c"


def street(m):
    f = m.wall((E, N), (W, N))
    mid = f.length / 2
    # Three groups of four, with extra masonry under the paired anchors.
    for i in range(12):
        s = mid + (i-5.5)*2.19 + (i//4-1)*.28
        for j, z in enumerate((4.72, 8.18, 11.52, 14.82)):
            h = (2.55, 2.24, 2.15, 2.06)[j]
            trim = "dbc5a5" if j == 3 else STONE
            pane = room_window(("506271", "627581", "465968")[(i+j)%3], *f.pt(s, z))
            f.panel(s, z-.06, 1.28, h+.12, SASH)
            f.panel(s, z, 1.09, h, pane, .075)
            f.panel(s, z+h*.5-.05, 1.12, .10, SASH, .12)
            if m.detail:
                for d in (-.18, .18):
                    f.panel(s+d, z, .034, h, IRON, .11)
                for k in (1, 2, 4, 5):
                    f.panel(s, z+h*k/6, 1.10, .035, IRON, .11)
                f.box(s, z+h+.05, 1.45, .18, .19, trim, .06)
                f.box(s, z+h+.24, 1.55, .24, .065, trim, .06)
                if j:
                    f.box(s, z-.16, 1.41, .22, .115, trim, .065)
                for d in (-.70, .70):
                    f.panel(s+d, z+h-.22, .10, .09, IRON, .06)
            else:
                f.panel(s, z+h+.04, 1.52, .25, trim, .065)
                if j:
                    f.panel(s, z-.16, 1.4, .12, trim, .06)
    f.box(mid, 4.53, f.length, .24, .14, STONE, .09)
    f.box(mid, 14.34, f.length, .10, .13, "9a4737", .03)
    for s in (4.64, 9.03, 13.52, 18.02, 22.43):
        for z in (7.59, 10.96, 14.33):
            for d in (-.17, .17):
                for sign in (-1, 1):
                    a, b = s+d-.125, s+d+.125
                    m.quad(f.pt(a,z-.12*sign,.115), f.pt(b,z+.12*sign,.115),
                           f.pt(b,z+.12*sign+.065,.115), f.pt(a,z-.12*sign+.065,.115), IRON)

    # Iron storefront, transoms and raised western access walk.
    f.box(mid, .02, f.length, .19, 4.25, IRON, .06)
    pitch = (f.length-.5)/12
    for i in range(13):
        s = .25 + pitch*i
        f.box(s, .12, .39, .34, 3.68, EDGE, .15)
        if m.detail:
            f.panel(s, .63, .26, 2.85, IRON, .34)
            for z, w in ((.14,.51),(.53,.45),(3.47,.46),(3.65,.57)):
                f.box(s, z, w, .43, .14, IRON, .20)
        if i == 12:
            break
        c = s+pitch/2
        door = i in (2, 7, 11)
        sill = .38 if door else 1.02
        f.panel(c, sill, 1.76, 2.87-sill, room_window("43474a", *f.pt(c,sill)), .18)
        f.panel(c, 3.01, 1.74, .58, glass("534f49"), .18)
        if not door:
            f.box(c, .04, 1.87, .26, .82, brick("743e32"), .10)
            f.box(c, .86, 1.88, .34, .14, "a38d74", .13)
        else:
            f.box(c, .29, 1.87, .42, .10, "958778", .22)
            f.panel(c, .39, .095, 2.49, IRON, .22)
            if i != 11:
                m.box(E-c, N+.55, 3.08, 2.05, 1.11, .18, "592e32" if i==2 else "423b39")
                m.quad(f.pt(c-1.02,3.25,1.1), f.pt(c+1.02,3.25,1.1),
                       f.pt(c+1.02,3.74,.18), f.pt(c-1.02,3.74,.18), "613637" if i==2 else "504644")
                for step in range(2):
                    f.box(c, .01, 1.93, .35, .25-step*.13, "9c9184", .59+step*.35)
                for d in (-1.05,1.05):
                    m.column(*f.pt(c+d,.04,.56), .055, 2.31, IRON, 6)
                    m.column(*f.pt(c+d,2.35,.56), .14, .26, "f5e6c9", 8)
    for z, depth, h, tint in ((3.8,.55,.35,IRON),(4.15,.76,.11,EDGE),(4.26,.61,.09,IRON),
                             (17.43,.30,.49,EDGE),(17.92,.66,.12,IRON),
                             (18.04,.83,.13,EDGE),(18.17,.91,.12,IRON)):
        f.box(mid, z, f.length, depth, h, tint, depth/2-.04)
    for i in range(13):
        s = .21+i*(f.length-.42)/12
        f.box(s, 17.03, .19, .36, .89, IRON, .15)
        f.box(s, 17.63, .26, .58, .29, EDGE, .27)
        if m.detail:
            f.box(s, 17.0, .24, .39, .15, EDGE, .18)
            for k in range(1, 4) if i < 12 else ():
                p = s + k*(f.length-.42)/48
                f.box(p, 17.71, .14, .51, .21, IRON, .24)
                f.box(p, 4.0, .15, .68, .15, EDGE, .30)
    f.box(23.37, 0, 6.85, 1.18, .34, "897f73", .8)
    for z in (.48, 1.24):
        f.box(23.37, z, 6.85, .055, .06, IRON, 1.36)
    for i in range(35 if m.detail else 6):
        f.box(20+i*6.74/(34 if m.detail else 5), .34, .042, .042, .9, IRON, 1.36)


def build(m):
    m.prism(MAIN, -.35, 18.4, brick("af5340"), "bdb8ab")
    m.prism(LOW, -.35, 14.4, brick("935543"), "b7b3a8")
    street(m)
    # Court windows only. Keep the flush lot walls clear.
    for a,b,n,floors in [((-10.46,-11.19),(4.37,-11.19),7,4),
                         (MAIN[1],MAIN[2],4,4), (MAIN[3],MAIN[4],4,4),
                         (LOW[0],LOW[1],4,3), (LOW[1],LOW[2],4,3),
                         ((W,-11.19),LOW[3],3,3), (LOW[3],LOW[0],4,3)]:
        wall = m.wall(a,b)
        for j in range(floors):
            for i in range(n):
                s,z = wall.length*(i+.5)/n, 4.8+j*3.29
                wall.panel(s,z,1.15,2.04,SASH)
                wall.panel(s,z+.07,1,1.89,room_window("535f66", *wall.pt(s,z)),.073)
                if m.detail:
                    wall.panel(s,z+.99,1,.08,IRON,.11)
                    wall.box(s,z-.10,1.29,.19,.12,"b39379",.06)
    for ring,z in ((MAIN,18.4),(LOW,14.4)):
        for wall in m.walls(ring):
            wall.box(wall.length/2,z,wall.length,.16,.20,"948678",-.09)
    for x,y,w,d,h in [(-9.79,.86,5.2,2.88,20.5),(-2.8,3.84,2.88,5.55,20.7)]:
        m.box(x,y,18.4,w,d,h-18.54,brick("92594a"))
        m.box(x,y,h-.14,w,d,.14,"ded9cb")
    for x,y in [(-9.6,9),(-5.7,-7),(2.7,12),(12,9),(9.7,-6)]:
        m.box(x,y,18.4,1.86,1.17,.18,EDGE)
        m.box(x,y,18.58,1.61,.96,.07,glass("687171"))
    for x,y in [(-.25,-6.3),(3.2,-5.8),(10.9,-14.3)]:
        m.box(x,y,18.4,2.20,3,.30,IRON)
        m.box(x,y,18.70,2,2.84,1.25,metal("93948e"))
        for dy in (-.65,.65):
            m.column(x,y+dy,19.95,.57,.09,IRON,10)
            if m.detail:
                m.column(x,y+dy,20.04,.17,.08,EDGE,6)
    m.box(-1.84,-3.92,18.4,.8,5,1.05,"a5a199")
    m.box(.51,-6.74,18.4,4,.71,.97,"9a9286")
