"""817 Broadway at East Twelfth, Manhattan."""
from art import ashlar, brick, glass, metal, room_window

SE = (19.3327, -13.3477)
NE = (21.3797, -.9545)
NW = (-13.0459, 18.1931)
SW = (-18.2558, -9.9248)
PLAN = [SE, NE, NW, (-17.2627, -4.565), SW, (-11.4813, -11.7758),
        (-10.5934, -6.3928), (-8.3804, -6.9071)]
PLACE = dict(name="817 Broadway Building", at=[-73.99152352, 40.73319539],
             angle=0, group="building", view=[0, 0, 30, 18.73, 43, -128],
             detail=52, replace=[[0, 0, 2, 2]],
             buildingCut=[[(-17.8, -7.5), (-17.37, -7.5), (-12.7, 17.9), (-13.08, 17.99)],
                          [(0, -8.852), (19.33, -13.344), (19.33, -13.24), (0, -8.75)]])

STONE = 'd9c3a5'
LIGHT = 'efdbb8'
CLAY = 'b18c69'
IRON = metal('39393b')
SHADE = '725846'
SILLS = [18.75 + 3.85*i for i in range(7)]


def street(m, w, n):
    length = w.length
    mid = length/2
    step = (length-1.1)/n
    def bay(i):
        return .55 + step*(i+.5)

    w.panel(mid, 0, length, 18.1, ashlar(STONE), .012)
    w.panel(mid, 18.1, length, 42.7, brick('d5bb99'), .012)
    # The restored storefront spans former piers at the acute corner.
    groups = [(0, 3)] if n == 3 else [(0, 2), (2, 2)] + [(i, 1) for i in range(4, n)]
    for start, count in groups:
        s = bay(start+(count-1)/2)
        width = count*step-.98
        w.panel(s, .15, width, 9.1, IRON, .055)
        for i in range(count):
            x = bay(start+i)
            span = width/count
            for z, h in [(.28, 4.7), (6.35, 2.72)]:
                w.panel(x, z, span-.13, h, room_window('56717b', *w.pt(x, z)), .105)
            if m.detail:
                w.panel(x, 3.8, span, .11, IRON, .16)
                if start in (6, 9) or (n == 3 and i == 1):
                    w.panel(x, .18, span-.28, 3.5, IRON, .17)
                    for sign in (-1, 1):
                        w.panel(x+sign*.21*span, .28, span*.36, 3.2, glass('405460'), .22)
                    w.box(x, 3.72, span+.36, 1.05, .17, IRON, .49)

    for i in range(n):
        s = bay(i)
        w.panel(s, 10.4, 2.38, 7.16, IRON, .055)
        for z in (10.54, 14.78):
            w.panel(s, z, 2.15, 2.64, room_window('586879', *w.pt(s, z)), .105)
            if m.detail:
                w.panel(s, z+1.18, 2.15, .115, IRON, .16)
        for row, z in enumerate(SILLS + [46.7, 50.54]):
            arched = row in (6, 8)
            paint = room_window('566678', *w.pt(s, z))
            if arched:
                w.arch(s, z-.19, 2.84, 3.81, CLAY, .066, 8)
                w.arch(s, z-.1, 2.24, 3.31, IRON, .12, 8)
                w.arch(s, z, 1.99, 3.05, paint, .18, 8)
                if m.detail:
                    w.box(s, z+3.16, .33, .27, .56, LIGHT, .2)
            else:
                if m.detail:
                    w.panel(s, z-.12, 2.23, 2.98, IRON, .065)
                w.panel(s, z, 2, 2.7, paint, .12)
            if m.detail:
                w.panel(s, z+(1.66 if arched else 1.25), 2, .12, IRON, .235)
                if row:
                    w.panel(s, z-.92, 2.14, .59, CLAY, .119)
                    w.panel(s, z-.82, 1.84, .38, STONE, .17)
                    w.box(s, z-.88, .43, .2, .47, LIGHT, .22)
        for side in (-1, 1):
            x = s+side*step/4
            w.panel(x, 55.56, 1.05, 2.86, room_window('475363', *w.pt(x, 55.56)), .09)
            w.arch(x, 59.57, .8, .91, SHADE, .08, 5)
            if m.detail:
                w.box(x, 60.64, 1.45, .52, .28, LIGHT, -.08)
    # Folded piers run to the spring line. Smaller shafts frame the upper arcade.
    for i in range(n+1):
        x = bay(i-.5)
        m.prism([w.xy(x-.66), w.xy(x, .49), w.xy(x+.66)], 18.42, 44.09, brick('dec6a7'))
        w.box(x, 43.21, 1.48, .67, .53, LIGHT, .15)
        m.column(*w.xy(x, .21), 46.24, .4, 7.16, STONE, 8)
        w.box(x, 53.21, 1.04, .86, .58, LIGHT, .19)
        if m.detail:
            for j in range(13):
                w.panel(x, 10.58+.54*j, 1.29, .061, CLAY, .08)
            for dx in (-.34, .34):
                w.box(x+dx, 17.4, .33, .9, .6, STONE, .41)
            w.box(x, 55.29, .57, .35, 3.24, STONE, .13)
    for z, depth in [(9.55,.54), (18,.96), (45.62,.89), (54.65,.54), (58.96,1.04)]:
        w.box(mid, z, length+.32, depth+.1, .36, LIGHT, depth/2)
        if m.detail:
            w.box(mid, z-.3, length+.14, depth*.72, .29, CLAY, depth*.32)
            w.box(mid, z+.36, length+.48, depth+.24, .14, STONE, depth/2)
    if m.detail:
        for i in range(n*5):
            w.box((i+.5)*length/(5*n), 58.42, .33, .54, .26, LIGHT, .21)
        w.box(mid, 19.36, length, .09, .1, IRON, .87)
        for i in range(n*3):
            w.panel((i+.5)*length/(3*n), 18.48, .085, .92, IRON, .87)


def service(m, w, groups):
    for start, count in groups:
        for i in range(count):
            s = start+2.08*i
            for z in SILLS[2:] + [46.7, 50.54, 55.56]:
                w.panel(s, z, 1.3, 2.29, room_window('505962', *w.pt(s, z)), .06)
                if m.detail:
                    w.panel(s, z+2.3, 1.57, .18, STONE, .1)
                    w.panel(s, z+1.09, 1.3, .12, IRON, .11)


def roof(m):
    # Low service parapet and terrace safety rails.
    for a,b in [(NW, SW), (SW, PLAN[5]), (PLAN[5], PLAN[6]), (PLAN[6], SE)]:
        edge = m.wall(a,b)
        edge.box(edge.length/2,60.8,edge.length,.25,.45,CLAY,-.14,STONE)
    for a,b in [(SE, NE),(NE, NW)]:
        edge = m.wall(a,b)
        edge.box(edge.length/2,60.8,edge.length-.8,.25,.22,STONE,-.45)
        if m.detail:
            edge.box(edge.length/2,61.82,edge.length-1,.083,.09,IRON,-.49)
            count = round(edge.length/2)
            for i in range(count+1):
                edge.box(.5+i*(edge.length-1)/count,61.02,.074,.074,.8,IRON,-.49)
    casing = metal('88827c')
    for ring, top in [
        ([(-15.28,3.2),(-10.91,2.37),(-9.62,9.32),(-14,10.11)],63.5),
        ([(-14.54,-10.66),(-11.73,-11.39),(-10.85,-6.2),(-13.32,-5.55)],63.7),
        ([(5.48,-7.05),(11.58,-8.45),(11.26,-9.91),(14.53,-10.66),
          (15.37,-7.05),(5.98,-4.88)],63.8)]:
        m.prism(ring, 60.8, top, casing, 'c6c1b7')
    m.column(-15.6,-7.15,60.8,1.79,4.98,'906d51',14)
    m.column(-15.6,-7.15,65.78,1.94,.82,'70594a',14,.07)
    m.box(-3,-5.72,60.8,6.84,3.27,1.85,casing,-.229)
    for x,y in [(-4.63,-5.34),(-1.37,-6.1)]:
        m.column(x,y,62.65,1.27,.29,'bdbbb4',12,cap=IRON)
        m.column(x,y,62.94,.41,.1,casing,8)
    for x,y in [(-.86,3.48),(4.38,.58)]:
        m.box(x,y,60.8,3.4,4.65,.68,metal('666663'),-.508)
    if m.detail:
        entry = m.wall((-10.91,2.37),(-9.62,9.32))
        entry.panel(3.5,60.85,2.1,2.25,IRON,.04)
        for x in (3,4):
            entry.panel(x,61.15,.81,1.78,glass('536773'),.09)
        for z in (61.5,63,64.5,65.62):
            m.column(-15.6,-7.15,z,1.82,.084,IRON,14,cap=False)
        for x,y in [(-12.57,5.51),(12.8,-8.69),(-12.57,-8.53)]:
            m.box(x,y,63.8 if x>0 else (63.5 if y>0 else 63.7),1.63,2.7,.35,casing,-.18)
        w = m.wall(NE,NW)
        for i in (2,5,30,33,36):
            w.box(i,60.8,2.24,.86,.62,'997055',-1.65)
            w.box(i,61.42,2.14,.76,.38,'65734f',-1.65)


def build(m):
    m.prism(PLAN, 0, 60.8, brick('927564'), 'c9bfb0')
    street(m, m.wall(SE, NE), 3)
    street(m, m.wall(NE, NW), 10)
    service(m, m.wall(NW, SW), [(2.35,4),(13.5,2)])
    south = m.wall(PLAN[6], SE)
    service(m, south, [(20.1,5)])
    for z in (45.62,58.96):
        south.box(south.length-.78,z,1.8,.83,.36,LIGHT,.36)
    for s in (25.51,25.81):
        m.column(*south.xy(s,.14), 0, .113, 61.15, metal('958476'), 6)
    roof(m)
