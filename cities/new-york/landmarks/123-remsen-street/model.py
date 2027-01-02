"""Remsen Street faces local negative Y."""
from math import pi, sin, cos
from art import brick, glass, room_window

PLACE = dict(name="Charles Condon House (123 Remsen Street)", group="building",
             at=[-73.99347466, 40.69405958], angle=-19.52,
             replace=[[0, 0, 1, 1]], view=[0, -10, 8, 20.3, 56, 9], frame=350)

W, F = 6.39, -13.595
stone, white, shade = "dfd7ca", "fff6e5", "97887d"
sand, slate, iron = "bd8568", "595660", "403c40"
wall, tar = brick("965e4c"), "524e55"


def build(m):
    fine = m.detail
    box = m.box

    def face(x, z, w, h, out, paint, start=-.02):
        assert min(w, h, out-start) > 0
        box(x, F-(start+out)/2, z, w, out-start, h, paint)

    def sheet(x, y, z, w, h, paint):
        assert min(w, h) > 0
        a, b = x-w/2, x+w/2
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), paint)

    def arch(x, z, radius, rise, out, paint, rim):
        n = 12 if fine else 6
        y = F-out
        def point(i, extra):
            t = pi*i/n
            return x+(radius+extra)*cos(t), y, z+(rise+extra)*sin(t)
        for i in range(n):
            a, b = point(i, 0), point(i+1, 0)
            m.tri((x,y,z), a, b, paint)
            m.quad(a, point(i,rim), point(i+1,rim), b, white)

    def pediment(x, z, width, out, rise):
        a, b = x-width/2, x+width/2
        y = F-out
        m.tri((a,y,z), (b,y,z), (x,y,z+rise), stone)
        for edge in (a,b):
            m.beam((edge,y,z), (x,y,z+rise), .085, white, 6)
        if fine:
            m.tri((x-width*.32,y-.03,z+.04), (x+width*.32,y-.03,z+.04),
                  (x,y-.03,z+rise*.71), shade)

    # Surveyed hall, L-shaped residence and notched bulkhead
    def plan(front):
        return [(-W,front),(W,front),(W,4.43),(-1.61,4.43),(-1.61,.26),(-W,.26)]
    m.prism([(-W,F),(W,F),(W,-F),(-W,-F)], 0, 6.5, wall, tar)
    m.prism(plan(F), 6.5, 13.35, wall, False)
    face(0, 0, 12.76, 1.64, .1, sand)
    face(0, 1.64, 12.77, .16, .18, "d59d7b")
    face(0, 1.8, 12.76, 10.4, .075, brick("bd5638"))
    curve = [(F,13.35),(F+.17,14.62),(F+.54,15.7),(F+1.28,16.6)]
    for (a,z),(b,h) in zip(curve,curve[1:]):
        m.prism(plan(a),z,h,slate,tar if h == 16.6 else False,plan(b))
        for x in (-6.24,-1.82,1.82,6.24):
            m.beam((x,a-.02,z),(x,b-.02,h),.09,stone,6)
    pent = [(.55,-6.63),(6.2,-6.63),(6.2,-3.5),(1.16,-3.5),(1.16,-4.71),(.55,-4.71)]
    m.prism(pent,16.6,19.85,brick("856554"),False)
    m.prism(pent,19.85,19.94,shade,"635b58")
    for (a,b),(c,d) in zip(pent,pent[1:]+pent[:1]):
        box((a+c)/2,(b+d)/2,19.94,abs(c-a)+.12,abs(d-b)-.12 if a == c else .12,.06,stone)
    box(2,-5.66,19.94,2.46,1.74,.06,shade,top=iron)
    sheet(2,-6.66,17.4,1.8,1.24,iron)
    if fine:
        for i in range(6):
            box(2,-6.68,17.45+i*.2,1.86,.14,.06,shade)
    for x in (-6.26,6.26):
        box(x,9.0,6.5,.24,9.18,.36,wall,top=shade)
    box(0,13.46,6.5,12.26,.24,.36,wall,top=shade)
    box(-.3,6.65,6.5,.52,4.5,.38,"878791")
    m.beam((-.3,8.9,6.7),(2,11.9,6.7),.28,shade,6)
    for y in (10,11.7):
        box(-5,y,6.5,1.5,1.4,.67,shade)
        m.column(-5,y,7.17,.49,.1,iron,10)
    for y, xs, levels in [(4.43,[-.45,1.5,3.4,5.25],[7,10.1,13.65]),
                          (.26,[-5.1,-3],[7,10.1,13.65]),(-F,[-5,-2.5,0,2.5,5],[1.55])]:
        for x in xs:
            for z in levels:
                box(x,y+.02,z,1.04,.09,1.95,room_window("46515b",x,y,z))
                if fine:
                    box(x,y+.06,z-.1,1.28,.22,.12,stone)
                    box(x,y+.07,z+.98,1.08,.07,.07,iron)

    # Rustication and bracketed cornice
    for x in (-6.12,-1.48,1.48,6.12):
        face(x,1.8,.46,10.4,.16,shade if fine else stone)
        if fine:
            for i in range(32):
                face(x,1.81+i*.325,.48,.293,.23,stone,.13)
    face(0,12.2,12.77,.98,.21,"b5a99b")
    face(0,12.2,12.78,.14,.35,white)
    face(0,13.18,12.78,.23,.59,stone)
    face(0,13.41,12.78,.1,.69,white)
    for i in range(9):
        face((i-4)*1.53,12.42,.2,.76,.52,white,.19)
    if fine:
        for i in range(60):
            face((i-29.5)*.21,12.34,.11,.18,.32,stone,.2)

    # Paired openings flank a single central bay.
    for x in (-3.88,0,3.88):
        offsets = [-.55,.55] if x else [0]
        width = 2.52 if x else 1.52
        for j,(z,h) in enumerate([(1.84,2.89),(6.04,2.16),(9.65,1.98)]):
            if not j and not x:
                continue
            face(x,z-.04,width,h+.42,.16,stone)
            face(x,z+h+.32,width+.32,.16,.39 if j<2 else .23,white)
            face(x,z-.12,width+.14,.12,.31,stone)
            if not j:
                arch(x,z+h+.48,.27,.23,.25,shade,.09)
            if fine:
                face(x,z+h+.48,width+.42,.075,.45,stone)
                face(x,z+h+.11,.18,.25,.29,white,.14)
                for s in (-1,1):
                    face(x+s*(width/2-.07),z,.1,h+.3,.24,white,.14)
                    face(x+s*(width/2-.19),z-.31,.16,.19,.26,stone)
            for dx in offsets:
                u = x+dx
                paint = room_window("43505e",u,F,z+h/2)
                sheet(u,F-.19,z,.9,h,paint)
                arch(u,z+h,.45,.15,.19,paint,.08)
                sheet(u,F-.225,z+h*.47,.94,.085,iron)
                if fine:
                    for s in (-1,1):
                        face(u+s*.47,z,.055,h,.215,iron,.15)
                    if x*dx < 0:
                        face(u,z,.78,.41,.46,"c5bcb0",.15)
                        sheet(u,F-.48,z+.05,.66,.3,shade)
                if not j:
                    sheet(u,F-.13,.28,.84,.94,glass("342f33"))
                    if fine:
                        for i in range(-3,4):
                            face(u+i*.11,.28,.035,.94,.18,iron,.08)

        # Dormer cheeks extend into the mansard.
        h = 1.85 if x else 2.18
        face(x,13.5,1.64,h+.69,.22,stone,-1.25)
        pane = room_window("455667",x,F,13.6)
        sheet(x,F-.26,13.59,.94,h,pane)
        arch(x,13.59+h,.47,.47,.26,pane,.16)
        sheet(x,F-.29,14.45,1,.085,iron)
        for s in (-1,1):
            face(x+s*.7,13.51,.18,h+.48,.37,white,.18)
        if x:
            face(x,16.04,2.06,.2,.49,white,-1.1)
            pediment(x,16.24,2.06,.49,.33)
        else:
            face(0,16.38,2.36,.67,.17,stone,-1.6)
            face(0,17.05,2.69,.2,.39,white,-1.67)
            arch(0,17.25,.25,.21,.28,stone,.09)
    box(0,F+1.19,16.46,12.75,.5,.2,stone)

    # Stoop, descending balusters and portico
    face(0,0,3.74,1.8,1.18,sand)
    for i in range(9):
        face(0,0,3.78,(9-i)*.18,1.48+i*.3,sand,1.18+i*.3)
    face(0,1.8,2.15,2.97,.2,"663425")
    arch(0,4.77,1.07,.39,.21,"633324",.18)
    for s in (-1,1):
        sheet(s*.49,F-.24,2.81,.57,1.62,glass("312a2b"))
        face(s*.49,2,.67,.58,.26,"87422a",.18)
        x = s*1.25
        face(x,1.8,.52,.28,1,stone,.44)
        m.column(x,F-.72,2.08,.22,3.01,white,12 if fine else 6,upper=.17)
        face(x,5.09,.55,.36,1.02,stone,.42)
        x = s*1.89
        face(x,0,.66,1.59,4.14,stone,3.53)
        face(x,1.59,.8,.15,4.2,white,3.47)
        m.column(x,F-3.84,1.74,.26,.34,stone,8,upper=.12)
        for i in range(9):
            box(x,F-1.32-i*.3,0,.22,.22,2.68-i*.18,stone)
        m.beam((x,F-1.19,2.79),(x,F-3.8,1.23),.145,white,8)
        face(x,0,.46,2.83,1.32,stone,.91)
    face(0,5.45,3.31,.31,1.17,stone)
    face(0,5.76,3.55,.14,1.29,white)
    pediment(0,5.9,3.55,1.29,.38)
