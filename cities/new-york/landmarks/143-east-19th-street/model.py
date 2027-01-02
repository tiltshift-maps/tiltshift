"""143 East 19th Street. Work in street axes, garden to positive Y."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="143 East 19th Street", at=[-73.98540439, 40.73675626],
             group="building", angle=-28.5673, replace=[[0, 0, 1, 1]],
             clear=[[2.164, -13.2, .4, .4]], frame=340,
             view=[0, -7.85, 6.15, 20.94, 57, 24])

F = -8.038
iron = metal("29282c")
sash = "352f30"
stone = "99796a"
lip = "b79a86"
red = brick("b75f43")


def build(m):
    box = m.box
    wire = m.wire
    fine = m.detail
    box(0, 0, 0, 6.267, 16.076, 1.72, stone)
    box(0, 0, 1.72, 6.267, 16.076, 10.36, red, top="dedbd0")
    # Joint against the displaced generated eastern wall only.
    box(3.4065, -2.419, 0, .547, 11.238, 11.98, brick("98634f"), top="aaa096")

    def panel(x, y, z, w, h, paint):
        assert min(w, h) > 0
        a, b = (x-w/2, x+w/2) if y < 0 else (x+w/2, x-w/2)
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), paint)

    def window(x, z, w, h, back=False, rows=4):
        sign = 1 if back else -1
        y = -sign*F
        assert w > .14 and h > .14
        box(x, y+sign*.04, z, w, .08, h, sash)
        panel(x, y+sign*.092, z+.07, w-.14, h-.14, room_window("51616a", x, y, z))
        box(x, y+sign*.09, z-.115, w+.17, .19, .115, lip)
        box(x, y+sign*.06, z+h, w+.16, .145, .135, stone)
        if fine:
            box(x, y+sign*.1, z+h+.135, w+.26, .21, .055, lip)
            line = y+sign*.103
            for j in range(1, rows):
                at = z+h*j/rows
                wire((x-w/2,line,at), (x+w/2,line,at), .024 if j*2 == rows else .014, iron)
            for u in (-1, 1):
                at = x+u*(w-.14)/6
                wire((at,line,z), (at,line,z+h), .015, iron)

    for x in (-2, 0, 1.9):
        window(x, 5.95, 1.04, 2.07)
        window(x, 9.36, .99, 1.53)
        window(x, 5.8, 1.12, 2, True)
        window(x, 9.36, 1.06, 1.59, True)
        window(x, .2, 1.29, 1.34, True)
        window(x, 1.85, 1.36, 2.85, True, 6)
        if x > 0:
            continue
        window(x, .2, 1.04, 1.06)
        window(x, 1.85, 1.07, 3.05, rows=6)
        for z, h in ((.18, 1.1), (1.84, .67)):
            y = F-.18
            for t in (z, z+h):
                wire((x-.54,y,t), (x+.54,y,t), .026, iron)
            count = 6 if fine else 3
            for j in range(count+1):
                u = x-.54+1.08*j/count
                wire((u,y,z), (u,y,z+h), .017, iron)
            if fine and z > 1:
                for i in range(3):
                    for j in range(2):
                        def loop(k):
                            return (x+.36*(i-1)+.167*cos(k*pi/4), y-.01,
                                    z+.17+.33*j+.16*sin(k*pi/4))
                        for k in range(8):
                            wire(loop(k), loop(k+1), .014, iron)

    # Recessed entrance within a projecting trabeated surround.
    door = 1.91
    box(door, F-.05, 1.68, 1.62, .105, 3.13, iron)
    for s in (-1, 1):
        box(door+s*.94, F-.165, 1.68, .26, .34, 3.16, stone)
        panel(door+s*.649, F-.117, 2.13, .19, 1.9, glass("697172"))
        if fine:
            for z, h in ((1.88,.63), (2.64,1.12), (3.9,.23)):
                box(door+s*.244, F-.119, z, .38, .044, h, "494247")
                panel(door+s*.244, F-.15, z+.05, .28, h-.1, "302e32")
    box(door, F-.16, 4.84, 2.14, .33, .47, stone)
    for j in range(3):
        box(door, F-.19, 5.31+j*.095, 2.18+j*.09, .4+.08*j, .095, (lip,stone,lip)[j])
    hub = (door,F-.126,4.26)
    def arc(k):
        return (door+.736*cos(pi*k/12), F-.126, 4.26+.498*sin(pi*k/12))
    for k in range(12):
        m.tri(hub, arc(k), arc(k+1), glass("536268"))
        if fine and k%2 == 0:
            wire(hub, arc(k), .018, iron)
    if fine:
        m.column(door-.38,F-.19,2.74,.05,.2,metal("bd9848"),8)
        wire((door-.38,F-.19,2.8),(door-.38,F,2.8),.035,iron)

    # Seven nosed treads and an iron fence around the area.
    box(door, F-.46, 0, 2.06, .92, 1.68, stone, top=lip)
    for j in range(7):
        y = F-.92-.315*(j+.5)
        h = 1.47-.21*j
        box(door,y,0,2.06,.315,h,stone,top=lip)
        if fine:
            box(door,y-.175,h-.057,2.1,.05,.057,lip)
    for x in (door-.97,door+.97):
        wire((x,F-.3,1.68),(x,F-.3,2.53),.024,iron)
        wire((x,F-.3,2.53),(x,F-.92,2.53),.034,iron)
        wire((x,F-.92,2.53),(x,F-3.02,1.13),.034,iron)
        for j in range(11):
            y = F-.92-j*.21
            wire((x,y,1.46-.14*j),(x,y,2.53-.14*j),.021,iron)
        wire((x,F-3.02,.19),(x,F-3.02,1.13),.045,iron)
    for z in (.24, 1.05):
        wire((-3.1,F-1.58,z),(.9,F-1.58,z),.026,iron)
    for j in range(25):
        x = -3.1+j/6
        wire((x,F-1.58,0),(x,F-1.58,1.13),.018,iron)

    # Garden landing with open supports.
    box(.37,9.21,1.55,5.48,2.35,.17,"897364")
    for x in (-2.3, 3.04):
        box(x,10.29,0,.12,.13,1.55,iron)
        wire((x,8.04,2.62),(x,10.31,2.62),.03,iron)
        for j in range(6):
            y = 8.06+.45*j
            wire((x,y,1.72),(x,y,2.62),.02,iron)
    wire((-2.3,10.31,2.62),(3.04,10.31,2.62),.03,iron)
    for j in range(13):
        x = -2.3+5.34*j/12
        wire((x,10.31,1.72),(x,10.31,2.62),.02,iron)

    for z, depth, height, paint in ((11.32,.19,.11,iron),(11.43,.13,.39,sash),
                                    (11.82,.43,.15,iron),(11.97,.52,.11,"4a4240")):
        box(0,F-depth/2,z,6.26,depth,height,paint)
    if fine:
        for j in range(21):
            box(-3+.3*j,F-.22,11.56,.128,.19,.26,iron)
    for x in (-3.04,3.04):
        box(x,0,12.08,.16,16,.18,"b7ab98")
    for y in (-7.91,7.91):
        box(0,y,12.08,5.92,.16,.18,"c3b9aa")
    for y in (-2.94,3.59):
        box(-2.61,y,12.08,.54,1.21,.95,brick("9b5945"))
        box(-2.61,y,13.03,.67,1.34,.14,stone)
        for dy in (-.3,.3):
            m.column(-2.61,y+dy,13.17,.17,.025,iron,8)
    for y in (-1.7,.12,2.18):
        box(.38,y,12.08,.94,1.1,.18,"817979")
        box(.38,y,12.26,.8,.95,.36,metal("ada99e"))
        if fine:
            m.column(.38,y,12.62,.28,.035,iron,12)
            for j in range(5):
                wire((.14,y-.2+.1*j,12.66),(.62,y-.2+.1*j,12.66),.016,stone)
