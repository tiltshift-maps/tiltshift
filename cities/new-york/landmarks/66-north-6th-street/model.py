"""North Sixth, looking southwest. Local right runs toward Kent Avenue."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="Former Music Hall of Williamsburg", group="building",
             at=[-73.961785, 40.71916056], angle=140.47,
             view=[0, -7, 5.9, 20.32, 56, -146], frame=400, detail=52,
             replace=[[0, 0, 3, 3]])

W, D = 7.6755, 14.604
ink = metal("282a30")
nickel = metal("c0beb7")
flash = metal("777675")
buff = brick("c9ad82")


def marquee(m):
    # An open bow with rolled edges. The straps run back to the transom.
    n = 24 if m.detail else 12

    def bow(t, z, extra=0):
        return (-1.5 + (3.32+extra)*sin(t), -D-.24-(1.55+extra)*cos(t), z)

    for i in range(n):
        a = pi*(i/n-.5)
        b = a+pi/n
        for z, h, r, color in [(3.55, 1.04, 0, nickel), (3.83, .51, .035, ink),
                               (3.54, .075, .065, flash), (4.53, .08, .065, flash)]:
            m.quad(bow(a,z,r), bow(b,z,r), bow(b,z+h,r), bow(a,z+h,r), color)
        m.quad(bow(b,3.55,-.1), bow(a,3.55,-.1), bow(a,4.59,-.1), bow(b,4.59,-.1), flash)
        m.quad(bow(a,4.61,.065), bow(b,4.61,.065), bow(b,4.61,-.1), bow(a,4.61,-.1), nickel)
        m.quad(bow(b,3.54,.065), bow(a,3.54,.065), bow(a,3.54,-.1), bow(b,3.54,-.1), nickel)
    # Shared arc vertices in both meshes. Seat each steel arm inside the
    # rolled band and extend its other end into the wall behind the glass.
    for t in (-pi/3, -pi/6, pi/6, pi/3):
        x, y, z = bow(t, 4.40)
        front, back = y+.06, -D+.04
        m.box(x, (front+back)/2, z, .12, back-front, .14, nickel)
    if m.detail:
        for t in (-1.05, -.39, .39, 1.05):
            x,y,z = bow(t,4.59)
            m.beam((x,y,z), (x,y-.13,4.88), .032, ink)
            m.beam((x,y-.13,4.88), (x,y-.45,4.78), .032, ink)
            m.box(x,y-.45,4.54,.16,.12,.27,ink)


def facade(m):
    face = m.wall((0,-D),(1,-D))

    def blocks(x,z,w,h,n,k):
        face.panel(x,z-.06,w+.14,h+.12,"373636",.05)
        face.panel(x,z,w,h,room_window("63818c",x,-D,z),.085)
        if m.detail:
            for j in range(1,n):
                face.panel(x+w*(j/n-.5),z,.032,h,"b9c8c3",.114)
            for j in range(1,k):
                face.panel(x,z+h*j/k,w,.032,"b9c8c3",.115)

    for x in (-5.1,0,5.1):
        blocks(x,6.35,2.94,2.29,15,12)
        face.box(x,6.21,3.13,.22,.11,brick("947759"),.06)
        face.box(x,8.69,3.25,.18,.14,brick("af8966"),.045)
    face.box(0,6.05,15.32,.1,.065,ink,.09)
    for x in (4.5,6.9):
        face.panel(x,3.45,1.22,1.97,ink)
        face.panel(x,3.55,1.02,1.75,room_window("526573",x,-D,3.55),.08)
        face.box(x,3.38,1.3,.19,.1,"967553",.08)
        face.panel(x,4.38,1.07,.07,ink,.13)
        if m.detail:
            for j in range(-3,4):
                face.panel(x+j*.14,3.5,.032,1.84,ink,.13)
    # Brown tile returns step up on the left side of the house doors.
    tile = "50413b"
    face.panel(-6.12,0,2.49,5.23,tile)
    face.panel(4.77,0,5.77,2.99,tile)
    if m.detail:
        for x,w,n in [(-6.12,2.49,12),(4.77,5.77,7)]:
            for j in range(1,n):
                face.panel(x,j*.43,w,.027,"75645a",.06)
    for x,w in [(-6.34,1.33),(6.73,1.11)]:
        face.box(x,0,w+.16,.15,2.52,ink,.07)
        face.panel(x,0,w,2.4,flash,.17)
        if m.detail:
            for j in range(1,21):
                face.panel(x,j*.115,w,.038,"414042",.2)
    face.box(4.65,.55,2.63,.18,1.9,ink,.08)
    for x in (3.81,4.65,5.49):
        face.panel(x,.75,.75,1.58,room_window("44525a",4.65,-D,.75),.2)
    face.box(4.65,.51,2.75,.31,.1,flash,.13)
    m.beam((4.88,-D,3.14),(4.88,-D-.24,3.14),.168,"a83e2d",10)
    face.box(-1.5,0,6.91,.08,5.27,ink,-.02)
    blocks(-1.5,3.15,6.49,1.96,32,10)
    face.box(-1.5,3.13,.12,.16,2.03,ink,.1)
    for x in (-4.26,1.26):
        blocks(x,.08,1.02,2.57,5,13)
    for x in (-3.09,-2.03,-.97,.09):
        face.panel(x,0,1.025,2.6,"25252a",.19)
        if m.detail:
            face.box(x+.38,.91,.055,.075,.26,nickel,.25)
    face.box(-1.5,1.8,6.55,.09,1.04,flash,.19)
    if m.detail:
        for j in range(12):
            face.panel(-1.5,1.82+j*.085,6.54,.032,"afb2b0",.26)
    face.box(-1.5,2.81,6.83,.44,.32,ink,.21)
    marquee(m)


def build(m):
    m.box(0,0,0,2*W,2*D,10.1,buff,top="dedbd1",bottom=False)
    for s in (-1,1):
        m.box(0,s*(D-.11),10.1,2*W,.22,.47,buff,top=flash)
        m.box(s*(W-.09),0,10.1,.18,2*D-.44,.31,"a29481",top=flash)
    # CityGML raised face against the 70 North Sixth party line.
    m.box(-5.985,-5.73,10.1,3.38,3.02,3.1,brick("96836e"),top="cac7ba")
    m.box(-4.27,-5.7,10.18,.09,1.14,2.22,flash)
    m.box(-5.96,-5.73,13.06,3.43,3.07,.09,flash)
    for x in (-3.42,3.42):
        for y in (.55,7.42):
            m.box(x,y,10.1,2.14,2.64,.31,flash)
            m.box(x,y,10.41,2.07,2.57,.11,"f2f0e4")
            if m.detail:
                m.box(x,y,10.52,.08,2.57,.045,nickel)
    for x,y,w,d,h in [(4.96,-9.3,2.3,3.2,1.43),(-4.9,-10.5,1.7,2.17,.99),
                      (5.34,11.73,1.54,1.92,.8),(-5.54,10.44,1.45,2.6,1.15)]:
        m.box(x,y,10.1,w,d,.23,ink)
        m.box(x,y,10.33,w-.14,d-.14,h,metal("a6a39b"),top="cccac1")
        for sign in (-1,1):
            m.column(x,y+sign*d*.22,10.33+h,min(w,d)*.19,.07,ink,10)
        if m.detail:
            for j in range(4):
                m.box(x,y-d/2+.06,10.54+j*.13,w-.38,.06,.055,ink)
    if m.detail:
        for x in (-6.65,6.65):
            m.box(x,3.6,10.1,.19,17.6,.14,nickel)
            for y in (-1,5,12):
                m.column(x,y,10.24,.13,.56,flash,8)
                m.column(x,y,10.8,.2,.1,ink,8)
    facade(m)
