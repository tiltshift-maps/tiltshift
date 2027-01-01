"""529 Arts. Looking up the local Y axis from West 20th."""
from art import brick, glass, metal, pavers, room_window

PLACE = dict(name="529 Arts", group="building", at=[-74.0068949833, 40.746643382],
             angle=-28.884758, replace=[[0, 0, 3, 3]], view=[.5, -5, 25, 19.05, 49, -20])

# Level 3 roof envelope in the footprint-centred street frame. Preserve the
# quantized party corners, including the separate west stair roof.
PLAN = [(-14.891,-15.303), (-11.953,-15.324), (-8.735,-15.333),
        (-8.694,-13.597), (9.488,-13.560), (9.531,-15.321),
        (16.021,-15.310), (16.001,12.803), (-14.911,12.810), (-14.898,-9.597)]
HOUSE = [(3.620,5.616), (-4.242,5.633), (-4.264,2.052), (-2.698,2.059),
         (-2.712,-4.515), (-5.091,-4.472), (-5.055,-10.876),
         (5.629,-10.835), (5.648,-4.400), (3.578,-4.400)]
IRON = metal("343439")
STONE = "d4c5ac"


def loft(m, wall, pairs, rear=False):
    for row in range(10):
        sill = 5.5 + row*3.68
        for j, center in enumerate(pairs):
            for side in (-1, 1):
                x = center + side*1.13
                vent = not rear and ((row, j, side) in {
                    (0,1,-1), (1,0,-1), (1,1,1), (3,1,-1), (6,1,-1), (8,2,1)
                } and len(pairs)==3)
                tint = ("667989","718797","82939b")[(j+row+side)%3]
                pane = IRON if vent else room_window(tint, *wall.pt(x,sill))
                wall.panel(x, sill, 1.55, 2.06, pane, .085)
                if m.detail:
                    wall.panel(x, sill-.08, 1.78, 2.29, "493a36", .04)
                    wall.panel(x, sill+.98, 1.57, .075, STONE, .125)
                    if not rear:
                        for edge in (-.81,.81):
                            wall.panel(x+edge, sill, .075, 2.09, "bcae9d", .10)
                        if vent:
                            for i in range(9):
                                wall.panel(x,sill+i*.22,1.52,.045,"958e84",.14)
                if len(pairs)>1 and m.detail:
                    wall.box(x,sill-.14,1.92,.28,.14,STONE,.09)
            if len(pairs)==1:
                wall.box(center,sill-.15,4.42,.26,.15,STONE,.08)
            elif m.detail and not rear:
                for x in (center-1.13,center+1.13):
                    wall.panel(x,sill-.58,.17,.15,"624135",.08)


def shop(wall, x, width, count, sill):
    wall.panel(x,sill,width,3.95-sill,IRON,.07)
    step = (width-.18)/count
    for i in range(count):
        s = x + (i-(count-1)/2)*step
        wall.panel(s,sill+.09,step-.10,3.38-sill,
                   room_window("485c65", *wall.pt(s,sill)),.12)
        wall.panel(s,3.59,step-.10,.24,glass("253442"),.12)


def street(m):
    west = m.wall(PLAN[0],PLAN[2])
    main = m.wall(PLAN[3],PLAN[4])
    east = m.wall(PLAN[5],PLAN[6])
    loft(m,west,[3.13])
    loft(m,main,[3.08,9.09,15.1])
    loft(m,east,[3.25])
    shop(west,1.02,1.2,1,.08)
    shop(west,3.94,3.6,3,.08)
    shop(main,1.78,3.15,3,.07)
    main.panel(4.13,.02,1.12,3.8,IRON,.07)
    main.panel(8.13,.02,6.04,4.05,IRON,.07)
    shop(main,13.7,4.28,4,.04)
    shop(main,17.02,1.36,1,.86)
    shop(east,3.23,5.48,4,.87)
    main.box(8.13,4.04,6.34,1.6,.26,IRON,.77)
    main.box(13.64,3.99,4.7,2.47,.56,IRON,1.2)
    main.box(13.64,3.94,4.36,2.24,.05,"b1966c",1.19)
    if m.detail:
        for i in range(18):
            main.panel(8.13,.16+.21*i,5.82,.042,"575455",.13)
        for x in (4.84,5.27,10.98,11.38):
            m.column(*main.xy(x,.72),0,.115,1.22,"eaba47",8)
        for x in (13.54,13.86):
            main.box(x,1.04,.055,.10,.84,STONE,.19)
        for x in (2.1,3.45):
            east.panel(x,.2,1.20,.46,IRON,.07)
            for i in range(3):
                east.panel(x,.29+i*.13,1.14,.045,STONE,.11)
        east.box(6.04,7.1,.065,1.23,6.35,IRON,.64)
        for z in (7.05,13.45):
            east.box(6.04,z,.10,1.36,.09,"998579",.66)


def roof(m):
    membrane = "dedbd0"
    m.box(-8.6,1.16,42.4,11.83,22.45,.06,pavers("b9aa96"),bottom=False)
    m.prism([PLAN[0],PLAN[1],(-11.96,-9.618),PLAN[-1]],42.4,45.3,
            brick("916453"),membrane)
    m.prism(HOUSE,42.4,46.4,brick("956954"),membrane)
    # The stair enclosure itself forms both southwest perimeter walls.
    for wall in m.walls(PLAN)[1:-1]:
        wall.box(wall.length/2,42.4,wall.length,.28,.55,brick("916452"),-.14,STONE)
    # Cistern on the long stem of the roof house.
    m.column(.39,-2.15,46.4,1.44,.52,IRON)
    m.column(.39,-2.15,46.92,1.83,3.55,"966e4c",16)
    m.column(.39,-2.15,50.47,1.98,.87,metal("806754"),16,upper=.12)
    if m.detail:
        for i in range(5):
            m.column(.39,-2.15,47.14+i*.74,1.86,.075,IRON,16,cap=False)
        for wall in m.walls(HOUSE):
            wall.box(wall.length/2,46.17,wall.length,.25,.23,STONE)
    m.box(.3,9.48,42.4,4.65,5.6,2.28,"afa699",top=membrane)
    for x,y,n in [(7.65,1.9,4),(11,5.1,3),(13.85,-9,1)]:
        for i in range(n):
            t = y+i*2.33
            m.box(x,t,42.4,1.57,1.92,1.26,metal("91938e"),top="c3c3bc")
            if m.detail:
                m.column(x,t,43.66,.57,.09,IRON,10)
                m.column(x,t,43.75,.16,.07,"94948d",8)
    if m.detail:
        for x in (6.22,9.32,12.66):
            m.box(x,4,42.4,.19,14,.25,"a49b8d")


def build(m):
    m.prism(PLAN,0,42.4,brick("a36550"),"e2e0d6")
    street(m)
    rear = m.wall(PLAN[7],PLAN[8])
    loft(m,rear,[3.25,9.35,15.45,21.55,27.65],True)
    for i in range(5):
        rear.panel(3.25+6.1*i,1.15,3.3,2.42,glass("4d6168"))
    roof(m)
