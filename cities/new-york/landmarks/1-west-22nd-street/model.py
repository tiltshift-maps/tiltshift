"""Schickel & Ditmars's little iron front. Local +y runs towards 23rd."""
from art import glass, metal, room_window
from math import pi, sin, cos

PLACE = dict(name="1 West 22nd Street", group="building",
             at=[-73.99042239, 40.74130889], angle=-29,
             view=[0, -17.45, 8.0, 21.55, 24, 12], frame=320,
             replace=[[0, 0, 1, 1]])

F = -17.708
cream = "e5d8bb"
iron = metal("f4e7ca")
shadow = "a2947f"
sash = "b9a989"
rail = metal("d6c6a6")
roof = "716f6c"


def build(m):
    # Consolidate collinear survey vertices. The rear meets the back of No. 12.
    m.prism([(-3.137, F), (3.135, F), (3.137, 17.706), (-3.136, 17.706)],
            0, 12.4, "cfc6b7", cap=roof)
    m.box(0, 12.653, 12.4, 6.27, 10.106, 1.6, "afa193", top="87817a")
    # Low flashing over joints to Fifth Avenue returns. Leave the court open.
    for y0, y1, edge, h in [(F, -11.013, 3.664, 5.15),
                            (-11.013, 1.748, 3.66, 8.1),
                            (13.19, 17.705, 3.684, 6.5)]:
        m.prism([(3.135, y0), (edge, y0), (edge, y1), (3.135, y1)],
                0, h, "cfc6b7", cap=roof)
    for x in (-3.03, 3.03):
        m.box(x, -5.05, 12.4, .19, 25.3, .45, "b3aaa0", top="dfd5c3")
    m.box(0, -16.92, 12.4, 6, 1.56, .64, cream)
    m.box(0, -17.57, 13.04, 6.16, .29, .44, cream)
    m.box(0, -17.61, 13.48, 6.25, .43, .14, iron)
    for y, x, w, d, z in [(-10, -.65, 1.5, 2.8, 12.4),
                           (4, .42, 2, 3.7, 12.4), (12, -.7, 1.4, 2.6, 14)]:
        m.box(x, y, z, w, d, .20, "544f4c")
        m.box(x, y, z+.20, w-.18, d-.2, .08, glass("829297"))
        if m.detail:
            for i in (-1, 0, 1):
                m.box(x, y+i*d/4, z+.28, w-.14, .07, .04, "c5bdae")
            m.box(x, y, z+.28, .06, d-.12, .05, "d4cdbd")
    for y in (-2, -.62):
        m.box(-1.93, y, 12.4, 1.05, 1.14, .57, "bcb6a9")
        if m.detail:
            m.column(-1.93, y, 12.97, .39, .06, "48494a", 12)
            m.column(-1.93, y, 13.03, .12, .045, "b2aa9c", 8)

    # Depths measured outward from the backing wall.
    def front(x, z, w, h, out, color, back=-.015):
        assert w > 0 and h > 0 and out > back
        m.box(x, F-(out+back)/2, z, w, out-back, h, color)

    front(0, 0, 6.25, 13.4, .035, cream)
    for z, h, out, paint in [(4.48,.16,.24,sash),(4.64,.11,.33,iron),
                             (8.46,.13,.2,sash),(8.59,.12,.27,iron),
                             (12.05,.19,.24,sash),(12.24,.13,.38,cream),
                             (12.37,.10,.47,iron),(13.35,.13,.29,iron)]:
        front(0, z, 6.24, h, out, paint)
    for x in (-2.91, -1.22, 1.22, 2.91):
        front(x, 0, .26, 4.48, .17, cream)
        front(x, 0, .36, .60, .23, sash)
        front(x, 4.75, .205, 7.49, .21, cream)
        for z in (4.76, 5.48, 8.73, 9.37, 11.82):
            front(x, z, .285, .14, .27, iron)
        if m.detail:
            for z in (4.1, 7.56, 11.06):
                front(x, z, .22, .33, .255, sash)
                front(x, z+.32, .32, .095, .31, iron)
                for dx in (-.065,.065):
                    front(x+dx, z-.075, .05, .32, .29, iron)
            front(x, 5.63, .11, 2.82, .238, iron)
            front(x, 9.53, .11, 2.28, .238, iron)
    for i, x in enumerate((-2.06, 0, 2.06)):
        w = 1.37 if x else 2.15
        for z, top in ((.4, 3.88), (5.9, 8.2), (10., 11.77)):
            sill = z if z < 1 else z-.24 if z < 9 else z-.46
            # A divided light and its transom belong to a single room.
            paint = room_window(("49606a","344652","3d515e")[i], round(x), F, z)
            front(x, sill-.08, w+.12, top-sill+.16, .079, shadow)
            front(x, sill, w, top-sill, .096, paint, .065)
            if x or z < 1:
                front(x, top-.57, w+.06, .09, .155, cream)
            if x and z < 1:
                front(x, 2.51, w+.05, .14, .155, cream)
                front(x, .05, w-.08, .54, .14, cream)
                if m.detail:
                    front(x, .14, w-.28, .30, .16, sash)
                    front(x+.52, 1, .045, .55, .215, iron, .09)
            if not x and z == 5.9:
                front(x, sill, .075, top-sill, .15, sash)
            if m.detail:
                for sign in (-1, 1):
                    front(x+sign*w/2, sill, .052, top-sill, .135, cream)
                front(x, sill-.1, w+.14, .10, .185, iron)
        # Two ranks of openwork with diamond tracery and central bosses.
        for base, h in ((4.86,.57),(8.85,.47)):
            front(x, base, w+.07, h, .08, "786c5b")
            count = 3 if x else 5
            for j in range(count):
                cx = x+w*((j+.5)/count-.5)
                for sign in (-1, 1):
                    m.wire((cx-w/count/2,F-.14,base+h*(sign+1)/2),
                           (cx+w/count/2,F-.14,base+h*(1-sign)/2), .022, cream)
                if m.detail:
                    front(cx, base+h/2-.045, .09, .09, .18, iron)
                    for k in range(8):
                        def pt(t):
                            return cx+.20*cos(t), F-.145, base+h/2+.21*sin(t)
                        m.wire(pt(k*pi/4), pt((k+1)*pi/4), .014, cream)
            for zz in (base-.045,base+h):
                front(x, zz, w+.12, .05, .19, iron)
        if m.detail:
            for z in (8.35,11.96):
                for j in range(round(w/.12)):
                    front(x-w/2+.07+.12*j, z, .065, .105, .225, iron)
            m.wire((x,F-.02,4.32),(x,F-.55,4.17),.035,"413b37")
            m.column(x,F-.55,4.025,.19,.16,"484545",10,upper=.06)
    escape(m)


def escape(m):
    # Bowed balusters on the right bay. The top flight leans out to a
    # cantilevered landing above the cornice.
    for z, reach in ((5.48,1.12),(9.37,1.12),(13.54,2.03)):
        if m.detail:
            for x in (1.1, 2.94):
                m.box(x, F-(reach-.015)/2, z, .07, reach+.015, .09, rail)
            for j in range(15):
                x = 1.17+j*.12
                m.wire((x,F,z+.055),(x,F-reach,z+.055),.027,rail)
            for d in (.1,reach/2,reach):
                m.box(2.02,F-d,z,1.82,.06,.08,rail)
        else:
            m.box(2.02,F-(reach-.015)/2,z,1.87,reach+.015,.09,rail)
        for x in (1.13,2.91):
            m.wire((x,F-.02,z-.56),(x,F-reach+.06,z),.04,rail)
        for a,b in [((1.1,.16),(1.1,reach)),((1.1,reach),(2.94,reach)),
                    ((2.94,reach),(2.94,.16))]:
            def point(t,h,bulge=0):
                return (a[0]+t*(b[0]-a[0])+bulge*(a[1]-b[1]),
                        F-a[1]-t*(b[1]-a[1])-bulge*(b[0]-a[0]),z+h)
            for h in (.12,.94):
                m.wire(point(0,h),point(1,h),.031,rail)
            n = 8 if m.detail else 3
            for j in range(n+1):
                t = j/n
                bend = .06 if 0<j<n else 0
                p = point(t,.43,bend)
                m.wire(point(t,.06),p,.019,rail)
                m.wire(p,point(t,.94),.019,rail)
    for z0,z1,d0,d1 in [(2.97,5.55,1.17,1.11),(5.55,9.45,1.11,.46),
                         (9.45,13.61,.46,1.89)]:
        for x in (1.24,1.82):
            m.wire((x,F-d0,z0),(x,F-d1,z1),.039,rail)
        n = int((z1-z0)/(.29 if m.detail else .51))
        for j in range(n):
            m.wire((1.24,F-d0-(d1-d0)*j/n,z0+(z1-z0)*j/n),
                   (1.82,F-d0-(d1-d0)*j/n,z0+(z1-z0)*j/n),.026,rail)
