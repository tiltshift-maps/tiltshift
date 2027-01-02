"""The two former factories behind the continuous West 14th Street canopy."""
from math import pi, sin, cos
from art import brick, glass, metal, room_window

W, E, F = -10.837, 11.945, 14.687
R, T = -10.26, -16.54
PLACE = dict(name="414–418 West 14th Street", group="building",
             at=[-74.00653069, 40.74114076], angle=-29.074,
             replace=[[0, 0, 3, 3]],
             frame=320, view=[.5, 6, 12, 19.86, 54, 210])

iron = metal("372f2d")
steel = metal("51535a")
clay = brick("bd573b")
slate = metal("50515a")
roof = "bcb6ad"


def build(m):
    # The higher east part of the terrace sits behind the three narrow bays.
    m.prism([(W,R),(E,R),(E,F),(W,F)], 0, 18.6, clay, cap="89766a")
    m.box((E+4.5)/2, 12.7935, 18.6, E-4.5, 3.787, 2.9, clay, top="857c71", bottom=False)
    m.box(.554, .32, 18.6, E-W, 21.16, 6.7, slate, top=roof, bottom=False)
    m.box((-8.31+4.126)/2, -13.4, 0, 12.436, 6.28, 14.7, brick("905644"), top="807b73")
    m.box((W-8.31)/2, -13.4, 0, -8.31-W, 6.28, 18.1, clay, top=roof)
    # Thin masonry attic across the lower terrace, with daylight behind the arches.
    m.box(-3.1685, 14.47, 18.6, 15.337, .434, 2.9, clay, bottom=False)
    for x in (W+.11, 4.37):
        m.box(x, 12.55, 18.6, .22, 3.7, 2.75, clay, bottom=False)

    def pane(x, y, z, w, h, mat):
        a, b = x-w/2, x+w/2
        m.quad((b,y,z),(a,y,z),(a,y,z+h),(b,y,z+h),mat)

    def arch(x, z, width, shoulder, rise, y, mat):
        pane(x,y,z,width,shoulder-z,mat)
        n = 10 if m.detail else 4
        def p(i):
            return (x+width*.5*cos(pi*i/n), y, shoulder+rise*sin(pi*i/n))
        for i in range(n):
            m.tri((x,y,shoulder), p(i+1), p(i), mat)

    # Street elevation. The old factory's fourth floor has round arches.
    bays = [-8.98,-6.69,-4.40,-2.11,.18,2.47,5.93,8.12,10.31]
    for i, x in enumerate(bays):
        for floor, z in enumerate((4.94,9.05,13.20,17.39)):
            short = floor == 3
            rise = .65 if short or (floor == 2 and i < 6) else .16
            shoulder = z + (1.65 if short else 2.96) - rise
            tint = "8196a0" if short and i < 6 else ("314352","35414b","405361")[i%3]
            if m.detail:
                arch(x,z-.05,1.57,shoulder,.16+rise,14.71,brick("9d402d"))
            arch(x,z,1.36,shoulder,rise,14.75,iron)
            arch(x,z+.09,1.17,shoulder-.04,rise*.85,14.79,room_window(tint,x,F,z))
            m.box(x,14.78,z-.095,1.48,.26,.10,"cfbba2")
            if m.detail:
                bar = shoulder - (.08 if rise>.3 else .44)
                pane(x,14.83,bar,1.19,.07,iron)
                if not short or i >= 6:
                    for dx in (-.195,.195):
                        pane(x+dx,14.83,z+.08,.046,bar-z-.08,iron)
                    for k in range(1,4):
                        pane(x,14.84,z+(bar-z)*k/4,1.18,.033,steel)
                    for dx in (-.3,0,.3):
                        m.wire((x+dx,14.84,bar),(x+dx*1.4,14.84,shoulder+rise*.6),.017,iron)
    # Paired end corbels mark the seam between the two former fronts.
    for x in [-10.38,-7.835,-5.545,-3.255,-.965,1.325,3.82,4.96,7.025,9.215,11.54]:
        m.box(x,14.88,19.24,.29,.46,1.49,iron)
        m.box(x,15.04,20.01,.39,.77,.71,iron)
        if m.detail:
            m.box(x,15.07,20.46,.47,.89,.20,steel)
            m.box(x,14.94,19.47,.35,.50,.12,steel)
            m.beam((x,15.07,19.6),(x,15.44,20.23),.12,iron,6)
    for y,z,d,h,c in [(14.84,20.71,1.32,.31,iron),(14.91,21.02,1.46,.28,steel),
                      (14.95,21.30,1.59,.20,iron)]:
        m.box(.554,y,z,22.84,d,h,c)

    # Shop lights, narrow vestibules and paired entry pulls.
    for i,(x,w) in enumerate([(-9.72,1.04),(-7.43,2.34),(-4.52,2.27),(-1.62,2.27),
                              (1.29,2.30),(3.68,1.01),(5.94,2.06),(8.14,2.06),(10.34,2.06)]):
        pane(x,14.74,.04,w,4.39,iron)
        pane(x,14.79,.17,w-.18,4.08,room_window("263643",x,F,.17))
        if i in (1,4,7):
            pane(x,14.84,.1,.08,3.34,iron)
            if m.detail:
                for dx in (-.11,.11):
                    m.box(x+dx,14.83,.68,.034,.3,1.49,"dfcfac")
        if m.detail:
            pane(x,14.84,3.36,w,.12,iron)
            m.box(x,14.78,.02,w,.36,.12,steel)

    m.box(.554,16.45,4.48,22.76,3.63,.11,glass("789394"))
    m.box(.554,18.28,4.41,22.8,.18,.32,iron)
    for j in range(27 if m.detail else 14):
        x = -10.7 + 22.5*j/(26 if m.detail else 13)
        m.box(x,16.45,4.37,.088,3.64,.25,iron)
    for x in (-10.11,-3.14,3.84,4.98,11.6):
        m.wire((x,14.68,12.76),(x,18.28,4.65),.033,iron)
        m.beam((x,14.63,12.76),(x,14.89,12.76),.235,iron,10)
    if m.detail:
        for y in (15.5,16.52,17.54):
            m.box(.554,y,4.33,22.75,.09,.16,steel)

    # Recessed penthouse and service elevation.
    for i in range(12):
        x = -9.49+i*1.82
        pane(x,10.96,21.57,1.72,2.84,room_window("68808d",x,10.9,21.57))
    for x in (-9,-6.8,-4.6,-2.4,-.2,2,5.45,7.85,10.25):
        for z in (1,5,9,13,17,21.5):
            if x < 4 and z < 16: continue
            pane(x,-10.31,z,1.38,2.34,room_window("43505c",x,R,z))
            if m.detail:
                pane(x,-10.35,z,.062,2.34,iron)
                pane(x,-10.36,z+1.54,1.38,.07,iron)
    for x in (-6.9,-4.55,-2.2,.15,2.5):
        for z in (1,5,9):
            pane(x,-16.59,z,1.26,2.4,room_window("424954",x,T,z))

    # Stepped west core and open mechanical screen along the south roof edge.
    core = [(W,-6.59),(-4.45,-6.59),(-4.45,-5.29),(-6.05,-5.29),(-6.05,-3.65),
            (-5.18,-3.65),(-5.18,1.95),(-6.22,1.95),(-6.22,3.47),(-9.35,3.47),
            (-9.35,4.32),(W,4.32)]
    m.prism(core,25.3,28,steel,cap="696667")
    for x,y,w,d in [(-3.63,-10.12,14.4,.22),(3.46,-7.76,.22,4.5),
                    (-.45,-5.35,8.08,.22),(-10.72,-8.37,.22,3.49)]:
        m.box(x,y,25.3,w,d,2.5,slate,top="aba7a0",bottom=False)
    for x in (-9,-6.1,-3.3,-.55,2.1):
        m.box(x,-8.31,25.3,2.11,2.54,1.65,"97958d",top="cecac0",bottom=False)
        m.column(x,-8.31,26.95,.76,.15,iron,10)
        if m.detail:
            m.column(x,-8.31,27.1,.26,.08,"ada89c",8)
    if m.detail:
        for j in range(8):
            m.box(-3.63,-10.23,25.49+j*.29,14.2,.088,.086,"88878a")
    for x,y,w,d in [(.56,10.78,22.76,.22),(11.82,.23,.22,20.82),
                    (7.64,-10.12,8.12,.22),(-10.72,7.5,.22,6.36)]:
        m.box(x,y,25.3,w,d,.23,steel,bottom=False)
    m.box(-1.39,1.54,25.3,.81,.76,.45,steel,bottom=False)
    m.column(-1.39,1.54,25.75,.26,.65,iron,8)
