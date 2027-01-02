from math import pi, cos, sin
from art import brick, glass, metal, room_window

PLACE = dict(name="443–445 Broadway · 22 Mercer Street",
             at=[-74.00155596, 40.72050681], angle=-32.92575,
             group="building", replace=[[0, 0, 5, 5]],
             view=[24, .4, 15, 20.15, 49, -67])

stone, edge, shade = "e2c9ab", "f8e4c6", "ba987e"
sash, iron = "492e2b", metal("56413e")
clay = brick("b8664e")
west, east, south, north = -30.375, 30.605, -7.37, 8.16


def elevation(m, w, front):
    mid = w.length/2
    step = 2.31 if front else 2.39
    bays = [mid + (i-2.5)*step for i in range(6)]
    fine = m.detail
    trim = stone if front else "cfab90"

    def block(x, z, width, h, depth, paint, start=-.03):
        assert min(width, h, depth-start) > 0
        w.box(x, z, width, depth-start, h, paint, (start+depth)/2)

    def arch(x, z, r, h, paint, base=False):
        assert h > r > .1
        n = 10 if fine else 6
        w.arch(x, z, 2*r, h, paint, .055, n)
        if fine:
            # Extruded archivolt with a shaded intrados.
            def p(j, radius, d):
                a = pi*j/n
                return w.pt(x+radius*cos(a), z+h-r+radius*sin(a), d)
            for j in range(n):
                for a,b,c,d,t in ((r,.02,r,.19,shade),
                                  (r,.19,r+.15,.19,edge),
                                  (r+.15,.19,r+.15,-.025,trim)):
                    m.quad(p(j,a,b),p(j,c,d),p(j+1,c,d),p(j+1,a,b),t)
            block(x, z+h-.05, .23, .27, .25, trim)
            for sign in [-1,1]:
                u = x+sign*(r+.07)
                block(u,z+h-r-.18,.25,.18,.235,edge)
                if front and not base:
                    block(u,z,.13,h-r-.18,.16,stone)

    # Separate pier and opening rhythms on the two streets.
    for i,x in enumerate(bays):
        pane = room_window("42505a", *w.pt(x,.45))
        if front:
            arch(x,.1,.93,4.94,pane,True)
        else:
            w.panel(x,.15,1.92,5.14,pane,.06)
        if fine:
            block(x,.1,1.85,.33,.11,iron)
            block(x,3.31,1.87,.14,.12,iron)
            if i in ((2,3) if front else (1,4)):
                block(x,.43,.085,2.88,.115,iron)
                for sign in [-1,1]:
                    block(x+.13*sign,1.2,.045,.48,.15,edge)
    for i in range(7):
        x = mid+(i-3)*step
        paint = stone if front else iron
        block(x,0,.39 if front else .49,4.04 if front else 5.16,.26,paint)
        if fine:
            for z,h,width in [(0,.46,.55),(.46,.12,.48),
                              (3.74 if front else 4.83,.28,.5),
                              (4.02 if front else 5.11,.09,.6)]:
                block(x,z,width,h,.34,paint)
    block(mid,5.29,15.49,.45,.38,trim if front else iron)
    block(mid,5.74,15.5,.13,.49,edge)
    for floor,(z,h) in enumerate([(6.27,3.51),(11.42,3.22),(16.24,2.97),(20.79,2.67)]):
        if front:
            block(mid,z-.27,15.49,.14,.105,trim)
        for i,x in enumerate(bays):
            r = .605 if front else .65
            pane = room_window(["51616c","677784","485762"][(i+floor*2)%3],*w.pt(x,z))
            if front or floor == 0:
                arch(x,z,r,h,pane)
            else:
                w.panel(x,z,2*r,h,pane,.055)
            block(x,z-.13,1.89 if front else 1.61,.13,.26,trim)
            if front or floor:
                block(x,z+h+.32,2.05 if front else 1.72,.16,.32,trim)
            if fine:
                block(x,z+.55*h,2*r,.087,.107,sash)
                for sign in [-1,1]:
                    block(x+sign*(r-.033),z,.066,h-(r if front or not floor else 0),.094,sash)
                    if front:
                        u = x+sign*.84
                        block(u,z+h-.11,.14,.43,.21,shade)
                        block(u,z+h+.12,.19,.20,.285,edge)
                        block(u,z-.30,.16,.17,.19,edge)
                if front:
                    block(x,z+h+.48,2.13,.075,.39,edge)
    if front:
        for sign in [-1,1]:
            x = mid+sign*7.405
            for i in range(34 if fine else 1):
                h = 24.5/(34 if fine else 1)
                block(x,i*h,.65,h-.054,.185,stone)
        # Two balustrade spans with urns above the three pedestals.
        block(mid,5.57,5.18,.31,1.0,stone)
        block(mid,6.63,5.04,.15,.99,edge,.69)
        for k in [-1,0,1]:
            x = mid+k*step
            block(x,5.88,.42,.96,1.01,stone,.63)
            if fine:
                block(x,5.1,.34,.47,.61,shade)
                m.lathe(*w.xy(x,.82),[(.14,6.84),(.09,6.98),(.19,7.18),(.21,7.25)],edge,8)
        count = 8 if fine else 4
        for j in range(2*count):
            x = mid+step*((j+.5)/count-1)
            block(x,5.88,.107,.75,.89,trim,.78)
        # Projecting cornice, alternating modillions and shallow pediment.
        block(mid,24.43,15.5,.19,.31,edge)
        block(mid,25.68,15.51,.39,.76,stone)
        block(mid,26.07,15.52,.23,.88,edge)
        for j in range(-3,4):
            x = mid+j*step
            block(x,24.18,.34,1.5,.43,stone)
            block(x,25.11,.48,.57,.66,edge)
            if fine and j<3:
                for k in [1,2,3]:
                    block(x+k*step/4,25.36,.2,.32,.55,edge)
        for out in [-.14,.68]:
            a,b,c = [w.pt(mid+x,z,out) for x,z in [(-5.79,26.3),(5.79,26.3),(0,27.71)]]
            m.tri(a,b,c,stone)
        for sign in [-1,1]:
            a,b = mid+sign*5.79,mid
            m.quad(w.pt(a,26.3,-.14), w.pt(b,27.71,-.14),
                   w.pt(b,27.71,.68),w.pt(a,26.3,.68),edge)
            m.beam(w.pt(a,26.3,.68),w.pt(b,27.71,.68),.14,edge,6)
            if fine:
                for k in range(1,7):
                    block(mid+sign*.72*k,26.31,.21,1.32-.175*k,.75,edge,.61)
    else:
        block(mid,24.73,15.51,.24,.34,trim)
        block(mid,25.45,15.52,.54,.52,edge)
        if fine:
            for j in range(30):
                block(mid+(j-14.5)*.5,25.12,.22,.33,.4,stone)


def build(m):
    # Street walls carry their own finishes. The low elbow follows the
    # registered adjoining wall only where that wall actually exists.
    shell = [(west,south), (east,south), (east,north), (west,north)]
    for i,wall in enumerate(m.walls(shell)):
        m.quad(wall.pt(0,0),wall.pt(wall.length,0),wall.pt(wall.length,26.5),
               wall.pt(0,26.5),[brick("967263"),stone,brick("997264"),clay][i])
    m.cap(shell,26.5,"acaaa1")
    m.prism([(-29.8,-8.065),(-8.28,-8.065),(-8.28,south),(-29.8,south)],
            0,26.4,brick("967263"))
    m.prism([(-8.28,-8.065),(-3.36,-8.065),(-3.34,-10.52),(-5.55,-10.55),
             (-5.56,-14.77),(-.99,-14.77),(-.99,south),(-8.28,south)],
            0,10.8,"987767",cap="b3b1aa")
    elevation(m,m.wall(shell[1],shell[2]),True)
    elevation(m,m.wall(shell[3],shell[0]),False)

    # Roof levels from command 20, re-registered to the two street lines.
    for side,a,b,c,d,h,top in [(1,13,14.82,21.02,24.43,29.6,33.2),
                               (-1,12.88,14.5,21.05,24.06,29.7,33.4)]:
        def tier(path,z,t):
            ring = [(side*x,y) for x,y in path]
            if side<0:
                ring.reverse()
            m.prism(ring,z,t,"94877c",cap="dfdbcf")
            for wall in m.walls(ring):
                if wall.length<3:
                    continue
                n = int(wall.length/1.65)
                step = wall.length/n
                assert step>.22 and t-z>.8
                for j in range(n):
                    u = (j+.5)*step
                    wall.panel(u,z+.32,step-.19,t-z-.8,
                               room_window("536773",*wall.pt(u,z+.32)),.06)
                if m.detail:
                    wall.box(wall.length/2,t-.19,wall.length,.18,.19,"ede4d7")
        tier([(a,-5.9),(d,-5.9),(d,6.43),(b,6.43),(b,.41),(a,.41)],26.5,h)
        tier([(b,-1.74),(c,-1.74),(c,6.43),(b,6.43)],h,top)
        m.box(side*27,.32,26.5,5,12,.08,"b69378")
        m.box(side*10,6.3,26.5,3.7,2.1,.44,metal("646665"))
        for x in [5,10]:
            m.box(side*x,-4.55,26.5,3.42,2.63,.36,"ddd8cb",top=glass("465563"))
            if m.detail:
                for j in [-1,0,1]:
                    m.box(side*x+j*.84,-4.55,26.86,.07,2.62,.08,"aaa69d")
        if m.detail:
            for j in range(4):
                m.box(side*(25.36+j*1.1),5.53,26.58,.83,.84,.87,"626865",top="819279")
    m.prism([(-7.51,2.25),(-4.36,2.25),(-4.36,5.24),(-1.87,5.24),
             (-1.87,8.15),(-7.51,8.15)],26.5,33.9,"94877e",cap="cac7bb")
    m.box(2.84,6.12,26.5,5.8,4.05,5.3,"998a80",top="ddd8cd")
    for j in range(5):
        x = -3.12+1.78*j
        m.box(x,1.28,26.5,1.48,1.52,1.46,"777c79",top="b7b6a9")
        if m.detail:
            m.column(x,1.28,27.96,.55,.14,"4c5251",10)
    for y in [-7.22,8.02]:
        m.box(.11,y,26.5,60.92,.24,.63,"aa9081",top="d9cdbb")
