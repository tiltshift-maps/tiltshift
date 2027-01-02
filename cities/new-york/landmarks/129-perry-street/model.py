"""Perry Street tenement. Coordinates follow the deep lot axis."""
from art import ashlar, brick, glass, metal, room_window

# Clockwise from the west end of the street wall, up both pinched courts.
plan = [(-3.701,-14.896), (-3.704,-9.554), (-3.045,-8.361),
        (-3.048,-2.764), (-2.048,-2.764), (-2.050,.542), (-3.050,.542),
        (-3.052,3.668), (-3.713,4.945), (-3.716,10.42), (3.817,10.45),
        (3.821,4.641), (2.834,3.672), (2.835,.545), (1.645,.545),
        (1.647,-2.609), (2.837,-2.608), (2.841,-8.357), (3.830,-9.549),
        (3.833,-15.246)]
# Command 92 has a kink where its higher street bay ends. Intersect
# its two west faces with our street, court diagonals and rear break.
# Keep plan as the survey datum for all window and entrance stations.
shell = plan.copy()
shell[10:12] = [(3.79221,10.44990), (3.79265,4.61317)]
shell[18:] = [(3.79371,-9.50526), (3.79379,-10.58625), (3.76018,-15.24262)]
tail = [shell[9], shell[10], (3.79199,13.46350), (3.81550,13.46383),
        (3.815,14.465), (-3.719,14.619)]
PLACE = dict(name="129 Perry Street", group="building",
             at=[-74.00748116,40.73514942], angle=10.78,
             frame=320, view=[0,-14.9,13.8,20.84,33,-14], replace=[[0,0,1,1]])


def build(m):
    rust = brick("914f40")
    stone = ashlar("c8a883")
    sand, buff, umber = "b19073", "dfc6a0", "734538"
    iron, sash = metal("28534b"), "493835"
    deck = "ccc8bb"
    m.prism(shell[::-1],0,21.53,rust,deck)
    m.prism(tail,0,10.1,brick("a3624e"),"bab8b2")
    f = m.wall(plan[0],plan[-1])
    c = f.length/2

    def strip(x,z,w,h,d,color):
        # Stop only the east ends of the stone courses at the party line.
        end = min(x+w/2, 3.696)
        width = end-(x-w/2)
        assert width > 0 and min(h,d) > 0
        f.box(c+end-width/2,z,width,d,h,color,d/2)

    def rod(x,z,u,X,Z,U,r=.028):
        m.wire(f.pt(c+x,z,u),f.pt(c+X,Z,U),r,iron)

    # A limestone course wraps around the raised entry and cellar openings.
    strip(0,0,7.52,4.91,.105,stone)
    strip(0,4.91,7.53,.21,.35,buff)
    for sign in (-1,1):
        x = sign*2.39
        f.panel(c+x,.13,1.44,.88,glass("26363a"),.14)
        strip(x,1.02,1.85,.14,.24,sand)
        strip(x,1.17,1.48,.43,.17,buff)
        strip(x,1.61,1.75,.14,.29,sand)
        f.panel(c+x,1.75,1.36,2.36,room_window("53626a",*f.pt(c+x,1.75)),.15)
        strip(x,4.12,1.91,.24,.21,buff)
        strip(x,4.05,.32,.59,.26,sand)
        strip(sign*1.08,1.13,.36,3.37,.32,sand)
        strip(sign*1.08,4.49,.59,.24,.43,buff)
        if m.detail:
            strip(x,2.94,1.36,.075,.20,sash)
            strip(x,1.77,.06,2.28,.21,sash)
            for i in range(8):
                rod(x-.67+i*.19,.12,.18,x-.67+i*.19,1.04,.18)
            for i in range(8):
                for j,w in [(3.43,.61),(1.45,.23)]:
                    strip(sign*j,1.28+i*.44,w,.033,.14,"97745c")
            strip(sign*1.08,1.18,.48,.33,.39,buff)
            strip(sign*1.08,4.32,.46,.15,.37,stone)
    strip(0,1.13,1.79,3.23,.16,metal("203d37"))
    f.panel(c,3.87,1.55,.38,glass("344544"),.19)
    strip(0,4.42,1.81,.35,.34,sand)
    if m.detail:
        for x in (-.39,.39):
            f.panel(c+x,2.1,.63,1.53,glass("435453"),.20)
            strip(x,1.36,.57,.51,.22,"39564d")
        strip(.11,2.05,.055,.44,.26,"bb9351")
    for i in range(6):
        d = 1.99-i*.27
        f.box(c,i*.19,2.05,d,.19,sand if i%2 else stone,d/2+.10)
    for a in (-.96,.96):
        rod(a,2.05,.15,a,2.05,.68,.05)
        rod(a,2.05,.68,a,1.10,2.02,.05)
        for i in range(6):
            rod(a,1.14-.19*i,.68+i*.268,a,2.05-.19*i,.68+i*.268,.034)

    # Recess shadows, flanking piers, and paired centre sashes.
    for z,h,d in [(8.05,.16,.23),(14.8,.18,.31),(15.05,.13,.18),(20.84,.14,.22)]:
        strip(0,z,7.52,h,d,umber)
    strip(0,20.98,7.52,1.17,.13,"d5c5ad")
    strip(0,22.15,7.53,.11,.19,"837366")
    for a in (-1,1):
        strip(1.61*a,8.23,.28,6.51,.13,brick("a96149"))
        if m.detail:
            for i in range(6):
                strip(3.47*a,5.18+.47*i,.49,.39,.12,umber)
            for z in (8.27,13.6,14.55):
                strip(1.61*a,z,.46,.16,.20,"bb8166")
    for level in range(5):
        z = 5.65+3.16*level
        for bay,x in enumerate((-2.55,-.69,.69,2.55)):
            s = c+x
            pane = room_window(("53606a","48565d","647070")[(level+bay)%3],*f.pt(s,z))
            if level == 2:
                f.arch(s,z-.08,1.46,2.77,umber,.06)
                f.arch(s,z-.04,1.26,2.58,"bb8063",.09)
                f.arch(s,z,1.04,2.42,pane,.13)
                strip(x,z+2.39,.23,.36,.17,"c49575")
            else:
                f.panel(s,z-.06,1.24,2.21,sash,.045)
                f.panel(s,z,1.04,2.05,pane,.09)
                strip(x,z+2.15,1.33,.17,.16,"ad7258")
            strip(x,z-.18,1.32,.14,.21,"bb8e73")
            if m.detail:
                strip(x,z+1.05,1.1,.07,.16,sash)
                if level in (1,2):
                    for a in (-.57,.57):
                        strip(x+a,z,.085,1.83,.15,umber)
                if (level,bay) in [(0,3),(1,0),(2,3),(4,1)]:
                    strip(x,z+.03,.72,.38,.41,"b8b4a8")
                    f.panel(s,z+.11,.57,.19,"797872",.43)

        # Open green stair with a landing under each pair of inner windows.
        t = z-.31
        strip(0,t,3.18,.12,1.04,iron)
        for a in (-1.53,1.53):
            rod(a,t+1.03,0,a,t+1.03,1,.04)
            rod(a,t-.57,0,a,t,1,.04)
        rod(-1.53,t+1.03,1,1.53,t+1.03,1,.045)
        n = 18 if m.detail else 6
        for j in range(n+1):
            x = -1.53+3.06*j/n
            rod(x,t+.07,1,x,t+1.03,1)
        if level < 4:
            for u in (.24,.84):
                rod(-1.27,t+.1,u,1.27,t+3.2,u,.062)
                rod(-1.27,t+.92,u,1.27,t+4.02,u,.035)
                for j in range(5):
                    rod(-1.27+j*.635,t+.1+j*.775,u,-1.27+j*.635,t+.92+j*.775,u)
            if m.detail:
                for j in range(1,13):
                    x = -1.27+2.54*j/13
                    rod(x,t+.1+3.1*j/13,.24,x,t+.1+3.1*j/13,.84,.045)

    # Court windows and rear elevation clear of party walls.
    for i,j,count,first in [(10,9,4,3),(3,2,3,0),(5,4,1,0),(7,6,2,0),
                            (13,12,2,0),(15,14,1,0),(17,16,3,0)]:
        wall = m.wall(plan[i],plan[j])
        for k in range(count):
            s = wall.length*(k+.5)/count
            for floor in range(first,6):
                z = 2.04+3.22*floor
                wall.panel(s,z,.84,1.74,room_window("475961",*wall.pt(s,z)))
                if m.detail:
                    wall.box(s,z-.12,1.02,.14,.12,sand,.07)
                    wall.panel(s,z+.85,.86,.075,sash,.065)

    for i,(a,b) in enumerate(zip(shell,shell[1:])):
        w = m.wall(a,b)
        # Turn the coping inward along the fitted runs and court shoulders.
        inset = i in (10,11,17,18,19)
        w.box(w.length/2,21.53,w.length,.16,.31,"ab8e79",.08 if inset else -.08)
    # Unequal service housings straddling the narrow part of the roof.
    for x,y,w,d,h in [(-1.01,-1.46,1.72,2.36,2.14),(1.37,1.92,2.32,2.17,1.45)]:
        m.box(x,y,21.53,w,d,h,brick("885b4a"))
        m.box(x,y,21.53+h,w+.16,d+.16,.13,metal("716e65"))
        if m.detail:
            m.box(x,y-d/2,21.91,.8,.09,.91,metal("524e49"))
    for y in (-5.18,-7.83):
        m.box(2.40,y,21.53,.62,.93,.47,metal("98958d"))
    m.box(1.75,7.64,21.53,2.38,2.03,.24,metal("726e68"))
    m.box(1.75,7.64,21.77,2.15,1.82,.13,glass("586267"))
    if m.detail:
        for i in range(4):
            m.box(.97+i*.52,7.64,21.9,.06,1.82,.06,"928b7b")
        for x,y in [(-2.29,-6),(-2.34,5),(.76,3.22),(-1.2,12)]:
            z = 10.1 if y>11 else 21.53
            m.column(x,y,z,.16,.62,metal("887f72"),8)
            m.column(x,y,z+.62,.23,.09,metal("625e59"),8)
