"""24 Charles at Waverly Place. Local survey metres, counterclockwise from NE."""
from art import brick, glass, metal, room_window, warm

A = (4.3856, 11.4741)
B = (-7.335, 9.4284)
C = (-7.8311, 8.6156)
D = (-3.3405, -10.5795)
E = (4.1916, -9.1466)
F = (4.7145, -11.8424)
G = (8.7329, -11.063)
H = (7.1466, -2.8392)
I = (3.0982, -3.6245)
J = (1.5676, 4.2673)
K = (5.624, 5.0542)
L = (4.5628, 10.5554)
R = (G[0]+(H[0]-G[0])*2.693/8.2238, -8.370)
PLAN = [A, B, C, D, E, R, H, I, J, K, L]

PLACE = dict(name="24 Charles Street", at=[-74.00138872, 40.7349965],
             group="building", view=[-1, 1.8, 10, 20.25, 57, 139],
             replace=[[0, 0, 1, 1]],
             buildingCut=[[G, H, (7.01, -2.87), (8.6, -11.08)]])

STONE = "d5bd99"
LIGHT = "ecd9b5"
SHADE = "ab8c70"
IRON = "303137"
RED = brick("a74e3e")


def sash(w, s, z, width=1.03, height=1.88, ornate=True):
    m = w.model
    pane = room_window("475966", *w.pt(s, z))
    w.panel(s, z-.1, width+.33, height+.26, STONE if ornate else SHADE, .055)
    w.panel(s, z, width, height, pane, .119)
    if ornate:
        w.panel(s, z+height+.15, .31, .24, LIGHT, .105)
    if not m.detail:
        return
    w.panel(s, z-.065, width+.13, height+.14, "503e37", .088)
    w.panel(s, z+height*.47, width+.06, .07, "302d2d", .155)
    w.box(s, z-.16, width+.46, .23, .13, LIGHT if ornate else STONE, .09)
    if ornate:
        for side in (-1, 1):
            w.box(s+side*(width/2+.12), z, .095, .15, height+.12, STONE, .064)
            w.panel(s+side*.29, z+height+.18, .19, .12, STONE, .13)
        w.box(s, z+height+.07, width+.42, .18, .11, LIGHT, .08)
        w.box(s, z+height+.14, .2, .22, .32, STONE, .1)
        w.box(s, z+height+.4, .32, .26, .08, LIGHT, .11)


def escape(w):
    m = w.model
    def line(a, b, r=.028):
        m.wire(w.pt(*a), w.pt(*b), r, IRON)

    for i in range(5):
        z = 4.17+3.11*i
        w.box(6.01, z-.13, 4.46, 1.16, .13, metal(IRON), .56)
        for s in (3.82, 8.2):
            line((s, z+.93, 0), (s, z+.93, 1.12), .04)
            line((s, z-.78, 0), (s, z-.08, 1.05), .047)
        line((3.82, z+.93, 1.12), (8.2, z+.93, 1.12), .045)
        n = 24 if m.detail else 8
        for j in range(n+1):
            s = 3.82+4.38*j/n
            line((s, z, 1.12), (s, z+.93, 1.12), .019)
        if i == 4:
            continue
        for d in (.35, .99):
            line((4.36, z, d), (7.62, z+3.09, d), .08)
            line((4.36, z+.86, d), (7.62, z+3.95, d), .035)
        for j in range(13 if m.detail else 5):
            t = j/(12 if m.detail else 4)
            s, h = 4.36+3.26*t, z+3.09*t
            line((s, h, .99), (s, h+.86, .99), .021)
            line((s, h, .35), (s, h+.86, .35), .021)
            if m.detail:
                w.box(s, h, .29, .67, .05, IRON, .67)
    for s in (7.42, 8.05):
        line((s, 3.42, 1.52), (s, 8.19, 1.13), .041)
    for j in range(14):
        z = 3.49+.34*j
        d = 1.52-(z-3.42)*.082
        line((7.42, z, d), (8.05, z, d))


def entrance(w):
    m = w.model
    s = 6.19
    for j in range(4):
        w.box(s, j*.17, 2.57, 1.77-j*.28, .17, SHADE, .875-.14*j)
    w.panel(s, .68, 2.22, 2.85, "493027", .078)
    w.panel(s, 3.03, 1.86, .32, warm("ae8354"), .12)
    for sign in (-1, 1):
        x = s+sign*1.25
        w.panel(s+sign*.47, 1, .78, 1.89, glass("39484c"), .13)
        w.box(x, 0, .5, .55, 1.26, STONE, 1.06)
        m.column(*w.xy(x, 1.06), 1.26, .19, 2.25, "a67558", 10, upper=.15)
        w.box(x, 3.51, .46, .46, .21, LIGHT, 1.06)
        if m.detail:
            for h in (1.22, 1.34, 3.42):
                m.column(*w.xy(x, 1.06), h, .232, .09, STONE, 10)
            w.box(s+.12*sign, 1.53, .055, .09, .37, metal("dcad59"), .175)
    w.box(s, 3.72, 3.17, 1.46, .39, STONE, .7)
    w.box(s, 4.11, 3.35, 1.5, .053, LIGHT, .72)
    for x in (1.05, 3.46):
        sash(w, x, 1.05, 1.15, 1.95, False)
    for x in (0.21, 2.37, 4.53):
        w.box(x, 0, .085, .085, 2.12, IRON, .84)
    for z in (.25, 1.65, 1.89):
        m.wire(w.pt(.21, z, .84), w.pt(4.53, z, .84), .04, IRON)
    for j in range(25):
        x = .29+.17*j
        m.wire(w.pt(x, .2, .84), w.pt(x, 2, .84), .021, IRON)


def shop(w, start, end, panes):
    span = end-start
    mid = (start+end)/2
    w.panel(mid, .46, span, 2.67, "564738", .079)
    for j in range(panes):
        x = start+(j+.5)*span/panes
        w.panel(x, .58, span/panes-.12, 2.39, glass("51696f"), .115)
        if w.model.detail:
            w.panel(x, 2.52, span/panes-.12, .065, STONE, .143)
    w.box(mid, 3.12, span, .34, .42, "35425c", .16)
    w.box(mid, .26, span, .19, .2, SHADE, .08)


def roof(m, front):
    for a, b in zip(PLAN, PLAN[1:]+PLAN[:1]):
        w = m.wall(a, b)
        w.box(w.length/2, 19.88, w.length, .2, .52, "955443", -.1)
    # Deck, access bulkhead, skylight and small services at the back.
    def block(x, y, z, width, depth, h, color):
        front.box(x, z, width, depth, h, color, -y)

    block(7.21, 7.28, 19.88, 5.43, 10.34, .15, "988374")
    if m.detail:
        for j in range(25):
            block(7.21, 2.36+j*.405, 20.03, 5.39, .038, .027, "725f55")
    for x in (5.88, 6.87, 7.86):
        block(x, 4.06, 20.03, .68, 1.85, .18, "efe2c9")
    for x, y, a, b in [(4.49, 2.11, 9.92, 2.11), (9.92, 2.11, 9.92, 12.45),
                       (4.49, 2.11, 4.49, 10.2)]:
        m.wire(front.pt(x, 20.95, -y), front.pt(a, 20.95, -b), .04, IRON)
        for j in range(8):
            p = front.xy(x+(a-x)*j/7, -y-(b-y)*j/7)
            m.wire((*p, 20), (*p, 20.95), .03, IRON)
    block(8.19, 15.27, 19.88, 2.76, 3.45, 1.77, "a49a90")
    block(8.19, 15.27, 21.65, 3.04, 3.73, .15, "ded6c9")
    block(5.61, 11.37, 20.03, 1.93, 1.56, .45, "665b57")
    for j in range(3):
        block(5.01+j*.6, 11.37, 20.48, .51, 1.4, .09, glass("92a5ab"))
    for x, y in ((2.35, 15.81), (3.86, 16.9), (6.04, 14.1)):
        block(x, y, 19.88, .84, .84, .73, "8a8580")
        if m.detail:
            m.column(*front.xy(x, -y), 20.61, .31, .09, IRON, 8)


def build(m):
    m.prism(PLAN, 0, 4, "cdb595", cap=False)
    m.prism(PLAN, 4, 19.88, RED, "c9c5be")
    m.prism([E, F, G, R], 0, 8.1, brick("965444"), "afa9a2")
    front, corner, side = m.wall(A, B), m.wall(B, C), m.wall(C, D)
    # Three facets above the chamfered shop pier.
    bay = [front.xy(front.length-2.21), corner.xy(-.32, .52),
           corner.xy(corner.length+.32, .52), side.xy(2.21)]
    m.prism(bay, 3.79, 19.77, RED, bottom=True)
    facets = [m.wall(a,b) for a,b in zip(bay, bay[1:])]
    for w in [front, corner, side]:
        l = w.length
        w.box(l/2, 3.69, l, .38, .23, STONE, .11)
        if m.detail:
            for j in range(7):
                w.panel(l/2, .44+.45*j, l, .037, SHADE, .025)
    streets = [m.wall(A, bay[0]), *facets, m.wall(bay[-1], D)]
    for w in streets:
        l = w.length
        for z, h, d, color in [(4, .14, .21, LIGHT), (6.98, .19, .27, STONE),
                               (16.39, .15, .24, STONE), (19.16, .36, .32, "744d40"),
                               (19.52, .25, .57, "51413b"), (19.77, .19, .74, "65534a")]:
            w.box(l/2, z, l, d, h, color, d*.36)
        if m.detail:
            for z in (4.78, 5.39, 6.01, 6.61):
                w.panel(l/2, z, l, .082, STONE, .029)
            n = round(l/.48)
            for j in range(n):
                w.box((j+.5)*l/n, 19.01, .18, .37, .49, SHADE, .15)
    # Close the two outside mitres where the cornice turns around the bay.
    for left, right in zip(facets, facets[1:]):
        for z, h, d, color in [(19.16, .36, .32, "744d40"),
                               (19.52, .25, .57, "51413b"),
                               (19.77, .19, .74, "65534a")]:
            m.prism([right.a, left.xy(left.length, .86*d), right.xy(0, .86*d)],
                    z, z+h, color, bottom=True)
    entrance(front)
    escape(front)
    shop(front, 7.96, 11.5, 3)
    shop(side, .42, 5.83, 4)
    for x in (7.32, 9.31, 12.35, 14.23, 16.7, 18.37):
        sash(side, x, 1.02, 1, 1.92, False)
    rear = m.wall(D, E)
    for i in range(5):
        z = 4.7+3.11*i
        for x in (1.16, 3.26, 5.12, 7.09):
            sash(front, x, z)
        for w in facets:
            sash(w, w.length/2, z, .94)
            w.box(w.length/2, z-.43, w.length, .27, .18, STONE, .09)
        for x in (3.42, 5.36, 7.32, 9.31, 12.35, 14.23, 16.7, 18.37):
            sash(side, x, z)
        for w, count in [(rear, 4), (m.wall(H,I), 2), (m.wall(I,J), 3), (m.wall(J,K), 2)]:
            for j in range(count):
                sash(w, (j+.5)*w.length/count, z, .91, 1.71, False)
        if i >= 2:
            for x in (1.05, 3.02):
                sash(m.wall(E,R), x, z, .87, 1.7, False)
    roof(m, front)
