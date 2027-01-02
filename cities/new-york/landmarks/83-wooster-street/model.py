"""83 and 85 share one five-bay loft. Local -Y faces Wooster."""
from art import brick, glass, metal, room_window

PLACE = dict(name="83–85 Wooster Street", group="building",
             at=[-74.00159413, 40.72396856], angle=57.334883,
             view=[0, -11, 11.5, 20.05, 29, -72], frame=410, replace=[[0, 0, 2, 2]])

iron = metal("343235")
bone = "eee6d6"
cream = "d4c6ac"
stone = "ad8665"
roof = "c8c4b9"
slate = metal("646669")
front = -13.588
# A centimetre inset on the upper part of the north party line for
# the quantized corner of survey command 265.
ring = [(-7.324, front), (7.3185, front), (7.322, 5.20),
        (7.302, 11.06), (7.324, 13.588), (-7.3185, 13.588)]


def storefront(m, wall):
    # Four pairs of doors and a display opening, with two raised stoops.
    for x, width in [(-4.17, 5.95), (4.17, 5.95)]:
        for j in range(4):
            wall.box(x, j*.18, width, 1.6-j*.3, .18, slate, .8-j*.15)
        for side in (-1, 1):
            s = x+side*2.79
            for out, z in ((.47, .72), (1.47, .18)):
                wall.box(s, z, .055, .055, .85, iron, out)
            m.beam(wall.pt(s, 1.57, .47), wall.pt(s, 1.03, 1.47), .04, iron)
    wall.box(0, 0, 2.39, 1.5, .18, slate, .75)
    for i in range(6):
        s = (i-2.5)*2.76
        wall.box(s, 0, .42, .36, 4.72, bone, .16)
        wall.box(s, .72, .58, .48, .21, cream, .19)
        wall.box(s, 4.41, .57, .47, .25, cream, .19)
        if m.detail:
            wall.panel(s, 1, .21, 3.34, "d3cec1", .355)
            m.quad(*(wall.pt(s+x, 2.55+z, .38) for x,z in
                     [(0,-.24),(.16,0),(0,.24),(-.16,0)]), bone)
            for dx in (-.14, 0, .14):
                wall.box(s+dx, 4.42, .05, .07, .21, bone, .43)
    for j in range(-2, 3):
        s = 2.76*j
        wall.panel(s, 3.65, 2.1, .67, glass("687b7d"), .07)
        paint = room_window("435760", *wall.pt(s, 1.6))
        if j == 0:
            wall.panel(s, 1.04, 2, 2.33, paint, .08)
            wall.box(0, .91, 2.23, .29, .12, cream, .13)
        else:
            for dx in (-.52,.52):
                wall.panel(s+dx, 1.58, .7, 1.7, paint, .07)
                if m.detail:
                    wall.panel(s+dx, .92, .77, .49, "c9c4bb", .05)
                    wall.panel(s+dx, .98, .65, .37, bone, .08)
                    wall.box(s+dx*.25, 1.48, .06, .12, .34, iron, .08)
            wall.panel(s, .73, .045, 2.66, slate, .05)
        if m.detail:
            wall.box(s, 3.44, 2.31, .19, .14, cream, .08)
    for z,w,d,h,c in [(4.68,14.55,.56,.16,cream),(4.84,14.44,.41,.61,bone),
                      (5.45,14.6,.73,.18,cream),(5.63,14.62,.91,.19,bone)]:
        wall.box(0,z,w,d,h,c,d/2-.025)


def sash(m, wall, x, z, width, height, ornate=False):
    assert width > .4 and height > .5
    wall.panel(x,z,width,height,iron,.04)
    wall.panel(x,z+.1,width-.2,height-.2,
               room_window("50616b", *wall.pt(x,z)),.075)
    if ornate or m.detail:
        wall.panel(x,z+height*.49,width,.09,iron,.105)
        if m.detail:
            wall.panel(x,z+.09,.055,height-.18,iron,.12)
            wall.box(x,z-.11,width+.24,.28,.14,stone,.12)
    if ornate:
        wall.box(x,z+height,width+.32,.26,.22,stone,.115)
        if m.detail:
            wall.box(x,z+height+.22,width+.44,.35,.09,"c59d7b",.15)
            for sign in (-1,1):
                wall.box(x+sign*(width/2+.045),z,.09,.16,height,"795642",.07)
                wall.box(x+sign*(width/2-.04),z-.28,.16,.21,.17,stone,.09)


def escape(m,w):
    for i,z in enumerate((5.97,10.88,15.31,19.43)):
        w.box(0,z,5.04,1.31,.12,iron,.63)
        for j in range(-4,5):
            w.box(.62*j,z+.12,.055,.055,.93,iron,1.25)
            if m.detail and j<4:
                for dx in (.2,.4):
                    w.box(.62*j+dx,z+.12,.035,.035,.93,iron,1.25)
        w.box(0,z+1.05,5.03,.075,.075,iron,1.25)
        for side in (-2.48,2.48):
            w.box(side,z+1.05,.075,1.23,.075,iron,.61)
            if m.detail:
                m.beam(w.pt(side,z-.87),w.pt(side,z,1.18),.055,iron)
        if i:
            for out in (.38,1.08):
                m.beam(w.pt(1.57,last,out),w.pt(-1.57,z,out),.067,iron,4)
            for j in range(1,16 if m.detail else 8):
                t=j/(16 if m.detail else 8)
                w.box(1.57-3.14*t,last+t*(z-last),.21,.76,.055,iron,.73)
        last=z+.12
    for x in (-.59,.04):
        w.box(x,4.68,.065,.07,1.37,iron,1.27)
    for i in range(4):
        w.box(-.275,4.81+i*.29,.63,.06,.045,iron,1.27)


def build(m):
    m.prism(ring,0,23.98,brick("76483c"),cap=roof)
    f=m.wall((0, front), ring[1])
    f.panel(0,0,14.63,5.8,bone,.025)
    f.panel(0,5.8,14.63,17.75,brick("a64732"),.02)
    storefront(m,f)
    for i,(sill,h) in enumerate([(6.17,3.92),(11.12,3.34),(15.63,3.03),(19.81,2.65)]):
        for j in range(-2,3):
            sash(m,f,j*2.77,sill,1.85,h,True)
        for side in (-1,1):
            f.box(7*side,sill-.23,.53,.19,h+.6,brick("893d30"),.075)
            if m.detail:
                for k in range(4):
                    f.box(7*side,sill+k*h/4,.6,.26,.16,stone,.11)
            if m.detail and not i:
                for j in range(-2,3):
                    f.panel(j*2.77,sill+h*(.5+.25*side),1.8,.05,iron,.112)
    escape(m,f)
    for z,d,h,c in [(22.93,.34,.16,cream),(23.09,.27,.55,bone),
                    (23.64,.67,.17,cream),(23.81,.86,.19,bone)]:
        f.box(0,z,14.62,d,h,c,d/2-.025)
    for j in range(-5,6):
        f.box(1.39*j,23.05,.22,.6,.58,cream,.29)
        if m.detail:
            f.box(1.39*j,23.41,.32,.72,.18,bone,.35)
    north=m.wall(ring[1],ring[4])
    north.panel(6.05,10,7.1,11.45,cream,.04)
    north.panel(6.05,10.18,6.74,11.09,"393639",.07)
    for s,z,w,h in [(12,21.45,1.23,1.26),(12,18.99,.87,1.47),
                    (12,7.7,.89,1.42),(14.3,7.7,.89,1.42),
                    (13.9,15.5,1.45,2.75),(18,15.59,1.42,2.66),
                    (18,19.54,1.48,2.68),(23.4,19.54,1.48,2.68)]:
        sash(m,north,s,z,w,h)
    back=m.wall((0, 13.588), ring[5])
    for z in (6.6,11.3,15.7,19.88):
        for j in range(-2,3):
            sash(m,back,j*2.68,z,1.51,2.6)
    for a,b in zip(ring[1:],ring[2:]+ring[:1]):
        wall=m.wall(a,b)
        wall.box(wall.length/2,23.98,wall.length,.21,.35,brick("765041"),-.115)
    # White membrane, raised access roof, service spine and rear vents.
    m.box(6.86,-7.2,23.98,.62,1.01,1.89,brick("71453b"))
    m.box(6.86,-7.2,25.87,.76,1.17,.14,slate)
    m.box(1.85,-6.7,23.98,3.66,3.9,2.59,brick("80584a"))
    m.box(1.85,-6.7,26.57,3.89,4.15,.18,roof)
    m.box(1.85,-6.7,26.75,1.43,1.62,.18,slate)
    m.box(1.85,-6.7,26.93,1.24,1.42,.11,glass("869698"))
    m.box(-3.8,2.2,23.98,1.01,17,.64,slate)
    m.box(-1.91,-5.76,23.98,2.82,.92,.61,"92918b")
    for x,y in [(-1,10),(4,10),(4,1.4),(4,-.4),(-4,-10)]:
        m.box(x,y,23.98,1.36,1.48,.84,"999993")
        m.column(x,y,24.82,.5,.11,iron,10)
        if m.detail:
            m.column(x,y,24.93,.21,.07,slate,8)
            for dy in (-.24,0,.24):
                m.box(x,y+dy,24.93,.91,.045,.04,slate)
    for x,y in [(1,4),(-1,1),(5,-9),(2,8)]:
        m.column(x,y,23.98,.26,.74,slate,8)
        m.column(x,y,24.72,.42,.15,"858580",8)
