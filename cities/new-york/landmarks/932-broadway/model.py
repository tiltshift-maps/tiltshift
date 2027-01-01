from art import ashlar, glass, metal, room_window, standing_seam

PLACE = dict(name="936 Broadway", at=[-73.98913308, 40.74025007], angle=0,
             group="building", replace=[[0, 0, 4, 4]], view=[-3, 4, 18, 19.39, 51, 167])

# NYC footprint in east/north metres, clockwise from the service wing.
P = [(21.263, 2.658), (11.109, -15.334), (6.807, -12.907), (2.765, -20.069),
     (-17.737, -8.499), (-10.917, 19.739), (-10.823, 20.092), (-10.659, 20.418),
     (-10.431, 20.703), (-10.149, 20.935), (-9.826, 21.104), (-9.474, 21.203),
     (-9.109, 21.227), (-7.999, 20.753), (9.566, 10.84), (15, 7.774),
     (14.969, 7.718), (14.323, 6.574)]
ivory = 'e6e2d9'
stone = ashlar('b4b0ab')
zinc = metal('b0b8ba')
iron = metal('384451')
shadow = '383e47'
tones = ['577085', '748999', '627d90', '8196a0', '51697d']


def build(m):
    ring = P[::-1]
    m.prism(ring, 0, 6.25, stone, False)
    m.prism(ring, 6.25, 26.21, ivory, '74777a')
    broad = m.wall(P[5], P[4])
    north = m.wall(P[15], P[13])
    arc = [m.wall(P[i], P[i-1]) for i in range(13, 5, -1)]
    wing = m.wall(P[0], P[17])
    for w in [north, broad, wing] + arc:
        c = w.length/2
        for z, d, h in [(3.9, .48, .19), (5.03, .32, .13), (6.08, .22, .18)]:
            w.box(c, z, w.length, d, h, 'cccac5', .06)
            if m.detail:
                w.panel(c, z-.09, w.length, .09, '797776', .1)
        w.box(c, 26.21, w.length, .34, .49, ivory, -.12)
        if m.detail:
            w.box(c, 26.7, w.length, .43, .09, zinc, -.12)

    # Curved corner vestibule and dark wraparound office lights.
    for i, w in enumerate(arc):
        c = w.length/2
        w.panel(c, .18, w.length+.03, 3.61, glass('243445'), .065)
        w.box(c, .03, w.length, .62, .15, shadow, .21)
        for z in (6.53, 11.24, 15.95, 20.66):
            w.panel(c, z, w.length+.027, 2.54, glass('31485e'), .058)
        if i in (0, 1, 4, 7):
            w.panel(.035, .17, .07, 3.64, zinc, .1)
            for z in (6.53, 11.24, 15.95, 20.66):
                w.panel(.035, z, .07, 2.54, iron, .09)
    arc[4].box(.16, 1, .055, .11, 1.05, zinc, .15)

    def glazing(w, x, z, width, h, count, row, strip=False):
        step = width/count
        w.panel(x+width/2, z, width, h, shadow, .045)
        for i in range(count):
            s = x+(i+.5)*step
            tint = room_window(tones[(i*3+row+int(x)) % 5], *w.pt(s, z))
            w.panel(s, z+.09, step-.11, h-.18, tint, .088)
            if m.detail:
                w.panel(s-step/2+.027, z, .055, h, zinc, .118)
                w.panel(s, z+h*.29, step-.09, .055, zinc, .124)
                if not strip:
                    w.panel(s, z, .058, h, zinc, .129)
        if m.detail:
            w.box(x+width/2, z-.06, width+.07, .23, .1, zinc, .06)
            w.box(x+width/2, z+h, width+.05, .21, .11, 'cac7bf', .055)

    for row in range(4):
        z = 6.53+4.71*row
        glazing(broad, .43, z, 27.92, 2.54, 16, row, True)
        for i in range(1, 4):
            broad.box(.43+6.98*i, z, .32, .24, 2.54, ivory, .045)
        glazing(wing, 1.4, z, 4.9, 2.54, 3, row)
        # Six punched openings give way to a widening mirror at the corner.
        pitch = 3.86
        for i in range(6-row):
            glazing(north, 1.04+i*pitch, z, 2.66, 2.54, 2, row)
        start = 24.28-row*pitch
        width = north.length-start
        north.box(start+width/2, z-.23, width, .29, 4.71 if row<3 else 6.24,
                  iron, .06)
        count = 1+2*row
        for i in range(count):
            s = start+width*(i+.5)/count
            north.panel(s, z-.16, width/count-.09, 2.92,
                        room_window(['344f68','49647b','274157'][i%3], *north.pt(s,z)), .24)
            north.panel(s, z+2.85, width/count-.09, 1.54 if row<3 else 3.07,
                        glass('344859'), .24)
        if row:
            north.box(start+1.93, z-.48, 3.86, .47, .24, zinc, .12)

    # Display windows, office portal and service shutters.
    for w, centers in [(broad, [3.18,9.46,15.74]), (north,[16.6,22.88])]:
        for x in centers:
            glazing(w, x-2.87, .43, 5.74, 3.34, 3, 6, True)
            w.box(x, .05, 5.83, .27, .36, '979591', .04)
    glazing(broad, 19.23, .12, 5.24, 3.62, 4, 5, True)
    broad.box(21.85, 3.74, 6.15, 1.63, .28, iron, .72)
    for x in (19.13, 24.58):
        m.column(*broad.xy(x,.26), .04, .2, 3.7, zinc, 8)
    glazing(broad, 25, .24, 3.56, 3.51, 3, 4, True)
    for w, x, width in [(north, 5.1, 6), (north, 12.2, 1.67), (wing, 3.9, 3.6)]:
        w.panel(x, .03, width, 3.37, iron, .06)
        if m.detail:
            for j in range(14):
                w.panel(x, .15+.22*j, width-.13, .055, '707880', .1)
    if m.detail:
        north.box(10.8, .01, 5, 1.18, .38, '88827c', .58)
        north.box(10.8, 1.23, 5, .065, .065, iron, 1.12)
        for i in range(7):
            north.box(8.35+i*.81, .39, .055, .06, .86, iron, 1.12)
    roof(m)


def roof(m):
    # Register the simplified GML corners to the current survey perimeter.
    def tier(points, top, paint):
        r = [(x-.14, y+.9) for x,y in points]
        m.prism(r, 26.21, top, paint, 'c4c4bb')
        if m.detail:
            w = m.wall(*r[:2])
            for i in range(6):
                w.panel(w.length/2, top-1.62+i*.18, w.length*.66, .12, iron, .06)
    tier([(16.29,-7.24),(12.91,-5.36),(11.29,-8.24),(14.66,-10.17)],29.5,zinc)
    tier([(-5.84,-4.74),(-10.03,-2.36),(-14.9,-10.99),(-10.71,-13.3)],30.2,'858688')
    tier([(11.41,.2),(7.6,2.33),(4.04,-3.99),(7.91,-6.11)],30.7,'a7a399')
    tier([(7.6,2.33),(2.85,5.01),(-.71,-1.3),(4.04,-3.99)],35.6,standing_seam('919598'))
    tier([(2.85,5.01),(-1.21,7.33),(-4.78,1.01),(-.71,-1.3)],30.6,'aaa69f')
    for x,y in [(9,-10), (6,-8.3), (1,-12), (12,2)]:
        m.box(x,y,26.21,2.4,1.8,1.27,zinc,-.514,bottom=False)
        if m.detail:
            m.column(x,y,27.48,.68,.14,iron,10)
            m.column(x,y,27.62,.24,.08,zinc,8)
    # A pale secondary curb stands back from the 22nd Street parapet.
    street = m.wall(P[15], P[13])
    path = [(1,-1.7),(3,-1.7),(4.4,-.76),(6,-.39),(7.6,-.76),
            (9,-1.7),(24.9,-1.7),(24.9,-.3)]
    for a,b in zip(path,path[1:]):
        curb = m.wall(street.xy(*a),street.xy(*b))
        curb.box(curb.length/2,26.21,curb.length+.05,.27,.68,'c8c6bd')
    # Blank diagonal billboard, catwalk and rear bracing.
    w = m.wall((-3.45,.35),(-15.95,-4.75))
    c = w.length/2
    w.box(c, 32, w.length, .42, 10.9, iron)
    w.panel(c, 32.18, w.length-.36, 10.54, 'c1c6cc', .25)
    w.box(c, 31.69, w.length+.44, 1.85, .27, zinc)
    for s in (1.3,c,w.length-1.3):
        w.box(s, 26.21, .42, .46, 15.9, iron, -.49)
        if m.detail:
            m.beam(w.pt(s,26.21,-2.9),w.pt(s,39,-.6),.14,iron,5)
    if m.detail:
        for j in range(10):
            w.box(.41+j*1.41,32,.11,.14,10.77,zinc,-.31)
        for j in range(4):
            w.box(c,32.6+3.1*j,w.length,.21,.16,iron,-.45)
