"""71 Leonard. Local x follows the numbered fronts towards Broadway."""
from art import brick, glass, metal, room_window

PLACE = dict(name="71 Leonard Street", at=[-74.00526474, 40.71768397],
             group="building", angle=-30.87, replace=[[0, 0, 2, 3]],
             view=[.27, -14.5, 13.5, 20.42, 37, -13], frame=350)

F = -14.638
C = .27
BAYS = (-2.09, C, 2.63)
STONE, EDGE, SHADE = 'dec9a6', 'f3e5c5', 'b29b78'
TEAL, BLUE = metal('24505a'), metal('487582')
SASH, IRON = '352f2b', metal('51433b')
RAIL = metal('e4d6b9')
ROOF = 'd2d0c4'


def build(m):
    # Preserve the survey jog at the end of 69. Follow the sliver between
    # the surveyed east edge and the built party face of 73 in both meshes.
    plan = [(-3.794, F), (4.344, F), (4.354, -13.83), (4.368, 11.7),
            (-3.801, 11.7), (-3.799, 6.012)]
    m.prism(plan, 0, 24.05, brick('946453'), cap=ROOF)
    m.prism([plan[4], plan[3], (4.369, 14.638), (-3.802, 14.638)],
            0, 8.8, brick('996957'), cap='a69e93')
    m.box(C, F-.045, 5.45, 8.1, .09, 18.25, STONE)
    storefront(m)
    for level, (z, h) in enumerate(((6.12, 3.74), (11.28, 3.03),
                                     (15.74, 2.62), (19.84, 2.42))):
        story(m, level, z, h)
    escape(m)
    for z, depth, height, paint in ((22.68, .27, .16, EDGE), (22.84, .36, .19, SHADE),
                                    (23.03, .26, .68, IRON), (23.71, .72, .17, IRON),
                                    (23.88, .81, .13, metal('746050')),
                                    (24.01, .88, .21, IRON)):
        m.box(C, F-depth/2, z, 8.11, depth, height, paint)
    for i in range(11):
        x = C + (i-5)*.76
        m.box(x, F-.45, 23.14, .22, .45, .57, '715b49')
        if m.detail:
            m.box(x, F-.5, 23.55, .32, .51, .13, '8d7459')
            m.box(x, F-.35, 23.05, .15, .32, .23, IRON)
    rear(m)
    roof(m)


def storefront(m):
    m.box(C, F-.04, 0, 8.1, .08, 5.45, '19272b')
    for x in BAYS:
        m.box(x, F-.1, .12, 2.02, .05, 4.52, glass('38484a'))
        m.box(x, F-.15, 2.95, 2.07, .1, .18, TEAL)
        m.box(x, F-.16, .1, 2.08, .13, .32, TEAL)
        if m.detail:
            for dx in (-.99, .99):
                m.box(x+dx, F-.14, .42, .09, .09, 4.19, TEAL)
            m.box(x, F-.165, 3.91, 2, .08, .08, BLUE)
            if x != BAYS[-1]:
                for j in range(-5, 6):
                    m.box(x+j*.155, F-.2, .42, .028, .04, 2.53, IRON)
                for z in (1.48, 2.81):
                    m.box(x, F-.23, z, 1.96, .045, .055, IRON)
            else:
                m.box(x, F-.19, .42, .08, .09, 2.53, SASH)
                m.box(x, F-.22, 2.79, 1.92, .14, .14, SASH)
    for side in (-1, 1):
        x = C+side*3.73
        m.box(x, F-.19, 0, .6, .38, 5.45, TEAL)
        if m.detail:
            m.box(x, F-.4, .31, .39, .045, 4.18, BLUE)
            m.box(x, F-.44, .43, .28, .04, 3.92, TEAL)
            m.box(x, F-.426, 4.8, .32, .1, .32, BLUE)
        x = C+side*1.18
        m.box(x, F-.22, 0, .55, .49, .44, TEAL)
        m.column(x, F-.23, .44, .215, 3.75, BLUE, 12, upper=.18)
        m.column(x, F-.23, 4.19, .19, .4, TEAL, 10, upper=.33)
        m.box(x, F-.24, 4.59, .62, .57, .1, BLUE)
        if m.detail:
            for z in (.49, .59, 4.14, 4.32):
                m.column(x, F-.23, z, .252, .065, TEAL)
            for j in (-1, 0, 1):
                m.beam((x+j*.115, F-.41, 4.3), (x+j*.21, F-.5, 4.56), .05, BLUE)
    for z, h, depth, color in ((4.69, .58, .36, TEAL), (5.27, .12, .46, BLUE),
                                (5.39, .16, .53, TEAL), (5.55, .09, .59, BLUE)):
        m.box(C, F-depth/2, z, 7.91, depth, h, color)


def story(m, level, z, h):
    for dz, depth, height, color in ((-.48, .26, .24, SHADE), (-.24, .38, .14, EDGE),
                                      (-.1, .29, .1, STONE)):
        m.box(C, F-depth/2, z+dz, 8.11, depth, height, color)
    for dx in (-3.69, -1.18, 1.18, 3.69):
        x = C+dx
        w = .54 if abs(dx)>2 else .4
        m.box(x, F-.175, z, w, .23, h+.16, EDGE)
        m.box(x, F-.21, z+h+.16, w+.18, .36, .19, SHADE)
        if m.detail:
            m.box(x, F-.22, z+h+.35, w+.26, .43, .105, EDGE)
            m.box(x, F-.2, z, w+.12, .34, .24, STONE)
            m.box(x, F-.303, z+.32, w-.18, .04, h-.29, STONE)
            for sign in (-1, 1):
                m.column(x+sign*w*.36, F-.397, z+h+.234, .063, .107, EDGE, 6)
    for i, x in enumerate(BAYS):
        pane = room_window(('4b6066', '536568', '394c53')[(level+i)%3], x, F, z+.13)
        # Low segmental heads, with a second recessed line of dark sash.
        for y, r, base, top, color in ((F-.114, .961, z, z+h, SHADE),
                                       (F-.134, .866, z+.04, z+h-.11, SASH),
                                       (F-.159, .78, z+.13, z+h-.22, pane)):
            path = [(x-r, y, base), (x+r, y, base), (x+r, y, top-.16),
                    (x+.51*r, y, top-.04), (x, y, top),
                    (x-.51*r, y, top-.04), (x-r, y, top-.16)]
            for j in range(1, 6):
                m.tri(path[0], path[j], path[j+1], color)
        m.box(x, F-.184, z+h*.48, 1.64, .06, .095, SASH)
        if m.detail:
            m.box(x, F-.228, z+.09, .044, .042, h-.28, SASH)
            for sign in (-1, 1):
                m.box(x+sign*.935, F-.151, z, .092, .127, h-.12, STONE)
            if i == 0 and level < 3:
                m.box(x-.36, F-.36, z+.03, .68, .48, .41, 'b4aba1')
                for k in range(4):
                    m.box(x-.36, F-.61, z+.1+k*.075, .57, .034, .043, IRON)


def escape(m):
    for z in (6.06, 11.22, 15.68, 19.78):
        m.box(C, F-.67, z, 2.32, 1.05, .094, RAIL)
        m.box(C, F-1.17, z+1.04, 2.34, .064, .065, RAIL)
        n = 14 if m.detail else 4
        for j in range(n+1):
            m.box(C+2.26*(j/n-.5), F-1.17, z+.094, .038, .04, .946, RAIL)
        for sign in (-1, 1):
            x = C+sign*1.13
            m.box(x, F-.69, z+1.04, .055, .91, .065, RAIL)
            m.box(x, F-.24, z+.094, .053, .052, .946, RAIL)
            if m.detail:
                m.beam((x, F-.19, z-.53), (x, F-1, z), .039, IRON)
                for j in range(1, 6):
                    m.box(x, F-.24-j*.15, z+.094, .032, .04, .946, RAIL)
        if m.detail:
            for k in range(10):
                m.box(C, F-.27-k*.09, z+.094, 2.15, .035, .02, SHADE)
    for dx in (.51, 1.04):
        m.box(C+dx, F-1.22, 3.32, .052, .07, 17.57, RAIL)
    for k in range(55 if m.detail else 28):
        m.box(C+.775, F-1.22, 3.39+k*(.32 if m.detail else .64), .48, .042, .04, RAIL)


def rear(m):
    for z, h in ((9.25, 1.32), (11.82, 2.52), (16.08, 2.31), (20, 2.28)):
        for x in BAYS:
            m.box(x, 11.73, z, 1.42, .08, h, room_window('475355', x, 11.7, z))
            m.box(x, 11.8, z-.12, 1.64, .24, .12, 'beb19d')
            if m.detail:
                m.box(x, 11.79, z+h*.52, 1.48, .06, .085, SASH)
                m.box(x, 11.77, z+h, 1.61, .17, .18, SHADE)
    m.box(C, 14.51, 8.8, 8.08, .24, .35, '9f9386')
    m.box(C, 13.17, 8.8, 5.75, 1.79, .3, glass('74817f'))
    for j in range(-3, 4):
        m.box(C+j*.92, 13.17, 9.1, .065, 1.8, .06, IRON)


def roof(m):
    z = 24.05
    m.box(C, 11.55, z, 8.1, .27, .42, ROOF)
    m.box(4.19, -1.48, z, .28, 26.2, .64, 'b8afa1')
    m.box(-3.6, -1.48, z, .29, 26.2, .22, ROOF)
    for j in range(10):
        m.box(-3.59, -14.4+2.85*j, z+.22, .058, .063, .86, IRON)
    for h in (.58, 1.08):
        m.box(-3.59, -1.575, z+h, .061, 25.72, .048, IRON)
    m.box(-3.34, -6.35, z, .72, 1.3, 1.49, brick('835444'))
    m.box(-3.34, -6.35, z+1.49, .82, 1.41, .16, IRON)
    for x, y, w, d, h in ((2.69, -12.78, 2.01, 2.42, 2.31),
                            (3.15, 6.71, 1.68, 3.91, 2.12)):
        m.box(x, y, z, w, d, h, 'bcbab0')
        m.box(x, y, z+h, w+.16, d+.16, .13, '928e85')
        if m.detail:
            m.box(x-w/2-.02, y, z, .06, .94, 1.91, IRON)
    for x, y, w, d in ((-1.21, -7.35, 1.42, 2.12), (-1.55, 4.11, 2.03, 1.56),
                        (1.82, -8.68, 1, .91), (.86, .61, .94, .88)):
        m.box(x, y, z, w, d, .19, '998f7a')
        def rim(k):
            return [(x+a*w*k, y+b*d*k) for a, b in ((-1,-1),(1,-1),(1,1),(-1,1))]
        m.prism(rim(.5), z+.19, z+.55, glass('697375'), roof=rim(.16), cap=IRON)
        if m.detail:
            for a, b in zip(rim(.5), rim(.16)):
                m.beam((*a, z+.19), (*b, z+.55), .032, IRON)
    for x, y in ((-.7,-2.9), (-1.65,-2.8), (2.65,1.6), (1.03,-5.57)):
        m.box(x, y, z, .71, .68, .6, 'ada99b')
        if m.detail:
            m.column(x, y, z+.6, .27, .07, IRON, 8)
            m.column(x, y, z+.67, .12, .04, 'a9a99f', 8)
