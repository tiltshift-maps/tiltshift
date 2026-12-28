"""Spring Street loft. Local X runs along the storefront toward Broadway."""
from art import brick, glass, metal, room_window

PLACE = dict(name="99 Spring Street", at=[-73.99931097, 40.72346921],
             group="building", angle=-33.320578, view=[0, -8, 15, 20.34, 37, 67],
             replace=[[0, 0, 1, 1]],
             buildingCut=[[(3.90, -9.767), (4.026, -9.767),
                           (4.022, 9.767), (3.90, 9.767)]])

F = -9.768
iron = metal("393639")
edge = metal("58504a")
rail = metal("32343a")
stone = "b7aca1"
sills = [5.18, 9.54, 13.54, 17.24, 20.65]


def build(m):
    plan = [(-4.022, F), (-3.069, F), (4.0265, F), (4.0223, -F),
            (-4.0261, -F), (-4.0223, -7.95)]
    m.prism(plan, 0, 25.14, brick("b67859"), cap="ccc8bf")
    box = m.box

    def front(x, z, w, h, color, out=.1, depth=.1):
        box(x, F-out+depth/2, z, w, depth, h, color)

    # Tall display, double doors with transom, dark service bay.
    front(0, 0, 8, 4.66, rail, .045)
    front(-2.52, .49, 2.12, 3.25, glass("896955"), .085)
    front(2.52, .18, 2.12, 3.64, glass("282932"), .085)
    front(0, 2.85, 2.1, .78, glass("45515a"), .08)
    for sign in (-1, 1):
        x = sign*.52
        front(x, .13, 1, 2.6, edge, .09)
        front(x, .44, .81, 2.12, glass("6d7375"), .13)
        if m.detail:
            front(sign*.14, 1, .047, .59, metal("c59d69"), .22)
    front(0, 0, 2.2, .12, stone, .34, .46)
    front(-2.52, 3.06, 2.2, .09, iron, .16)
    for x in (-3.78, -1.26, 1.26, 3.78):
        front(x, 0, .33, 4.1, iron, .23, .28)
        for z in (.22, 3.85):
            front(x, z, .42, .14, edge, .31, .32)
        if m.detail:
            front(x, .43, .18, 3.33, edge, .26)
            for z in (1.91, 2.06):
                front(x, z, .36, .065, rail, .32)
    front(0, 4.1, 7.88, .53, iron, .24, .29)
    front(0, 4.63, 8, .14, edge, .5, .56)
    front(-3.74, 2.61, .075, .61, rail, 1.18, 1)

    def hood(x, z):
        # Elliptical segment with a stepped lip and dropped ends.
        for i in range(-3, 3):
            a, b = i/3, (i+1)/3
            za, zb = z+.27*(1-a*a), z+.27*(1-b*b)
            l, r = x+.96*a, x+.96*b
            for dh, rise, out, paint in [(0, .17, .26, iron), (.17, .075, .34, edge)]:
                if not m.detail and dh:
                    continue
                y = F-out
                p, q = (l, y, za+dh), (r, y, zb+dh)
                u, v = (l, y, za+dh+rise), (r, y, zb+dh+rise)
                m.quad(p, q, v, u, paint)
                m.quad(u, v, (r, F, v[2]), (l, F, u[2]), paint)
                if m.detail:
                    m.quad(q, p, (l, F, p[2]), (r, F, q[2]), iron)
        if m.detail:
            for dx in (-.87, .87):
                front(x+dx, z-.19, .17, .31, iron, .24, .26)
                front(x+dx, z-.12, .11, .11, edge, .3)
            front(x, z+.11, .15, .25, edge, .37, .25)

    for i, (z, h) in enumerate(zip(sills, (3.05, 2.72, 2.48, 2.21, 1.95))):
        for x in (-2.49, 0, 2.49):
            pane = room_window("61737b", x, F-.12, z+h/2)
            front(x, z, 1.42, h, iron, .076)
            front(x, z+.09, 1.2, h-.16, pane, .12)
            front(x, z-.12, 1.72, .15, edge, .32, .34)
            hood(x, z+h-.06)
            if m.detail:
                front(x, z+.09, .048, h-.16, iron, .163)
                front(x, z+h*.56, 1.23, .087, iron, .18)
                for dx in (-.72, .72):
                    front(x+dx, z-.29, .16, .18, iron, .24, .27)
                if x == 2.49 and i in (1, 3, 4):
                    front(x, z+.04, .81, .27, metal("8e8880"), .39, .29)
                    front(x, z+.1, .68, .15, rail, .42)
            box(x, -F+.045, z, 1.29, .11, h-.21,
                room_window("586970", x, -F, z))
            if m.detail:
                box(x, -F+.12, z+h*.43, 1.32, .08, .09, iron)
                box(x, -F+.1, z-.14, 1.57, .25, .14, stone)

    # Heavy bracketed crown and dentil band.
    for z, h, depth, paint in [(23.33,.12,.25,edge), (23.62,.15,.4,edge),
                               (23.77,1.09,.18,iron), (24.86,.18,.88,edge),
                               (25.04,.18,1.02,iron), (25.22,.09,1.08,stone)]:
        front(0, z, 8, h, paint, depth, depth+.02)
    for x in (-3.72,-1.53,-1,1,1.53,3.72):
        front(x,23.77,.29,1.09,edge,.52,.4)
        front(x,24.39,.35,.47,iron,.81,.43)
        if m.detail:
            front(x,24.59,.39,.1,edge,.87,.32)
    if m.detail:
        for i in range(33):
            front((i-16)*.235,23.45,.115,.17,iron,.24,.27)

    # Open fire escape with parallel stair flights and a low cantilever ladder.
    def bar(a, b, r=.032):
        m.beam(a, b, r, rail, 4)

    for i, z in enumerate(sills):
        y = F-1.24
        box(-1.25, y, z-.13, 4.56, .13, .14, rail)
        box(-1.25, y, z+.92, 4.56, .06, .06, rail)
        for x in (-3.49, .99):
            box(x, F-.68, z-.13, .09, 1.16, .14, rail)
            box(x, F-.68, z+.92, .06, 1.16, .06, rail)
            if m.detail:
                bar((x,F-.1,z-.63),(x,y,z))
        for j in range(21 if m.detail else 5):
            x = -3.49+4.48*j/(20 if m.detail else 4)
            box(x, y, z, .031, .034, .92, rail)
        if m.detail:
            for j in range(8):
                box(-1.25, F-.21-.125*j, z-.07, 4.41, .048, .066, rail)
        if i:
            low = sills[i-1]
            for offset in (.37, 1.02):
                bar((.11,F-offset,low),(-2.58,F-offset,z),.093)
                if m.detail:
                    bar((.11,F-offset,low+.82),(-2.58,F-offset,z+.82))
            if m.detail:
                for j in range(1,15):
                    box(.11-2.69*j/15,F-.695,low+(z-low)*j/15,.22,.68,.06,rail)
    for offset in (.5,1.09):
        bar((-3.34,F-offset,3.91),(3.67,F-offset,3.14),.08)
        bar((-2.37,F-offset,5.1),(-.9,F-offset,3.67),.075)
    if m.detail:
        for j in range(22):
            box(-3.25+.32*j,F-.795,3.92-.035*j,.055,.6,.054,rail)

    # Pale membrane, front enclosure, mid-roof lights and rear services.
    for x in (-3.92,3.92):
        box(x,0,25.14,.18,19.53,.36,stone)
    box(0,9.66,25.14,7.65,.2,.36,stone)
    box(1.82,-7.97,25.14,3.19,2.91,2.29,brick("99735f"))
    box(1.82,-7.97,27.43,3.4,3.12,.16,"dad6c9")
    box(1.75,-6.49,25.16,1.05,.09,1.98,edge)
    for x in (-1.66,1.39):
        box(x,-1.91,25.14,2.37,1.34,.32,edge)
        box(x,-1.91,25.46,2.18,1.16,.08,glass("819297"))
        if m.detail:
            for dx in (-.55,0,.55):
                box(x+dx,-1.91,25.54,.055,1.2,.06,stone)
    box(2.2,4.56,25.14,1.94,2.01,1.62,"95877c")
    box(2.2,4.56,26.76,2.07,2.15,.12,"bdb8ac")
    for y in (2.84,6.57,8.14):
        box(-2.44,y,25.14,1.35,1.11,.79,metal("aaa9a2"))
        m.column(-2.44,y,25.93,.42,.09,rail,10)
        if m.detail:
            m.column(-2.44,y,26.02,.14,.04,stone,8)
