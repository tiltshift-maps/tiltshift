"""Chelsea, the pale house with the retained parlor portal."""
from math import sin, cos, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="464 West 23rd Street", at=[-74.00389783, 40.74733742],
             angle=-29.06298, group="building", replace=[[0, 0, 2, 2]],
             view=[0, 8.6, 10.5, 21.12, 53, -145])

F = 8.599
stone, trim, shade = "e0d4bf", "d1bfa7", "a69681"
iron, bronze = metal("393736"), metal("64594c")
cornice = "494442"
bays = (2.16, 0, -2.16)
tiers = ((.54, 1.57), (3.46, 2.31), (7.42, 1.99), (10.93, 1.82), (14.1, 1.49))


def build(m):
    # Collinear survey points along the adjoining houses collapse to four corners.
    m.prism([(-3.412,-8.598), (3.410,-8.598), (3.412,F), (-3.410,F)],
            0, 18.06, brick("956857"), cap="d9d7cc")

    def front(x, z, w, h, paint, depth=.08, off=0):
        m.box(x, F+off+depth/2, z, w, depth, h, paint)

    def arch(x, z, radius, rise, thickness, depth, paint, round_top=False):
        # Extruded segmental moulding. The full semicircle fits the former door.
        n = 12 if m.detail else 6
        def point(i, outer, y):
            t = pi*i/n
            dx = cos(t)*(radius + (outer if round_top else 0))
            dz = sin(t)*rise + (sin(t) if round_top else 1)*outer
            return (x+dx, F+y, z+dz)
        for i in range(n):
            a,b,c,d = [point(j,k,depth) for j,k in
                       ((i,0),(i+1,0),(i+1,thickness),(i,thickness))]
            m.quad(a,b,c,d,paint)
            m.quad(d,c,point(i+1,thickness,0),point(i,thickness,0),paint)
            m.quad(b,a,point(i,0,0),point(i+1,0,0),shade)

    front(0, 0, 6.82, 2.51, "c6b9a5", .05)
    front(0, 2.51, 6.82, 13.94, stone, .05)
    front(-1.11, 2.38, 4.58, .23, trim, .15)
    for j,(z,h) in enumerate(tiers):
        for i,x in enumerate(bays):
            # Yard elevation with shallow brick headers and stone stools.
            pane = room_window("57686b",x,-8.6,z)
            m.box(x,-8.63,z,1.12,.09,h,iron)
            m.box(x,-8.7,z+.07,.94,.07,h-.14,pane)
            if m.detail:
                m.box(x,-8.76,z+h*.49,1,.06,.06,iron)
                m.box(x,-8.67,z-.11,1.29,.24,.11,shade)
                m.box(x,-8.65,z+h,1.25,.14,.18,"784a3d")
            if i==0 and j<2:
                continue
            pane = room_window(("566467","586365","637377")[i],x,F,z)
            front(x,z,1.06,h,iron,.1)
            front(x,z+.08,.89,h-.16,pane,.04,.09)
            if j:
                arch(x,z+h-.04,.53,.085,.08,.13,iron)
                if m.detail:
                    arch(x,z+h+.04,.67,.085,.14,.087,"daceb8")
            front(x,z-.105,1.49 if j>1 else 1.15,.105,trim,.25)
            if j>1:
                front(x,z-.16,1.55,.06,shade,.21)
                for s in (-.56,.56):
                    front(x+s,z-.28,.18,.13,trim,.19)
            if m.detail:
                front(x,z+h*.49,1,.06,iron,.04,.13)
                front(x,z+.06,.035,h-.12,iron,.03,.13)
                if not j:
                    for k in range(-3,4):
                        front(x+k*.13,z,.025,h,iron,.035,.19)
                if (j,i) in ((1,1),(2,0),(2,1),(4,0),(4,1)):
                    front(x,z+.03,.52,.36,"ccc4b5",.44,.12)
                    for k in range(4):
                        front(x,z+.09+k*.067,.42,.035,bronze,.025,.56)

    # Garden-level vestibule under the old raised entry.
    x = bays[0]
    front(x,0,1.75,2.98,shade,.12)
    front(x,0,1.49,2.28,iron,.16)
    front(x,.08,1.32,2.11,glass("695749"),.055,.13)
    front(x-.33,0,.075,2.23,iron,.06,.18)
    front(x,1,.95,.06,bronze,.05,.19)
    front(x,2.94,1.57,.52,trim,.17)
    front(x,3.41,1.55,1.8,iron,.2)
    pane = room_window("485558",x,F,3.46)
    for s in (-1,1):
        front(x+s*.35,3.54,.59,1.54,pane,.05,.18)
        p=x+s*1.01
        front(p,0,.35,5.99,trim,.22)
        for z in (2.25,2.44,2.59,5.18,5.93):
            front(p,z,.42,.1,shade,.32)
        front(p,5.38,.28,.58,shade,.39)
        if m.detail:
            front(p,5.72,.32,.22,trim,.49)
            front(p,5.28,.18,.24,trim,.35)
            front(x+s*.59,2.42,.13,.32,bronze,.32)
            front(x+s*.59,2.49,.15,.18,"edcd99",.05,.31)
    for k in range(12):
        def fan(i):
            return x+.77*cos(pi*i/12), F+.2, 5.21+.77*sin(pi*i/12)
        m.tri((x,F+.2,5.21),fan(k+1),fan(k),glass("403f3a"))
    arch(x,5.21,.77,.77,.12,.29,trim,True)
    front(x,6.02,2.43,.26,shade,.35)
    front(x,6.25,2.49,.1,trim,.49)
    arch(x,6.35,1.26,.28,.13,.51,shade)
    arch(x,6.48,1.26,.28,.08,.57,trim)
    if m.detail:
        for k in range(-4,5):
            front(x+k*.24,6.14,.12,.11,trim,.425)
    # Clipped hedge in the long dark planter, leaving the door approach open.
    m.box(-1.19,9.57,.02,4.24,.62,.36,iron)
    m.box(-1.19,9.57,.38,4.29,.66,1.14,"345333",top="507343")

    front(0,16.45,6.82,1.5,cornice,.16)
    for z,d,h,c in ((16.61,.26,.1,bronze),(17.32,.46,.2,iron),
                    (17.73,.6,.23,cornice),(17.96,.65,.1,"766f63")):
        front(0,z,6.82,h,c,d)
    for p in (-2.96,-1.47,-.73,.73,1.47,2.96):
        front(p,16.37,.23,1.04,iron,.34)
        front(p,16.84,.3,.52,bronze,.51)
        if m.detail:
            for z,d in ((16.42,.42),(16.94,.55),(17.23,.57)):
                front(p,z,.33,.12,cornice,d)
    if m.detail:
        for k in range(-9,10):
            front(k*.355,17.51,.15,.22,bronze,.52)
        for p in bays:
            front(p,16.8,.92,.42,"635b51",.18)
    # Pale membrane and low service fixtures between the shared walls.
    for p in (-3.31,3.31):
        m.box(p,0,18.06,.18,17.19,.19,"b9ae9e")
    for y in (-8.5,8.5):
        m.box(0,y,18.06,6.43,.18,.19,trim)
    for y in (4.1,-4.86):
        m.box(.19,y,18.06,1.36,1.19,.29,bronze)
        m.box(.19,y,18.35,1.11,.96,.09,glass("91a1a0"))
        if m.detail:
            m.box(.19,y,18.44,.06,.96,.05,bronze)
    for y in (6.2,-1.4,-6.5):
        m.box(-2.79,y,18.06,.75,1.12,.89,brick("996e54"))
        m.box(-2.79,y,18.95,.86,1.24,.13,shade)
        if m.detail:
            for dy in (-.26,.26):
                m.column(-2.79,y+dy,19.08,.17,.18,bronze,8)
    if not m.detail:
        # Keep the same flue silhouette.
        for y in (6.2,-1.4,-6.5):
            m.box(-2.79,y,19.08,.34,.84,.18,bronze)
