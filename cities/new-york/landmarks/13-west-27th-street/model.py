"""West 27th loft. X follows the street toward Fifth, Y goes into the block."""
from art import circle, ashlar, brick, metal, glass, room_window

PLACE = dict(name="15 West 27th Street", at=[-73.98825451, 40.74451541],
             angle=-29.03, group="building", replace=[[0, 0, 2, 2]],
             view=[0, -5, 24, 19.13, 20, 64], frame=340)

buff = brick("d6b894")
common = brick("946457")
stone = ashlar("d9c4ac")
ivory = "f5dfbd"
iron = metal("37404b")
edge = metal("626571")
slate = metal("505968")
roof = "998f82"


def build(m):
    # End points fitted independently to the two shared walls.
    m.prism([(-7.424,-13.84), (7.439,-13.84), (7.429,6.54),
             (7.445,14.146), (-7.41,14.149), (-7.425,-2.43)],
            0,45.6,common,cap=roof)

    def face(x,z,w,h,out,paint,back=13.84):
        assert min(w,h,out-back)>0
        m.box(x,-(out+back)/2,z,w,out-back,h,paint)

    # The base changes from channelled stone to a plain surround at the belt.
    face(0,0,14.84,13.8,13.92,iron)
    for side in (-1,1):
        x=6.75*side
        face(x,0,1.34,2.1,14.19,"988c81")
        face(x,2.1,1.34,7.18,14.10,stone)
        if m.detail:
            for i in range(13):
                face(x,2.12+i*.54,1.32,.49,14.18,"e4ceb3",14.08)
        face(x,9.28,1.34,4.52,14.16,stone)
        face(x,9.05,1.35,.22,14.29,ivory)
        face(side*3.92,0,.42,13.35,14.14,slate)
        if m.detail:
            for z,h in [(5.48,3.48),(10.32,2.93)]:
                face(side*3.92,z,.23,h,14.19,iron,14.1)
                for end in (z,z+h-.17):
                    face(side*3.92,end,.54,.17,14.26,edge,14.07)

    # Office lobby at number 15, central restaurant doors and right service grille.
    for x,w,z,h in [(-5.1,1.78,.08,4.24),(5.1,1.78,.08,2.52),
                    (-2.49,2.28,.59,3.73),(0,2.44,.04,4.28),(2.49,2.28,.59,3.73)]:
        face(x,z,w,h,14.01,room_window("56757d",x,-14,z) if x<4 else iron,13.91)
        if m.detail:
            face(x,2.52,w,.095,14.07,edge,13.98)
            face(x,z,.072,h,14.09,iron,13.97)
    if m.detail:
        for j in range(11):
            face(5.1,2.77+j*.135,1.78,.065,14.05,edge)
        for x in (-5.1,-2.49,0,2.49,5.1):
            face(x,4.58,1.65,.63,14.035,edge)
            for j in range(-4,5):
                face(x+j*.164,4.66,.087,.47,14.09,iron,14.01)
    for z,h in [(5.52,3.46),(10.34,2.89)]:
        for x in (-5.1,-3.10,-1.86,-.62,.62,1.86,3.10,5.1):
            w=1.78 if abs(x)>4 else 1.12
            face(x,z,w,h,14.015,room_window("64808d",x,-14,z),13.91)
            if m.detail:
                face(x,z+h-.76,w,.108,14.10,iron,13.98)
                face(x,z+h-.83,w,.07,14.06,edge,13.97)
    face(0,5.32,12.12,.15,14.23,edge)
    for z,d in [(9.28,14.59),(13.35,14.48),(36.52,14.52)]:
        face(0,z,14.86,.47,d,stone)
        face(0,z+.32,14.9,.15,d+.1,ivory,14.25)
        if m.detail:
            for j in range(-24,25):
                face(.294*j,z-.15,.155,.15,d-.08,ivory,14.16)

    # Two forward single bays flanking three closer, recessed ones.
    for x,width,d in [(-5.42,3.99,14.15),(0,6.85,14.005),(5.42,3.99,14.15)]:
        face(x,13.82,width,30.93,d,buff)
    for row in range(8):
        z=13.9+3.83*row
        for x in (-5.36,-2.34,0,2.34,5.36):
            d=14.15 if abs(x)>4 else 14.005
            face(x,z,1.65,2.68,d+.045,iron,d-.03)
            face(x,z+.09,1.47,2.47,d+.083,
                 room_window("657f91",x,-14,z),d+.02)
            face(x,z-.09,1.87,.145,d+.24,stone,d-.02)
            if m.detail:
                face(x,z+1.26,1.5,.092,d+.144,iron,d+.065)
                for side in (-1,1):
                    face(x+side*.866,z,.09,2.72,d+.123,buff,d-.03)
                face(x,z+2.68,1.82,.16,d+.12,buff,d-.015)

    # Paired consoles, draped relief and deep metal eaves.
    for x in (-6.89,-3.79,3.79,6.89):
        for z,w,h,d in [(35.65,.38,.87,14.49),(42.83,.44,1.83,14.61),
                        (43.47,.76,1.11,14.86),(44.4,.89,.39,15.09)]:
            face(x,z,w,h,d,stone)
        if m.detail:
            m.ellipsoid(x,-14.84,43.4,.34,.24,.55,ivory,8,4)
            face(x,36.17,.61,.24,14.62,ivory)
    face(0,43.63,1.09,1.11,14.62,stone)
    if m.detail:
        m.ellipsoid(0,-14.61,43.64,.46,.19,.46,ivory,10,4)
        for a,b in [(-6.89,-3.79),(-3.79,0),(0,3.79),(3.79,6.89)]:
            for j in range(1,10):
                u=j/10
                face(a+(b-a)*u,44.34-2.08*u*(1-u),.34,.31,14.43,ivory)
    for z,w,d,h,p in [(44.75,14.84,14.61,.29,iron),(45.04,14.87,15.24,.26,slate),
                      (45.30,14.89,15.32,.30,iron),(45.6,14.84,15.18,.27,edge)]:
        face(0,z,w,h,d,p)
    if m.detail:
        for i in range(-13,14):
            face(i*.54,44.77,.215,.27,15.08,edge,14.45)
            face(i*.54,45.87,.31,.11,15.14,iron,14.78)

    # Yard sash and limited high openings toward the low red-brick neighbor.
    for i in range(10):
        z=5.8+i*3.84
        for x in (-5.42,-2.76,0,2.76,5.42):
            m.box(x,14.17,z,1.48,.12,2.41,room_window("526675",x,14,z))
            if m.detail:
                m.box(x,14.22,z-.12,1.7,.25,.14,"b7977d")
                m.box(x,14.23,z+1.17,1.5,.08,.1,iron)
        if i>=2:
            for y in (6.75,10.24):
                m.box(-7.45,y,z,.14,1.27,2.41,room_window("536877",-7.4,y,z))
                if m.detail:
                    m.box(-7.49,y,z-.11,.25,1.53,.14,"bb997b")
    # Pale brick return on the otherwise plain flank above number 17.
    m.box(-7.42,-13.58,13.82,.08,.61,30.93,buff)
    for side in (-1,1):
        m.box(7.28*side,.12,45.6,.22,27.86,.55,common,top=stone)
    m.box(0,13.94,45.6,14.32,.22,.55,common,top=stone)
    m.box(-5.3,-6.03,45.6,2.12,4.28,2.7,common,top=slate)
    m.box(3.46,10.96,45.6,5.12,5.3,3.42,stone,top="bdb9aa")
    m.box(2.51,8.31,45.6,1.15,.14,2.28,iron)
    for x,y in [(-2.92,-4),(2.91,-4),(3.62,5.91),(5.82,-.15)]:
        m.box(x,y,45.6,1.82,2.12,.75,slate,top="bfc1b6")
        if m.detail:
            m.column(x,y,46.35,.67,.16,iron,10)
            m.column(x,y,46.51,.22,.08,edge,8)

    # Elevated timber cistern with a solid underside and cross-braced trestle.
    x,y=-2.74,8.84
    for s in (-1,1):
        for t in (-1,1):
            m.box(x+s*1.13,y+t*1.13,45.6,.23,.23,4.84,iron)
            if m.detail:
                m.beam((x+s*1.13,y+t*1.13,45.72),
                       (x-s*1.13,y+t*1.13,50.32),.075,iron,4)
    m.box(x,y,50.44,3.19,3.19,.24,iron)
    n=16 if m.detail else 10
    m.column(x,y,50.68,1.76,3.87,"a57350",n,cap=False)
    rim=circle(x,y,1.8,n)
    for a,b in zip(rim,rim[1:]+rim[:1]):
        m.tri((x,y,50.68),(*b,50.68),(*a,50.68),iron)
    for z in (50.68,52.57,54.42):
        m.column(x,y,z,1.8,.13,iron,n)
    m.column(x,y,54.55,1.92,.87,"b68d6b",n,upper=0)
