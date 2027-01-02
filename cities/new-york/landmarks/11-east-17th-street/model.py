"""Seven-story store and loft, north side of East 17th."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="11 East 17th Street", at=[-73.99118062, 40.73773057],
             angle=-28.90074, group="building", replace=[[0, 0, 3, 4]],
             view=[0, -13.7, 16, 20.48, 39, 49], frame=320)

F = -14.6596
PLAN = [(-3.7781, F), (3.7046, F), (3.7041, 10.999),
        (3.7041, 14.9305), (-3.2268, 14.9305), (-3.2268, 10.6834),
        (-3.7787, 10.6835), (-3.7786, 6.7235)]
iron = metal("35343a")
edge = metal("514e50")
stone = "ebd8b8"
shade = "bf9877"
cream = "fff0cf"
roof = "766e69"


def build(m):
    m.prism(PLAN, 0, 23.5, brick("995948"), cap=roof)
    # The high front roof returns behind the arched parapet.
    m.box(-.86, F+2.16, 23.5, 5.82, 4.32, .62, brick("985749"), top="93867b")
    m.box(.05, F+2.17, 24.12, 3.63, 4.24, 1.88, "887971", top="b7afa3")
    m.box(2.86, F+.15, 23.5, 1.62, .3, .62, brick("9a5341"))

    # A facade parallel to the street. Depth is measured outward from the brick.
    def band(x, z, w, h, d, paint, start=0):
        m.box(x, F-(d+start)/2, z, w, d-start, h, paint)

    def panel(points, d, paint, back=None):
        pts = [(x, F-d, z) for x,z in points]
        m.quad(*pts, paint)
        if back is not None:
            for a,b in zip(pts, pts[1:]+pts[:1]):
                m.quad(b, a, (a[0], F-back, a[2]), (b[0], F-back, b[2]), paint)

    def arc(x, z, r, s, thickness, d, paint, count, full=False, back=None):
        def pt(i, inset):
            a = (2 if full else 1)*pi*i/count
            return x+(r-inset)*cos(a), z+(s-inset)*sin(a)
        for i in range(count):
            panel([pt(i, thickness), pt(i, 0), pt(i+1, 0), pt(i+1, thickness)],
                  d, paint, back)

    # Two-story limestone surround. The entry is on the right.
    band(-.04, 0, 7.43, 7.86, .055, "c8b496")
    for x,w in [(-2.19,1.72), (-.37,1.79), (1.08,1), (2.28,1.3)]:
        band(x, .12, w, 3.18, .115, room_window("534645", x, F, .12))
        band(x-w/2, .07, .085, 3.24, .19, iron)
    band(-1.28, 0, 3.65, .52, .22, iron)
    band(1.85, 2.5, 2.52, .13, .21, iron)
    band(0, 3.31, 6.3, .97, .23, iron)
    panel([(-3.1,2.99),(3.1,2.99),(3.1,3.12),(-3.1,3.12)], .91, iron, .14)
    m.quad((-3.1,F-.91,3.12),(3.1,F-.91,3.12),(3.1,F-.21,3.57),
           (-3.1,F-.21,3.57), metal("374443"))
    for x in (-2.23,-.75,.75,2.23):
        band(x, 4.31, 1.45, 2.26, .11, room_window("7b8582",x,F,4.31))
    for x in (-3,-1.5,0,1.5,3):
        band(x, 4.29, .095, 2.31, .17, iron)
    band(0, 6, 6.1, .08, .18, iron)
    band(0, 6.57, 6.2, .55, .205, stone)
    band(-.04, 7.12, 7.44, .61, .25, stone)
    band(-.04, 7.73, 7.46, .18, .39, cream)
    for side in (-1,1):
        x = side*3.37
        band(x, 0, .64, 7.12, .27, stone)
        band(x, 0, .66, 1.02, .315, shade)
        band(x, 1.02, .66, .19, .37, cream)
        panel([(side*u,z) for u,z in [(2.41,6.57),(3.06,5.98),(3.26,6.25),(2.58,6.86)]][::side],
              .38, cream, .13)
        if m.detail:
            band(side*3.13, 1.21, .12, 4.94, .34, cream)
            band(side*1.69, .96, .05, .65, .29, shade, .1)
            arc(side*3.16,7.35,.41,.36,.095,.34,shade,8,back=.23)
    band(0,6.65,4.98,.2,.36,cream)
    band(0,6.95,.78,.8,.38,stone)
    arc(0,7.35,.46,.57,.11,.46,cream,16,True,.23)
    if m.detail:
        for x in (-.64,.64):
            arc(x,7.12,.23,.26,.13,.37,shade,10,True,.21)
        band(0,4.28,6.18,.08,.3,edge)

    # Black iron five-light frames with projecting sills and center lintel plates.
    colors = ["59646b","75838b","485661","82939b","59616a"]
    for row,z in enumerate((8.05,11.56,15.07,18.58,21.48)):
        h = 2.64 if row<4 else 2.14
        band(0,z,4.97,h,.085,iron)
        for j in range(5):
            x = (j-2)*.95
            pane = room_window(colors[(row*3+j)%5],x,F,z)
            band(x,z+.15,.826,h-.32,.126,pane)
            if m.detail or row==3:
                band(x,z+h*.51,.84,.064,.18,iron,.115)
            if row>=3 and m.detail:
                band(x,z+.15,.038,h-.32,.166,iron,.119)
        for j in range(6):
            band((j-2.5)*.95,z,.115,h,.216,iron)
        band(0,z-.075,5.08,.14,.29,edge)
        band(0,z+h-.12,4.98,.125,.25,iron)
        if row<3:
            band(0,z+h-.19,1.05,.285,.295,edge)
            if m.detail:
                band(0,z+h-.13,.87,.13,.32,iron,.28)
        if m.detail:
            for j in {0:[2],2:[-1,2]}.get(row,[]):
                band(j*.95,z+.09,.58,.4,.55,"c8beb0")
                band(j*.95,z+.14,.49,.29,.57,edge,.54)

    # Fanlight, deep archivolt, keyed intrados and paired scroll shoulders.
    n = 20 if m.detail else 10
    spring = 23.62
    for i in range(n):
        def ray(k):
            a = k*pi/n
            return 1.49*cos(a), F-.14, spring+1.66*sin(a)
        m.tri((0,F-.14,spring),ray(i),ray(i+1),glass("758995"))
    arc(0,spring,1.58,1.75,.155,.23,iron,n,back=.01)
    arc(0,spring,2.03,2.38,.455,.37,stone,n,back=-.17)
    arc(0,spring,.59,.72,.14,.255,iron,n,back=.1)
    if m.detail:
        arc(0,spring,1.96,2.27,.095,.45,cream,n,back=.355)
        arc(0,spring,1.10,1.19,.045,.19,iron,n,back=.13)
        for k in range(1,10):
            a=k*pi/10
            band(1.59*cos(a),spring+1.8*sin(a)-.09,.138,.19,.41,cream,.21)
            if k%2:
                m.beam((.52*cos(a),F-.183,spring+.65*sin(a)),
                       (1.48*cos(a),F-.183,spring+1.64*sin(a)),.031,iron,5)
    for sign in (-1,1):
        band(sign*2.08,23.53,.98,.47,.29,stone)
        band(sign*2.98,22.05,1.04,1.99,.32,stone)
        arc(sign*2.98,22.99,.49,.61,.155,.45,cream,n,True,.305)
        if m.detail:
            arc(sign*2.98,22.99,.28,.36,.11,.41,shade,14,True,.30)
            for i in range(44):
                band(sign*(3.49+.12*(i%2)),8.16+i*.31,.145,.146,.079,"d9af86")
        for z in (19.17,20.04,20.91):
            for j in range(5):
                band(sign*(2.99+.162*(j-2)),z+.077*abs(j-2),.15,.21,.16,stone)

    # Rear yard elevation and the large segmented skylight in the roof shadow.
    for row in range(6):
        z = 4.24+row*3.24
        for x in (-1.86,.24,2.34):
            m.box(x,14.98,z,1.27,.14,2.18,iron)
            m.box(x,15.053,z+.1,1.07,.078,1.97,room_window("657781",x,15,z))
            if m.detail:
                m.box(x,15.09,z+1,.99,.06,.072,edge)
                m.box(x,15.04,z-.1,1.45,.32,.12,shade)
    for x in (-3.66,3.59):
        m.box(x,-.06,23.5,.19,20.51,.36,"ac8e75")
    m.box(-3.1,12.79,23.5,.19,4.2,.36,"ac8e75")
    m.box(3.59,12.59,23.5,.19,4.72,.36,"ac8e75")
    m.box(.24,14.8,23.5,6.47,.21,.36,"ac8e75")
    m.box(.37,1.21,23.5,5.1,4.6,.28,edge)
    m.box(.37,1.21,23.78,4.9,4.39,.19,glass("748691"))
    for i in range(-2,3):
        m.box(.37+i*.82,1.21,23.97,.065,4.39,.075,edge)
    if m.detail:
        for y in (.12,1.21,2.3):
            m.box(.37,y,23.97,4.9,.07,.052,edge)
    for x,y in [(-2.25,-7),(-1,-6.8),(1,9.3)]:
        m.box(x,y,23.5,.92,1.22,.61,"bfb7a8")
        m.column(x,y,24.11,.34,.09,iron,10)
