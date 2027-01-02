"""A narrow daylight loft on the north side of West 25th."""
from art import brick, glass, metal, room_window

PLACE = dict(name="147 West 25th Street", at=[-73.99358279, 40.74515105],
             angle=-28.981, group="building", replace=[[0, 0, 3, 4]],
             view=[0, -13.4, 26, 19.27, 19, 32], detail=48, frame=340)

F = -13.613
iron = metal("393737")
trim = "b39a77"
buff = brick("987c5c")
stone = "ddd6c6"
lead = metal("727775")


def build(m):
    m.box(0, 0, 0, 10.496, -2*F, 48.6, brick("90715c"), top="ded8c7", bottom=False)

    def front(x, z, width, height, projection, paint):
        assert min(width, height, projection) > 0
        m.box(x, F-projection/2, z, width, projection, height, paint)

    def panel(x, y, z, w, h, paint):
        assert w > 0 and h > 0
        a, b = x-w/2, x+w/2
        if y > 0:
            a, b = b, a
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), paint)

    # Light showroom surround and a continuous dark second-floor lintel.
    front(0, 0, 10.46, 9.1, .075, stone)
    for x, w in [(-3.72, 1.84), (-.89, 3.46), (2.78, 3.46)]:
        front(x, .08, w, 4.26, .15, iron)
        for sign in (-1, 1):
            a = x+sign*w/4
            panel(a, F-.175, .23, w/2-.115, 2.96, glass("44606a"))
            panel(a, F-.175, 3.32, w/2-.115, .88, glass("70828a"))
            if m.detail and x < -3:
                front(x+sign*.14, .96, .045, .63, .225, metal("c1a671"))
    front(-3.72, 3.27, 2.13, .13, .62, iron)
    front(.95, .04, 7.38, .24, .21, lead)
    for x in (-4.85, 4.85):
        front(x, 9.1, .752, 39.5, .185, buff)
        if m.detail:
            front(x, 44.1, .83, .34, .29, trim)
            front(x, 44.5, .59, 2.61, .22, trim)

    # Six sashes, heavy paired mullions and textured brick aprons.
    for i in range(11):
        z = 5.24 if i == 0 else 9.67+(i-1)*3.82
        h = 3.16 if not i else 2.54
        front(0, z-.11, 8.96, h+.22, .105, iron)
        for j in range(6):
            x = (j-2.5)*1.47
            tint = room_window(("536879","687e89","485967")[(j+i*2)%3], x, F, z)
            panel(x, F-.13, z, 1.335, h, tint)
            if m.detail:
                front(x, z+h*.55, 1.38, .075, .163, iron)
                if (i,j) in ((3,0),(5,3),(7,0),(8,4),(9,1),(10,3)):
                    front(x, z-.03, .84, .48, .55, lead)
                    panel(x,F-.58,z+.06,.68,.28,iron)
        for x in (-1.47, 1.47):
            front(x, z-.1, .115, h+.20, .19, iron)
        if i:
            front(0, z-.98, 8.94, .86, .14, buff)
            front(0, z-.24, 9.04, .125, .26, trim)
            if m.detail:
                front(0,z-.99,8.92,.12,.215,trim)
                for k in range(-2,3):
                    front(k*1.47,z-.79,.16,.43,.18,trim)
        # Rear service elevation, set within masonry jambs.
        for k in range(5):
            x = (k-2)*1.91
            panel(x,-F+.028,z,1.28,h-.15,room_window("52616a",x,-F,z))
            if m.detail:
                m.box(x,-F+.075,z-.14,1.49,.15,.14,trim)
                m.box(x,-F+.035,z+1.17,1.31,.07,.075,iron)

    for z,w,d,h,c in [(4.54,10.42,.24,.24,stone),(8.64,10.39,.34,.23,trim),
                      (44.37,10.41,.37,.15,stone),(46.85,10.43,.32,.2,trim),
                      (47.12,10.48,.53,.18,iron),(47.34,10.46,.42,.23,trim)]:
        front(0,z,w,h,d,c)
    front(0,47.58,10.44,1.23,.2,buff)
    for x in (-4.6,0,4.6):
        front(x,47.65,1.12,1.53,.29,trim)
        front(x,49.18,1.26,.14,.35,stone)
    if m.detail:
        for i in range(18):
            front((i-8.5)*.54,46.61,.19,.45,.38,trim)
        for x in (-2.3,2.3):
            front(x,47.91,2.85,.51,.24,brick("80664d"))

    for x in (-5.14,5.14):
        m.box(x,0,48.6,.20,27.21,.45,trim)
    m.box(0,13.49,48.6,10.06,.22,.45,trim)
    # Registered six-corner headhouse, including the short dogleg.
    ring = [(-4.30,-12.88),(-.80,-12.88),(-.80,-4.45),(-1.82,-4.45),
            (-1.82,-3.95),(-4.30,-3.95)]
    m.prism(ring,48.6,52.8,brick("99836e"),cap="e5e0d2")
    if m.detail:
        for y in (-10,-7):
            m.box(-.77,y,49.48,.065,1.26,1.37,iron)
            for j in range(5):
                m.box(-.73,y,49.6+j*.25,.10,1.14,.075,lead)
    m.box(-1.45,3.1,48.6,2.29,3.53,.5,lead)
    m.box(-1.45,3.1,49.1,1.89,3.13,.16,glass("657077"))
    if m.detail:
        for y in (2.24,3.1,3.96):
            m.box(-1.45,y,49.23,1.99,.08,.1,lead)
    tank(m, 2.13,-9.36,2.03,3.15,3.75,lead)
    tank(m, 2.29,6.45,1.68,4.18,3.61,metal("535655"))


def tank(m,x,y,r,rise,h,roof):
    n = 16 if m.detail else 10
    z = 48.6+rise
    for s in (-1,1):
        for t in (-1,1):
            m.box(x+s*.61*r,y+t*.61*r,48.6,.21,.21,rise,iron)
        if m.detail:
            for a in (-1,1):
                m.beam((x+s*.61*r,y+a*.61*r,48.78),
                       (x+s*.61*r,y-a*.61*r,z-.06),.065,iron)
                m.beam((x+a*.61*r,y+s*.61*r,48.78),
                       (x-a*.61*r,y+s*.61*r,z-.06),.065,iron)
    m.box(x,y,z,r*1.94,r*1.94,.26,iron)
    m.column(x,y,z+.25,r,h,brick("94745a"),n,cap=False)
    if m.detail:
        for a in (.08,.24,.53,.81,.94):
            m.column(x,y,z+.25+a*h,r+.035,.072,iron,n)
    m.column(x,y,z+.25+h,r+.09,.14,roof,n)
    m.column(x,y,z+.39+h,r+.09,.71,roof,n,upper=.17)
