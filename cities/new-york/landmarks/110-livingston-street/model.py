"""110 Livingston Street. Distances in the New York pack's east/north plane."""
from art import ashlar, brick, glass, metal, room_window

# Counterclockwise from Livingston, around the open side of the court.
A, B, C, D, E, F, G, H, I = [
    (-14.91, 34.4), (-20.2, 17.93), (-7.4, 12.26), (-14.36, -4.43),
    (-28.96, 1.11), (-31.51, 1.93), (-38.29, -13.55), (7.38, -34.8),
    (35.28, 17.82)]
PLACE = dict(name="110 Livingston Street", at=[-73.98998345, 40.69080527],
             group="building", replace=[[0, 0, 3, 3]],
             buildingCut=[[A, B, (-19.64, 17.72), (-14.46, 34.23)]],
             view=[0, 0, 32, 18.25, 56, -122])

stone = ashlar("dfccaf")
trim = "f1dfc0"
buff = brick("bf9877")
bronze = metal("554840")
slate = metal("52616c")
deck = "ac9e8f"


def street(m, a, b, n, height, front=False):
    w = m.wall(a, b)
    pitch = (w.length-1.7)/n
    center = w.length/2
    for z, depth, h in [(9.6, .45, .36), (21.1, .65, .52),
                        (height-1.1, .68, .54), (height-.56, 1.14, .56)]:
        if not m.detail and z < height-.6:
            w.panel(center,z,w.length,h,trim,.15)
            continue
        w.box(center, z, w.length+.22, depth, h, trim, .12)
    if m.detail:
        for z in (4.52, 10.8, 20.8, height-3.85):
            w.box(center, z, w.length, .42, .18, stone, .14)
        for k in range(2*n):
            w.box(.85+(k+.5)*pitch/2, height-1.56, .46, .64, .48, stone, .25)
        for s in (.48, w.length-.48):
            w.box(s, .1, .92, .22, 20.95, stone)
            w.panel(s, 22, .66, height-26.2, "a48165")
    for j in range(n):
        s = .85+(j+.5)*pitch
        entry = front and j == n//2
        garage = front and j in (0, n-1)
        if entry:
            w.arch(s, 0, 4.8, 9.35, trim, .14)
            w.arch(s, 0, 4.15, 9, bronze, .21)
            for dx in (-.81, .81):
                w.panel(s+dx, .6, 1.5, 4.6, glass("304352"), .29)
            if m.detail:
                for k in range(3):
                    w.box(s, k*.19, 4, .95-k*.26, .19, stone, .34)
        else:
            w.panel(s, 0 if garage else .92, 3.25 if garage else 2.02,
                    4.3 if garage else 3.05, glass("374350"), .09)
            pane = room_window("536675", *w.pt(s, 5))
            if m.detail:
                w.arch(s, 4.85, 2.57, 4.5, "ae8e70", .075, 8)
                w.box(s, 8.84, .42, .3, .72, trim, .12)
                w.panel(s, 7.3, 2.05, .12, bronze, .19)
            w.arch(s, 5.08, 2, 3.8, pane, .13, 6 if m.detail else 3)
        # Balustrade and paired windows in the two-storey high order.
        if m.detail:
            w.panel(s, 10, 2.64, .81, "826852", .06)
            for k in range(-3, 4):
                w.panel(s+.35*k, 10, .14, .81, trim, .15)
            w.panel(s, 11, 2.88, 6.62, bronze, .055)
        for k in range(3):
            z = 11.18+k*3.38
            for dx in (-.67, .67):
                w.panel(s+dx, z, 1.19, 2.25, room_window("587381", *w.pt(s+dx, z)), .12)
        if j:
            x = s-pitch/2
            if front and abs(j-n/2) < 1:
                m.column(*w.xy(x, .39), 10, .59, 10.35, stone, 10, .49)
                w.box(x, 20.3, 1.4, 1.34, .8, trim, .37)
            elif m.detail:
                w.box(x, 10, .66, .34, 10.47, stone, .1)
                w.box(x, 20.47, 1, .5, .63, trim, .1)
    # Nine paired groups above the Livingston arcade, with wider
    # brick piers between the two flanking fields and the centre.
    groups = 9 if front else n
    pitch = (w.length-2.6)/groups
    for j in range(groups):
        s = 1.3+(j+.5)*pitch
        if front:
            s += .39 if j >= 6 else (-.39 if j < 3 else 0)
            if j in (3,6) and m.detail:
                w.panel(s-pitch/2-.2,22,.82,24,"ad8568")
        # Separate punched windows and compressed attic openings.
        for k in range(int((height-25)/3.6)):
            z = 22.2+k*3.55
            for dx in (-pitch*.25, pitch*.25):
                x = s+dx
                if m.detail:
                    w.panel(x, z-.14, 1.62, 2.51, "876b55", .045)
                    w.panel(x, z+1.53, 1.42, .11, bronze, .15)
                    w.panel(x, z-.16, 1.7, .15, trim, .14)
                w.panel(x, z, 1.37, 2.2, room_window("526777", *w.pt(x, z)), .1)
        w.panel(s, height-3.57, 2.67, 1.77, room_window("536471", *w.pt(s, height-3.57)), .1)
        if m.detail:
            w.panel(s, height-3.57, .13, 1.77, bronze, .16)


def build(m):
    # The shallow Schermerhorn frontage drops in two steps at the west.
    J, K = (-9.34, -27.02), (-29.65, -17.57)
    L, M, N, O = (-6.71, -21.38), (-19.15, -15.86), (-27.21, -12.36), (-36.09, -8.48)
    P, Q, R, S = (-9.9,-6.11), (-2.77,10.2), (-.71,-9.61), (6.29,6.2)
    # Leave the hall open to the sky above its two low roof planes.
    court = [A,B,C,Q,S,R,P,D,E,F]
    base = court + [G,H,I]
    m.prism(base, 0, 9.98, stone, False)
    m.prism(base, 9.98, 29.4, buff, deck)
    m.prism(court + [G,K,N,M,L,J,H,I], 29.4, 36.4, buff, deck)
    m.prism(court + [O,N,M,L,J,H,I], 36.4, 50.5, buff, deck)
    m.prism([F,O,N,M,D,E], 50.5, 57.3, brick("b08d71"), "796d63")
    street(m, I, A, 11, 50.5, True)
    street(m, H, I, 13, 50.5)
    street(m, G, K, 2, 36.4)
    street(m, K, J, 5, 29.4)
    street(m, J, H, 4, 50.5)

    # Dark upstands and a small service island at the western end.
    for a,b,z in [(F,O,57.3),(O,M,57.3),(M,D,57.3),(D,E,57.3),(E,F,57.3),
                  (G,K,36.4),(K,J,29.4)]:
        w = m.wall(a,b)
        w.box(w.length/2,z,w.length,.27,.66,"8e7e70",-.14,top="bdb2a5")
    m.box(-24,-8,57.3,7.2,5.1,.26,"564f4c",-.4)
    m.box(-26,-7.2,57.56,2.2,2,1.14,slate,-.4,top="bbb4a8")
    m.box(-22.8,-8.6,57.56,2.3,1.6,.75,"817a72",-.4)
    if m.detail:
        for a,b in [(H,I),(I,A),(J,H)]:
            w = m.wall(a,b)
            w.box(w.length/2,50.5,w.length,.23,.68,"a89b8e",-.19,top=trim)
            for k in range(1,int(w.length/6)):
                x = k*6
                w.box(x,50.5,2.35,.76,.56,"80685a",-1.12,top="687458")
                w.box(x+.55,50.5,.16,1.95,1.04,metal("899699"),-2.62)
        for k in range(2):
            m.box(-25+k*3.2,-17.4-k*1.4,29.4,2.8,1.3,.43,"b3a599",-.43)

    # Low roofs over the hall at the bottom of the light well.
    m.prism([D,P,Q,C], 0, 8.3, buff, "716861")
    m.prism([P,R,S,Q], 0, 12.5, buff, "837a71")
    for a,b,start,end in [(A,B,5,13),(B,C,3,13),(C,Q,3,13),(Q,S,4,13),
                          (S,R,4,13),(R,P,4,13),(P,D,3,13),(D,E,3,15),
                          (F,O,0,15),(O,N,9,15),(N,M,8,15),(M,L,8,13)]:
        w = m.wall(a,b)
        count = round(w.length/3.3)
        for k in range(start,end):
            z = 1.25+k*3.65
            for j in range(count):
                x = (j+.5)*w.length/count
                w.panel(x,z,1.49,2.15,room_window("546673", *w.pt(x,z)), .09)

    # Setback lofts, with staggered projecting oriels on the street sides.
    loft = [(-14.52,31.2),(-19.27,17.52),S,R,D,M,(5.79,-26.92),(27.35,16.08),
            (21.23,18.33),(7.79,23.14),(1.91,25.27)]
    m.prism(loft, 50.5, 64.9, slate, deck)
    for i,w in enumerate(m.walls(loft)):
        n = max(1,round(w.length/5))
        pitch = w.length/n
        for j in range(n):
            x = (j+.5)*pitch
            out = i >= 5 and (i == 6 or j%2 == 0)
            z = 50.56 if i == 6 else 54.1
            if out:
                w.box(x,z,pitch*.88,1.26,64.9-z,metal("869fa8"), .56)
            for k in range(4):
                sill = 50.79+k*3.55
                d = 1.27 if out and sill>z else .08
                w.panel(x,sill,pitch*.82,3.19,room_window("6992aa", *w.pt(x,sill)),d)
                if m.detail:
                    for dx in (-.2,.2):
                        w.panel(x+dx*pitch,sill,.105,3.19,"b5c8c9",d+.075)
    south = [(-16.96,-14.73),(5.6,-23.36),(22.6,16.58),(20.79,17.27),
             (18.04,10.39),(14.91,11.52),(12.1,4.27),(9.54,5.33),
             (1.85,-12.17),(-13.02,-8.17)]
    core = [(21.23,18.33),(7.79,23.14),(3.79,13.45),(6.85,12.33),
            (5.04,7.2),(12.1,4.27),(14.91,11.52),(18.04,10.39)]
    west = [(.1,20.95),(-11.96,26.02),(-14.65,19.27),(6.16,10.45),
            (6.85,12.33),(3.79,13.45),(-1.96,15.95)]
    for ring,h in [(south,68.1),(west,68.4),(core,72.6)]:
        m.prism(ring,64.9,h,metal("76858b"),"736f6b" if ring is core else "dddcd5")
    m.prism([(-1.96,15.95),(3.79,13.45),(7.79,23.14),(1.91,25.27)],
            64.9,70.1,slate,"bec4c1")
    if m.detail:
        for w in m.walls(core):
            w.box(w.length/2,72.6,w.length,.18,.68,slate,-.1,top="b3b9b5")
        for shift in (-1.92,1.92):
            m.box(3.86+.37*shift,19.6+.93*shift,70.1,4.1,3,.35,"38424a",-.38)
        for i in range(3):
            m.box(15-1.1*i,3-2.55*i,68.1,1.04,1.8,.47,"adaeaa",-.4)
    for x,y,z in [(15,15,72.6),(10.6,12.4,72.6),(10,9.1,72.6),
                  (-9,21,68.4),(4,-18,68.1),(11,-6,68.1)]:
        m.box(x,y,z,2.86,2.62,1.13 if m.detail else 1.27,"e5e0d3",-.4)
        if m.detail:
            for dx in (-.62,.62):
                m.column(x+dx,y-.4*dx,z+1.13,.5,.14,slate,8)
