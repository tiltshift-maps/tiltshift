"""Through loft, looking up from Seventeenth. Street grid coordinates in metres."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="5 East 17th Street", group="building",
             at=[-73.99141825, 40.73793713], angle=-28.90027,
             view=[.24, -23, 26.5, 19.64, 39, 56], frame=320,
             replace=[[0, 0, 2, 2]])

F, B = -25.041, 30.816
# North to south along the three registered faces of command 193.
# Its end walls stop short of both the rear frontage and the shoulder.
party = [(-3.9125, 30.0953), (-3.9058, 25.8155),
         (-3.9261, 16.0238), (-3.9100, 3.9676)]
ring = [(-5.634, F), (6.119, F), (6.118, 7.809), (3.071, 7.809),
        (3.071, B), (-4.485, B), (-4.485, 30.095), *party,
        (-4.485, 3.9664), (-4.485, 2.772), (-5.635, 2.772)]
stone, pale, brickwork = ashlar("cbbca8"), "eadfca", brick("b8a391")
shadow, sash, iron = "857769", metal("686457"), metal("454649")
levels = [5.4, 10, 14.1, 18.2, 22.3, 26.4, 30.5]


def build(m):
    box = m.box
    m.prism(ring, 0, 33.53, brick("9d7563"), cap="afa89d")
    # Projecting dressings overlap the backing in depth. Each successive
    # course has a different reveal, including the small panel mouldings.
    def face(x, z, w, h, paint, out, back=.04):
        if h < .15 or w < .26 or (h < .28 and out <= .47):
            pane(x, F-out, z, w, h, paint)
            return
        box(x, F+(back-out)/2, z, w, out+back, h, paint)

    def pane(x, y, z, w, h, color, north=False):
        a, b = x-w/2, x+w/2
        if north:
            a, b = b, a
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), color)

    c = .24
    face(c, 0, 11.73, 9.78, stone, .09)
    face(c, 9.78, 11.73, 23.75, brickwork, .09)
    for x in (c-5.29, c, c+5.29):
        face(x, 0, 1.09, 9.35, "d6caba", .4)
        face(x, 0, 1.14, .53, stone, .51)
        face(x, 9.92, 1.01, 15.89, brickwork, .33)
        face(x, 26.4, .95, 7.27, stone, .32)
        for z in (8.76, 13.42, 24.1, 25.62):
            face(x, z, 1.14, .24, pale, .49)
        if m.detail:
            for n in range(8):
                face(x, 1.2+n*.91, 1.13, .21, pale, .47)
            for n in range(3):
                face(x, 10.36+n*1.04, 1.08, .27, pale, .445)
            for z in (14.4, 17.4, 18.5, 21.5, 22.6):
                face(x, z, 1.02, .24, stone, .36)
            for z in (8.21, 24.93):
                face(x, z-.39, .88, .78, stone, .46)
                for dx in (-.30, .30):
                    face(x+dx, z+.07, .19, .2, shadow, .53)
                m.beam((x,F-.42,z), (x,F-.62,z), .28, pale, 8, .17)
    # Engaged column between the upper pairs.
    m.column(c, F-.31, 26.43, .36, 6.58, pale, 10, upper=.29)
    face(c, 33.01, .98, .42, stone, .71)
    for z, h, d, color in [(9.19,.63,.43,stone),(9.82,.22,.66,pale),
                           (25.57,.67,.44,stone),(26.24,.22,.74,pale),
                           (33.43,1.68,.51,stone),(35.11,.31,.97,pale),
                           (35.42,.18,1.05,shadow)]:
        face(c,z,11.74,h,color,d)
    for i in range(13):
        x = c+(i-6)*.883
        face(x, 33.88, .32, 1.23, pale, .91)
        if m.detail:
            face(x, 34.71, .44, .25, stone, .96)
    if m.detail:
        for z in (9.55,25.98,33.53):
            for j in range(27):
                face(c+(j-13)*.425,z,.16,.19,pale,.59)

    for side in (-1,1):
        axis = c+side*2.645
        for i, floor in enumerate(levels):
            z = floor+.18
            h = [3.42,3.12,2.93,2.93,2.8,2.96,2.38][i]
            face(axis,z-.09,4.21,h+.18,shadow,.145)
            for j in (-1,0,1):
                x = axis+j*1.392
                tint = ("53616a","64737a","485961")[(i+j+side)%3]
                pane(x,F-.18,z,1.235,h,room_window(tint,x,F,z))
                if m.detail:
                    face(x,z+h*(.69 if not i else .51),1.27,.084,sash,.229)
                    for dx in (-.62,.62):
                        face(x+dx,z,.068,h,sash,.213)
            for dx in (-.696,.696):
                face(axis+dx,z-.04,.185,h+.08,stone,.295)
                if m.detail:
                    face(axis+dx,z+h-.29,.24,.23,pale,.342)
            face(axis,z-.17,4.23,.16,pale,.37)
            if i in (1,2,3,5):
                base = floor+3.41
                face(axis,base,4.18,.51,shadow,.22)
                if m.detail:
                    for j in range(8):
                        x = axis+(j-3.5)*.48
                        for sign in (-1,1):
                            m.wire((x-.24,F-.245,base+.25),
                                   (x,F-.245,base+.25+sign*.16),.045,pale)
                            m.wire((x,F-.245,base+.25+sign*.16),
                                   (x+.24,F-.245,base+.25),.045,pale)
                    face(axis,base-.06,4.2,.105,stone,.28)
        # Shop vents and recessed panels under second-floor glazing.
        face(axis,3.73,4.14,.91,sash,.16)
        for j in (-1,0,1):
            x = axis+j*1.39
            face(x,4.7,1.27,.43,stone,.205)
            if m.detail:
                for k in range(6):
                    face(x,3.8+k*.14,1.29,.052,shadow,.24)
                face(x,4.77,1.13,.26,"a69b8a",.222)
    face(2.885,.69,4.08,2.91,iron,.19)
    pane(2.885,F-.23,.82,3.91,2.67,glass("394e52"))
    face(2.885,.59,4.14,.18,pale,.31)
    for x in (-3.51,-2.46,-.96):
        face(x,.05,1.04,3.48,sash,.211)
        pane(x,F-.245,.34,.84,2.4,glass("30424a"))
        pane(x,F-.245,2.93,.86,.48,glass("39434a"))
    for x in (-4.25,-1.72):
        face(x,0,.3,3.53,stone,.49)
    face(-2.985,3.52,3.01,.25,pale,.59)
    for s in (-1,1):
        m.beam((-2.985+s*1.48,F-.46,3.79),(-2.985,F-.46,4.49),.145,stone,5)
    m.quad((-4.42,F-.35,3.72),(-1.55,F-.35,3.72),
           (-2.96,F-.35,4.45),(-3.01,F-.35,4.45),shadow)

    # Eighteenth Street, including the western escape and service opening.
    box(-.707,B,0,7.54,.2,33.53,brickwork)
    for z in (5,9.62,25.94,33.48):
        box(-.707,B+.16,z,7.54,.55,.33,stone)
    box(.45,B,33.81,5.22,.92,1.79,shadow)
    box(-3.32,B,33.81,2.32,.28,1.27,brickwork)
    if m.detail:
        for j in range(9):
            box(-1.85+j*.57,B+.49,34.3,.23,.39,.93,stone)
    box(-.18,B+.1,.04,5.54,.2,4.52,iron)
    for i,floor in enumerate(levels):
        for j,x in enumerate((-3.22,-.71,1.79)):
            z = floor if j==0 else floor+.47
            h = (3.02 if j==0 else 2.55) - (.54 if i==6 else 0)
            pane(x,B+.15,z,1.49,h,room_window("485961",x,B,z),True)
            if m.detail:
                pane(x,B+.2,z+h*.53,1.55,.1,sash,True)
                box(x,B+.15,z-.16,1.76,.25,.15,pale)
        box(-2.24,B+.55,floor-.13,4.11,1.21,.15,iron)
        for dx in (-2,0,2):
            box(-2.24+dx,B+1.1,floor,.075,.08,1.02,iron)
        box(-2.24,B+1.1,floor+.98,4.09,.09,.09,iron)
        if m.detail:
            for k in range(1,10):
                x = -4.24+k*.4
                m.wire((x,B+1.1,floor),(x,B+1.1,floor+1),.023,iron)
        if i:
            for d in (.34,.91):
                m.beam((-3.89,B+d,levels[i-1]),(-.61,B+d,floor),.081,iron,4)
            if m.detail:
                for k in range(1,14):
                    x = -3.89+3.28*k/14
                    z = levels[i-1]+(floor-levels[i-1])*k/14
                    m.wire((x,B+.32,z),(x,B+.93,z),.063,iron)
        if i>=3:
            for j in range(8):
                y = 9.42+j*2.8
                z = floor+.41
                mat = room_window("495459",3.07,y,z)
                m.quad((3.12,y-.77,z),(3.12,y+.77,z),
                       (3.12,y+.77,z+2.45),(3.12,y-.77,z+2.45),mat)
                if m.detail:
                    box(3.14,y,z-.14,.23,1.79,.16,stone)
                    m.wire((3.16,y-.78,z+1.16),(3.16,y+.78,z+1.16),.044,iron)

    # Survey lift overrun, central roof lantern and terraces.
    box(3.115,.95,33.53,5.91,2.94,5.77,brickwork,top="e0d6c5")
    for x,y,w,d in [(.24,-24.89,11.7,.28),(-.71,30.65,7.5,.28),
                    (-5.47,-11.14,.25,27.75),(5.96,-8.61,.25,32.8),
                    (2.91,19.32,.25,22.94)]:
        box(x,y,33.53,w,d,1.02,stone)
    # Keep the coping just inside the fitted wall, including both returns.
    coping = [(-4.465,30.51), (-4.465,30.115), (-3.8925,30.115),
              *((x+.02,y) for x,y in party[1:3]),
              (-3.89,3.947), (-4.465,3.947), (-4.465,2.815),
              (-4.215,2.815), (-4.215,3.697), (-3.64,3.697),
              *((x+.27,y) for x,y in reversed(party[1:3])),
              (-3.6425,30.365), (-4.215,30.365), (-4.215,30.51)]
    m.prism(coping, 33.53, 34.55, stone)
    box(-.24,-5.89,33.53,9.96,9.42,2.07,"d4cabc",top="e7dcc9")
    box(-.24,-5.89,35.6,2.06,6,.25,metal("766f64"),top=glass("889696"))
    box(-.45,16.7,33.53,6.21,22.6,.23,"9e8c7c")
    box(-1.64,18.5,33.76,2.43,12,.32,stone,top=glass("68878a"))
    for y in (-15,-19.8,7.7,27.8):
        z = 33.76 if y>0 else 33.53
        box(1.43,y,z,1.87,2.42,.83,metal("858584"))
        if m.detail:
            for j in range(6):
                box(1.43,y-.8+j*.32,z+.83,1.62,.14,.08,iron)
    if m.detail:
        for j in range(7):
            box(-.24,-8.82+j*.975,35.85,2.1,.066,.09,sash)
