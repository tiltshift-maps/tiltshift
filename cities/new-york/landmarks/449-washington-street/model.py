"""Washington Street to the court, in metres. Positive x faces the hotel."""
from art import brick, glass, metal, room_window, warm

PLACE = dict(name="449 Washington Street", group="building",
             at=[-74.01002462, 40.72389501], angle=-97.7165,
             replace=[[0, 0, 1.2, 1.2]], view=[0, -6, 14, 19.79, 33, 111])

iron = metal("343339")
edge = metal("545157")
copper = metal("85715e")
red = brick("ab705d")
roof = "45474b"
deck = "ab896e"
F = 11.883
H = 24.55


def build(m):
    # Very slight flare along the hotel, preserving the Washington alignment.
    ring = [(-3.765, -F), (3.77, -F), (3.82, F), (-3.77, F)]
    m.prism(ring, 0, H, red, cap=deck)
    street = m.wall(*ring[:2])
    court = m.wall(*ring[2:])

    def sash(wall, x, z, width, height, color, tall=False):
        s = wall.length/2 + x
        assert min(width, height) > .3 and abs(x)+width/2+.12 < wall.length/2
        wall.panel(s, z-.065, width+.13, height+.13, iron, .035)
        wall.panel(s, z, width, height, room_window(color, *wall.pt(s, z)), .075)
        wall.box(s, z+height+.015, width+.2, .2, .21, iron, .075)
        wall.box(s, z-.135, width+.22, .3, .105, edge, .115)
        for i in (-1, 1):
            wall.panel(s+i*width/6, z, .055, height, iron, .12)
            if m.detail:
                wall.box(s+i*(width/2+.035), z, .07, .15, height, iron, .075)
                wall.box(s+i*width/6, z, .045, .055, height, edge, .105)
        for f in ((.28,.66) if tall else (1/3, 2/3)):
            wall.panel(s, z+height*f, width, .06, iron, .155)
        if m.detail:
            wall.box(s, z+height+.225, width+.27, .26, .045, edge, .1)
            wall.panel(s, z+height+.065, width+.08, .105, edge, .21)
            wall.panel(s, z+.025, width, .045, edge, .13)

    # Five paired loft rows above the asymmetrical maisonette and lobby.
    for i, z in enumerate((5.49, 9.39, 13.29, 17.24, 21.28)):
        for side in (-1, 1):
            sash(street, side*1.57, z, 2.09, 2.04 if i<3 else 2.17,
                 ("516574", "617784", "455b69")[(i+side)%3])
        sash(court, -1.49, z-.62, 2.4, 2.72, "526978", True)
        sash(court, 1.56, z, 2.05, 2.09, "637481")
    sash(street, .67, .58, 2.27, 2.42, "52616a")
    sash(court, 0, .4, 4.6, 2.88, "536676")

    for x in (-3.56, 3.56):
        m.box(x, -F-.085, 0, .3, .23, H+.11, iron)
        if m.detail:
            for dx in (-.137,.137):
                m.box(x+dx, -F-.21, 0, .045, .13, H+.15, edge)
            for z in (.55, 6, 12, 18, 23.96):
                m.box(x, -F-.235, z, .15, .11, .25, edge)
                m.box(x, -F-.236, z-.045, .12, .09, .045, warm("ffd596"))
    door = 1.29
    street.box(door, 0, 1.5, .18, 3.15, edge, .065)
    street.panel(door, .04, 1.23, 2.94, iron, .19)
    street.panel(door, .15, 1.03, 2.3, glass("354651"), .23)
    street.panel(door, 2.57, 1.03, .31, glass("938b77"), .23)
    if m.detail:
        street.box(door+.38, .9, .055, .12, .78, copper, .26)
        street.box(door+.91, 1.19, .17, .12, .31, iron, .055)
        street.box(door, .01, 1.32, .46, .07, "93847a", .225)
    street.box(street.length/2, 3.78, 7, 1.35, .105, glass("839396"), .66)
    for x in (-3.22, -1.25, 1.25, 3.22):
        m.box(x, -F-.69, 3.63, .095, 1.44, .15, iron)
    m.box(0, -F-1.34, 3.74, 6.98, .09, .17, edge)
    m.box(0, -F-.08, H-.13, 6.94, .21, .14, iron)

    def guard(a, b, z):
        wall = m.wall(a,b)
        n = max(2, round(wall.length/1.45))
        wall.box(wall.length/2, z+.99, wall.length+.065, .075, .07, iron)
        for i in range(n+1):
            wall.box(wall.length*i/n, z, .065, .065, .99, iron)
        if m.detail:
            wall.box(wall.length/2, z+.32, wall.length, .038, .04, edge)
            wall.box(wall.length/2, z+.66, wall.length, .038, .04, edge)

    for z in (5.49,9.39,13.29,17.24,21.28):
        m.box(1.51, F+.46, z-.8, 2.91, 1.02, .17, edge)
        guard((.12,F+.9),(2.9,F+.9),z-.63)
        for x in (.12,2.9):
            m.box(x, F+.44, z+.36, .075, .87, .07, iron)
    # Terrace level, including a street pergola, stair and mechanical strip.
    for y in (-11.68,11.68):
        guard((-3.55,y),(3.55,y),H)
    for side in (-1,1):
        m.box(side*3.62, 0, H, .23, 23.25, .47, red)
        m.box(side*3.62, 0, H+.47, .27, 23.29, .08, edge)
        guard((side*3.53,-11.62),(side*3.53,11.62),H+.53)
    m.box(-.12,-.45,H,6.68,10.8,3.38,brick("955f50"),top=roof)
    for y, direction in [(-5.85,1),(4.95,-1)]:
        wall=m.wall((-3.46 if direction==1 else 3.22,y),
                    (3.22 if direction==1 else -3.46,y))
        sash(wall, direction*1.09, H+.22, 3.61, 2.63, "475c69", True)
    m.box(-2.15,-2.66,H+3.38,2.35,5.91,.28 if m.detail else .31,"aba89e")
    m.box(.84,1.93,H+3.38,2.32,1.31,.19,metal("657681"))
    if m.detail:
        # Seams end at the overview cap elevation.
        for i in range(3):
            m.box(.12+i*.72,1.93,H+3.57,.055,1.31,.06,edge)
        for i in range(4):
            m.box(-2.15,-4.91+i*1.45,H+3.66,2.11,.055,.03,edge)
        for i in range(16):
            m.box(0,5.17+i*.39,H,6.8,.025,.022,"876850")
    for x in (-3.22,3.22):
        for y in (-11.32,-9.33):
            m.box(x,y,H,.12,.12,2.45,iron)
        m.box(x,-10.325,H+2.45,.13,2.18,.13,iron)
    for i in range(6 if m.detail else 3):
        m.box(0,-11.32+1.99*i/(5 if m.detail else 2),H+2.58,6.62,.095,.09,edge)
    for x,y,w,d in [(3.01,8.4,.69,4.8),(.85,10.97,3.4,.73),(-2.92,8.2,.8,5.7)]:
        m.box(x,y,H,w,d,.5,"695347")
        m.box(x,y,H+.5,w-.08,d-.08,.44,"516244")
    m.box(-2.35,-7.01,H,1.62,1.73,.89,"9d9b94")
    if m.detail:
        m.column(-2.35,-7.01,H+.89,.56,.09,iron,12)
        for i in range(5):
            m.box(-2.35,-7.39+i*.19,H+.98,.79,.045,.035,edge)
