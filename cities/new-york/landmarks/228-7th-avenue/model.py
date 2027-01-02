"""228 Seventh Avenue. Local +X runs uptown, +Y into the block."""
from art import brick, glass, metal, room_window

F = -12.214
W = 5.761
PLACE = dict(name="228 Seventh Avenue", at=[-73.99574107, 40.7444871],
             group="building", angle=61.0165, view=[0, -10, 6.8, 20.84, 66, -42], frame=320,
             replace=[[0, 0, 2, 2]])

masonry = brick("915649")
dark = metal("353237")
trim = "cfb395"
stone = "e0cbae"
iron = metal("514549")


def build(m):
    b = m.box
    # Registered wall of 230, including its lower tail and short back return.
    left, right = -W/2, W/2
    corner = (2.17, 8.8445)
    end = (2.1067, 11.6674)

    def edge(y):
        return 2.131 + .039 * (y + 12.7544) / 21.5989

    tail = [corner, end, (right, 11.665), (right, -F), (left, -F)]

    def plan(y):
        return [(left, y), (edge(y), y)]

    m.prism(plan(F+1.16) + tail, 0, 3.55, masonry, cap=False)
    m.prism(plan(F) + plan(1.25)[::-1], 3.55, 12.55, masonry, cap="d9d2c2", bottom=True)
    m.prism(plan(1.25) + tail, 3.55, 7.3, brick("966755"), cap="968f86")

    # Keep the original module coordinates for the room seeds. The projecting
    # neighbor reaches past the shop, so fit the complete composition between walls.
    scale = (edge(F)-left)/W

    def sx(x):
        return left + (x-left)*scale

    def shop(x, y, z, w, d, h, paint, **opts):
        assert min(w, d, h) > 0
        b(sx(x), y, z, w*scale, d, h, paint, **opts)

    shop(-.94, F+.58, 0, 3.881, 1.16, 3.55, dark, top=False, bottom=False)
    m.prism([(sx(2.4995), F), (edge(F), F), (edge(F+1.16), F+1.16),
             (sx(2.4995), F+1.16)], 0, 3.55, dark, cap=False)

    def front(x, z, w, h, paint, out, deep):
        shop(x, F-out+deep/2, z, w, deep, h, paint)

    def diamond(x, z, r, paint, out):
        y = F-out
        m.quad((sx(x-r),y,z), (sx(x),y,z-r), (sx(x+r),y,z), (sx(x),y,z+r), paint)

    # Shopfront with glazed return, kick plates, set-back door and sloped hood.
    front(-.92, .68, 3.68, 2.53, glass("456374"), .045, .07)
    front(-.92, .05, 3.77, .61, iron, .067, .08)
    for x in (-2.77, -.53, .93):
        front(x, .66, .064, 2.59, dark, .094, .11)
    front(1.75, 0, 1.52, 3.49, dark, -1.09, .09)
    front(1.75, .22, 1.27, 2.57, glass("304450"), -1.04, .09)
    shop(1.75, F+.56, 0, 1.5, 1.16, .105, "8c8078")
    shop(1.035, F+.59, .69, .09, 1.14, 2.47, glass("526a72"))
    if m.detail:
        front(1.27, .9, .055, .54, stone, -1, .08)
        front(-.92, 2.76, 3.74, .055, iron, .082, .09)
        for j in range(6):
            front(-2.65, .12+j*.07, .25, .035, dark, .11, .06)
    m.prism([(sx(-2.84),F-1.04),(sx(2.84),F-1.04),(sx(2.84),F+.04),(sx(-2.84),F+.04)],
            2.68, 3.52, "39363c", roof=[(sx(-2.84),F-.09),(sx(2.84),F-.09),
                                       (sx(2.84),F+.04),(sx(-2.84),F+.04)], bottom=True)
    for x,w,col in [(-2.15,1.38,"ed9384"),(-.05,2.82,"d94943"),(2.10,1.48,"2984a6")]:
        front(x, 2.48, w, .2, col, 1.04, .07)

    # Continuous five-light industrial openings, each divided at the meeting rail.
    for floor,z in enumerate((3.78, 6.47, 9.16)):
        front(0, z-.06, 4.84, 2.04, dark, .042, .07)
        for i in range(5):
            x = (i-2)*.95
            tint = ("7996a2","a3b7be","658492","89aaba")[(i+floor*3)%4]
            front(x, z, .862, 1.87, room_window(tint,x,F-.082,z), .082, .065)
        front(0, z+.89, 4.76, .062, iron, .129, .105)
        front(0, z-.135, 4.89, .125, trim, .165, .19)
        front(0, z+1.98, 4.92, .175, brick("b67056"), .06, .08)
        if m.detail:
            for j in range(42):
                front((j-20.5)*.115,z+1.99,.02,.15,trim,.083,.042)
            for x in (-1.425,-.475,.475,1.425):
                front(x,z,.061,1.9,iron,.112,.091)
        front(-2.08,z+.08,.72,.48,metal("b1ada4"),.62,.63)
        front(-2.08,z+.14,.61,.36,iron,.659,.06)
        if m.detail:
            for j in range(5):
                front(-2.08,z+.18+j*.06,.55,.024,"918883",.682,.04)
            for x in (-2.33,-1.83):
                m.beam((sx(x),F-.09,z-.34),(sx(x),F-.52,z+.09),.027,iron,4)
        for x in (-1.78,0,1.78):
            h=z+2.36
            if floor<2:
                front(x,h-.18,.4,.36,brick("77483d"),.038,.065)
                diamond(x,h,.19,trim,.065)
                diamond(x,h,.145,masonry,.09)
            else:
                diamond(x,h,.16,stone,.045)

    # Raised basket-weave parapet with a small pediment and pale coping.
    front(0,11.88,W,.67,brick("70453e"),.03,.34)
    front(0,11.80,W,.08,trim,.087,.13)
    for x,w,h in [(-2.44,.88,13.08),(-1.54,.92,12.86),(0,2.16,13.08),
                  (1.54,.92,12.86),(2.44,.88,13.08)]:
        front(x,12.55,w,h-12.55,brick("70453e"),.03,.34)
        front(x,h,w,.07,trim,.068,.42)
    for y,sign in ((F-.03,1),(F+.31,-1)):
        m.tri((sx(-.77*sign),y,13.15),(sx(.77*sign),y,13.15),(sx(0),y,13.42),masonry)
    for s in (-1,1):
        m.quad((sx(0),F-.03,13.42),(sx(.77*s),F-.03,13.15),(sx(.77*s),F+.31,13.15),
               (sx(0),F+.31,13.42),trim)
        m.beam((sx(0),F-.05,13.42),(sx(.77*s),F-.05,13.15),.045,stone,4)
    if m.detail:
        for i in range(-8,9):
            for j in range(3):
                for k in (-1,0,1):
                    x,z=i*.332,12.06+j*.325
                    if (i+j)%2:
                        front(x+k*.103,z-.15,.024,.3,trim,.057,.05)
                    else:
                        front(x,z+k*.1,.29,.023,trim,.057,.05)
        for x in (-2.45,2.45):
            front(x,12.14,.39,.75,iron,.085,.07)
            for z in (12.33,12.69):
                diamond(x,z,.17,trim,.11)
                diamond(x,z,.12,masonry,.135)
    diamond(0,12.65,.215,stone,.098)

    # Party upstands, roof hatch, service vents and lower glazed monitor.
    b(-2.79,-5.32,12.55,.18,13.14,.19,masonry,top=trim)
    b(-2.79,6.73,7.3,.18,10.96,.18,masonry,top=trim)
    for path,z,h in [([(edge(-11.89),-11.89),(edge(1.25),1.25)],12.55,.19),
                     ([(edge(1.25),1.25),corner,end],7.3,.18)]:
        m.prism(path + [(x-.18,y) for x,y in reversed(path)], z, z+h, masonry, cap=trim)
    b(right-.09,11.94,7.3,.18,.54,.18,masonry,top=trim)
    b(-.56,-5.48,12.55,1.42,1.64,.17,iron)
    b(-.56,-5.48,12.72,1.23,1.44,.08,metal("967a65"))
    for x,y in ((1.55,-2.44),(-1.78,-.42),(-.69,-.42)):
        b(x,y,12.55,.69,.73,.36,metal("b1aba0"))
        m.column(x,y,12.91,.24,.13,iron,8)
    for x in (-1.8,-.6,.6,1.8):
        for z in (7.83,10.44):
            b(x-.30,1.28,z,.82,.106,1.59,room_window("637981",x,1.25,z))
            if m.detail:
                b(x-.30,1.32,z+.8,.86,.084,.06,iron)
                b(x-.30,1.32,z-.09,.96,.22,.09,trim)
    b(-.30,6,7.3,4.44,3.76,.31,iron)
    for i in range(5):
        b((i-2)*.86-.30,6,7.61,.78,3.53,.077,glass("637880"))
    b(-1.4,10.36,7.3,1.1,1.52,.44,"bbb5a6")
