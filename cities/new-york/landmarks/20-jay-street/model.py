"""Arbuckle warehouse. Local south is Plymouth Street."""
from art import glass, metal, rectangle, room_window

PLACE = dict(name="20 Jay Street", at=[-73.98706896, 40.70410941],
             angle=-2.56207, group="building", replace=[[0, 0, 8, 8]],
             view=[0, 0, 25, 18.23, 60, 37], detail=80)

W, D = 63.95, 63.103
CAST, EDGE, RECESS = "cfc8b6", "eee5cf", "a59e90"
IRON, SASH = metal("414746"), "394444"


def facade(m, wall, side):
    # Plymouth, Jay, John, Pearl, each read from left to right.
    cross = side % 2 == 0
    n = 12 if cross else 9
    pitch = wall.length / n
    for i in range(n):
        x = (i + .5) * pitch
        end = min(i, n-1-i) < 2
        shaft = side == 1 and i in (3, 4)
        special = not cross and i in (2, 5, 7)
        w = (3.25 if end else 4.1) if cross else 5.25
        dock = (side == 2 and i >= 9) or (side == 1 and i >= 6)
        entry = (side, i) in ((1, 3), (0, 5))
        if dock:
            wall.panel(x, .08, w+.35, 4.35, SASH, .06)
            wall.panel(x, .1, w, 4, metal("737972"), .11)
            if m.detail:
                for j in range(1, 10):
                    wall.panel(x, j*.4, w, .06, IRON, .16)
        else:
            base = .08 if entry else .61
            wall.panel(x, base, w+.26, 4.35-base, SASH, .065)
            wall.panel(x, base+.12, w, 4-base, glass("344952"), .13)
            if m.detail or entry:
                for j in (-1, 0, 1):
                    wall.panel(x+j*w/4, base, .13, 4.2-base, IRON, .185)
                wall.panel(x, 3, w, .14, EDGE if entry else IRON, .22)
            if entry:
                for sign in (-1, 1):
                    wall.box(x+sign*(w/2+.36), 0, .42, .68, 4.7, EDGE, .3)
                wall.box(x, 4.48, w+1.3, 2.1, .22, IRON, .99)
                wall.box(x, 4.7, w+1.1, 2, .09, glass("729797"), 1)
        if shaft:
            wall.panel(x, 5, w, 39.9, "c2bdaf", .05)
            if m.detail:
                wall.panel(x, 5, w-.38, 39.9, CAST, .1)
            continue

        for f in range(1, 11):
            z = 5.36 + (f-1)*4.02
            h = 2.62 if f != 8 else 2.45
            pivot = special and f >= 2
            count = 4 if pivot else 2 if cross and end else 3
            pane = room_window("50636a" if pivot else "465863", *wall.pt(x, z))
            if m.detail:
                wall.panel(x, z-.1, w+.18, h+.2, SASH, .055)
                if pivot:
                    wall.panel(x, z-.72, w+.18, .62, metal("61746f"), .06)
                elif not end and 3 <= f <= 7:
                    wall.panel(x, z-.91, w-.18, .57, "b8b19f", .055)
                wall.panel(x, z-.2, w+.4, .13, EDGE, .16)
                wall.panel(x, z+1.26, w, .1, SASH, .17)
                if end and 3 <= f <= 8:
                    wall.panel(x, z+h-.12, .46, .46, EDGE, .15)
            for j in range(count):
                gap = .11 if pivot else .26
                s = x + ((j+.5)/count-.5)*w
                wall.panel(s, z, w/count-gap, h, pane, .11)
                if m.detail and not pivot and j:
                    wall.panel(x+(j/count-.5)*w, z-.06, .21, h+.12, CAST, .14)

    for i in range(1, n):
        x = i*pitch
        if 2 <= i <= n-2:
            wall.box(x, 12.75, .76, .32, 20, CAST, .075)
            if m.detail:
                wall.panel(x, 13.25, .46, 18.95, "bbb5a7", .26)
                wall.box(x, 32.1, 1, .53, .46, EDGE, .21)
        if m.detail:
            wall.box(x, 32.98, .7, .48, 3.41, EDGE, .18)
            wall.panel(x, 33.34, .41, 2.62, RECESS, .45)
            wall.box(x, 36.18, .98, .58, .24, EDGE, .21)
            wall.box(x, 4.99, .73, .36, 3.63, CAST, .1)
    if m.detail:
        for i in range(36):
            wall.box((i+.5)*wall.length/36, 44.78, .69, .95, .55, EDGE, .44)


def roof(m):
    # The service floor wraps the terrace and reaches the two elevator houses.
    def plate(x0,y0,x1,y1,z,top,color=CAST,cap="a49e93"):
        m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z,
              color, top=cap, bottom=False)

    plate(-22.7,-16.7,16.65,17.7,46.4,50.6,RECESS,"928982")
    plate(-19.75,-5,-12.85,5.2,50.6,55.8)
    plate(-31.93,-3.1,-27.9,8.1,46.4,51.2)
    plate(27.2,-10.55,31,4.1,46.4,54.8)
    plate(20.1,4.1,31,17.7,46.4,50.6,CAST,EDGE)
    m.prism([(16.65,-6.35),(27.2,-9.85),(27.2,-6.9),(26.3,-6.9),
             (26.3,-3),(27.2,-3),(27.2,4.1),(20.1,4.1),(21.7,3.9),
             (20.75,-5.25),(16.65,-3.8)],46.4,50.6,RECESS)
    plate(15.95,-25.3,22.25,-16.7,46.4,50.6)
    plate(16.65,-16.7,22.25,-14.3,46.4,50.6)
    plate(-21,17.7,-3,26.8,46.4,47.65,RECESS,"807976")
    # Short return at the north edge of the occupied roof, with exhaust stack.
    plate(-5.2,17.7,.2,27.1,46.4,51.1,CAST,"b2a695")
    m.column(-2.5,24.2,51.1,1.12,2.1,RECESS,10,cap=IRON)
    plate(-18,20,-14.8,23.3,47.65,48.8,IRON)
    m.column(-16.4,21.65,48.8,.92,.65,EDGE,10,cap=IRON)
    plate(-27.4,-14.8,-22.8,-6,46.4,47.1,RECESS,"938d84")
    if m.detail:
        for y in (-8,-10,-12,-14):
            plate(-27,y,-23.3,y+.3,47.1,47.35,EDGE)
        for x in (-12,-9,-6.6):
            plate(x,22,x+1.6,24,47.65,48.55,"868988",EDGE)
    # Diagonal roof garden with a pale paved margin.
    plate(-5,-16.2,16,16.9,50.6,50.77,"d4cbb9","d4cbb9")
    m.prism([(-4,-15),(14,0),(-4,16)],50.77,50.9,"906f58")
    for sign in (-1,1):
        m.box(5,sign*8.15,50.77,19,1.5,.68,"995d42",sign*-.7,top="657344")
    for sign in (-1,1):
        m.box(10,sign*10,50.77,10,1.25,.55,"836c54",sign*-.7)
        for j in range(4):
            m.column(-3.9,sign*(5+j*2.65),50.77,1,.97,"685744",6,upper=.83,cap="516639")
    if m.detail:
        for x,y in ((0,-6),(1,2),(6,0),(-2,7),(-2,-2),(0,6),(4,3),(3,-3)):
            for delta in (-.83,.83):
                m.box(x+delta,y,50.9,.4,.44,.46,"b85934")
            m.column(x,y,50.9,.12,.62,IRON,6)
            m.column(x,y,51.52,.56,.11,EDGE,8)
        for x in (23,25,27):
            plate(x,-2,x+1,2,50.6,51.4,"878783",EDGE)
    plate(-18,5.7,-11.4,13,50.6,52.65,"888983")
    for y in (7.5,11.15):
        m.column(-14.7,y,52.65,1.63,.3,IRON,10)
        if m.detail:
            for a in (0,1.047,2.094):
                m.box(-14.7,y,52.95,3,.18,.09,EDGE,a)
    for x,y in ((-11,-7),(-11,-10)):
        m.column(x,y,50.6,1.18,1.63,metal("9e9e96"),10,cap="cdc7b8")

    # Tank on a braced trestle. The platform closes the cylinder underneath.
    for x in (17,21.2):
        for y in (-23,-18.8):
            m.box(x,y,50.6,.32,.32,3.3,IRON)
            if m.detail:
                m.wire((x,y,50.6),(38.2-x,y,53.9),.085,IRON)
                m.wire((x,y,50.6),(x,-41.8-y,53.9),.085,IRON)
    m.box(19.1,-20.9,53.9,5.4,5.4,.38,IRON)
    m.column(19.1,-20.9,54.28,2.26,4.28,"987253",14,cap=False)
    m.column(19.1,-20.9,58.56,2.26,.84,"705444",14,upper=.12)
    if m.detail:
        for z in (54.5,55.25,56.5,57.75,58.41):
            m.column(19.1,-20.9,z,2.31,.09,IRON,14,cap=False)

    # Open billboard steel on Pearl and Plymouth, without advertising.
    for a,b in (((-29,24),(-29,7)),((-30,-28),(-13,-28))):
        wall = m.wall(a,b)
        for j in range(5):
            s = wall.length*j/4
            wall.box(s,46.4,.24,.26,8.5,IRON)
            m.wire(wall.pt(s,46.4,-4),wall.pt(s,53.7),.12,IRON)
            if j and m.detail:
                m.wire(wall.pt(s-4.25,49),wall.pt(s,54.6),.07,IRON)
        for z in (49,54.6):
            wall.box(8.5,z,17.4,.44,.25,IRON)


def build(m):
    m.box(0,0,0,W,D,46.4,CAST,top="c5b9a6",bottom=False)
    for z,d,h in ((4.83,.14,.17),(8.75,.21,.23),(12.34,.78,.43),
                  (32.62,.42,.36),(36.42,.81,.53),(45.33,1.15,.58)):
        m.box(0,0,z,W+2*d,D+2*d,h,EDGE)
        if m.detail:
            m.box(0,0,z-.16,W+d,D+d,.16,RECESS)
            m.box(0,0,z+h,W+2*d+.24,D+2*d+.24,.12,EDGE)
    for side,wall in enumerate(m.walls(rectangle(0,0,W,D))):
        facade(m,wall,side)
        # Low perimeter upstand inside the projecting crown.
        wall.box(wall.length/2,46.4,wall.length-.32,.32,.46,EDGE,-.16)
    roof(m)
