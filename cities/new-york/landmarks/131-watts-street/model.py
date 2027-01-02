"""Franklin Baylies' corner warehouse, with its later residential roof."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window

PLACE = dict(name="Samuel Wilde’s Sons & Co. Building", group="building",
             at=[-74.00967039, 40.72399551], angle=-7.717,
             view=[1, 1, 13, 19.62, 55, -121], replace=[[0, 0, 2, 2]])

# Local X follows Watts. The small southwest recess separates the rear walls.
plan = [(-7.483, -4.030), (9.131, -4.030), (9.131, 3.875),
        (-9.548, 3.875), (-9.548, -2.269), (-7.483, -2.269)]
clay = brick("ae6049")
trim, brown, sand = "bc755a", "79463b", "c69775"
iron, sash = metal("383638"), "302f34"


def arcade(m, w, s, z, pane):
    steps = 12 if m.detail else 6

    def polar(i, r, offset):
        a = pi*i/steps
        return w.pt(s+r*cos(a), z+r*sin(a), offset)

    for i in range(steps):
        m.tri(w.pt(s, z, .106), polar(i, .59, .106), polar(i+1, .59, .106), pane)
        for a, b, d, color in [(.59, .69, .12, sash), (.69, .87, .14, trim)]:
            m.quad(polar(i, a, d), polar(i, b, d), polar(i+1, b, d),
                   polar(i+1, a, d), color)
        if m.detail:
            m.quad(polar(i, .87, .14), polar(i, .87, .01),
                   polar(i+1, .87, .01), polar(i+1, .87, .14), brown)
            m.wire(polar(i, .81, .15), polar(i, .87, .15), .018, brown)
    w.panel(s, z-.065, 1.34, .11, sash, .155)


def facade(m, w, long):
    L = w.length
    bays = [1.5, 3.38, 6.58, 9.34, 12.10, 15.3, 17.18] if long else [1.5, 3.95, 6.4]
    piers = [.33, 4.77, L-4.77, L-.38] if long else [.38, L-.33]

    def band(z, h, depth, color):
        w.box(L/2, z, L, depth+.03, h, color, (depth-.03)/2)

    for s in piers:
        w.box(s, 4.96, .62, .105, 18.82, clay, .03)
        for z in (20.36, 23.37, 25.72):
            w.box(s, z, .73, .26, .16, trim, .08)
        w.box(s, 25.08, .64, .43, .64, clay, -.06)
        if m.detail:
            for j in range(4):
                w.box(s, 5.52+j*.73, .68, .17, .105, brown, .06)

    for z,h,d,c in [(4.69,.32,.16,brown),(8.47,.21,.22,brown),
                    (19.95,.35,.18,brown),(20.30,.14,.26,trim),
                    (21.85,.12,.10,trim),(23.58,.21,.19,brown),
                    (24.09,.36,.32,brown),(24.45,.13,.46,trim),
                    (25.19,.10,.12,trim)]:
        band(z,h,d,c)
    if m.detail:
        for z in (8.33, 19.82, 23.46, 24.03):
            band(z,.075,.235,trim)
        n = round(L/.56)
        for i in range(n):
            s = (i+.5)*L/n
            w.box(s,23.77,.21,.32,.31,trim,.13)
            w.box(s,23.96,.29,.39,.115,sand,.16)
            w.box(s,23.36,.13,.17,.11,brown,.07)

    for row,z in enumerate([5.36,9.08,12.85,16.6,20.5]):
        if row in (1,2,3):
            band(z-.12,.105,.125,brown)
        for i,s in enumerate(bays):
            h = 1.43 if row == 4 else 2.39
            color = ("56717b","526370","69838b")[(row*3+i*5+row*i)%3]
            pane = room_window(color,*w.pt(s,z))
            w.panel(s,z-.035,1.38,h+.075,sash,.05)
            w.panel(s,z,1.18,h,pane,.106)
            if row == 4:
                arcade(m,w,s,z+h,pane)
            else:
                for j,c in enumerate((brown,trim,brown)):
                    x = s+(j-1)*.55
                    w.panel(x,z+h+.05,.54,.43,c,.085)
                w.box(s,z+h+.015,.295,.195,.49,sand,.065)
            if m.detail:
                w.box(s,z-.1,1.43,.24,.099,sash,.085)
                w.panel(s,z+h*.52,1.22,.085,sash,.135)
                for side in (-.63,.63):
                    w.box(s+side,z,.082,.16,h,sash,.052)
                if row != 4:
                    w.box(s,z+h-.045,1.32,.21,.085,sash,.055)
                if not row:
                    w.panel(s,z,1.19,.23,iron,.146)

    # The shop turns the corner for just the first pair of Watts bays.
    start, end = (0,4.72) if long else (0,L)
    mid = (start+end)/2
    w.box(mid,4.03,end,.29,.65,iron,.13)
    w.box(mid,4.61,end,.52,.15,sash,.22)
    w.panel(mid,.08,end-.48,3.94,sash,.06)
    n = 2 if long else 3
    pitch = (end-1.38)/n
    for j in range(n):
        s = .69+(j+.5)*pitch
        w.panel(s,.59,pitch-.17,3.02,glass("40565b"),.112)
        w.box(s-pitch/2,.15,.145,.31,3.85,iron,.135)
        if m.detail:
            w.panel(s,3.35,pitch-.1,.10,iron,.155)
            w.panel(s,.64,.07,2.82,iron,.156)
            w.panel(s,.47,pitch-.12,.33,"354343",.15)
    w.box(mid,0,end-.6,.66,.33,iron,.31)
    if not long:
        w.box(mid,.01,L-.93,1.1,.27,sash,.52)
        for j in range(6):
            s=.66+j*(L-1.32)/5
            w.box(s,.26,.06,.06,1.02,iron,1.0)
        for z in (.77,1.25):
            w.box(mid,z,L-1.32,.07,.06,iron,1.0)
        return

    for j in range(5):
        w.box(11.62,.9+j*.765,13.76,.14,.108,brown,.038)
    for s in bays[2:5]:
        w.panel(s,1.29,1.36,2.82,sash,.136)
        w.panel(s,1.4,1.16,2.55,glass("536168"),.17)
        w.box(s,1.21,1.52,.285,.16,sand,.106)
        if m.detail:
            for i in range(-3,4):
                w.panel(s+i*.16,1.39,.038,2.62,iron,.214)
    w.panel(16.23,.12,3.31,3.94,sash,.145)
    w.panel(16.23,.27,1.89,3.18,"522f29",.167)
    for s in (15.83,16.63):
        w.panel(s,.93,.72,2.24,glass("392f31"),.192)
    w.box(16.23,4,4.42,.45,.66,iron,.19)
    w.box(16.23,4.58,4.63,.69,.21,sash,.31)
    w.box(16.23,0,3.62,.97,.25,brown,.46)
    for s in (14.49,17.97):
        w.box(s,.23,.46,.51,3.78,brown,.22)
        w.box(s,3.56,.62,.63,.39,sand,.27)
        w.box(s,3.01,.19,.8,.21,"ffdfab",.39)


def build(m):
    m.prism(plan,0,25.24,clay,cap="baaa96")
    east,north = m.walls(plan)[1:3]
    facade(m,east,False)
    facade(m,north,True)
    for x,y in [(8.79,3.53),(4.39,3.51),(8.77,-3.59)]:
        m.box(x,y,0,.91,.81,1.12,"dbbfa1")
        m.box(x,y,1.12,.865,.78,2.95,clay)
        for z in (1.78,2.56,3.36,3.97):
            m.box(x,y,z,.935,.84,.15,sand)
    # Roof terrace, setback volume and service cluster.
    for w in (east,north):
        n = round(w.length/(1.45 if m.detail else 2.4))
        for i in range(n+1):
            w.box(.12+(w.length-.24)*i/n,25.23,.055,.055,1.04,iron,-.16)
        for z in (25.76,26.21):
            w.box(w.length/2,z,w.length-.2,.06,.055,iron,-.16)
    m.box(-.12,-3.83,25.22,14.5,.29,.38,brown)
    m.box(-9.12,2.99,25.22,.76,1.1,1.62,clay)
    m.box(-9.12,2.99,26.84,.84,1.2,.14,sand)
    m.box(.72,.23,25.2,8.84,3.48,2.22,"857f78")
    m.box(.72,.23,27.42,9.06,3.68,.16,metal("586472"))
    m.box(.72,-1.97,25.21,8.77,1.03,1.71,"ddd9c9")
    m.box(6.59,.19,25.2,2.48,3.64,.33,"e6dac4")
    m.box(6.59,.19,25.53,.93,2.38,.17,"b1b2ab")
    terrace = m.wall((5.14,1.97),(-3.7,1.97))
    for i in range(6):
        s=.85+1.42*i
        terrace.panel(s,25.42,1.29,1.81,room_window("556972",*terrace.pt(s,25.42)))
    for x,y in [(-6.27,.97),(-4.75,.97),(-5.54,-1.02)]:
        m.box(x,y,25.21,1.29,1.54,.93,metal("91999b"))
        if m.detail:
            m.column(x,y,26.14,.49,.08,iron,10)
            for j in range(4):
                m.box(x,y+.77,25.41+j*.15,1.08,.07,.064,"5c6062")
