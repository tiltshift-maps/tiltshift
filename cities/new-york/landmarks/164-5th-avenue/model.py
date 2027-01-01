from art import ashlar, brick, glass, metal, room_window

# X runs uptown. Y runs back from Fifth. Register the footprint to the
# CityGML party lines while retaining the footprint centroid as map origin.
X, F = -.75, -15.74
PLACE = dict(name="164 Fifth Avenue", at=[-73.99064906, 40.7406556],
             angle=61.15, group="building", replace=[[0, 0, 3, 4]],
             anchor=[X, -11, 20.2], view=[X, -13, 10.9, 20.81, 51, -58])

stone = ashlar("d6c3aa")
trim = "ebd9bc"
shade = "ac9278"
iron = metal("343339")
edge = metal("555459")
deck = "817e7c"


def build(m):
    def block(x, y, z, w, d, h, paint, top=None):
        m.box(X+x, F+y, z, w, d, h, paint, top=top, bottom=False)

    # Lower street parapet and the taller, much longer roof behind.
    block(0, 15.2, 0, 8.48, 30.4, 16.48, brick("a58b79"), deck)
    block(0, 17.22, 16.48, 8.48, 26.36, 3.48, brick("b29e8b"), deck)
    for x in (-4.14, 4.14):
        block(x, 2.02, 16.48, .2, 4.04, .22, shade)
        block(x, 17.22, 19.96, .2, 26.36, .24, shade)
    for y in (4.15, 30.29):
        block(0, y, 19.96, 8.08, .22, .24, shade)

    def front(x, z, w, h, out, paint, depth=.1):
        block(x, depth/2-out, z, w, depth, h, paint)

    def pane(x, z, w, h, out, paint):
        y = F-out
        a, b = X+x-w/2, X+x+w/2
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), paint)

    def light(x, z, color, y=0):
        return room_window(color, X+x, F+y, z)

    # A continuous stone portal encloses the shop and two very different
    # tiers of metal sash. The center display projects between two doors.
    front(0, 0, 6.62, 11.86, .035, iron)
    for s in (-1, 1):
        x = 3.755*s
        front(x, 0, .97, 11.88, .21, stone, .23)
        for z, h, out in [(0,.68,.29),(.68,.13,.34),(11.04,.55,.27),(11.59,.19,.36)]:
            front(x, z, .97, h, out, trim, out)
        if m.detail:
            for i in (-1,0,1):
                front(x+i*.23, 11.17, .13, .28, .32, shade)
            for z in (1.72, 3.4, 5.08, 6.76, 8.44, 10.12):
                pane(x,z,.94,.026,.24,"bda88e")
            front(x, 1.94, .5, .28, .28, iron)
        x = 2.44*s
        pane(x,.32,1.18,2.7,.065,light(x,.32,"514f48"))
        pane(x,3.25,1.18,.56,.065,glass("796a55"))
        if m.detail:
            front(x-s*.47,1.1,.05,.87,.135,metal("c5b9a1"))
            front(x,3.1,1.42,.075,.12,edge)
            front(x,.05,1.45,.09,.13,edge)
    front(0,0,3.34,.65,.24,iron,.25)
    pane(0,.65,3.34,3.26,.19,light(0,.65,"686e6a"))
    for x in (-1.67,1.67):
        front(x,.65,.085,3.27,.23,iron,.24)
    for z,h,out,p in [(3.94,.22,.24,iron),(4.16,.09,.31,edge),
                      (7.04,.83,.14,iron),(7.87,.13,.24,edge)]:
        front(0,z,6.54,h,out,p,out+.02)

    for x,w in [(-2.34,1.49),(0,2.98),(2.34,1.49)]:
        pane(x,4.32,w,2.63,.08,light(x,4.32,"877669"))
        pane(x,8.08,w,3.55,.08,light(x,8.08,"668095"))
        if m.detail:
            if x:
                for i in (-1,1):
                    pane(x+i*.25,8.08,.04,3.55,.13,iron)
                for i in range(1,4):
                    pane(x,8.08+i*.88,w,.095 if i==2 else .04,.14,iron)
            # Open cross lattice, kept separate from the glass.
            n = 3 if x else 6
            for i in range(n):
                a = x-w/2+i*w/n
                b = a+w/n
                pane(a,4.32,.037,2.63,.13,iron)
                for j in range(5):
                    z = 4.32+j*.526
                    for u,v in [(a,b),(b,a)]:
                        def point(t,h):
                            return X+t,F-.12,h
                        m.quad(point(u,z),point(u+.033,z),point(v+.033,z+.51),
                               point(v,z+.51),iron)
            for j in range(1,5):
                pane(x,4.32+j*.526,w,.04,.14,iron)
    for x in (-3.17,-1.555,1.555,3.17):
        front(x,4.25,.13,7.44,.175,iron,.16)
        if m.detail:
            for z in (4.25,6.94,8,11.55):
                front(x,z,.21,.1,.21,edge)

    front(0,11.78,8.48,4.82,.19,stone,.21)
    for z,h,out,p in [(11.78,.12,.29,trim),(12.56,.12,.32,shade),
                      (12.68,.34,.26,trim),(13.02,.12,.36,shade),
                      (13.14,.18,.45,trim),(15.89,.09,.26,trim),
                      (16.48,.14,.31,trim),(16.62,.08,.36,edge)]:
        front(0,z,8.48,h,out,p,out)
    if m.detail:
        for i in range(-18,19):
            front(i*.22,12.74,.12,.2,.31,stone)
        for x in (-3.72,3.72):
            m.beam((X+x,F-.18,12.21),(X+x,F-.31,12.21),.265,shade,12)
            m.beam((X+x,F-.31,12.21),(X+x,F-.35,12.21),.18,trim,10)

    for x in (-2.35,0,2.35):
        front(x,13.42,1.55,2.33,.225,iron)
        pane(x,13.53,1.34,2.09,.26,light(x,13.53,"587083"))
        front(x,13.36,1.66,.09,.33,shade,.16)
        pane(x,15.02,1.34,.075,.30,iron)
        if m.detail:
            for dx in (-.23,.23):
                pane(x+dx,13.53,.038,2.09,.30,iron)
            for z in (14.24,15.34):
                pane(x,z,1.34,.035,.30,iron)
    # Setback glazing and shaded yard elevation.
    front(0,16.98,6.9,1.96,-3.96,iron,.12)
    for i in range(-3,4):
        x = i*.96
        pane(x,17.08,.89,1.76,-3.92,light(x,17.08,"688293",4.04))
    for z in (4.8,8.52,13.45,17.28):
        for x in (-2.4,0,2.4):
            block(x,30.43,z,1.46,.08,2.1,iron)
            block(x,30.49,z+.1,1.27,.055,1.9,light(x,z,"505c60",30.4))
            if m.detail:
                block(x,30.52,z+1.2,1.31,.06,.07,edge)
                block(x,30.5,z-.1,1.63,.2,.11,shade)

    # Dark square curb near the street and a pale service enclosure aft.
    block(-.35,10.4,19.96,2.85,2.85,.26,edge)
    block(-.35,10.4,20.22,2.54,2.54,.08,glass("414b53"))
    block(1.64,21.9,19.96,3.6,6.1,1.94,metal("a69e93"))
    block(1.64,21.9,21.9,3.8,6.3,.16,"c6bfb2")
    block(-2.32,25,19.96,2,3.6,.86,edge)
    if m.detail:
        for i in (-1,1):
            block(-.35+i*.46,10.4,20.3,.055,2.54,.05,edge)
            m.column(X-2.32,F+25+i*.82,20.82,.65,.09,iron,10)
            m.column(X-2.32,F+25+i*.82,20.91,.21,.06,edge,8)
        for i in range(5):
            block(1.6,18.82,20.54+i*.16,2.42,.09,.075,edge)
