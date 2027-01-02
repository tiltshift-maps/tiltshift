"""Four iron shop fronts below a brick loft arcade on Wooster."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window

PLACE = dict(name="120 Wooster Street", group="building",
             at=[-74.00009597, 40.72505872], angle=-122.42649,
             frame=385, replace=[[0, 0, 4, 4]], view=[0, -7, 16.5, 19.56, 43, 158])

F = -12.933
W = 30.604
H = 25.454
stone = "dfa785"
light = "f1c299"
shade = "ad7358"
iron = metal("31343a")
slate = metal("505055")
roof = "544f52"
levels = [5.32, 9.55, 13.6, 17.59, 21.58]


def build(m):
    m.prism([(-15.304, F), (15.299, F), (15.304, -F), (-15.299, -F)],
            0, H, brick("c48464"), cap=roof)

    def front(x, z, w, h, depth, paint):
        # Flat glazing and fine inlaid strips on the projecting frames.
        if depth == .08 or w < .16 or (h <= .1 and depth < .4):
            y = F-depth
            a, b = x-w/2, x+w/2
            m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), paint)
        else:
            m.box(x, F-depth/2+.01, z, w, depth+.02, h, paint)

    # Four groups of four lights. The top storey has round brick heads.
    for i, z in enumerate(levels):
        arch = i == 4
        h = [3.21, 2.97, 2.92, 2.87, 2.02][i]
        front(0, z-.19, W, .19, .25 if arch else .18, stone)
        if m.detail:
            front(0, z-.29, W, .09, .14, shade)
            front(0, z-.14, W, .065, .28, light)
        for g in range(4):
            c = (g-1.5)*7.4
            if not arch:
                front(c, z+h, 6.74, .22, .205, stone)
                if m.detail:
                    front(c, z+h+.21, 6.85, .07, .23, light)
                    for j in (-1, 0, 1):
                        x = c+j*1.66
                        front(x, z, .29, h, .175, stone)
                        front(x, z+h-.23, .4, .18, .235, light)
                        front(x, z+.04, .37, .26, .23, stone)
                        front(x, z+.38, .065, h-.78, .205, shade)
            for j in range(4):
                x = c+(j-1.5)*1.66
                pane = room_window(("455867", "566877", "384855")[(i+g+j)%3], x, F, z)
                front(x, z, 1.26, h, .08, pane)
                if m.detail:
                    for side in (-.646, .646):
                        front(x+side, z, .075, h, .115, iron)
                    front(x, z+h*(.44 if arch else .54), 1.28, .084, .132, iron)
                if arch:
                    y = F-.08
                    def arc(k, r):
                        a = pi*k/segments
                        return x+r*cos(a), y, z+h+r*sin(a)
                    segments = 7 if m.detail else 5
                    for k in range(segments):
                        a, b = arc(k, .63), arc(k+1, .63)
                        m.tri((x,y,z+h), a, b, pane)
                        if m.detail:
                            m.quad(a, arc(k,.79), arc(k+1,.79), b, shade)
                    if m.detail:
                        front(x, z+h+.54, .19, .27, .165, light)

    # Banded outer and intermediate piers continue up from the shop plinths.
    for j in range(5):
        x = (j-2)*7.4
        front(x, 0, .93, 4.12, .32, stone)
        front(x, .02, .99, .68, .41, shade)
        front(x, 5.25, .76, 16.01, .16, brick("ca8969"))
        if m.detail:
            for z in (.73, 2.18, 3.91):
                front(x, z, .99, .105, .385, light)
            for z in (.94, 2.48):
                for k in range(-2, 3):
                    front(x+k*.153, z, .046, 1.12, .35, shade)
            for s in (-1,1):
                front(x+s*.25, 4.23, .235, .66, .46, stone)
            for z in levels[:-1]:
                for dz in (.18, 2.5):
                    front(x, z+dz, .8, .22, .195, light)
                if z > 6:
                    for dx in (-.2,0,.2):
                        front(x+dx, z+.49, .086, 1.9, .2, shade)

    front(0, 4.1, W, .93, .265, stone)
    front(0, 4.1, W, .13, .39, shade)
    front(0, 4.93, W, .19, .49, light)
    for g in range(4):
        c = (g-1.5)*7.4
        # Double doors flanking a wider display, mirrored across the escape.
        sign = 1 if g in (1, 3) else -1
        for k in range(3):
            door = k != 0
            x = c+sign*(-1.73, .5, 2.36)[k]
            w = (2.84, 1.47, 1.61)[k]
            front(x, .03, w, 4, .09, iron)
            sill = .79 if not door else .88
            front(x, sill, w-.2, 3.92-sill, .134,
                  room_window("364956", x, F, sill))
            if m.detail:
                front(x, 2.71, w-.1, .14, .18, iron)
                front(x, sill-.12, w, .12, .19, slate)
                if door:
                    front(x, .04, .095, 2.68, .21, iron)
                    for s in (-.11,.11):
                        front(x+s, .99, .05, .43, .24, "c1985e")
                else:
                    for n in range(-6,7):
                        front(x+n*.19, .12, .045, .49, .15, slate)
        for dx in (-.22,1.45):
            x = c+sign*dx
            front(x, 0, .22, 4.08, .29, stone)
            if m.detail:
                for z in (.02,2.12,3.81):
                    front(x, z, .3, .21, .36, light)

    # Projecting metal crown with paired consoles at the terminals.
    for z, h, depth, tint in [(24.52,.17,.28,slate), (24.69,.62,.35,iron),
                               (25.31,.24,.79,slate), (25.55,.16,.92,"756e68")]:
        front(0, z, W, h, depth, tint)
    if m.detail:
        for j in range(29):
            x = (j-14)*1.045
            front(x, 24.76, .21, .54, .61, slate)
            front(x, 25.1, .31, .18, .72, "696360")
    escape(m)
    for i,z in enumerate(levels):
        for j in range(10):
            x = (j-4.5)*2.9
            a, b, y = x-.77, x+.77, -F+.05
            m.quad((b,y,z),(a,y,z),(a,y,z+2.51),(b,y,z+2.51),
                   room_window("465563", x,-F,z))
            m.box(x,-F+.08,z-.14,1.89,.23,.14,stone)
            if m.detail:
                m.quad((b,y+.04,z+1.26),(a,y+.04,z+1.26),
                       (a,y+.04,z+1.34),(b,y+.04,z+1.34),iron)
    rooftop(m)


def escape(m):
    y = F-1.48
    for i,sill in enumerate(levels):
        z = sill+.02
        m.box(-1.77,F-.74,z-.14,9.46,1.53,.14,iron)
        m.box(-1.77,y,z+.96,9.46,.09,.09,iron)
        count = 21 if m.detail else 8
        for j in range(count+1):
            x = -6.45+9.36*j/count
            m.box(x,y,z,.06,.065,.97,iron)
        for x in (-6.45, 2.91):
            m.box(x,F-.75,z+.96,.1,1.52,.09,iron)
        if m.detail:
            m.box(-1.77,y,z+.26,9.42,.075,.06,iron)
            for x in (-6,-3.5,0,2.5):
                m.beam((x,F,z-.91),(x,y,z-.06),.065,iron,4)
        if i:
            low = levels[i-1]
            for dy in (.14,.93):
                m.beam((-3.21,y+dy,low),(-.49,y+dy,z),.094,iron,4)
                if m.detail:
                    m.beam((-3.21,y+dy,low+.95),(-.49,y+dy,z+.95),.051,iron,4)
                    for k in range(6):
                        m.box(-3.21+2.72*k/5,y+dy,low+(z-low)*k/5,.06,.06,.97,iron)
            if m.detail:
                for j in range(1,16):
                    m.box(-3.21+2.72*j/16,y+.535,low+(z-low)*j/16,.21,.8,.07,iron)
    if m.detail:
        for x in (2.23,2.84):
            m.box(x,y,3.32,.075,.075,7.4,iron)
        for k in range(22):
            m.box(2.535,y,3.4+.33*k,.61,.062,.052,iron)


def rooftop(m):
    for x in (-15.16,15.16):
        m.box(x,0,H,.27,25.86,.42,shade,top="aa9689")
    for y in (-12.79,12.79):
        m.box(0,y,H,30.02,.26,.42,shade,top="aa9689")

    m.box(-.07,-7.22,H,4.78,5.32,3.7,brick("996352"),top=roof)
    m.box(-.07,-7.22,H+3.7,4.98,5.52,.16,"96877e",top=roof)
    m.box(-.07,-2.69,H,4.12,3.74,1.76,"807e78",top="a49e93")
    for x,y in ((-8,-4.6),(-6.1,3.2)):
        m.box(x,y,H,2.35,1.94,.34,slate)
        ring = [(x-1.1,y-.9),(x+1.1,y-.9),(x+1.1,y+.9),(x-1.1,y+.9)]
        peak = (x,y,H+1.21)
        for a,b in zip(ring,ring[1:]+ring[:1]):
            m.tri((*a,H+.34),(*b,H+.34),peak,glass("849b9d"))
            if m.detail:
                m.beam((*a,H+.34),peak,.06,"d0cabe",4)

    for x,count,start in ((3.2,7,-3.91),(6.4,5,.12)):
        m.box(x,start+count*.92-.92,H,2.24,count*1.84,.34,iron)
        for j in range(count):
            y = start+j*1.84
            z = H+.34
            m.box(x,y,z,1.7,1.41,1.03,"b2a99c")
            if m.detail:
                m.column(x,y,z+1.03,.48,.09,slate,6)
    # Rear cylindrical silhouette and a short conical cap.
    x,y = 1.42,10.12
    n = 16 if m.detail else 10
    m.box(x,y,H,3.42,3.42,2.23,iron)
    m.box(x,y,H+2.23,4.18,4.18,.26,slate)
    m.column(x,y,H+2.49,1.97,4.05,"856858",n)
    if m.detail:
        for dz in (2.57,3.16,4.04,5.21,6.26):
            ring = [(x+2.02*cos(2*pi*j/n), y+2.02*sin(2*pi*j/n)) for j in range(n)]
            m.prism(ring,H+dz,H+dz+.095,iron,bottom=True)
    rim = [(x+2.08*cos(2*pi*j/n), y+2.08*sin(2*pi*j/n)) for j in range(n)]
    m.prism(rim,H+6.54,H+6.7,slate,bottom=True)
    m.column(x,y,H+6.7,2.08,.84,metal("747674"),n,upper=.14)
