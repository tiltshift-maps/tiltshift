"""Lee Strasberg Way, viewed from the south. Local X runs along 15th."""
from math import cos, sin, pi
from art import brick, metal, room_window, glass, lit

PLACE = dict(name="Lee Strasberg Theatre & Film Institute",
             at=[-73.9887316, 40.73510435], angle=-28.451606,
             group="building", replace=[[0, 0, 2, 2]],
             view=[0, -14, 7.5, 20.66, 34, 23], frame=420)

F = -15.52
clay = brick("ad5440")
ivory = "f2e7cf"
shade = "bba991"
door = "c01c2a"
iron = metal("413f42")
zinc = metal("b4b8b2")


def build(m):
    # Leave actual pockets behind the three pairs of doors.
    m.box(0, .27, 0, 15.08, 30.5, 3.36, clay, top=False)
    m.box(0, 0, 3.36, 15.08, 31.04, 12.07, clay, top="54535a")
    for a, b in [(-7.54, -6.63), (-4.97, -.83), (.83, 4.97), (6.63, 7.54)]:
        m.box((a+b)/2, F+.27, 0, b-a, .54, 3.36, clay, top=False)
        m.box((a+b)/2, F-.025, 0, b-a, .05, .21, "942633")
        if m.detail:
            for i in range(5):
                m.box((a+b)/2, F-.018, 1.36+i*.43, b-a, .036, .047, "82402f")

    def face(x, z, w, h, color, out):
        assert w > 0 and h > 0
        l, r, y = x-w/2, x+w/2, F-out
        m.quad((l,y,z), (r,y,z), (r,y,z+h), (l,y,z+h), color)

    def ledge(x, z, w, h, depth, paint=ivory):
        assert min(w,h,depth) > 0
        m.box(x, F-depth/2, z, w, depth, h, paint)

    for x in (-5.8, 0, 5.8):
        m.box(x, F+.23, 0, 1.66, .62, .14, "98242a")
        face(x, .14, 1.66, 3.22, "8f1820", -.51)
        for side in (-1, 1):
            face(x+side*.41, .15, .79, 2.26, door, -.48)
            ledge(x+side*.91, 0, .16, 3.36, .115)
            if m.detail:
                m.box(x+side*.09, F+.43, 1, .043, .12, .31, iron)
                ledge(x+side*.81, .14, .045, 3.17, .145, shade)
        ledge(x, 3.36, 1.98, .22, .125)
        if m.detail:
            ledge(x, 3.58, 2.06, .05, .17)
            for sign in (-1, 1):
                if abs(x+sign*1.39) < 7:
                    sx = x+sign*1.39
                    ledge(sx, 1.16, .55, .85, .092, "7d332c")
                    face(sx, 1.23, .42, .71, glass("344251"), .11)
    for x in (-1.28, 1.28):
        m.box(x, F-.105, 3.14, .075, .21, .08, iron)
        m.box(x, F-.31, 2.82, .17, .17, .32, lit("ffce84"))
        m.box(x, F-.31, 3.14, .24, .23, .07, iron)

    # Paired casements and transoms. Keep a single occupancy sample for the fan.
    def sash(x, z, w, h, divided=False):
        pane = room_window("536774", x, F-.082, z+h/2)
        face(x, z, w, h, ivory, .058)
        face(x, z+.08, w-.16, h-.16, pane, .082)
        face(x, z+.08, .078, h-.16, ivory, .108)
        if divided:
            face(x, z+.61, w-.16, .086, ivory, .121)
        if m.detail:
            for side in (-1, 1):
                face(x+side*w*.237, z+.08, .025, h-.16, "d2ccba", .102)
                ledge(x+side*(w/2-.035), z, .07, h, .114)
            for i in range(1, round(h/.43)):
                face(x, z+i*h/round(h/.43), w-.16, .024, "d2ccba", .096)
            ledge(x, z-.074, w+.12, .074, .168)
        return pane

    for x in (-2.94, 2.94):
        face(x, .22, 1.48, 1.62, ivory, .051)
        sash(x, 1.84, 1.48, 1.47)
        ledge(x, 1.13, 1.56, .09, .16)
        m.box(x, F-.21, 1.28, .83, .37, .46, "d6d2c7")
        face(x, 1.33, .64, .34, iron, .41)
        if m.detail:
            for j in range(7):
                face(x-.27+j*.09, 1.33, .033, .34, zinc, .43)

    for z, h, d in [(3.99,.27,.16), (4.26,.15,.35), (12.19,.19,.25),
                    (14.24,.16,.19), (14.4,.2,.4)]:
        ledge(0, z, 15.06, h, d)
        if m.detail:
            ledge(0, z-.052, 15.04, .052, d*.85, shade)

    def arch(x, pane):
        n = 16 if m.detail else 8
        def pt(i, r, out):
            return (x+r*cos(pi*i/n), F-out, 10.42+r*sin(pi*i/n))
        for i in range(n):
            m.tri(pt(0,0,.082), pt(i,.81,.082), pt(i+1,.81,.082), pane)
            for r, R, depth, color in [
                (.81,.90,.108,ivory), (.90,1.07,.05,"843e32"),
                (1.07,1.29,.15,"bf674e" if i%2 else "b65d45")]:
                m.quad(pt(i,r,depth), pt(i,R,depth), pt(i+1,R,depth),
                       pt(i+1,r,depth), color)
            for r in (1.07,1.29):
                m.quad(pt(i,r,0), pt(i,r,.15), pt(i+1,r,.15), pt(i+1,r,0), "803e33")
            if m.detail:
                m.wire(pt(i,.4,.122), pt(i+1,.4,.122), .018, ivory)
        for i in (n//4, n//2, 3*n//4):
            m.wire(pt(0,0,.12), pt(i,.82,.12), .022, ivory)

    for x in (-5.84, -2.94, 0, 2.94, 5.84):
        center = abs(x) < 4
        w = 1.8 if center else 1.36
        if center:
            for z,h in [(4.41,.64), (7.66,1.04)]:
                face(x, z, w, h, ivory, .034)
                if m.detail:
                    face(x, z+.11, w-.23, h-.22, "d7ceba", .052)
                    face(x, z+.15, w-.31, h-.30, "e9dfcb", .074)
            for s in (-1,1):
                ledge(x+s*1.045, 4.41, .067, 6, .102, "893f31")
        sash(x, 5.05, w, 2.61, True)
        pane = sash(x, 8.7, w, 1.72 if center else 1.95)
        if center:
            arch(x, pane)
        sash(x, 12.38, 1.32, 1.54)
    for x in (-4.52,-1.47,1.47,4.52):
        ledge(x, 10.24, .54 if abs(x)>3 else .78, .18, .185)

    # Bare flagstaff, no banner. Low coping and mechanical runs on a tar roof.
    m.beam((0,F,15.04), (0,F-3.2,16.53), .048, iron)
    if m.detail:
        m.wire((0,F,14.69), (0,F-2.12,16.03), .021, iron)
        m.column(0,F-3.2,16.51,.078,.12,"bb9151",8)
    else:
        m.column(0,F-3.2,16.51,.078,.12,"bb9151",6)
    for s in (-1,1):
        m.box(0,s*15.41,15.43,15.08,.22,.42,clay,top=shade)
        m.box(s*7.41,0,15.43,.26,30.6,.24,"756b63")
        m.box(s*2.48,-1,15.43,.79,12,.48,zinc)
        m.box(s*2.48,2,15.91,1.22,2.24,.51,"949894")
        if m.detail:
            for y in (-6,-4,-2,0,4):
                m.box(s*2.48,y,15.91,.84,.064,.05,iron)
    for y in (0,3.8):
        m.box(0,y,15.43,4.17,.65,.45,zinc)
    m.box(4.58,1.72,15.43,1.9,5.6,.84,"909690")
    m.box(0,1.84,15.43,1.48,2.1,.7,"818887")
    for j in range(3):
        m.box(-6.36+j*.97,-12.25-j*.96,15.43,1.16,.85,.89,zinc,angle=-pi/4)
    if m.detail:
        for y in (-.13,1.7,3.53):
            m.column(4.58,y,16.27,.62,.07,iron,12)
            m.column(4.58,y,16.34,.17,.04,zinc,8)
        for x,y in [(-6.36,-12.25),(-5.39,-13.21),(-4.42,-14.17),(0,1.84)]:
            m.column(x,y,16.13 if x==0 else 16.32,.34,.05,iron,10)
