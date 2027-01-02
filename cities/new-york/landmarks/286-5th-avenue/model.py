"""286 Fifth Avenue. Local x runs uptown, y goes into the block."""
from art import ashlar, brick, glass, metal, room_window

S, N, COURT = -4.3775, 5.7195, 3.2705
F, B, J = -17.912, 20.505, -3.135
PLAN = [(S,F), (N,F), (N,J), (COURT,J), (COURT,B), (S,B)]
PLACE = dict(name="286 Fifth Avenue", group="building",
             at=[-73.98659259, 40.74627299], angle=61.300276,
             replace=[[0,0,2,2]],
             buildingCut=[[(-4.376,19.94),(3.269,19.94),
                           (3.269,20.504),(-4.376,20.504)]],
             frame=320, view=[.55,-10,29,19.12,33,-78])

stone = ashlar("d6cabb")
high = "eadfcd"
shade = "ac9d8e"
iron = metal("464548")
zinc = metal("807c75")
roof = "706d6b"
center = .671


def avenue(m):
    front = m.wall((0,F),(1,F))

    def slab(x,z,w,h,paint,d):
        front.box(x,z,w,d+.04,h,paint,(d-.04)/2)

    def band(z,h,d,paint,span=10.06):
        slab(center,z,span,h,paint,d)

    def sash(x,z,w,h,outer=.105):
        front.panel(x,z-.09,w+.18,h+.18,iron,outer-.045)
        front.panel(x,z,w,h,room_window("647985",x,F,z),outer)
        front.panel(x+.012,z+h*.56,w+.04,.105,iron,outer+.035)
        if m.detail:
            front.panel(x,z,.075,h,iron,outer+.055)
            slab(x,z-.18,w+.31,.13,high,outer+.13)

    # Bronze shop surround and separate uptown lobby.
    band(.04,5.13,.075,iron)
    for x,w in [(-3.58,1.03),(-1.92,2.11),(.34,2.11),(2.05,1.02),(4.33,1.52)]:
        front.panel(x,.25,w,3.64,glass("52636a"),.135)
        front.panel(x,3.14,w,.135,iron,.18)
        if m.detail:
            front.panel(x,.22,w,.22,zinc,.177)
            if x in (-3.58,2.05,4.33):
                front.panel(x+.31,1.14,.065,.94,high,.204)
    slab(3.01,.02,.71,5.3,stone,.31)
    slab(4.33,3.98,1.91,.68,zinc,.47)
    band(5.13,1.96,.2,stone)
    if m.detail:
        for i in range(8):
            front.panel(center+(i-3.5)*1.22,5.28,1.17,1.63,high,.236)
    # Shallow three-centred head under the heavy modillion shelf.
    band(7.09,3.61,.058,stone)
    for i in range(14):
        a,b = (i-7)*.63,(i-6)*.63
        def head(s):
            return 10.27-.88*(s/4.41)**2
        for lo,hi,paint,out in [(0,.27,shade,.22),(.27,.4,high,.25)]:
            m.quad(front.pt(center+a,head(a)+lo,out),
                   front.pt(center+b,head(b)+lo,out),
                   front.pt(center+b,head(b)+hi,out),
                   front.pt(center+a,head(a)+hi,out),paint)
    for x in (-2.27,center,3.612):
        sash(x,7.25,2.42,2.15,.156)
    for x in (S+.29,N-.29):
        slab(x,4.94,.56,10.24,stone,.35)
        if m.detail:
            for i in range(14):
                slab(x,7.25+i*.52,.63,.4,high,.41)
    band(10.67,.44,.62,shade)
    band(11.11,.19,.69,high)
    if m.detail:
        for i in range(13):
            slab(center+(i-6)*.72,10.39,.27,.28,stone,.54)

    bays = (center-2.93,center,center+2.93)
    for x in bays:
        sash(x,11.62,2.24,2.86)
    band(14.8,.32,.39,high)
    band(15.12,.26,.28,shade)
    slab(center,15.38,2.95,.25,high,.55)
    # Six deeply divided loft floors, two upper floors and an attic.
    for i in range(9):
        z = 15.95+i*3.88
        for x in bays:
            sash(x,z,1.98 if i<8 else 1.9,2.63 if i<8 else 2.23)
            if i in (0,6):
                slab(x,z-.43,2.32,.25,zinc,.39)
                if m.detail:
                    for j in range(-4,5):
                        front.panel(x+j*.235,z-.18,.045,.59,iron,.405)
                    front.panel(x,z+.38,2.19,.07,iron,.41)
            if i<5 or i==6:
                slab(x,z+2.83,2.19,.66,shade,.14)
                if m.detail:
                    for j in (-1,0,1):
                        front.panel(x+j*.69,z+2.93,.59,.45,stone,.188)
                        front.panel(x+j*.69,z+3,.4,.3,shade,.222)
    for x,w in [(S+.42,.81),(center-1.465,.59),(center+1.465,.59),(N-.42,.81)]:
        for z,h in [(15.38,22.92),(39.11,6.87)]:
            slab(x,z,w,h,stone,.33)
            slab(x,z+h-.5,w+.22,.5,high,.46)
            if m.detail:
                for sign in (-1,1):
                    front.panel(x+sign*w*.32,z+.08,.07,h-.61,high,.38)
                for j in (-1,0,1):
                    slab(x+j*.18,z+h-.43,.113,.32,shade,.51)
    for z in (38.3,45.98,50.16):
        band(z,.43,.39,shade)
        band(z+.43,.24,.66,high)
        band(z+.67,.14,.51,stone)
        if m.detail:
            for i in range(19):
                slab(center+(i-9)*.5,z+.11,.21,.32,stone,.52)
    band(50.97,.81,.21,stone)
    band(51.78,.22,.37,high,9.91)


def returns(m):
    # Party walls stay solid below the neighboring roofs.
    for a,b,first,stations in [
        ((N,F),(N,J),6,[1.6,5.4,7.8,10.25]),
        ((COURT,J),(COURT,B),2,[2,4.5,7,10.7,13.2,15.7,20,22]),
        ((COURT,B),(S,B),5,[1.29,3.82,6.35]),
        ((S,B),(S,F),9,[1.5,4.1,9.3,11.9,19.4,27,29.5,34.7])]:
        wall = m.wall(a,b)
        for i in range(first,12):
            z = 16.04+(i-3)*3.88
            for j,s in enumerate(stations):
                width = 1.42 if a==(COURT,B) else 1.1
                h = 2.12 if i==11 else 2.36
                wall.panel(s,z-.1,width+.19,h+.2,iron,.044)
                wall.panel(s,z,width,h,room_window("63737a",*wall.pt(s,z)),.088)
                if m.detail:
                    wall.panel(s,z+h*.55,width,.1,iron,.131)
                    wall.box(s,z-.2,width+.33,.24,.135,shade,.08)
                    if (j+3*i)%11==1:
                        wall.box(s,z+.02,.83,.49,.41,zinc,.22)
                        wall.panel(s,z+.1,.66,.2,iron,.49)


def rooftop(m):
    for a,b in [((N,F),(N,-12.85)),((COURT,J),(COURT,B)),((COURT,B),(S,B)),((S,B),(S,2.21)),((S,-9.9),(S,F))]:
        wall = m.wall(a,b)
        wall.box(wall.length/2,50.6,wall.length,.21,.67,shade,-.105)
    # Registered roof survey. The outside faces continue the party walls.
    south = [(S,-9.9),(-1.72,-9.9),(-1.68,-3.64),(.53,-3.64),(.53,2.21),(S,2.21)]
    north = [(-.58,-12.81),(N,-12.85),(N,J),(1.69,J),(1.69,-4.59),(-.58,-4.61)]
    for ring,h in [(south,54.6),(north,54.3)]:
        m.prism(ring,50.6,h,brick("b6a99b"),cap=roof)
        for a,b in zip(ring,ring[1:]+ring[:1]):
            wall = m.wall(a,b)
            wall.box(wall.length/2,h,wall.length,.17,.15,high,-.085)
    for x in (.87,3.54):
        for y in (-10.6,-7.45):
            m.box(x,y,54.3,1.59,2.41,.81,zinc,top="c5c4bb")
            if m.detail:
                for dy in (-.52,.52):
                    m.column(x,y+dy,55.11,.43,.08,iron,10)
                    m.column(x,y+dy,55.19,.13,.06,zinc,8)
    m.box(3.64,-4.75,54.3,2.31,2.09,1.23,shade,top=high)
    # Timber cistern on a closed curb, with continuous bearing and metal hoops.
    x,y = -1.93,-.71
    m.box(x,y,54.6,3.85,3.85,.72,iron)
    m.column(x,y,55.32,1.89,3.92,"98745a",16)
    for z in ([55.32,56,56.69,57.38,58.07,58.76,59.16] if m.detail else [55.32,59.16]):
        m.column(x,y,z,1.93,.075,iron,16,cap=False)
    m.column(x,y,59.24,2,.78,"775c4d",16,upper=.13)
    if m.detail:
        for y in (4.4,11.7,17.5):
            m.box(-.45,y,50.6,1.11,1.51,.28,zinc,top=iron)
            m.box(-.45,y,50.88,.91,1.31,.15,glass("819196"))


def build(m):
    m.prism(PLAN,0,50.6,brick("bcafa2"),cap=roof)
    avenue(m)
    returns(m)
    rooftop(m)
