"""Montague Street runs along the local north edge. East is viewer left."""
from art import brick, glass, metal, room_window

PLACE = dict(name="120 Montague Street", at=[-73.99468408, 40.69469573],
             group="building", angle=-20.06, replace=[[0, 0, 2, 2]],
             view=[0, 8, 8.4, 20.42, 62, -179], frame=340)

chalk = "f7f3e6"
stone = "dbd7cb"
iron = metal("34353b")
slate = brick("778694")
felt = "cdcac0"
F = 10.074


def build(m):
    # The two side lines taper slightly in the city's metric projection.
    def course(y, back, z, top, color, lid=False):
        def ends(v):
            return (-3.966-.0005*v, v), (3.966-.0005*v, v)
        a, b = ends(back)
        d, c = ends(y)
        m.prism([a,b,c,d], z, top, color, cap=lid)

    course(F, -F, -.32, 3.24, chalk)
    course(F, -F, 3.24, 13.7, slate, felt)
    course(F, -4.43, 13.7, 16.24, brick("8c969d"), felt)

    def sash(x, y, z, w, h, side=1, cols=3, rows=4, trim=chalk, shop=False):
        wall = m.wall((x+side, y), (x-side, y))
        tint = glass("37444c") if shop else room_window("435968", x, y, z)
        wall.panel(1, z, w, h, tint, .034)
        for dx in (-w/2-.045, w/2+.045):
            wall.box(1+dx, z, .09, .115, h, trim, .047)
        wall.box(1, z+h, w+.18, .115, .08, trim, .047)
        wall.box(1, z-.105, w+.26, .23, .105, trim, .094)
        if m.detail:
            for i in range(1, cols):
                wall.panel(1-w/2+i*w/cols, z, .035, h, trim, .067)
            for i in range(1, rows):
                wall.panel(1, z+h*i/rows-.021, w, .042, trim, .076)
        elif rows > 1:
            wall.panel(1, z+h/2, w, .06, trim, .07)

    def fence(x, y, z, span, h, n):
        m.box(x,y,z+h,span+.06,.07,.065,iron)
        for i in range(n+1):
            m.box(x-span/2+i*span/n,y,z,.044,.05,h,iron)
        if m.detail:
            m.box(x,y,z+.09,span,.038,.038,iron)
            for i in range(n):
                m.box(x-span/2+(i+.5)*span/n,y,z,.022,.024,h,iron)

    # Cream shop surround, two displays beside a glazed door, separate dark entry.
    m.box(1.32,F+.09,2.64,4.57,.22,.52,chalk)
    m.box(1.32,F+.21,3.11,4.61,.05,.045,"c7a477")
    for x in (.02,1.39):
        sash(x,F,.85,.97,1.61,shop=True)
        if m.detail:
            m.box(x,F+.035,.17,1.08,.09,.5,stone)
            m.box(x,F+.085,.21,.98,.035,.42,chalk)
    sash(2.74,F,.105,.94,2.35,cols=1,rows=1,shop=True)
    sash(-2.57,F,.105,1.56,2.36,cols=2,rows=1,trim=iron,shop=True)
    m.box(-2.57,F+.23,2.91,2.54,.51,.19,stone)
    fence(-2.57,F+.436,3.1,2.33,.52,11)
    for dx in (-1.15,1.15):
        m.box(-2.57+dx,F+.22,3.1,.05,.43,.55,iron)
        if m.detail:
            for i in range(3):
                m.box(-2.57+dx*.89,F+.1+i*.04,2.61+.1*i,.21,.24+.08*i,.1,stone)
            m.box(-2.57+dx*.89,F+.11,2.31,.09,.26,.18,iron)
            m.column(-2.57+dx*.89,F+.23,2.26,.13,.11,iron,8,upper=.055)
    if m.detail:
        for x in (-2.69,-2.45,2.41):
            m.box(x,F+.092,.99,.045,.135,.34,"b79765")
        for x,w in ((2.74,.94),(-2.57,1.56)):
            m.box(x,F+.067,.105,w,.08,.28,iron)
            m.box(x,F+.08,2.05,w,.08,.073,iron)

    # Projected triple lights with transoms and the isolated western opening.
    m.box(1.39,F+.122,3.98,3.88,.29,2.0,"e5dfd3")
    m.box(1.39,F+.174,3.84,4.02,.43,.14,"a0998a")
    for x in (2.67,1.39,.11,-2.58):
        y = F if x < 0 else F+.267
        sash(x,y,4.09,1.02,1.78,cols=4,rows=3)
        m.box(x,y+.061,5.34,1.04,.068,.085,chalk)
        if m.detail and x>0:
            m.box(x,F+.117,3.62,.14,.29,.22,stone)
    m.box(0,F+.14,5.98,7.92,.33,.39,chalk)
    for level,(z,h) in enumerate(((7.46,2.04),(10.95,1.7),(14.33,1.03))):
        for i,x in enumerate((2.58,0,-2.58)):
            sash(x,F,z,1.04,h,rows=4 if level<2 else 3)
            m.box(x,F+.077,z+h+.08,1.57,.195,.28 if level<2 else .18,chalk)
            if m.detail and (level,i) in ((0,1),(1,0),(1,1)):
                m.box(x,F+.2,z,.56,.37,.32,"aaa9a2")
                for k in range(4):
                    m.box(x,F+.39,z+.045+k*.069,.46,.03,.029,iron)

    # Layered cornice forms the ledge below the attic railing.
    for z,d,h,color in ((13,.19,.31,stone),(13.31,.39,.16,chalk),
                        (13.47,.53,.12,stone),(13.59,.59,.11,chalk)):
        m.box(0,F+d/2-.012,z,7.91,d,h,color)
    if m.detail:
        for i in range(23):
            m.box(-3.63+i*.33,F+.28,13.185,.105,.22,.125,chalk)
    fence(0,F+.48,13.7,7.68,.56,32)
    for x in (-3.84,3.84):
        m.box(x,F+.235,13.7,.05,.49,.59,iron)
    fence(0,F-.15,16.24,7.59,.67,6)
    m.box(0,F-.15,16.57,7.6,.034,.034,iron)

    for z in (1.02,4.38,7.65,10.96,14.32):
        y = -F if z<14 else -4.43
        for x in (-2.48,0,2.48):
            sash(x,y,z,1.02,1.57 if z<14 else 1.15,-1,2,2,stone)

    # Low perimeter flashing, cross runs on the lower roof and edge vents.
    for y,depth,z in ((2.822,14.504,16.24),(-7.252,5.644,13.7)):
        for x in (-3.86,3.86):
            m.box(x,y,z,.18,depth,.16,"aaa9a1")
        m.box(0,y-depth/2+.09,z,7.54,.18,.16,stone)
        if m.detail:
            for i in range(int(depth)-1):
                m.box(0,y-depth/2+1+i,z,7.51,.025,.014,"bdbcb5")
    for y in (-5.7,-6.18):
        m.box(0,y,13.7,7.6,.085,.105,"888884")
    for x,y,z in ((3.54,3.2,16.24),(-3.51,-2.68,16.24),(3.5,-8.7,13.7)):
        m.box(x,y,z,.43,.55,.41,"9f9488")
        m.box(x,y,z+.41,.5,.62,.075,iron)
        if m.detail:
            m.column(x,y,z+.485,.129,.14,"88898a",8)
