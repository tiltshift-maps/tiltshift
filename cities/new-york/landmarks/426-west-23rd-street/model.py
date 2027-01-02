"""426 West 23rd. Positive local Y faces the London Terrace side of the street."""
from art import brick, metal, glass, room_window

W, E, F = -4.125, 3.665, 13.49
PLACE = dict(name="426 West 23rd Street", at=[-74.00255698, 40.74672021],
             angle=-29.07, group="building", view=[-.23, 12, 11, 20.65, 46, -166], frame=320,
             replace=[[0, 0, 2, 2]])


def build(m):
    stone, trim, reveal = "dabca6", "f0d7bc", "957466"
    iron, bronze = metal("322b30"), metal("56443c")
    rear, deck = brick("996555"), "a79889"
    box = m.box

    # Set back twice at the garden. The upper survey face wraps an east recess.
    m.prism([(W,-8.14),(-1.64,-8.14),(-1.64,-15.37),(E,-15.37),
             (E,-6.1),(W,-6.1)], 0,10.8,rear,deck)
    m.prism([(W,-6.1),(E,-6.1),(E,F),(W,F)],0,20.4,stone,deck)
    m.prism([(W,-2.24),(E,-2.24),(E,F),(W,F)],20.4,21.3,stone,"bfb8ac")
    m.prism([(W,-2.24),(E,-2.24),(E,8.96),(.7,8.96),(.7,11.7),(W,11.7)],
            21.3,22.9,"aa9383","cec7b9")
    for x in (W+.08,E-.08):
        box(x,-7.12,10.8,.16,2.04,.3,reveal)
    for x in (-1.56,E-.08):
        box(x,-11.75,10.8,.16,7.22,.3,reveal)
    box(1.01,-15.29,10.8,5.3,.16,.3,reveal)
    for x,y,z,w,d in [(-2.4,6,22.9,1.32,2.2),(1.25,1.3,22.9,1.7,2),
                       (.2,-12,10.8,1.3,1.6)]:
        box(x,y,z,w,d,.21,bronze)
        box(x,y,z+.21,w-.18,d-.18,.08,glass("66797c"))
        if m.detail:
            box(x,y,z+.29,.07,d,.035,trim)
    box(-3.6,9.94,22.9,.66,.95,.75,rear)
    box(-3.6,9.94,23.65,.79,1.08,.13,bronze)
    for y in (3.6,4.7):
        box(2.93,y,22.9,.92,.86,.58,"918b81")
        m.column(2.93,y,23.48,.29,.05,iron,8)

    # Garden elevation and rear return of the narrow lower wing.
    for j,(y,z) in enumerate([(-15.37,.75),(-15.37,4.26),(-15.37,7.73),
                              (-6.1,11.56),(-6.1,15),(-6.1,18.05)]):
        for x in ((-.16,2.22) if j<3 else (-2.74,-.23,2.28)):
            box(x,y-.035,z,1.42,.08,2.06,bronze)
            box(x,y-.09,z+.1,1.21,.04,1.86,room_window("526066",x,y,z))
            if m.detail:
                box(x,y-.13,z+1.03,1.26,.05,.09,iron)
                box(x,y-.12,z-.1,1.62,.24,.15,trim)
        if j<3:
            box(-1.68,-10.13,z,.1,1.08,1.9,room_window("536368",-1.64,-10.13,z))

    def front(x,z,w,h,d,color,offset=0):
        box(x,F+offset+d/2,z,w,d,h,color)

    # Shallow segmental heads. Each curved band runs between two parabolas.
    def band(x,z,width,lower,upper,rise,depth,color):
        def point(t,h):
            return x+width*t/2,F+depth,z+h+rise*(1-t*t)
        n = 8 if m.detail else 4
        for k in range(n):
            a,b = 2*k/n-1,2*(k+1)/n-1
            m.quad(point(b,lower),point(a,lower),point(a,upper),point(b,upper),color)

    front(-.23,0,7.79,3.55,.055,"c5aa98")
    front(-.23,3.55,7.79,.11,.13,trim)
    for j,(z,h) in enumerate([(.84,1.92),(4.62,3.51),(10.22,2.71),
                              (14.52,2.18),(17.94,1.79)]):
        for i,x in enumerate((-2.79,-.23,2.33)):
            if not j and i==2:
                continue
            w = 1.48 if j<3 else 1.39
            pane = room_window(("465057","5a6063","454951")[(i+j)%3],x,F,z)
            front(x,z,w,h,.10,iron)
            front(x,z+.09,w-.18,h-.16,.035,pane,.1)
            band(x,z+h,w,-.22,.04,.16,.105,iron)
            band(x,z+h,w+.24,.04,.19,.16,.17,trim)
            front(x,z-.12,w+.18,.13,.21,trim)
            front(x,z+h*.51,w,.087,.045,iron,.137)
            if m.detail:
                for dx in (-w*.145,w*.145):
                    front(x+dx,z+.09,.035,h-.16,.03,bronze,.14)
                for t in (.25,.75):
                    front(x,z+t*h,w-.15,.035,.03,bronze,.14)
                band(x,z+h,w+.24,.19,.235,.16,.18,reveal)
                if not j:
                    for k in range(-3,4):
                        front(x+.19*k,z,.045,h,.06,iron,.19)
            if i!=1 and (j>=3 or (j==2 and i==0) or (j==1 and i==2)):
                front(x,z-.64,.81,.49,.085,reveal)
                front(x,z-.57,.69,.36,.03,iron,.09)
                if m.detail:
                    for k in range(3):
                        front(x,z-.52+.105*k,.69,.035,.04,"a09484",.12)

    # East entrance, transom, flanking lamps and wrought iron garden enclosure.
    front(2.33,0,1.75,3.21,.12,iron)
    front(2.33,.14,1.46,2.91,.04,glass("393738"),.12)
    for x in (1.35,3.31):
        front(x,0,.22,3.27,.23,stone)
        front(x,2.41,.17,.41,.17,bronze,.24)
        front(x,2.47,.13,.29,.055,trim,.41)
    front(2.33,3.25,2.26,.3,.37,trim)
    front(2.33,.05,1.5,.22,.04,metal("be945d"),.17)
    front(2.33,2.56,1.5,.1,.04,bronze,.17)
    if m.detail:
        for k in range(-4,5):
            front(2.33+.157*k,.28,.046,2.75,.045,iron,.17)
    for z in (.14,.93):
        front(-.23,z,7.74,.073,.075,iron,2.14)
        for x in (W+.07,1.3):
            box(x,F+1.07,z,.07,2.14,.07,iron)
    for k in range(45 if m.detail else 12):
        front(-4.03+7.6*k/(44 if m.detail else 11),.04,.046,1.02,.046,iron,2.16)
    for k in range(8):
        box(-3.59+.63*k,F+1.4,.1,.67,.88,.62+.14*(k%3),("455a38","53693e")[k%2])

    # Three pairs of carved consoles under a deep, stepped metal cornice.
    for z,h,d,col in [(20.25,.12,.22,bronze),(20.37,.56,.19,iron),
                      (20.93,.13,.48,bronze),(21.06,.18,.64,iron),(21.24,.1,.71,bronze)]:
        front(-.23,z,7.79,h,d,col)
    for x in (-3.86,-2.18,-1.36,.9,1.72,3.4):
        front(x,20.04,.22,.89,.34,bronze)
        front(x,20.57,.29,.36,.56,iron)
        if m.detail:
            front(x,20.26,.32,.11,.44,bronze)
            front(x,20.78,.36,.12,.63,bronze)
    if m.detail:
        for k in range(32):
            front(-3.96+.24*k,20.8,.105,.13,.32,"876b58")
