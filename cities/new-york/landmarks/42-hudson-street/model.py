from art import brick, glass, metal, room_window, window

# Hudson to rear along x. The sixth floor stops short of the chamfer.
front, step, back = -12.369, 10.90, 12.551
south, north = -4, 3.954
PLACE = dict(name="42 Hudson Street", group="building", at=[-74.00877768, 40.71720249],
             angle=-8.0245, view=[-7, 0, 11.7, 20.28, 63, 109],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(-12.18, 3.0), (12.55, 3.0), (12.55, 3.953), (-12.18, 3.953)]])

iron = metal("655849")
edge = metal("a39178")
ivory = "e4d6c1"
shadow = "403936"
navy = metal("2e394c")


def build(m):
    plan = [(front, south), (11.432, south), (back, -1.352),
            (back, north), (front, north)]
    wall = brick("a97560")
    m.prism(plan, 0, 17.9, wall, cap="c3bbb0")
    m.prism([(front, south), (step, south), (step, north), (front, north)],
            17.9, 22.2, wall, cap="817d78")
    f = m.wall((front, 3.977), (front, -4.023))
    storefront(m, f)
    lofts(m, f)
    roof(m)

    # Rear light court, with a shallower top floor.
    for i in range(6):
        upper = i == 5
        x = step if upper else back
        rear = m.wall((x, -1.35), (x, north))
        z = [1, 5.15, 8.82, 12.14, 15.45, 18.85][i]
        for s in ([-1.12, .77, 2.65, 4.53] if upper else [.77, 2.65, 4.53]):
            rear.panel(s, z, 1.28, 2.12, shadow)
            rear.panel(s, z+.08, 1.1, 1.94, room_window("506577", *rear.pt(s, z)), .07)
            if m.detail:
                rear.box(s, z-.09, 1.46, .2, .12, edge, .06)
                rear.panel(s, z+1, 1.19, .09, iron, .1)


def storefront(m, f):
    f.panel(4, 0, 7.94, 4.3, navy)
    for s in (1.35, 6.65):
        f.panel(s, .92, .92, 1.44, glass("526779"), .08)
        f.panel(s, 2.53, 1.55, .92, glass("657682"), .08)
        if m.detail:
            f.box(s+.43, 1, .06, .1, .38, edge, .13)
            f.panel(s, .29, .87, .45, "404d62", .09)
            for d in (-.68, .68):
                f.panel(s+d, .92, .17, 1.44, glass("445968"), .08)
    f.panel(4, .62, 2.73, 2.83, window("917965"), .08)
    f.box(4, 2.78, 2.87, .11, .09, navy, .12)
    for s, w in ((.25,.47), (2.36,.24), (5.64,.24), (7.75,.47)):
        f.box(s, 0, w, .27, 3.68, ivory, .125)
        f.box(s, 0, w+.04, .33, .61, "c5bcaf", .14)
        if m.detail:
            f.panel(s, .75, w*.55, 2.73, "c8b79f", .274)
    f.box(4, 3.57, 7.94, .29, .62, "b8a994", .13)
    if m.detail:
        for i in range(49):
            f.box(.64+.14*i, 3.68, .051, .12, .4, ivory, .29)
    f.box(4, .02, 7.82, 1.73, .19, metal("696561"), .87)
    f.box(4, 4.18, 7.53, 2.37, .19, metal("373631"), 1.19, "797872")
    f.box(4, 4.37, 7.61, 2.41, .075, iron, 1.21)
    for s in (.55, 2.85, 5.15, 7.45):
        m.beam(f.pt(s, 7.86, .25), f.pt(s, 4.42, 2.27), .034, iron, 5)
        if m.detail:
            f.box(s, 4.07, .09, 2.12, .11, shadow, 1.25)


def lofts(m, f):
    f.panel(4, 4.44, 7.94, 17.76, shadow)
    for s in (.49, 7.51):
        f.box(s, 4.45, .94, .31, 3.61, iron, .15)
        f.box(s, 8.06, .94, .27, 13.16, brick("ac6046"), .13)
        for i in range(18):
            f.box(s, 8.17+i*.72, .95, .21, .56, brick("c07855"), .28)
    for j, (z, h) in enumerate(((4.61,2.87), (8.32,2.4), (11.68,2.34),
                                 (15,2.31), (18.29,2.23))):
        for k in range(4):
            s = 1.75+1.5*k
            pane = room_window(("495c68","627381","4d6069")[(k+j)%3], *f.pt(s, z+h/2, .086))
            f.panel(s, z, 1.32, h, pane, .086)
            f.panel(s, z+(h-.61 if not j else h*.48), 1.34, .085, iron, .132)
            if m.detail:
                for d in (-.66,.66):
                    f.panel(s+d, z, .065, h, "958267", .126)
        for s in (2.5,4,5.5):
            f.box(s,z,.18,.2,h,iron,.18)
            if m.detail:
                f.box(s,z+h-.23,.25,.27,.23,edge,.21)
                f.box(s,z,.24,.26,.15,edge,.21)
        if j:
            f.box(4,z-.89,6.09,.26,.86,"887460",.16)
            f.box(4,z-.16,6.19,.4,.16,edge,.22)
        if j == 2 and m.detail:
            for k in range(4):
                s = 1.75+k*1.5
                for t in range(7):
                    f.panel(s+.166*(t-3), z-.62+.028*(t-3)**2, .17,.094,ivory,.317)
                f.box(s-.68,z-.64,.085,.085,.38,edge,.33)
    for z, w, d, h, color in ((7.5,7.91,.47,.31,iron), (7.81,7.94,.63,.17,edge),
                               (8,7.94,.72,.12,iron), (17.97,7.94,.53,.16,edge),
                               (20.54,7.94,.52,.23,edge), (20.77,7.94,.45,1.14,iron),
                               (21.9,7.94,.87,.24,edge), (22.14,7.94,1,.18,iron),
                               (22.32,7.94,1.06,.12,"c3ad8e")):
        f.box(4,z,w,d,h,color,d/2)
    if m.detail:
        for i in range(16):
            s = .4+.48*i
            f.box(s,21.37,.21,.36,.53,edge,.6)
            f.box(s,21.7,.29,.46,.19,iron,.64)
            f.box(s,7.64,.15,.2,.17,edge,.52)
            f.panel(s,20.97,.25,.2,"b19a78",.48)
        for i in range(28):
            f.box(1.16+i*.21,8.14,.035,.05,.66,iron,.46)
        f.box(4,8.8,6,.07,.07,iron,.46)


def roof(m):
    for y in (-3.9,3.854):
        m.box(-.735,y,22.2,23.27,.2,.36,"b8a38f")
    m.box(10.8,-.023,22.2,.2,7.53,.36,ivory)
    m.box(-11.45,0,22.2,1.83,7.45,.18,"d9cdb8")
    # Roof terrace, raised roof light and low service runs.
    m.box(-7.14,.38,22.2,5.25,5.7,.12,"98795d")
    m.box(-2.45,1.69,22.2,3.2,3.65,1.54,"b1a18e",top="ded6c7")
    m.box(-2.45,1.69,23.74,2.29,1.43,.2,iron,top=glass("62838a"))
    m.box(2.6,-1.42,22.2,5.87,1.34,.56,edge,top=glass("67848a"))
    m.box(8,0,22.2,4.54,6.41,.32,"d9d1c1")
    for x,y in ((6.5,1.93),(8.9,1.93),(9,-2.2)):
        m.box(x,y,22.52,1.24,1.06,.67,metal("aea99c"))
        m.column(x,y,23.19,.39,.06,shadow,10)
    if m.detail:
        for i in range(10):
            m.box(-9.48+i*.52,.38,22.32,.043,5.7,.03,"715c4b")
        for i in range(7):
            m.box(-.25+i*.95,-1.42,22.76,.08,1.36,.07,ivory)
        for x in (-3.48,-2.45,-1.42):
            m.box(x,1.69,23.94,.07,1.43,.045,ivory)
        for y in (-3.46,3.46):
            m.box(-7.14,y,23.15,5.7,.06,.06,iron)
            for i in range(5):
                m.box(-9.94+1.4*i,y,22.2,.05,.05,.95,iron)
