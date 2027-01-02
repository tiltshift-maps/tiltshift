"""405 West 14th. Local +Y runs from the shop through the two lower roofs."""
from art import brick, glass, metal, room_window

PLACE = dict(name="405 West 14th Street", group="building",
             at=[-74.00576956, 40.74146515], angle=-29.1477,
             replace=[[0, 0, 1, 1]], view=[0, -15, 8, 20.62, 45, 35])

W = 8.708
F = -17.692
brownstone = "644338"
iron = metal("473936")
cream = "eee6d7"
shade = "bfb6a8"
sash = metal("372e2c")


def build(m):
    # CityGML breaks translated back onto the photogrammetric parcel.
    for a, b, h, roof in [(F, -.08, 15.77, "c9c2b6"),
                          (-.08, 12.96, 9.2, "807972"),
                          (12.96, 17.53, 5.4, "b8aea0")]:
        if a == 12.96:
            # The last 0.68 m steps in against the tall eastern rear wall.
            m.prism([(-4.354,a),(4.354,a),(4.354,17.56),(3.68,b),
                     (3.68,17.67),(-4.354,17.68)], 0, h, brick("a2523e"), cap=roof)
        else:
            m.box(0, (a+b)/2, 0, W, b-a, h, brick("a2523e"), top=roof, bottom=False)
        for sign in (-1, 1):
            m.box(sign*4.254, (a+b)/2, h, .2, b-a, .25, brownstone, top=shade)
        m.box(0, b-.1, h, W-.4, .2, .25, brownstone, top=shade)

    def front(x, z, w, h, reach, color, start=-.01):
        assert w > 0 and h > 0 and reach > start
        m.box(x, F-(reach+start)/2, z, w, reach-start, h, color)

    # Twelve brownstone heads, deep lower sills and three-over-three grids
    # on each half of the double hung sash.
    for level, z in enumerate((5.05, 8.58, 12.01)):
        h = (2.38, 2.26, 2.05)[level]
        for i, x in enumerate((-3.03, -1.01, 1.01, 3.03)):
            pane = room_window(("465662", "566471", "52616b")[level], x, F-.3, z)
            front(x, z-.05, 1.24, h+.1, .06, sash)
            front(x, z+.04, 1.07, h-.08, .095, pane, .05)
            front(x, z-.16, 1.36, .16, .22, brownstone)
            front(x, z+h, 1.39, .32, .175, brownstone)
            front(x, z+h*.5-.035, 1.13, .07, .145, sash, .08)
            if m.detail:
                front(x, z+h-.045, 1.29, .055, .12, iron)
                for dx in (-.18, .18):
                    front(x+dx, z+.04, .032, h-.08, .119, iron, .09)
                for t in (.25, .75):
                    front(x, z+h*t, 1.08, .035, .13, iron, .09)
                front(x, z-.05, 1.39, .06, .245, "805949")

    # Projecting metal crown, paired mouldings, console brackets and
    # shallow relief bosses in the recessed frieze.
    front(0, 14.64, W, 1.38, .16, iron)
    for z, h, reach, paint in [(14.6,.12,.33,brownstone), (14.76,.07,.26,"997762"),
                               (15.3,.12,.3,brownstone), (15.88,.16,.53,iron),
                               (16.04,.16,.62,metal("705749"))]:
        front(0, z, W, h, reach, paint)
    for j in range(5):
        x = (j-2)*2.02
        front(x, 14.84, .24, 1.04, .39, brownstone)
        front(x, 15.68, .36, .2, .49, iron)
        if m.detail:
            front(x, 15.01, .11, .62, .415, "896654", .37)
            front(x, 14.71, .32, .18, .435, brownstone)
            if j < 4:
                for k in range(10):
                    front(x+.29+k*.16, 15.42, .084, .15, .235, "806252")
                m.ellipsoid(x+1.01, F-.17, 15.08, .21, .09, .14, metal("906e54"), 8, 4)

    # Painted shopfront. Two narrow pairs beside a wider three-leaf display.
    front(0, 0, W, 4.56, .075, shade)
    front(0, 4.02, W, .54, .235, cream)
    front(0, 4.56, W, .13, .38, shade)
    front(0, 4.69, W, .09, .43, cream)
    for x in (-4.1, 4.1):
        front(x, .01, .49, 4.2, .28, cream)
        front(x, 4.07, .47, .77, .44, cream)
        if m.detail:
            front(x, 4.21, .33, .25, .46, shade)
            m.ellipsoid(x, F-.299, 4.81, .232, .143, .24, cream, 10, 6)
            front(x, 2.36, .09, .41, .55, iron)
            front(x, 2.48, .21, .27, .64, glass("b39972"), .44)
            front(x, 2.75, .27, .09, .69, iron, .41)
    for x in (-1.51, .68):
        m.column(x, F-.17, .04, .164, 4.05, cream)
        front(x, .01, .42, .63, .39, cream)
        m.column(x, F-.17, 3.74, .207, .27, shade)
    for left, right, count in [(-3.84,-1.69,2), (-1.33,.5,2), (.86,3.84,3)]:
        width = right-left
        pitch = width/count
        x = (left+right)/2
        front(x, .02, width, 3.63, .14, cream)
        tint = room_window("394d52", x, F, .58)
        for k in range(count):
            u = left+pitch*(k+.5)
            front(u, .59, pitch-.126, 2.62, .174, tint, .11)
            if m.detail:
                front(u, .14, pitch-.16, .32, .168, shade, .13)
                front(u, .17, pitch-.22, .26, .19, cream, .16)
                front(u, 1.31, .038, .47, .216, metal("b19b72"), .15)
                front(u, 3.255, pitch-.09, .17, .175, glass("485253"), .125)
        # Sloping fabric with a deep valance and triangular end cheeks.
        cloth = "543337"
        front(x, 3.06, width, .24, .98, cloth, .89)
        a, b = F-.98, F-.08
        m.quad((left,a,3.3),(right,a,3.3),(right,b,4),(left,b,4),cloth)
        for edge in (left,right):
            m.tri((edge,a,3.3),(edge,b,3.3),(edge,b,4),cloth)
        if m.detail:
            front(x, 3.055, width, .035, .998, "8a5951", .94)
            for u in (left+.06,right-.06):
                m.beam((u,b,3.24),(u,a,3.24),.027,iron)

    # Plain rear reveals are interpretive.
    for y, z, n in [(-.08,10,4),(-.08,13.05,4),(12.96,6.14,3)]:
        for i in range(n):
            x = (i-(n-1)/2)*2.05
            m.box(x,y+.03,z,1.28,.09,1.98,iron)
            m.box(x,y+.079,z+.09,1.07,.054,1.78,room_window("536061",x,y,z))
            if m.detail:
                m.box(x,y+.099,z+.97,1.12,.08,.068,sash)
                m.box(x,y+.09,z-.09,1.36,.22,.12,brownstone)

    # Pale front membrane, low curb and plant on the intermediate roof.
    m.box(0,-1.42,15.77,8.24,.29,.18,shade)
    m.box(-3.74,-10.9,15.77,.64,.79,.39,brownstone,top=iron)
    if m.detail:
        for i in range(8):
            m.box(0,-3.15-i*1.85,15.77,8.28,.04,.025,"afa89d")
    for x,y,z,w,d,h in [(-1.25,3.1,9.2,2.1,2.9,1.24), (1,3.4,9.2,1.38,1.65,.91),
                        (-1.84,5.62,9.2,1.3,1.37,.69), (1.35,15.2,5.4,2.16,1.75,.72)]:
        m.box(x,y,z,w+.15,d+.15,.18,iron)
        m.box(x,y,z+.18,w,d,h,metal("8e9993"),top="afb6ac")
        m.column(x,y,z+.18+h,w*.34,.1,metal("455152"),12)
        if m.detail:
            m.column(x,y,z+.28+h,.16,.055,shade,8)
            for i in range(4):
                m.box(x,y-d/2,z+.26+i*.13,w*.82,.085,.053,iron)
