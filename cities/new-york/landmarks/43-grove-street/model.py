"""Samuel Whittemore House. Local X runs along Grove toward Bleecker."""
from math import pi, cos, sin
from art import brick, ashlar, glass, metal, room_window

PLACE = dict(name="Samuel Whittemore House · 43–45 Grove Street",
             at=[-74.00432268, 40.73300518], angle=23.79, group="building",
             view=[0, -7, 9, 20.15, 52, -37], detail=50, replace=[[0, 0, 1, 1]])

F = -10.049
red = brick("b5634b")
stone = ashlar("a9806c")
ivory = "eee0c4"
shadow = "b9a58e"
iron = metal("543b34")
black = metal("343235")
wood = "703e2d"
roof = "bfbcb3"


def build(m):
    fine = m.detail

    # Centimetre returns at the two unplanned tile faces.
    main = [(-7.077,F),(7.065,F),(7.069,-6.54),(7.075,-6.54),
            (7.076,7.154),(-7.076,7.154)]
    wing = [(-2.338,7.154),(2.347,7.154),(2.348,13.84),
            (2.329,13.84),(2.329,14.199),(-2.337,14.199)]
    m.prism(main, 0, 1.86, stone, False)
    m.prism(main, 1.86, 17.83, red, roof)
    m.prism(wing, 0, 17, brick("9f5946"), roof)

    # Front solids are specified by their outer face and depth back to the wall.
    def face(x,z,w,h,out,d,c):
        assert min(w,h,d) > 0
        m.box(x,F-out+d/2,z,w,d,h,c)

    def line(x,o,z,u,p,t,r=.022,c=iron):
        m.wire((x,F-o,z),(u,F-p,t),r,c)

    def sash(x,z,w,h,out,split=False):
        assert w > .2 and h > .22
        face(x,z,w,h,out,.065,shadow)
        face(x,z+.08,w-.14,h-.16,out+.035,.045,room_window("46555e",x,F-out-.035,z))
        if fine:
            for s in (-1,1):
                face(x+s*(w/2-.053),z,.074,h,out+.055,.07,ivory)
                if split:
                    face(x+s*.65,z+.04,.09,h-.08,out+.07,.06,ivory)
            face(x,z+h*.49,w-.18,.06,out+.06,.04,ivory)
            for s in (-1,1):
                line(x+s*.22,out+.05,z+.07,x+s*.22,out+.05,z+h-.07,.014,ivory)
            for a in (.245,.745):
                line(x-w/2+.07,out+.05,z+h*a,x+w/2-.07,out+.05,z+h*a,.015,ivory)

    # Taller piano nobile and progressively shorter upper sash.
    for level,(z,h) in enumerate(((6.92,2.95),(10.93,2.32),(14.39,1.94))):
        for x in (-5.39,-2.82,0,2.82,5.39):
            w = 2.12 if x == 0 else 1.35
            sash(x,z,w,h,.063,x==0)
            face(x,z-.12,w+.16,.12,.17,.18,stone)
            face(x,z+h,w+.28,.22,.14,.15,stone)
            if fine:
                for side in (-1,1):
                    face(x+side*(w/2-.04),z+h+.024,.26,.17,.175,.045,shadow)
                face(x,z+h+.05,w-.45,.12,.165,.03,"bd9982")

    # Raised parlor surrounds with blind centre panels, paired lights and gables.
    for s in (-1,1):
        a = 4.14*s
        face(a,.06,4.89,1.56,.14,.16,wood)
        for b in (-1.45,0,1.45):
            face(a+b,.14,1.19,1.32,.18,.06,glass("394648"))
            if fine:
                face(a+b,.16,.06,1.28,.21,.04,wood)
                face(a+b,1.19,1.17,.07,.21,.04,wood)
        face(a,1.62,5.01,.24,.35,.36,stone)
        face(a,1.86,4.76,3.85,.18,.19,"d5c6ac")
        face(a,2.12,1.47,3.37,.24,.07,shadow)
        face(a,2.2,1.32,3.21,.27,.04,ivory)
        for t in (-1,1):
            sash(a+t*1.52,2.46,1.13,2.99,.235)
            face(a+t*1.52,2.33,1.25,.13,.34,.17,ivory)
            for dx in (.842,2.23):
                x = a+t*dx
                face(x,1.9,.21,3.75,.36,.2,ivory)
                if fine:
                    for z,h in ((1.9,.23),(2.94,.14),(5.39,.26)):
                        face(x,z,.3,h,.418,.18,shadow)
                    for k in (-.055,0,.055):
                        line(x+k,.37,3.12,x+k,.37,5.36,.013,shadow)
        face(a,5.71,4.89,.45,.32,.33,"dac9af")
        face(a,6.16,5.08,.14,.52,.53,ivory)
        for depth,c in ((.38,shadow),(.53,ivory)):
            m.tri((a-1.57,F-depth,6.3),(a+1.57,F-depth,6.3),(a,F-depth,6.76),c)
        for t in (-1,1):
            m.quad((a,F-.53,6.76),(a+1.57*t,F-.53,6.3),
                   (a+1.57*t,F-.38,6.3),(a,F-.38,6.76),ivory)
            if fine:
                line(a,.55,6.68,a+t*1.05,.55,6.36,.026,shadow)
        if fine:
            for j in range(-5,6):
                face(a+j*.228,6.04,.106,.12,.45,.16,ivory)

    # Fanlight, concentric arch mouldings and paired walnut doors.
    face(0,1.86,2.13,2.79,.11,.12,wood)
    for s in (-1,1):
        face(s*.49,2.66,.76,1.75,.16,.06,glass("352f30"))
        face(s*1.16,1.86,.21,2.79,.22,.23,stone)
        if fine:
            face(s*.49,2.04,.69,.45,.18,.09,"8c5037")
            face(s*.11,2.55,.045,.39,.21,.11,"d5a35d")
            face(s*1.16,4.52,.31,.13,.31,.24,shadow)
    def arc(r,i,d):
        return (r*cos(i*pi/16),F-d,4.65+r*sin(i*pi/16))
    for i in range(16):
        m.tri((0,F-.12,4.65),arc(1.07,i,.12),arc(1.07,i+1,.12),glass("45383a"))
        for r,d,c in ((1.06,.18,wood),(1.16,.21,stone),(1.25,.19,shadow)):
            m.quad(arc(r-.09,i,d),arc(r+.017,i,d),arc(r+.017,i+1,d),arc(r-.09,i+1,d),c)
        if fine and i%4==0:
            m.wire((0,F-.15,4.65),arc(1,i,.15),.031,wood)
    face(0,5.63,.25,.44,.3,.31,stone)
    face(0,4.58,2.1,.09,.185,.09,wood)

    face(0,0,3.18,1.86,1.13,1.14,stone)
    for j in range(9):
        face(0,0,2.76,1.674-.186*j,1.42+j*.29,.29,"bea18b")
    for s in (-1,1):
        x = s*1.44
        # Stone cheeks rise to meet the balusters along the stair run.
        for j in range(9):
            face(x,0,.19,1.9-.186*j,1.42+j*.29,.29,stone)
        line(x,1.1,1.92,x,3.59,.25,.085,"b99a85")
        face(x,0,.35,1.03,3.75,.43,stone)
        face(x,.99,.44,.12,3.8,.53,shadow)
        for o,z,p,t in ((.16,2.85,1.1,2.85),(1.1,2.85,3.59,1.07)):
            line(x,o,z,x,p,t,.05,black)
            n = 12 if fine else 4
            for j in range(n+1):
                y = o+(p-o)*j/n
                h = z+(t-z)*j/n
                line(x,y,h,x,y,h-1.18,.023,black)
        m.column(x,F-3.59,1.1,.065,1.21,black,8)
        m.column(x,F-3.59,2.31,.095,.37,"efd4a3",6,.17)
        m.column(x,F-3.59,2.68,.2,.17,black,6,.038)

    # Rusted fire escape, grated walks, ladder and two stair flights.
    decks = (6.72,10.73,14.19)
    for i,z in enumerate(decks):
        face(1.45,z,5.36,.104,1.22,1.23,iron)
        line(-1.23,1.2,z+1.08,4.13,1.2,z+1.08,.033)
        for x in (-1.23,4.13):
            line(x,0,z+1.08,x,1.2,z+1.08,.03)
        n = 30 if fine else 8
        for j in range(n+1):
            x = -1.23+5.36*j/n
            line(x,1.2,z+.06,x,1.2,z+1.08)
            if j%(5 if fine else 2)==0:
                line(x,0,z-.63,x,1.17,z,.036)
        if i:
            start = decks[i-1]+.1
            for o in (.34,1.06):
                line(1.4,o,start,3.64,o,z,.064)
            for j in range(13):
                face(1.4+j*.18,start+(z-start)*j/13,.205,.062,1.09,.79,iron)
    for x in (-.46,.15):
        line(x,1.25,4.73,x,1.25,11.78,.037)
    for j in range(22):
        line(-.46,1.25,4.89+j*.32,.15,1.25,4.89+j*.32,.024)

    for z,h,d,c in ((16.85,.14,.23,ivory),(16.99,.52,.19,"d6c7b2"),
                    (17.51,.14,.55,shadow),(17.65,.18,.68,ivory)):
        face(0,z,14.12,h,d,d+.02,c)
    for j in range(7):
        face((j-3)*2.28,16.91,.26,.59,.49,.37,ivory)
    if fine:
        for j in range(-35,36):
            face(j*.196,17.34,.085,.17,.32,.14,ivory)

    # Two exposed rear shoulders and narrow garden wing.
    for z in (2.62,7.12,11.06,14.36):
        for x in (-5.85,-3.65,-1.12,1.12,3.65,5.85):
            y = 14.199 if abs(x)<2 else 7.154
            m.box(x,y+.028,z,1.14,.07,1.78,room_window("48535b",x,y,z))
            if fine:
                m.box(x,y+.07,z-.105,1.32,.19,.105,stone)
                m.box(x,y+.072,z+.86,1.15,.045,.065,shadow)
        for s in (-1,1):
            for y in (9.15,12.12):
                m.box(s*2.37,y,z,.086,1.05,1.78,room_window("48535b",s*2.37,y,z))
                if fine:
                    m.box(s*2.405,y,z-.1,.175,1.22,.1,stone)

    for s in (-1,1):
        m.box(s*6.89,-1.45,17.83,.29,17.18,.27,stone)
        m.box(s*2.2,10.67,17,.21,7.03,.19,stone)
        m.box(s*4.54,7,17.83,4.37,.25,.27,stone)
        m.box(s*6.3,-.45,17.83,.78,1.6,1.21,red)
        m.box(s*6.3,-.45,19.04,.91,1.73,.16,shadow)
    m.box(0,14.05,17,4.13,.24,.19,stone)
    m.box(0,-9.87,17.83,13.46,.32,.27,stone)
    m.box(.35,-1.7,17.83,1.88,3.85,.44,metal("686461"))
    m.box(.35,-1.7,18.27,1.54,3.52,.14,glass("536473"))
    if fine:
        for j in range(5):
            m.box(.35,-3.28+j*.79,18.41,1.68,.066,.055,shadow)
        for x in (-4,3.6):
            m.column(x,3.8,17.83,.19,.5,"7c7570",8)
            m.column(x,3.8,18.33,.26,.1,shadow,8)
