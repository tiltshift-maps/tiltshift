"""31 Grove Street. Local x follows the row toward Bleecker."""
from art import brick, metal, room_window, glass

PLACE = dict(name="31 Grove Street", at=[-74.00487555, 40.73281796],
             angle=23.789, group="building", replace=[[0, 0, 2, 2]],
             view=[0, -5.9, 7.2, 20.45, 49, -17], detail=55)

IRON = metal("292932")
STEEL = metal("42545b")
WOOD = "805035"
STONE = "a87a65"
EDGE = "c2957f"
SHADE = "785345"
SASH = "f5edda"
F = -8.71


def build(m):
    b = m.box
    main = [(-3.687,F),(3.27,F),(3.27,4.72),(-3.677,4.72),
            (-3.70,3.85),(-3.684,2.955)]
    m.prism(main, 0, 13.9, brick("b85740"), cap="aaa59e")
    b(.29,6.905,0,5.96,4.37,10.1,STEEL,top="cab598")

    def face(x,z,w,h,color,out,depth=.08):
        assert w > 0 and h > 0 and depth > 0
        b(x,F-out+depth/2,z,w,depth,h,color)

    # Rusticated garden story and belt below the French windows.
    for i in range(3):
        face(-.21,.61*i,6.94,.60,STONE,.07)
    face(-.21,1.83,6.94,.51,EDGE,.115,.14)
    for x in (-2.31,-.20,1.91):
        for z,h in ((.26,1.45),(2.38,2.88),(7.05,2.08),(10.66,1.84)):
            if x > 1 and z < 6:
                continue
            parlor = z == 2.38
            face(x,z,1.18,h,SASH,.135,.155)
            face(x,z+.09,1.01,h-.18,room_window("425660",x,F,z),.17,.055)
            face(x,z+h*(.73 if parlor else .49),1.04,.066,SASH,.20,.05)
            if m.detail:
                for dx in ([0] if parlor else [-.17,.17]):
                    face(x+dx,z+.06,.048 if parlor else .027,h-.12,SASH,.207,.043)
                for t in ([.24,.75] if not parlor else [.26,.5]):
                    face(x,z+h*t,1.02,.025,SASH,.195,.045)
            if z > 2:
                face(x,z-.095,1.36,.12,STONE,.23,.25)
                face(x,z+h,1.44,.19,SHADE,.225,.25)
                face(x,z+h+.19,1.61,.105,STONE,.31,.33)
                if m.detail:
                    face(x,z+h+.13,1.51,.06,EDGE,.266,.28)
                    face(x,z+h+.295,1.68,.048,EDGE,.34,.36)
            if z < 6:
                lo,hi = (2.39,3.05) if parlor else (.25,1.75)
                for level in (lo,hi):
                    face(x,level,1.06,.04,IRON,.33,.21)
                count = 8 if m.detail else 4
                for j in range(count+1):
                    face(x-.51+1.02*j/count,lo,.032,hi-lo,IRON,.32,.035)
                if parlor and m.detail:
                    for dx in (-.26,.26):
                        for side in (-1,1):
                            tip = (x+dx+.215*side,F-.315,2.72)
                            for level in (lo,hi):
                                m.beam((x+dx,F-.315,level),tip,.022,IRON,4)

    # Recessed panel effect behind a brownstone post and lintel surround.
    face(1.91,0,1.61,5.22,"251f20",.10,.13)
    face(1.91,2.14,1.28,2.62,"242632",.155)
    face(1.91,4.81,1.24,.32,glass("38444a"),.16)
    for x in (1.06,2.76):
        face(x,2.06,.30,3.18,STONE,.43,.45)
        for z,w,h in ((2.06,.39,.23),(4.97,.37,.16),(5.13,.45,.11)):
            face(x,z,w,h,EDGE,.49,.51)
    if m.detail:
        for x in (1.61,2.21):
            for z,h in ((2.36,.76),(3.28,1.26)):
                face(x,z,.51,h,"494042",.18,.042)
                face(x,z+.05,.41,h-.1,"181b22",.20,.035)
        face(1.97,3.1,.05,.33,metal("d9b775"),.25,.10)
    for z,w,h,d,c in ((5.24,2.05,.44,.46,STONE),(5.68,2.18,.12,.53,SHADE),
                      (5.80,2.34,.13,.60,EDGE)):
        face(1.91,z,w,h,c,d,d+.02)
    b(1.91,F-.64,0,2.10,1.28,2.14,STONE)
    for i in range(9):
        y = F-1.42-.28*i
        rise = 2.14-.214*(i+1)
        b(1.91,y,0,2.06,.28,rise,STONE)
        if m.detail:
            b(1.91,y-.12,rise-.05,2.09,.11,.055,EDGE)
    for x in (.97,2.85):
        for i in range(11):
            y = F-.35-i*.31
            z = 2.14-max(0,i-3)*.237
            b(x,y,z-.26,.053,.053,1.13,IRON)
            if i:
                m.beam(last,(x,y,z+.84),.048,IRON,5)
            last = (x,y,z+.84)
        b(x,F-3.74,0,.48,.46,.33,STONE)
        m.column(x,F-3.74,.33,.175,.49,STONE,8,.26)
        m.column(x,F-3.74,.82,.28,.10,EDGE,8)
        m.column(x,F-3.74,.92,.087,.53,IRON,8,.06)
        m.beam(last,(x,F-3.74,1.31),.05,IRON,5)
    for z in (.28,1.27):
        b(-1.445,F-2.51,z,4.39,.052,.05,IRON)
    for i in range(27 if m.detail else 9):
        b(-3.61+i*(4.32/(26 if m.detail else 8)),F-2.51,0,.041,.04,1.45,IRON)
    b(-3.61,F-1.25,1.27,.06,2.52,.055,IRON)

    # Painted wood cornice with two scales of projecting teeth.
    face(-.21,12.99,6.94,.61,"e5dbc3",.19,.21)
    face(-.21,13.60,6.94,.18,SASH,.47,.49)
    face(-.21,13.78,6.94,.13,STEEL,.52,.54)
    for i in range(17):
        face(-3.49+i*.41,13.31,.125,.29,SASH,.40,.25)
        if i < 16 and m.detail:
            for dx in (.14,.27):
                face(-3.49+i*.41+dx,13.49,.07,.11,SASH,.33,.165)

    # Garden wall. Steel perimeter, warm timber framing and hopper panes.
    for i in range(3):
        z = .13+i*3.32
        for j in range(4):
            x = -1.78+j*1.38
            b(x,9.105,z,1.37,.09,3.02,room_window("507080",x,9.09,z))
            if i or j == 0:
                b(x,9.17,z+(.68 if i == 2 else 2.31),1.38,.075,.085,WOOD)
            if i < 2 and j == 0:
                for dz in (.73,1.52):
                    b(x,9.17,z+dz,1.38,.075,.08,WOOD)
        for j in range(5):
            h = (3.02 if j in (0,2,4) else .74) if i == 2 else (3.02 if j != 2 else .70)
            b(-2.47+j*1.38,9.18,z+(3.02-h if i < 2 else 0),.09,.115,h,WOOD)
        b(.29,9.13,z+3.02,5.96,.14,.29,STEEL)
    for x in (-2.59,3.17):
        b(x,9.12,0,.19,.22,10.1,STEEL)
    for x in (-1.58,.29,2.16):
        b(x,4.73,10.19,1.68,.11,2.85,room_window("41545b",x,4.72,10.19))
        b(x,4.81,12.47,1.71,.09,.08,WOOD)

    def guard(x,y,dx,dy,n):
        b(x+dx/2,y+dy/2,11.07,abs(dx)+.05,abs(dy)+.05,.06,STEEL)
        for j in range(n+1):
            b(x+dx*j/n,y+dy*j/n,10.1,.045,.045,1.01,STEEL)
    guard(-2.57,8.98,5.72,0,16 if m.detail else 5)
    for x in (-2.57,3.15):
        guard(x,4.72,0,4.26,10 if m.detail else 3)

    # Light roof deck with glazed stair light and a recessed service end.
    b(-.2,-.65,13.9,6.55,10.31,.12,"d7c7ad")
    for x in (-3.56,3.15):
        b(x,-1.98,13.9,.18,13.38,.48,"937468",top="d0bfa9")
    b(-.20,-8.58,13.9,6.54,.22,.36,STEEL)
    b(-1.73,-3.03,14.02,2.45,4.12,.33,STEEL)
    for i in range(4):
        b(-1.73,-4.53+i,14.35,2.28,.92,.045,glass("465768"))
    if m.detail:
        for i in range(24):
            b(.87,-5.53+i*.42,14.02,3.87,.024,.013,"baa68f")
    for x in (-2.27,-.75,.77,2.29):
        b(x,-6.96,13.9,1.25,1.42,.22,STEEL)
        b(x,-6.96,14.12,1.10,1.23,.62,"a5a49c")
        m.column(x,-6.96,14.74,.43,.055,STEEL,12 if m.detail else 6)
        m.column(x,-6.96,14.795,.115,.03,"c6c5ba",8)
