"""Hudson Street loft, local X running from storefront into the block."""
from art import brick, metal, glass, room_window

X, Y = 10.2643, 3.871
PLACE = dict(name="40 Hudson Street", at=[-74.00881535, 40.71713495],
             group="building", angle=-8.02435, view=[-6, 0, 12.6, 20.55, 61, 88],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(-10.263, 2.98), (10.263, 2.98),
                           (10.263, 3.8708), (-10.263, 3.8708)]])

stone = "c5bdaf"
edge = "e1d8c6"
shade = "8e887f"
iron = metal("b6af9e")
dark = metal("423f3d")
roof = "57585a"


def build(m):
    # Three CityGML terraces registered to the lot edges.
    masonry = brick("997362")
    west = [(-X,-Y), (-7,-Y), (-7,-.91), (-3.89,-.91), (-3.89,Y), (-X,Y)]
    high = [(-7,-Y), (3.78,-Y), (3.78,-.25), (2.81,-.25),
            (2.81,Y), (-3.89,Y), (-3.89,-.91), (-7,-.91)]
    east = [(3.78,-Y), (X,-Y), (X,Y), (2.81,Y), (2.81,-.25), (3.78,-.25)]
    m.box(0,0,0,2*X,2*Y,22.5,masonry,top=False,bottom=False)
    m.cap(east,22.5,roof)
    m.prism(west,22.5,23.1,masonry,cap="978777")
    m.prism(high,22.5,26.1,"807973",cap=roof)
    front(m, m.wall((-X,Y),(-X,-Y)))
    back = m.wall((X,-Y),(X,Y))
    for z in (1,5.6,9.4,13.15,16.9,20.3):
        for s in (1.48,Y,6.26):
            back.panel(s,z,1.55,1.93,dark)
            back.panel(s,z+.09,1.35,1.75,room_window("546571",*back.pt(s,z)),.075)
            if m.detail:
                back.box(s,z-.09,1.75,.24,.13,shade,.07)
                back.panel(s,z+.91,1.4,.08,iron,.11)
    terraces(m)


def front(m,w):
    # s runs from north to south as seen from across Hudson.
    def trim(s,z,width,h,color,reach):
        w.box(s,z,width,reach,h,color,reach/2)

    def pane(s,z,width,h,tone,split=False):
        w.panel(s,z,width,h,dark,.055)
        w.panel(s,z+.07,width-.12,h-.14,room_window(tone,*w.pt(s,z)),.095)
        if m.detail and split:
            w.box(s,z+h*.49,width,.075,.085,dark,.125)

    trim(Y,0,7.73,23.1,"777378",.028)
    # Two wood double doors flank the wide display window.
    for side in (-1,1):
        s = Y+side*2.55
        trim(s,.04,1.73,3.31,"825335",.14)
        for dx in (-.41,.41):
            w.panel(s+dx,.48,.66,2.69,glass("354349"),.17)
            if m.detail:
                w.box(s+dx,.14,.63,.07,.23,"69402e",.17)
                w.box(s+dx*.27,1,.045,.08,.46,iron,.22)
        pane(s,3.41,1.65,.74,"43474b")
        pane(s,5.2,1.65,2.8,"75777a")
        trim(Y+side*1.59,.03,.2,8.04,iron,.21)
        trim(Y+side*3.6,0,.51,8.2,stone,.25)
        if m.detail:
            for j in range(14):
                w.box(Y+side*3.6,.47+j*.55,.14,.06,.14,edge,.28)
                w.panel(Y+side*3.6,.5+j*.55,.08,.08,shade,.33)
    pane(Y,.84,2.96,3.33,"463f3c")
    trim(Y,.68,3.05,.16,edge,.23)
    trim(Y,4.21,3.12,.92,"403f43",.19)
    for s in (Y-.74,Y+.74):
        pane(s,5.2,1.47,2.8,"5a6970")
    trim(Y,5.18,.085,2.82,iron,.17)
    for z,width,h,d in [(3.33,6.73,.08,.16),(5.1,6.7,.1,.23),
                         (8,7.66,.22,.28),(8.22,7.73,.14,.41)]:
        trim(Y,z,width,h,edge,d)
    if m.detail:
        w.box(Y,7.35,3,.065,.08,iron,.13)
        for j in range(20):
            w.panel(.45+j*.36,8.05,.095,.095,shade,.31)

    # Fluted colossal pilasters enclose three tiers of four lights.
    for side in (-1,1):
        s = Y+side*3.37
        trim(s,8.36,.96,.64,stone,.24)
        trim(s,9,.96,.19,edge,.37)
        trim(s,9.19,.84,9.76,stone,.27)
        trim(s,18.95,.98,.32,edge,.35)
        if m.detail:
            for j in range(-3,4):
                w.panel(s+j*.103,9.29,.052,9.55,shade,.29)
            for j in range(-2,3):
                w.box(s+j*.16,18.99,.085,.08,.17,shade,.37)
    for i,z in enumerate((9.12,12.91,16.69)):
        for j in range(4):
            s = Y+(j-1.5)*1.5
            pane(s,z,1.38,2.53,("819498","697e86","879a9c")[(i+j)%3],True)
        for s in (Y-1.5,Y,Y+1.5):
            trim(s,z,.16,2.53,iron,.19)
            if m.detail:
                trim(s,z+2.35,.28,.16,edge,.24)
                trim(s,z+.02,.24,.12,stone,.22)
        trim(Y,z-.12,5.99,.12,stone,.23)
        trim(Y,z+2.53,5.99,1.14 if i<2 else 1.29,"8c898b",.17)

    # Attic openings separated by broad panelled piers.
    for s in (Y-2.33,Y,Y+2.33):
        pane(s,20.51,1.38,1.74,"647983")
    for s in (.41,Y-1.165,Y+1.165,7.332):
        trim(s,20.51,.81,1.74,stone,.23)
        if m.detail:
            w.panel(s,20.63,.63,1.5,shade,.255)
            w.panel(s,20.7,.52,1.36,stone,.28)
            for z in (20.98,21.39,21.8):
                w.box(s,z-.1,.21,.08,.2,edge,.32)
    for z,h,d,c in [(22.25,.14,.31,edge),(22.39,.66,.22,stone),
                    (23.05,.15,.36,edge),(23.2,.41,.3,shade),
                    (23.61,.16,.72,stone),(23.77,.13,.84,edge)]:
        trim(Y,z,7.74,h,c,d)
    m.box(-X+.12,0,23.1,.25,7.74,.8,stone)
    if m.detail:
        for j in range(16):
            trim(.27+.48*j,23.22,.19,.39,stone,.62)
        for j in range(8):
            s = .51+j*.96
            for k in range(-3,4):
                w.box(s+k*.12,22.51+.028*k*k,.13,.075,.09,edge,.26)


def terraces(m):
    for sign in (-1,1):
        m.box(-8.63,sign*3.78,23.1,3.26,.16,.47,stone)
        m.box(7.03,sign*3.78,22.5,6.46,.16,.47,stone)
    m.box(10.17,0,22.5,.18,7.74,.47,stone)
    # Glazed atrium toward the front deck and a narrow upper rooflight.
    atrium = m.wall((-3.89,3.65),(-3.89,-.8))
    for j in range(4):
        atrium.panel(.56+j*1.1,23.24,1.02,2.53,glass("465963"))
    m.box(-.49,2.17,26.1,5.88,.86,.21,iron)
    m.box(-.49,2.17,26.31,5.66,.67,.06,glass("465760"))
    m.box(1.76,-2.49,26.1,3.3,2.06,1.55,"68676a")
    m.box(1.76,-2.49,27.65,3.44,2.18,.12,"92918d")
    for i in range(3):
        x = 4.78+i*1.42
        m.box(x,-2.75,22.5,1.14,1.31,.84,"b2afa7")
        m.column(x,-2.75,23.34,.38,.08,dark,10)
    if m.detail:
        for i in range(10):
            m.box(-3.11+i*.58,2.17,26.37,.047,.71,.045,iron)
        for i in range(16):
            m.box(-9.92+i*.37,1.3,23.1,.034,4.69,.025,"716457")
        for i in range(5):
            m.box(1.76,-1.44,26.36+i*.21,2.65,.09,.09,dark)
