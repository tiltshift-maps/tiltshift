"""The narrow Bearns loft, facing south onto North Moore."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window

PLACE = dict(name="41 North Moore Street", group="building",
             at=[-74.0080495, 40.72009529], angle=-7.47,
             replace=[[0, 0, 2, 4]], view=[0, -8, 13, 20.32, 39, 17], frame=340)


def build(m):
    clay = brick("c58b67")
    terra, pale = "a36349", "ebdbbd"
    iron, shadow = metal("b5aa92"), metal("544b43")
    green = metal("364f49")
    front = -10.69
    # Follow the inset party wall behind the projecting corner pilaster.
    ring = [(-3.045, front), (3.043, front), (3.043, 10.69),
            (-3.043, 10.69), (-3.044, -.76), (-3.065, -.76),
            (-3.065, -10.14), (-3.045, -10.14)]
    m.prism(ring, 0, 23.18, clay, cap="716e68")
    wall = m.wall(ring[0], ring[1])

    def slab(x, z, w, h, depth, color, start=-.02):
        assert min(w, h, depth) > 0
        m.box(x, front-start-depth/2, z, w, depth, h, color)

    def rod(a, b, radius=.025, paint=iron):
        m.beam(a, b, radius, paint, 4)

    # Raised freight platform, timber shop and separate west entrance.
    slab(0, 0, 5.99, .47, 1.53, "635854")
    slab(0, .47, 6, .09, 1.56, "aa9d88")
    for j in range(3):
        slab(-1.98, 0, 1.48, .14*(3-j), .30, "978979", 1.54+.30*j)
    for x, w in [(-1.99, 1.46), (.04, 2.34), (2.04, 1.36)]:
        slab(x, .56, w, 3.35, .11, "75472f")
        for sign in (-1, 1):
            s = x+sign*w*.23
            wall.panel(s+3.045, 1.08, w*.425, 2.08, glass("354c54"), .12)
            if m.detail:
                wall.panel(s+3.045, .66, w*.37, .3, "956242", .125)
                wall.panel(s+3.045, 3.27, w*.42, .49, glass("48616a"), .12)
                if x != .04:
                    slab(x+sign*.085, 1.42, .045, .39, .09, "c4a270", .085)
        # Sloping cloth hood with a returned valance.
        a, b = x-w/2, x+w/2
        m.quad((a,front-.08,3.86),(a,front-.81,3.05),
               (b,front-.81,3.05),(b,front-.08,3.86),"344157")
        slab(x, 2.88, w, .18, .06, "243146", .78)
    for x in (-2.86,-1.2,1.28,2.86):
        slab(x,.56,.15,3.37,.23,pale)
    slab(0,3.93,5.86,.27,.32,iron)
    slab(0,4.2,5.94,.12,2.67,"716f66")
    for x in (-2.65,0,2.65):
        slab(x,4.32,.095,.11,2.79,shadow)
        if x:
            rod((x,front,7.52),(x,front-2.59,4.4),.036)
    for x in (-.93,.67,2.55):
        rod((x,front-1.43,.54),(x,front-1.43,1.54),.038,shadow)
    rod((-.93,front-1.43,1.54),(2.55,front-1.43,1.54),.04,shadow)

    # Iron-framed triples. The fifth floor keeps a straight lintel.
    levels = [5.05,8.85,12.53,16.32,19.75]
    for row,z in enumerate(levels):
        h = [2.68,2.52,2.48,2.36,1.94][row]
        slab(0,z-.16,4.52,.16,.29,pale)
        if row < 4:
            slab(0,z+h,4.45,.32,.24,pale)
            for x in (-.73,.73):
                slab(x,z,.17,h,.25,pale)
                if m.detail:
                    slab(x,z+h-.15,.31,.15,.32,"d2c1a5",.01)
                    slab(x,z,.24,.21,.32,"d2c1a5",.01)
        for i,x in enumerate((-1.46,0,1.46)):
            pane = room_window(["405963","58707a","3a505c"][(row+i)%3],x,front,z)
            s = x+3.045
            if row == 4:
                wall.arch(s,z,1.27,h+.08,terra,.03)
                wall.arch(s,z,1.05,h,pane,.06)
            else:
                wall.panel(s,z,1.29,h,shadow,.035)
                wall.panel(s,z+.06,1.17,h-.12,pane,.06)
            wall.panel(s,z+h*.47,1.09,.07,pale,.09)
            if m.detail:
                wall.panel(s,z+.06,.046,h-.12,iron,.105)
                if row == 4:
                    for k in range(8):
                        def point(j,r):
                            return wall.pt(s+r*cos(pi*j/8),z+h-.525+r*sin(pi*j/8),.11)
                        m.quad(point(k,.54),point(k,.66),point(k+1,.66),point(k+1,.54),"d79970")
        # Short lowest landing, full upper galleries and diagonal stairs.
        base = z-.08
        x,w = (-.83,2.65) if not row else (0,4.98)
        slab(x,base-.095,w,.095,1.21,iron)
        for side in (-1,1):
            end=x+side*(w/2-.035)
            slab(end,base,.056,.89,.07,iron,1.12)
            slab(end,base+.86,.056,.055,1.18,iron)
            if m.detail:
                rod((end,front,base-.61),(end,front-1.13,base-.08))
        slab(x,base+.86,w,.06,.075,iron,1.12)
        n=6 if row else 3
        for j in range(1,n):
            slab(x+w*(j/n-.5),base,.044,.87,.05,iron,1.13)
        if m.detail:
            slab(x,base+.13,w,.045,.052,iron,1.13)
            for j in range(n):
                mid=x+w*((j+.5)/n-.5)
                for k in range(10):
                    def loop(t):
                        a=2*pi*t/10
                        return (mid+.32*cos(a),front-1.155,base+.5+.35*sin(a))
                    rod(loop(k),loop(k+1),.016)
        if row:
            low=levels[row-1]-.08
            for out in (.34,.94):
                rod((-1.42,front-out,low),(1.05,front-out,base),.056)
            if m.detail:
                for k in range(1,14):
                    slab(-1.42+2.47*k/14,low+(base-low)*k/14,.21,.05,.64,iron,.32)

    # Broken terra-cotta courses and deep bracket cornice.
    for x in (-2.61,2.61):
        slab(x,15.34,.8,.48,.16,terra)
        slab(x,15.82,.83,.16,.28,"b47d59")
    slab(0,18.93,6,.24,.38,terra)
    slab(0,19.17,6,.11,.48,"88513d")
    slab(0,21.89,6,.17,.29,green)
    slab(0,22.06,6,.64,.42,"455951")
    slab(0,22.7,6,.31,1.01,green)
    slab(0,23.01,6,.31,1.17,"293d39")
    slab(0,23.32,6,.17,1.25,green)
    for j in range(10):
        x=-2.7+.6*j
        slab(x,22.36,.19,.34,.63,green,.38)
        if m.detail:
            slab(x,22.18,.14,.18,.26,"65796d",.38)
            slab(x,18.76,.14,.17,.26,terra)

    # Yard light on the north return and the exposed western half.
    for face,centres in [(m.wall(ring[2],ring[3]),(1.24,2.67,4.82)),
                         (m.wall(ring[3],ring[4]),(1.74,3.17,7.65,9.08))]:
        for z in levels:
            for s in centres:
                face.panel(s,z,1.08,2,shadow)
                face.panel(s,z+.08,.92,1.84,room_window("47616a",*face.pt(s,z)),.06)
                face.box(s,z-.12,1.26,.2,.12,"ad8569")
                if m.detail:
                    face.panel(s,z+.94,.95,.07,iron,.09)
                    face.panel(s,z+.08,.05,1.84,iron,.11)
                    face.box(s,z+2,1.22,.18,.16,terra)

    for x in (-2.94,2.94):
        m.box(x,0,23.18,.2,21.36,.59,clay,top="b2a393")
    for y in (-10.55,10.55):
        m.box(0,y,23.18,5.68,.26,.59,clay,top="b2a393")
    m.box(-1.47,3.58,23.18,2.29,6.9,1.06,"928e83",top="aca99e")
    m.box(-1.47,6.43,24.24,2,1.04,.29,"565456")
    m.box(.95,-6.03,23.18,2.85,3.35,.34,"484746")
    for x in (.23,1.67):
        for y in (-6.83,-5.31):
            m.box(x,y,23.52,1.19,1.21,.84,"aca89b")
            if m.detail:
                m.column(x,y,24.36,.45,.05,shadow,12)
                m.column(x,y,24.41,.14,.04,iron,8)
    for y in (-3,-1.63,8.66):
        m.column(-2.34,y,23.18,.23,1.24,iron,8)
        m.column(-2.34,y,24.42,.31,.11,shadow,8)
