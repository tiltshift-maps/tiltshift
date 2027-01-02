"""Griffith Thomas's cast iron corner. Local +Y faces Broome."""
from art import brick, glass, metal, room_window

PLACE = dict(name="453–455 Broome Street", at=[-74.00097357, 40.72207808],
             angle=-32.785, group="building", replace=[[0, 0, 2, 2]],
             view=[1, 4, 12, 19.38, 43, -133], frame=420)

W, E, S, N = -7.667, 7.585, -14.586, 14.431
iron, edge, shade = "b7b9aa", "dedccd", "888d82"
sash, bronze = "292f34", metal("967859")
steps = (0, 6.15, 10.93, 15.18, 19.24, 23.39, 27.1)


def build(m):
    # Small service recess in the southwest corner runs to the roof.
    for z, top, inset in ((0, steps[5], 0), (steps[5], 27.1, .48)):
        ring = [(W, -12.232), (-6.586, -12.232), (-6.586, S),
                (E-inset, S), (E-inset, N-inset), (W, N-inset)]
        m.prism(ring, z, top, brick("927366"), cap="92847a")
        east, north = E-inset, N-inset
        for front, wall, count in (
                (True, m.wall((east, north), (W, north)), 6),
                (False, m.wall((east, S), (east, north)), 11)):
            wall.panel(wall.length/2, z, wall.length, top-z, iron, .024)
            for floor in ([5] if inset else range(5)):
                arcade(m, wall, front, count, floor)
            if not front and not inset:
                escape(m, wall)
        # Folded continuous entablatures, including the projecting corner.
        def belt(base, h, out, paint):
            m.prism([(east-.06, S), (east+out, S), (east+out, north+out),
                     (W, north+out), (W, north-.06), (east-.06, north-.06)],
                    base, base+h, paint, bottom=True)
        for f in ([5] if inset else range(5)):
            t = steps[f+1]
            reach = (.54, .38, .38, .38, .82, .34)[f]
            belt(t-.25, .25, reach, edge)
            belt(t-.49, .24, reach*.76, shade)
            if m.detail:
                belt(t-.56, .07, reach*.88, iron)
                belt(t-.18, .09, reach+.055, iron)
    roof(m)


def arcade(m, w, front, n, f):
    z, t = steps[f:f+2]
    pitch = (w.length-.64)/n
    nodes = [.32+i*pitch for i in range(n+1)]
    heavy = (0, 1, n-1, n)
    sill = z + (.12, .69, .2, .2, .2, .38)[f]
    head = t - (.96 if f in (0, 4) else .73)
    for i in range(n):
        left = nodes[i]+(.39 if i in heavy else .19)
        right = nodes[i+1]-(.39 if i+1 in heavy else .19)
        s = (left+right)/2
        door = f == 0 and (i in (0, 1, 5) if front else i in (0, 10))
        a = sill if f or door else .79
        b, h = right-left, head-a
        assert b > 1 and h > 1.4
        color = ("435661", "354753", "536975", "384955")[(i*3+f+front)%4]
        pane = room_window(color, *w.pt(s, a))
        if m.detail:
            # Clipped upper corners of the iron window heads.
            for d, paint, out in ((0, sash, .055), (.095, pane, .085)):
                r = b/2-d
                y = head-d
                w.panel(s, a+d, 2*r, y-.16-a-d, paint, out)
                m.quad(w.pt(s-r, y-.16, out), w.pt(s+r, y-.16, out),
                       w.pt(s+r-.16, y, out), w.pt(s-r+.16, y, out), paint)
            w.panel(s, a, .062, h, sash, .12)
            w.panel(s, a+h*(.74 if not f else .48), b, .087, sash, .12)
            if door:
                w.box(s, a, b, .15, .49, sash, .09)
                w.box(s, 3.28, b, .17, .17, shade, .1)
                if (front and i == 0) or (not front and i == 10):
                    m.tri(w.pt(left, 3.45, .18), w.pt(right, 3.45, .18),
                          w.pt(s, 3.99, .18), shade)
                for side in (-1, 1):
                    w.box(s+side*.11, 1, .035, .09, .61, bronze, .17)
            if not f and not door:
                w.panel(s, .12, b, .53, shade, .055)
                for j in range(8):
                    w.panel(left+(j+.5)*b/8, .16, .048, .45, sash, .09)
            if f == 1:
                w.panel(s, z+.09, b, .45, shade, .06)
                if front or i in (0, n-1):
                    for j in range(7):
                        w.box(left+(j+.5)*b/7, z+.07, .105, .2, .52, edge, .12)
                else:
                    w.panel(s, z+.15, b-.18, .33, iron, .1)
            if f in (0, 4):
                for j in range(4):
                    w.box(left+(j+.5)*b/4, t-.86, .18, .37, .3, edge, .2)
        else:
            w.panel(s, a, b, h, pane, .07)
            w.panel(s, a+h*.54, b, .1, sash, .105)
    if f:
        w.box(w.length/2, sill-.14, w.length, .32, .14, shade, .14)
    for i, s in enumerate(nodes):
        wide = i in heavy
        if not m.detail and f == 5:
            w.panel(s, z, .62 if wide else .34, t-z-.57, edge, .13)
        elif wide or f == 5:
            width = .63 if wide else .34
            w.box(s, z, width, .32, t-z-.57, iron, .14)
            if m.detail and f < 5:
                for j in range(8 if not f else 6):
                    w.panel(s, z+.32+j*(t-z-1.2)/(8 if not f else 6),
                            width, .048, shade, .31)
        elif m.detail:
            m.column(*w.xy(s, .135), z, .176, head-z, edge, 8, upper=.146)
            m.column(*w.xy(s, .135), head-.19, .15, .19, bronze, 8, upper=.26)
        else:
            w.box(s, z, .32, .3, head-z+.08, edge, .13)
        if m.detail:
            w.box(s, head, .72 if wide else .52, .45, .16, edge, .18)
            w.box(s, z, .69 if wide else .46, .4, .31 if not f else .16, iron, .18)


def escape(m, w):
    s = .32+4.5*(w.length-.64)/11
    rail = metal("cccabd")
    for f in range(1, 6):
        z = steps[f]+.04
        w.box(s, z, 4.75, 1.52, .12, shade, .69)
        for x in (s-2.31, s+2.31):
            w.box(x, z+1, .065, 1.24, .065, rail, .84)
            w.box(x, z+.12, .068, .068, .88, rail, .26)
        w.box(s, z+1, 4.73, .075, .065, rail, 1.42)
        count = 20 if m.detail else 4
        for j in range(count+1):
            w.box(s-2.31+4.62*j/count, z+.12, .042, .042, .88, rail, 1.42)
        if f < 5:
            dz = steps[f+1]-steps[f]
            for out in (.57, 1.18):
                m.beam(w.pt(s-1.98,z+.1,out), w.pt(s+1.98,z+.1+dz,out), .075, rail, 4)
            if m.detail:
                for j in range(1, 16):
                    w.box(s-1.98+3.96*j/16, z+.08+dz*j/16, .265, .68, .05, rail, .875)


def roof(m):
    raised = [(W,-6.06), (-5.78,-6.06), (-3.82,-8.07), (-.02,-8.07),
              (-.02,-.97), (1.13,-.97), (1.13,1.9), (0,1.9), (0,8.98), (W,8.98)]
    m.prism(raised, 27.1, 29.7, shade, cap="e6e3d7")
    for j in range(11):
        if j == 5:
            continue
        y = -7.27+j*1.53
        m.box(-1.32,y,29.7,1.86,1.13,.13,iron)
        m.box(-1.32,y,29.83,1.62,.91,.07,glass("76868a"))
        if m.detail:
            m.box(-1.32,y,29.87,.056,.92,.03,edge)
    for x,y,b,d in [(6.99,-.28,.22,28.58),(-.45,13.84,14.63,.22),
                    (.2,-14.43,13.51,.24)]:
        m.box(x,y,27.1,b,d,.52,iron)
    for x,y,n in ((2.92,-6.8,4),(2.92,3.2,4),(-4,10.55,2),(-4.4,-11,2)):
        for j in range(n):
            a = y+j*1.78
            m.box(x,a,27.1,1.61,1.47,.84,"aaaca6")
            if m.detail:
                m.column(x,a,27.94,.51,.09,metal("545e60"),10)
                m.column(x,a,28.03,.18,.06,iron,8)
