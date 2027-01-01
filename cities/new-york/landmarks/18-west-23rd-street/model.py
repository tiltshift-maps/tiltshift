"""18 West 23rd. Local +y faces the street."""
from math import pi, cos, sin
from art import brick, metal, glass, room_window

PLACE = dict(name="18 West 23rd Street", at=[-73.99051523, 40.74163808],
             angle=-29, group="building", frame=340, view=[0, 8, 10.8, 20.64, 54, 194],
             replace=[[0, 0, 2, 3]])


def build(m):
    box = m.box
    stone, trim, frame = "dec9ac", "f0dcc0", metal("786453")
    iron, roof = metal("443e38"), "ad9e8b"
    wall = brick("a37963")
    # Keep the survey wall of 20 up to its street end. Return to the
    # footprint for the full-width shop, stopping short of 16's mouldings.
    west = [(-2.537,-9.408), (-2.577,6.649), (-2.520,9.253),
            (-2.540,13.672), (-3.105,13.69), (-3.105,14.39)]
    front = [(3.10,14.39), (3.10,14.00), (3.135,14.00)]
    low = [(-2.568,-14.39), (3.11,-14.39), (3.135,-13.97)]
    m.prism(low + front[::-1] + west[::-1], -.18, 11.4, wall, cap=roof)
    step = [(-2.547,-5.35), (2.44,-5.35), (2.44,-7.2), (3.135,-7.2)]
    m.prism(step + front[::-1] + west[:0:-1], 11.4, 20.1, wall, cap="b9aca0")
    pent = step + [(3.135,8.31), (1.06,8.31), (1.06,5.16), (-2.573,5.16)]
    m.prism(pent, 20.1, 22.6, "b2977e", cap="c6b9a5")

    def face(x, z, w, h, color, depth=.1, out=0):
        box(x, 14.39+out+depth/2, z, w, depth, h, color)

    def pane(x, z, w, h, out, sash=False):
        tint = room_window("496171" if x else "597482", x, 14.39, z)
        face(x, z, w, h, tint, .045, out)
        if m.detail:
            for dx in (-w/2,w/2):
                face(x+dx, z, .064, h, frame, .09, out)
            face(x, z+h-.55, w, .085, frame, .085, out)
            if sash:
                face(x, z+h*.41, w, .075, iron, .08, out)

    face(0, 0, 6.19, 20.12, stone, .045)
    # Double lobby door at street left, then store entry and plate glass.
    for x,w in ((2.03,1.49), (.47,1.08), (-1.49,2.54)):
        pane(x,.22,w,3.47,.05)
    face(2.03,.2,.09,2.98,frame,.14)
    face(0,2.95,5.62,.12,stone,.15)
    face(0,3.74,6.15,1.11,"c5ac91",.34)
    face(0,4.85,6.18,.23,trim,.56)
    face(0,5.08,5.76,3.64,"847364",.1)
    pane(0,5.12,2.62,3.34,.37)
    face(0,7.68,2.76,.12,stone,.44)
    for side in (-1,1):
        x = side*2.11
        pane(x,5.12,1.34,2.49,.13)
        face(x,7.61,1.35,.79,glass("354553"),.06,.11)
        face(side*1.36,5.1,.09,3.46,frame,.46)
        face(side*2.934,0,.31,8.72,"b9a085",.36)
        face(side*2.934,4.43,.32,.55,trim,.51)
        face(side*2.934,7.71,.33,.16,trim,.48)
        if m.detail:
            for i in range(10):
                def arc(j,r):
                    return (x+r*cos(j*pi/10),14.73,7.60+r*sin(j*pi/10))
                m.quad(arc(i,.62),arc(i+1,.62),arc(i+1,.73),arc(i,.73),trim)
            for j in range(15):
                z = .37+j*.235
                for base in ([0,5.05] if j<10 else [0]):
                    h = z+base
                    m.quad((side*2.934,14.77,h-.11),(side*2.85,14.77,h),
                           (side*2.934,14.77,h+.11),(side*3.018,14.77,h),trim)
    face(0,5.73,6.04,.054,iron,.054,.51)
    for i in range(37 if m.detail else 9):
        face(-3+6*i/(36 if m.detail else 8),5.07,.028,.68,iron,.035,.52)

    # Broad central lights, narrow sash, green scored spandrels.
    for floor,z in enumerate((9.37,12.98,16.59)):
        face(0,z,5.69,2.83,frame,.085)
        for x,w in ((0,2.58),(-2.02,1.19),(2.02,1.19)):
            pane(x,z+.09,w,2.62,.09,x!=0)
        face(0,z-.1,5.78,.16,trim,.21)
        if floor<2:
            face(0,z+2.92,5.62,.47,"759581",.11)
            face(0,z+2.8,5.78,.12,trim,.18)
            if m.detail:
                for i in range(-10,11):
                    face(i*.26,z+2.92,.018,.47,"a7b3a1",.02,.11)
    # Peaked parapet and two pitched terracotta hoods.
    for y,sign in ((14.55,-1),(14.31,1)):
        m.tri((3.08*sign,y,20.1),(0,y,21.46),(-3.08*sign,y,20.1),stone)
    for x in (-3.08,3.08):
        m.quad((x,14.31,20.1),(x,14.55,20.1),(0,14.55,21.46),(0,14.31,21.46),trim)
    for z, rise in ((8.63,.68),(19.55,.63)):
        face(0,z-.12,6.17,.14,frame,.78)
        for side in (-1,1):
            face(side*2.91,z-.54,.23,.44,frame,.42)
            face(side*2.91,z-.32,.27,.2,stone,.62)
        m.quad((-3.08,14.48,z+rise),(-3.08,15.17,z),
               (3.08,15.17,z),(3.08,14.48,z+rise),"a34e39")
        if m.detail:
            for i in range(-17,18):
                x = i*.175
                m.beam((x,14.48,z+rise),(x,15.18,z),.048,"cf7654",5)

    # Rear terrace, upper doors and roof access.
    for y,levels in ((-14.39,(.92,4.94,8.31)),(-5.35,(12.31,16.18,20.24))):
        for z in levels:
            for x in (-1.63,0,1.63):
                box(x,y-.045,z,1.08,.09,2.08,room_window("4d6268",x,y,z))
                if m.detail:
                    box(x,y-.09,z+.97,1.1,.08,.07,frame)
                    box(x,y-.08,z-.12,1.25,.19,.12,stone)
    for x in (-1.86,-.65,.55):
        box(x,5.21,20.22,1.06,.1,2.12,room_window("526472",x,5.16,20.22))
    for x in (1.62,2.61):
        box(x,8.35,20.25,.75,.08,1.9,glass("465860"))
    for z,y,length,left,right in ((11.4,-9.87,8.88,-2.43,3.0),
                                  (20.1,9.7,8.84,-2.42,3.01),
                                  (22.6,-.12,10.21,-2.43,2.99)):
        for x in (left,right):
            box(x,y,z,.16,length,.43,stone)
            box(x,y,z+.43,.19,length,.06,trim)
    for y,z in ((-14.26,11.4),(-5.21,22.6)):
        box(.25,y,z,5.48,.16,.32,stone)
        box(.25,y,z+.92,5.48,.05,.06,iron)
        for i in range(13):
            box(-2.42+i*.445,y,z+.32,.04,.04,.6,iron)
    box(2.12,6.67,22.6,1.83,2.96,.39,"8d7968")
    box(2.12,6.67,22.99,1.94,3.06,.11,"d7d2c5")
    for y in (-6.8,-8.3):
        box(-1.66,y,11.4,1.12,1.24,.8,metal("918d82"))
        m.column(-1.66,y,12.2,.4,.09,iron,10)
    if m.detail:
        for i in range(17):
            box(.15,-4.86+i*.57,22.6,4.95,.018,.012,"b5a691")
        for i in range(8):
            box(-.69,5.6+i*.49,20.1,3.02,.018,.012,"ad9c90")
