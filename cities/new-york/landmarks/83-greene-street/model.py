"""Spring at Greene, southwest corner. Local +X follows Spring toward Greene."""
from art import brick, glass, metal, room_window

PLACE = dict(name="83 Greene Street", at=[-74.00069672, 40.72379625],
             group="building", angle=-32.768, frame=410, view=[3.8, 2, 7.8, 20.11, 53, -90],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[-15.10, -4.2125, .66, 6.705],
                          [-14.56, -.505, 1.74, .71],
                          [-14.035, 3.43, .70, 7.16]])

# The back wall jogs just over a metre where the Spring frontage ends.
A, B, C = (-15.43, -7.565), (14.905, -7.565), (14.905, 7.70)
D, E, F = (-14.385, 7.70), (-14.385, -.15), (-15.43, -.15)
J, K = (-10.84, 7.70), (-10.84, 2.67)
L, M = (11.11, 2.67), (11.11, -7.565)
iron = metal("282733")
claret = brick("994f40")
coal = brick("494249")
coping = metal("c78c64")
tar = "514f54"


def shopfront(m, wall, bays):
    # Store bays specified along the wall, starting at its left end.
    # Negative door index means uninterrupted display glass.
    w = wall
    mid = w.length / 2
    for z, h in [(5.36, 1.88), (11, 2.06)]:
        w.box(mid, z, w.length, .14, h, coal, .03)
    w.box(mid, 13.06, w.length, .15, .22, claret, .03)
    w.box(mid, 13.28, w.length+.16, .38, .12, coping)

    # Vertical soldier courses separating the openings.
    prev = 0
    for start, end, *_ in bays + [(w.length, 0)]:
        span = start-prev
        w.box(prev+span/2, 0, span, .17, .88, "302c30", .035)
        for z, h in [(.88, 4.48), (7.24, 3.76)]:
            w.box(prev+span/2, z, span, .16, h, "b7624e", .028)
            if m.detail:
                n = round(span/.15)
                for i in range(1, n):
                    w.panel(prev+span*i/n, z, .024, h, "884439", .13)
                for i in range(1, 6):
                    w.panel(prev+span/2, z+i*h/6, span, .024, "d08a70", .14)
        if m.detail:
            w.box(prev+span/2, .85, span, .3, .075, "cabcaa", .055)
        prev = end

    for a, b, upper, lower, door in bays:
        s, width = (a+b)/2, b-a
        w.box(s, 4.41, width, .23, .95, iron, .09)
        for z, top, count in [(.9, 4.41, lower), (7.24, 11, upper)]:
            pitch = width/count
            w.panel(s, z, width, top-z, iron, .025)
            for i in range(count):
                x = a+pitch*(i+.5)
                entry = z < 1 and i == door
                sill = .31 if entry else z
                tone = ("69838a", "526a75", "60737b", "84969a")[int(x*3+z)%4]
                paint = room_window(tone, *w.pt(x, sill))
                w.panel(x, sill+.05, pitch-.105, top-sill-.12, paint, .104 if entry else .064)
                if entry:
                    for j in range(2):
                        w.box(x, j*.155, pitch+.06, .65-j*.29, .155, "ac9c8a", .25-j*.14)
                    if m.detail:
                        w.box(x, .34, pitch, .14, .18, iron, .06)
                        w.box(x+pitch*.33, 1.15, .045, .085, .67, coping, .15)
                        for side in (-1, 1):
                            w.box(x+side*(pitch/2-.06), .31, .12, .26, 4.1, iron, .092)
                elif z < 1:
                    w.box(x, 0, pitch, .18, .86, "b9ada2" if width > 6 or w.a == B else "353238", .05)
                    w.box(x, .86, pitch, .28, .07, "dac6ac", .075)
                if m.detail:
                    w.box(x-pitch/2+.025, z, .072, .09, top-z, iron, .096)
            w.box(s, top-1.16, width, .09, .085, iron, .097)
        if m.detail:
            w.box(a-.28, 4.14, .085, .81, .68, iron, .48)
            w.box(s, 4.39, width, .1, .04, "ac8863", .185)


def build(m):
    m.prism([A,B,C,D,E,F], 0, 13.04, claret, cap=tar)
    m.prism([A,M,L,K,J,D,E,F], 13.04, 16.64, claret, cap="625c5d")
    shopfront(m, m.wall(B,C), [(1,5,3,3,0), (6.35,14,6,3,-1)])
    shopfront(m, m.wall(C,J), [(1.32,8.94,6,4,3), (10.19,14.5,3,3,0),
                               (15.73,24.35,6,5,4)])

    # Narrow west stair bay with a separate secondary door.
    w = m.wall(J,D)
    for x,z,width,h in [(1.32,7.4,1.04,3.2), (1.41,.18,1.44,4.5), (2.97,.1,.86,2.55)]:
        w.box(x,z,width,.15,h,iron,.05)
        w.panel(x,z+.11,width-.22,h-.24,glass("415660"),.15)
        w.box(x,z+h-.8,width,.08,.08,iron,.18)
    w.box(1.41,0,1.65,.5,.18,"998976",.21)
    # Low coping follows the high roof all the way round its return.
    ring = [A,M,L,K,J,D,E,F,A]
    for a,b in zip(ring,ring[1:]):
        w = m.wall(a,b)
        w.box(w.length/2,16.64,w.length,.23,.20 if m.detail else .26,claret,-.115)
        if m.detail:
            w.box(w.length/2,16.84,w.length,.27,.06,"b98268",-.114)
    for a,b,n in [(L,K,8),(M,L,3)]:
        w = m.wall(a,b)
        for i in range(n):
            x = w.length*(i+.5)/n
            w.panel(x,13.76,1.82,2.18,iron)
            w.panel(x,13.87,1.62,1.94,room_window("485762",*w.pt(x,13.87)),.07)
            if m.detail:
                w.box(x,13.72,2,.21,.09,"b99e86",.06)
                w.box(x,13.85,.06,.08,2,iron,.11)
    # Dark membrane, collector duct and ventilators in the inset service area.
    m.box(-.6,-2.63,16.64,18,6.38,.025,"35383c")
    for x,y,dx,dy in [(-.65,-5.4,17,.38),(-9,-2,.38,6.7),(7.67,-2.86,.38,5.4)]:
        m.box(x,y,16.67,dx,dy,.16,metal("858281"))
    for i,x in enumerate([-7.3,-4.7,-2.1,1.25,4.2,6.22]):
        y = -2.98 if i%3 else -1.56
        m.box(x,y,16.67,1.55,2.19,.23,metal("898889"))
        if m.detail:
            for dy in (-.5,.5):
                m.column(x,y+dy,16.9,.44,.04,iron,10)
                m.column(x,y+dy,16.94,.14,.045,"9c9996",8)
    m.box(-1.6,-.65,16.68,4.2,1.35,.305,"767476")
