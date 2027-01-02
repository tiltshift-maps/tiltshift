"""Willoughby and Duffield. Local y runs up Duffield."""
from art import brick, metal, room_window, glass

PLACE = dict(name="115 Willoughby Street", group="building",
             at=[-73.98447503, 40.69234982], angle=-2.46,
             replace=[[0, 0, 2, 2]], frame=420, view=[.35, -9.6, 5, 20.32, 46, -29])

ink = metal("343337")
iron = metal("504b49")
milk = brick("eee3d4")
stone = "d6cabc"
tin = metal("a29e93")


def sash(w, s, z, h, width=.93):
    assert width > .2 and h > .25 and width/2 < s < w.length-width/2
    w.panel(s, z, width, h, ink, .04)
    w.panel(s, z+.075, width-.15, h-.15,
            room_window("51626a", *w.pt(s, z)), .065)
    w.box(s, z-.09, width+.17, .19, .1, iron, .065)
    if w.model.detail:
        w.panel(s, z+h*.49, width, .055, ink, .09)
        w.box(s, z+h, width+.09, .115, .075, stone, .035)


def shop(w, start, end, door, panes, base, head, finish):
    # Independent entrance leaf and display lights under a shared transom bar.
    a, b = start+.12, end-.12
    lo, hi = door-.47, door+.47
    assert a <= lo and hi <= b and head > 2.35
    w.panel((start+end)/2, .03, end-start, head-.03, finish, .035)
    for x,y,n in [(a,lo,panes[0]), (lo,hi,1), (hi,b,panes[1])]:
        if not n:
            continue
        width = (y-x)/n
        assert width > .17
        for i in range(n):
            s = x+width*(i+.5)
            bottom = .14 if x == lo else base
            w.panel(s, bottom, width-.07, head-.1-bottom,
                    room_window("45616a", *w.pt(s, bottom)), .07)
            if w.model.detail:
                w.panel(s, 2.08, width-.07, .065, finish, .095)
                if x == lo:
                    w.box(s+.3, .84, .04, .09, .42, tin, .12)
                elif base == .45:
                    w.panel(s, 1.24, width-.07, .05, finish, .095)


def build(m):
    west, east, south, join = -3.295, 2.69, -13.96, -.805
    front = [(west,south),(east,south),(east,join),(west,join)]
    wing = [(west,join),(3.45,join),(3.45,13.64),(-2.77,13.64),
            (-2.77,3.855),(west,3.855)]
    m.prism(front, -.6, 10.2, milk, "88837e")
    m.prism(wing, -.6, 6.9, brick("e2d7c8"), "736f6b")
    f, d, back, _ = m.walls(front)
    side = m.wall(wing[1], wing[2])
    for z,h in [(3.78,2.35),(7.09,1.91)]:
        for s in (1.05,3.02,4.97):
            sash(f,s,z,h)
        for s in (1.51,5.03,8.24):
            sash(d,s,z,h)
    sash(d,12.14,3.78,2.35)
    for s in (1.01, 2.94, 4.81, 7.97, 9.83, 11.67, 13.49):
        sash(side,s,4.14,1.58,.83)
    sash(side,6.65,4.76,.96,.47)

    # Sign boxes and two mitred cloth skirts meet at the corner.
    shop(f, .11, f.length, 2.58, (3,4), .45, 2.62, iron)
    shop(d, 0, 3.71, 3.1, (3,0), .45, 2.62, iron)
    for w,a,b,dl,dr in [(f,.06,f.length,0,.82),(d,0,3.81,.82,0)]:
        extension = .23 if dr else 0
        w.box((a+b+extension)/2,2.68,b-a+extension,.23,.8,ink,.115)
        m.quad(w.pt(a-(.21 if dl else 0),2.7,.21),w.pt(a-dl,2.37,.82),
               w.pt(b+dr,2.37,.82),w.pt(b+(.21 if dr else 0),2.7,.21),"474349")
        w.panel((a-dl+b+dr)/2,2.26,b+dr-a+dl,.11,ink,.82)
        if m.detail:
            for z in (2.7,3.42):
                w.panel((a+b)/2,z,b-a,.035,tin,.24)
    m.box(east,south,0,.18,.18,2.68,iron)
    d.panel(5.32,.62,1.84,1.71,stone)
    d.panel(5.32,.72,1.64,1.51,"b8afa4",.07)
    shop(d,9.37,12.98,11.99,(2,0),.53,2.63,ink)
    d.box(11.17,2.63,3.68,.35,.18,ink,.15)

    shop(side,.21,5.81,5.13,(4,0),.38,2.83,iron)
    side.box(3,2.83,5.66,.32,.68,ink,.14)
    side.panel(6.54,0,1.03,2.84,ink)
    side.panel(6.54,2.13,.88,.62,glass("566162"),.06)
    shop(side,7.14,14.35,9.94,(2,4),.64,2.87,"344946")
    for a,b in [(7.11,9.34),(9.37,14.38)]:
        side.box((a+b)/2,2.87,b-a,.46,.34,tin,.18)
    side.box(7.22,6.47,14.44,.42,.31,iron,.15)
    side.box(7.22,6.78,14.44,.65,.12,ink,.22)
    if m.detail:
        for i in range(24):
            side.box(.3+i*.6,6.32,.13,.27,.15,iron,.11)
        for i in range(5):
            d.box(4.23+i*.81,2.74,.18,.23,.13,ink,.11)
        for s in (1.95,4.1):
            side.box(s,2.44,.47,.13,.24,tin,.17)

    # Exterior exhaust duct, stand-off braces, offset elbow and spun cap.
    x,y = east+.33,-6.55
    m.box(x,y,.07,.36,.41,10.47,iron)
    m.box(x-.36,y,10.54,1.08,.41,.36,iron)
    m.column(x-.74,y,10.9,.17,.35,tin,10)
    m.column(x-.74,y,11.25,.37,.41,tin,12,upper=.33)
    m.column(x-.74,y,11.66,.39,.07,iron,12)
    for z in (.45,3.03,6.69,9.94):
        m.box(east+.24,y,z,.58,.47,.075,ink)
    m.box(1.92,-2.96,10.2,.68,.69,.72,brick("966857"))
    m.column(1.92,-2.96,10.92,.185,.59,iron,8)
    m.box(1.92,-2.96,11.51,.56,.57,.09,ink)
    for w in (f,d,back):
        w.box(w.length/2,10.2,w.length,.19,.17,stone,-.095)
    if m.detail:
        for w in (f,d):
            w.box(w.length/2,10.37,w.length,.26,.055,"f6eee0",-.09)
        for z in (11.3,11.52):
            m.column(x-.74,y,z,.385,.035,iron,12)
        for s in (1.12,4.23,6.52,10.77,13.16):
            side.box(s,6.9,.17,5.81,.045,tin,-2.97)
    # Small curb and service unit behind the lower wing's projecting cornice.
    m.box(-.53,2.01,6.9,1.83,1.35,.21,iron)
    m.box(-.53,2.01,7.11,1.61,1.16,.61,tin)
    if m.detail:
        m.column(-.53,2.01,7.72,.45,.045,ink,12)
        for i in range(5):
            m.box(-.53,1.73+i*.14,7.765,.66,.04,.025,tin)
