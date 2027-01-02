"""23 Grove. Street at negative y, east light court on the right."""
from art import brick, metal, glass, room_window

PLACE = dict(name="23 Grove Street", group="building",
             at=[-74.00521494, 40.7327359], angle=23.78877,
             view=[-.2, -13.65, 10.9, 20.34, 32, -30],
             detail=52, replace=[[0, 0, 1.2, 1.2]])

# NYC photogrammetry in the street frame, from the west front corner clockwise.
ring = [(-3.814,-14.044), (-3.813,-7.199), (-2.946,-6.406),
        (-2.946,.028), (-1.971,.028), (-1.971,1.644), (-2.946,1.644),
        (-2.945,5.371), (-3.704,6.429), (-3.704,11.954), (-.243,11.954),
        (-.242,15.632), (3.804,15.632), (3.804,10.56), (2.852,9.039),
        (2.851,2.995), (1.655,2.995), (2.159,2.472), (2.159,.492),
        (1.85,-.096), (2.851,-.096), (2.851,-6.406), (3.391,-7.199),
        (3.391,-11.936), (3.39,-14.044)]

buff = "d2b598"
band = "a88a72"
umber = "785549"
rail = metal("743f39")
iron = metal("443f3e")
sash = "dbcbb3"
roof = "d3cec0"
c = -.212
f = -14.044


def build(m):
    body = brick("966553")
    m.prism(ring[::-1], 0, 22.9, body, roof)
    front = [ring[0], ring[-1], *ring[-3:-1][::-1], *ring[-5:-3][::-1],
             ring[3], ring[2], ring[1]]
    m.prism(front, 22.9, 23.4, body, roof)
    # Raised dogleg core follows the two unequal shaft recesses.
    core = [(-1.971,.028), (1.9,.028), (2.159,.492), (2.159,2.472),
            (1.655,2.995), (1.655,3.39), (-.57,3.39), (-.57,2.38),
            (-2.79,2.38), (-2.79,1.644), (-1.971,1.644)]
    m.prism(core, 22.9, 25.8, brick("836154"), "91897c")
    for x, y, z in [(-2.36,-5,23.4), (2.31,-9.7,23.4), (3.23,12,22.9)]:
        m.box(x,y,z,.72,1.24,.95,body,bottom=False)
        m.box(x,y,z+.95,.84,1.36,.14,band,bottom=False)
        if m.detail:
            for dy in (-.28,.28):
                m.column(x,y+dy,z+1.09,.18,.29,iron,8)
    for x,y,z in [(-.72,-4,23.4), (.86,8.1,22.9)]:
        m.box(x,y,z,1.5,2,.33,iron,top=glass("69777a"),bottom=False)
        if m.detail:
            for dy in (-.85,-.29,.29,.85):
                m.box(x,y+dy,z+.33,1.5,.07,.06,sash,bottom=False)
    if m.detail:
        for j in (0,2,6,8,11,13,14,20,22):
            w = m.wall(ring[j+1],ring[j])
            w.box(w.length/2,23.4 if j in (0,2,20,22) else 22.9,
                  w.length,.14,.21,band,-.08)

    # Quiet court windows. Leave both party walls blank.
    for j,n in [(2,3),(6,2),(8,2),(9,2),(10,1),(11,2),(13,2),(14,3),(20,3)]:
        w = m.wall(ring[j+1],ring[j])
        for i in range(n):
            s = w.length*(i+.5)/n
            for k in range(6):
                z = 1.94+k*3.53
                w.panel(s,z,.91,1.81,room_window("475763",*w.pt(s,z)),.06)
                if m.detail:
                    w.panel(s,z+.92,.91,.065,band,.1)
                    w.box(s,z-.115,1.06,.17,.115,band,.064)

    def slab(x,z,width,h,depth,tint):
        assert min(width,h,depth)>0
        m.box(c+x,f-depth/2,z,width,depth,h,tint,bottom=False)

    def panel(x,z,width,h,out,tint):
        assert min(width,h)>0
        m.quad((c+x-width/2,f-out,z),(c+x+width/2,f-out,z),
               (c+x+width/2,f-out,z+h),(c+x-width/2,f-out,z+h),tint)

    # Channelled stone ground floor with carved projecting console blocks.
    slab(0,0,7.18,4.96,.14,buff)
    slab(0,0,7.19,.48,.19,band)
    slab(0,4.94,7.19,.21,.29,sash)
    for side in (-1,1):
        x = 2.26*side
        panel(x,.52,1.43,.62,.18,iron)
        panel(x,1.94,1.29,2.14,.19,room_window("394957",c+x,f,1.94))
        slab(x,1.79,1.67,.15,.27,sash)
        slab(x,4.08,.32,.73,.32,band)
        slab(x,4.72,.46,.21,.39,sash)
        if m.detail:
            panel(x,1.94,.07,2.14,.24,buff)
            for j in range(1,5):
                panel(x,1.94+j*.425,1.29,.045,.23,buff)
            for j in range(-4,5):
                panel(x+.15*j,.52,.04,.62,.22,band)
            for j in range(6):
                panel(side*2.44,1.24+.55*j,2.22 if j<2 else .16,.05,.17,band)
            for dx in (-.1,0,.1):
                panel(x+dx,4.18,.05,.48,.35,buff)
            panel(x,1.33,1.16,.27,.18,band)
            for j in range(-3,4):
                panel(x+.15*j,1.38,.095,.17,.23,buff)
        slab(side*1.05,1.08,.32,3.29,.38,sash)
        slab(side*1.05,1.08,.43,.79,.44,band)
        slab(side*1.05,4.14,.46,.27,.49,band)
        if m.detail:
            for dx in (-.085,.085):
                panel(side*1.05+dx,2,.055,2.02,.41,band)
    slab(0,4.41,2.58,.49,.47,band)
    panel(0,1.08,1.78,3.31,.21,"393537")
    panel(0,1.26,1.28,2.8,.25,"524940")
    if m.detail:
        panel(0,2.19,.94,1.56,.28,glass("28383a"))
        panel(.51,2.03,.065,.35,.32,"cda65e")
        for i in range(-3,4):
            panel(i*.33,4.53,.19,.21,.51,buff)
    for j in range(6):
        d = .9+.29*j
        m.box(c,f-d/2,.9-.18*j,2.38,d,.18,"b79f88",bottom=False)
    for side in (-1,1):
        x = c+side*1.15
        for y,z in ((.49,1.08),(2.25,.18)):
            m.box(x,f-y,z,.07,.07,.89,iron)
        m.wire((x,f-.49,1.97),(x,f-2.25,1.07),.045,iron)
        if m.detail:
            for j in range(1,10):
                m.wire((x,f-.49-.176*j,1.01-.09*j),(x,f-.49-.176*j,1.97-.09*j),.022,iron)

    # Four sash axes, with rusticated outer piers and a fan below the crown.
    slab(0,5.15,7.17,17.27,.066,brick("ae614a"))
    for x in (-3.34,-1.62,1.62,3.34):
        slab(x,5.15,.39,17.22,.18,umber)
        if m.detail:
            for j in range(30):
                panel(x,5.19+j*.57,.39,.51,.215,"99715e")
    for k in range(5):
        z = 5.48+3.49*k
        for x in (-2.47,-.75,.75,2.47):
            panel(x,z,1.19,2.39,.125,umber)
            panel(x,z+.09,1.01,2.19,.17,room_window("52616a",x+c,f,z))
            slab(x,z-.11,1.32,.14,.3,band)
            slab(x,z+2.39,1.29,.22,.24,umber)
            if m.detail:
                slab(x,z+2.61,1.39,.09,.32,band)
                panel(x,z+1.15,1.04,.085,.22,sash)
                for dx in (-.49,.49):
                    panel(x+dx,z+.09,.055,2.19,.23,sash)
                if k in (1,3):
                    panel(x,z+2.76,.96,.28,.12,band)
                    for dx in (-.31,0,.31):
                        panel(x+dx,z+2.8,.15,.2,.17,umber)
        escape(m,z-.19,k)
    for z,h,d,tint in [(22.37,.22,.31,band),(22.59,.48,.4,rail),
                       (23.07,.17,.62,umber),(23.24,.16,.73,rail)]:
        slab(0,z,7.19,h,d,tint)
    for x in (-3.29,-1.62,1.62,3.29):
        slab(x,21.96,.42,1.08,.55,rail)
        if m.detail:
            slab(x,22.85,.54,.2,.66,band)
    if m.detail:
        for j in range(-12,13):
            slab(.267*j,22.95,.116,.119,.51,"b07960")
        for j in range(-5,6):
            m.wire((c,f-.17,22.05),(c+.225*j,f-.17,22.34-.009*j*j),.025,buff)


def escape(m,z,k):
    y = f-1.31
    m.box(c,f-.655,z,3.19,1.31,.115,rail)
    for dx in (-1.53,1.53):
        m.box(c+dx,y+.055,z+.115,.068,.068,.945,rail)
        m.wire((c+dx,y+.055,z+1.05),(c+dx,f,z+1.05),.035,rail)
        m.wire((c+dx,y+.055,z),(c+dx,f,z-.67),.041,rail)
    m.wire((c-1.53,y+.055,z+1.05),(c+1.53,y+.055,z+1.05),.045,rail)
    if m.detail:
        for j in range(-9,10):
            m.wire((c+j*.154,y+.055,z+.11),(c+j*.154,y+.055,z+1.05),.023,rail)
        for dx in (-1.53,1.53):
            for j in range(1,8):
                m.wire((c+dx,f-.155*j,z+.11),(c+dx,f-.155*j,z+1.05),.022,rail)
    if k:
        for dy in (.34,.89):
            m.wire((c-1.21,f-dy,z-3.39),(c+1.21,f-dy,z),.059,rail)
        if m.detail:
            for j in range(1,13):
                m.box(c-1.21+j*.186,f-.615,z-3.39+j*.26,.24,.55,.055,rail)
    for dx in (1.05,1.51):
        m.wire((c+dx,y,z if k else 2.16),(c+dx,y,z+(4.39 if k==4 else 3.49)),.033,rail)
    if m.detail:
        for j in range(-9 if not k else 1,15 if k==4 else 11):
            m.wire((c+1.05,y,z+j*.316),(c+1.51,y,z+j*.316),.023,rail)
