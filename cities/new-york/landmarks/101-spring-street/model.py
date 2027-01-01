"""Nicholas Whyte's corner loft, with the long Mercer elevation facing local west."""
from art import brick, glass, metal, room_window

SW = (-3.9989, -11.713)
SE = (3.79384, -12.02567)
NE = (4.18, 11.61424)
NW = (-3.9854, 11.74938)
BEND = (-3.9989, 10.92291)
RING = [SW, SE, (3.80366, -11.42421), (3.83333, -9.60617),
        (4.12272, 8.10936), NE, NW, BEND]

PLACE = dict(name="Judd Foundation – 101 Spring Street", group="building",
             at=[-73.9993799, 40.72352083], angle=-32.372575,
             view=[0, 0, 11.5, 20.02, 50, 75], replace=[[0, 0, 2, 2]],
             buildingCut=[
                 [(-3.55, 10.76), (4.164, 10.76), (4.178, 11.613), (-3.55, 11.741)],
                 [(3.77, -11.39), (3.803, -11.39), (4.122, 8.11), (4.06, 8.11)]])

IRON = '90959b'
EDGE = 'b7bdc1'
SHADE = '505860'
STEEL = '404850'
FLOORS = (0, 5.65, 10.25, 14.46, 18.55, 22.42)


def opening(m, wall, s, z, width, height, level, pane):
    # Rounded shoulders on II and IV, clipped ears on III and inward
    # scrolls flanking the shorter uppermost sashes.
    r = width / 2
    head = z + height
    curve = [(0, .42), (.03, .26), (.12, .12), (.26, .03), (.42, 0)]
    if level == 2:
        curve = [(0, .22), (.13, .22), (.13, .09), (.22, .09), (.22, 0)]
    if level == 4:
        curve = [(0, .4), (.2, .35), (.35, .2), (.4, 0)]
    if not m.detail:
        curve = [curve[0], curve[-1]]
    wall.panel(s, z, width, height-curve[0][1], pane, .045)
    for sign in (-1, 1):
        def pt(pair, outer=False):
            x, y = pair
            return wall.pt(s + sign*(r-x+.065*outer), head-y+.065*outer, .045+.068*outer)
        arc = curve + [(r, 0)]
        for a, b in zip(arc, arc[1:]):
            p, q = pt(a), pt(b)
            m.tri(wall.pt(s, head-curve[0][1], .045), p, q, pane)
            if m.detail:
                m.quad(p, q, pt(b, True), pt(a, True), SHADE)
                if level in (1, 3):
                    m.beam(pt(a, True), pt(b, True), .052, EDGE, 4)
        if m.detail:
            wall.panel(s+sign*(r+.035), z, .07, height-curve[0][1], SHADE, .095)
    wall.panel(s, z+height*.49, width, .077, STEEL, .081)
    if m.detail and level:
        wall.panel(s, z, .039, height, SHADE, .08)


def base(w, s, width, i, long):
    door = (i == 1) if long else (i != 0)
    shutter = long and i in (0, 2, 3, 6, 7)
    if shutter:
        w.panel(s, .12, width, 3.32, '727c86', .11)
        for j in range(4):
            c = s + width*(j-1.5)/4
            w.panel(c, .94, .29, 2.18, SHADE, .14)
            w.panel(c, .96, .24, 2.1, IRON, .155)
        for j in range(11):
            w.panel(s+(j-5)*width/12, 3.44, .043, 1.4, IRON, .118)
    if door:
        w.panel(s, .14, width, .84, SHADE, .117)
        w.panel(s, .18, .135, 3.95, IRON, .13)
        for h in (2.67, 4.06):
            w.panel(s, h, width, .13, IRON, .132)
        w.box(s, .02, width, .32, .14, SHADE, .17)
        for side in (-1, 1):
            w.panel(s+side*.105, 1.16, .044, .38, 'c0a57c', .155)
    else:
        w.panel(s, .15, width, .48, STEEL, .17)
        for h in (.12, .62):
            w.box(s, h, width, .2, .08, IRON, .11)


def elevation(m, w, n):
    long = n == 10
    length = w.length
    pitch = (length-.48)/n
    for f, (lo, hi) in enumerate(zip(FLOORS, FLOORS[1:])):
        w.panel(length/2, lo, length, hi-lo, IRON, .018)
        for i in range(n):
            s = .24 + pitch*(i+.5)
            sill = lo+.17 if f else .73
            width = pitch - (.54 if f else .32)
            pane = room_window(('435562','536673','647581')[(i+2*f)%3], *w.pt(s, sill))
            if not f and long and i in (0, 2, 3, 6, 7):
                pane = glass('384550')
            opening(m, w, s, sill, width, hi-.62-sill, f, pane)
            if not f:
                base(w, s, width, i, long)
        for i in range(n+1):
            s = .24+i*pitch
            if m.detail:
                r = .205 if f else .144
                m.column(*w.xy(s,.125), lo+.12, r, hi-lo-1.09, IRON, 8)
                w.box(s, lo+.02, 2*r+.09, .34, .22, EDGE, .16)
                w.box(s, hi-1.08, 2*r+.085, .39, .165, EDGE, .15)
                w.panel(s, lo+.32, .059, hi-lo-1.46, EDGE, r+.143)
                # Cast bosses between the arch mouldings
                m.quad(*[w.pt(s+x, hi-.56+y, .16) for x,y in
                         ((0,-.118),(.112,0),(0,.118),(-.112,0))], EDGE)
            else:
                w.panel(s, lo+.12, .26, hi-lo-.84, EDGE, .18)
        w.box(length/2, hi-.27, length, .4, .17, SHADE, .18)
        w.box(length/2, hi-.1, length, .56, .154, EDGE, .25)
        if m.detail and f in (1, 3):
            for j in range(n*4):
                w.box((j+.5)*length/(n*4), hi-.36, .113, .33, .105, IRON, .19)
        if f in (1, 3):
            peaks = ([1,2,3,6,7,8] if f == 1 else [2,7]) if long else ([0,1,2] if f == 1 else [1])
            for i in peaks:
                s = .24+(i+.5)*pitch
                a,b,c = [w.pt(s+x, hi+z, .444) for x,z in ((-pitch/2,0),(pitch/2,0),(0,.46))]
                m.tri(a,b,c,SHADE)
                for end in (a,b):
                    m.beam(end,c,.068,EDGE,4)
    w.box(length/2, 22.48, length, .23, .48, IRON, .11)
    for j in range(2*n+1):
        s = .24+j*pitch/2
        offsets = (-.14,.14) if j%2 == 0 and m.detail else (0,)
        for dx in offsets:
            w.box(s+dx,22.55,.129,.48,.4,SHADE,.285)
            if m.detail:
                w.box(s+dx,22.79,.154,.45,.165,EDGE,.364)
    w.box(length/2,22.94,length,.76,.26,EDGE,.35)
    if m.detail:
        w.panel(length/2,23.02,length,.063,SHADE,.745)


def escape(m, w):
    # Return landings and a horizontal counterbalanced lower flight.
    w.box(18.26,3.48,7.0,.84,.1,STEEL,.76)
    for height in (3.94, 4.28):
        w.box(18.26,height,7,.046,.04,STEEL,1.16)
    for k in range(8):
        w.box(14.76+k,3.58,.042,.045,.74,STEEL,1.16)
    for j,z in enumerate(FLOORS[1:-1]):
        start = 16.1 if j < 3 else 18.5
        end = 23.24
        w.box((start+end)/2,z-.12,end-start,1.12,.13,STEEL,.69)
        for height in (.5,1.01):
            w.box((start+end)/2,z+height,end-start,.055,.045,STEEL,1.23)
        for s in (start,end):
            w.box(s,z+1, .05,1.12,.05,STEEL,.68)
            w.box(s,z,.05,.05,1,STEEL,.19)
        count = round((end-start)*4) if m.detail else 6
        for k in range(count+1):
            w.box(start+(end-start)*k/count,z,.034,.04,1,STEEL,1.23)
        l, bottom, r = (19.98,3.58,21.48) if not j else (17.35,FLOORS[j],21.96)
        for out in (.39,1.11):
            m.beam(w.pt(l,bottom,out),w.pt(r,z,out),.095,STEEL,4)
            if m.detail:
                m.beam(w.pt(l,bottom+.83,out),w.pt(r,z+.83,out),.031,STEEL,4)
        if m.detail:
            for k in range(15):
                t = k/15
                w.box(l+(r-l)*t,bottom+t*(z-bottom),.25,.76,.046,SHADE,.75)


def build(m):
    m.prism(RING, -.18, 22.73, brick('896e60'), cap='bcbab2')
    # The triangle clipper leaves open cuts above our parapet. Close just
    # the vertical cross-sections on the lot line, without extending roofs.
    def joint(a, b, h, base=22.73):
        m.quad((*a,base), (*b,base), (*b,h), (*a,h), '97857b')
    joint((3.803,-11.39), (4.122,8.11), 25.1)
    joint((-3.397,11.738), (4.178,11.613), 27.3)
    joint((-1.508,11.707), (2.236,11.645), 29.7, 27.3)
    elevation(m, m.wall(SW, SE), 3)
    mercer = m.wall(NW, SW)
    elevation(m, mercer, 10)
    escape(m, mercer)
    for w in (m.wall(SE,NE),m.wall(NE,NW)):
        w.box(w.length/2,22.73,w.length,.18,.47,'938e85',-.102)
    m.box(-1.63,-4.49,22.73,4.15,14.05,.17,'ab9379')
    if m.detail:
        for k in range(15):
            m.box(-3.51+k*.27,-4.49,22.9,.022,14,.018,'857767')
    m.box(2.19,1.81,22.73,2.64,17.98,.32,'777872')
    for y in (1.1,3.35,5.6,7.85):
        m.box(2.12,y,23.05,2.12,1.92,.88,metal('a5a7a3'))
        for x in (1.63,2.61):
            m.column(x,y,23.93,.404,.103,STEEL,8)
            if m.detail:
                m.column(x,y,24.033,.165,.034,IRON,8)
    m.box(2.12,-4.79,23.05,1.82,3.56,.23,glass('689094'))
    m.box(.49,9.62,22.73,1.68,2.27,1.62,'817d77')
    m.box(.49,9.62,24.35,1.78,2.37,.12,'c2c1b9')
    if m.detail:
        m.box(3.46,2.1,23.08,.24,16.69,.39,EDGE)
        for y in (-6,-5,-4):
            m.box(2.12,y,23.28,1.85,.07,.055,EDGE)
