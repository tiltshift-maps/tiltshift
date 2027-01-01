"""The southern half of a paired iron front on Greene Street."""
from art import brick, glass, metal, room_window

F = -12.667402
R = 12.66706
PLAN = [(-3.87268,F), (3.86826,F), (3.87021,-3.43393),
        (3.87374,R), (-3.86720,R), (-3.87075,-3.69142)]
PLACE = dict(name="65 Greene Street", group="building",
             at=[-74.0011404,40.72323432], angle=57.253504,
             replace=[[0,0,2,2]],
             buildingCut=[[(3.11,F+.002),(3.868,F+.002),
                           (3.873,R-.002),(3.11,R-.002)]],
             view=[0,-12.6,14,20.48,39,-92], frame=320)

ivory = "eee7d7"
cream = "d5cbb8"
edge = "fff7e7"
shade = "978b7c"
iron = metal("bcb7aa")
slate = "433f40"
roof = 22.64664


def build(m):
    b = m.box
    fine = m.detail
    m.prism(PLAN,0,roof,brick("9e7261"),cap="a39c91")

    def face(x,z,w,h,paint,out=.04,y=F):
        sign = -1 if y == F else 1
        a,c = x+sign*w/2,x-sign*w/2
        y += sign*out
        m.quad((a,y,z),(c,y,z),(c,y,z+h),(a,y,z+h),paint)

    def trim(x,z,w,h,d,paint=ivory):
        b(x,F-d/2,z,w,d,h,paint)

    # Far left freight panel, center shop door, right display and grille.
    face(0,0,7.73,roof,cream,.015)
    for i in range(3):
        b(-.94,F-.86,.15*i,5.82,2.08-.29*i,.15,slate)
    b(2.89,F-.56,0,1.93,1.12,.47,slate)
    bays = (-2.24,.20,2.64)
    trim(-2.24,.45,1.97,4.46,.08,ivory)
    face(-2.24,.51,1.72,3.31,"b4a998",.10)
    for x,z in ((.20,.48),(2.64,1.17)):
        face(x,z,1.98,4.91-z,glass("354348"),.085)
        trim(x,3.87,2,.115,.15)
        for side in (-.94,.94):
            trim(x+side,z,.09,4.91-z,.16)
    trim(.20,.49,.08,3.38,.14)
    face(2.64,.48,1.93,.65,slate,.11)
    if fine:
        for i in range(13):
            trim(1.77+.145*i,.49,.035,.62,.14,iron)
        for z in (.62,.97,1.12):
            trim(2.64,z,1.86,.04,.16,iron)
        for x in (.05,.35):
            trim(x,1.48,.04,.67,.22,iron)
        for z in (1,2.55,3.8):
            trim(-2.24,z,1.76,.055,.13,cream)

    # Decreasing loft heights, shallow rounded shoulders and turned shafts.
    floors = [5.96,10.62,14.95,19.01,22.65]
    for j,(lo,hi) in enumerate(zip([.45]+floors,floors)):
        head = hi-(1.01 if j==0 else .83)
        if j:
            for k,x in enumerate(bays):
                h = head-lo-.17
                face(x,lo,2.14,h+.12,shade,.058)
                pane = room_window(("536777","384b59","647785")[(j+k*2)%3],x,F,lo)
                face(x,lo+.09,1.87,h-.09,pane,.079)
                trim(x,lo+h*.51,1.96,.092,.132)
                if fine:
                    trim(x,lo,.054,h,.118)
                    for s in (-1,1):
                        trim(x+s*.975,lo,.087,h,.16,ivory)
                        for i,t in enumerate((.06,.16,.30)):
                            trim(x+s*(1.09-t/2),head-.33+i*.105,t,.11,.35,ivory)
                    trim(x,head-.16,2.02,.12,.16,edge)
        for x in (-3.46,-1.02,1.42,3.72):
            r = .195 if j else .23
            if x>3: r=.135
            height = head-lo
            y = F-.21
            if fine:
                m.lathe(x,y,[(r,lo),(r,lo+.15),(.82*r,lo+.23),
                             (.78*r,head-.34),(r,head-.32),(.84*r,head-.25),
                             (r,head-.10)],ivory,8)
                b(x,y,head-.11,r*2.16,.5,.115,edge)
                b(x,y,lo,2.1*r,.48,.11,cream)
            else:
                m.column(x,y,lo,r*.86,height,ivory,6)
        trim(.16,head,7.38,hi-head-.08,.37,ivory)
        trim(.16,hi-.25,7.39,.16,.49,cream)
        trim(.16,hi-.095,7.39,.12,.59,edge)
        trim(-3.605,lo,.51,hi-lo-.02,.48,cream)
        if fine:
            count = round((hi-lo)/.47)
            for i in range(count):
                dz = (hi-lo)/count
                trim(-3.605,lo+i*dz,.50,dz-.045,.55,ivory)
            trim(-3.605,hi-.47,.52,.44,.73,edge)
            trim(-3.605,hi-.64,.37,.17,.64,cream)
            if j in (0,4):
                for i in range(18):
                    trim(-3.12+i*.39,hi-.41,.155,.21,.54,cream)
    trim(0,22.64,7.72,.16,.74,ivory)
    trim(0,22.8,7.72,.12,.85,edge)

    # Independent iron escape over the two northern bays. Open landings.
    def rail(a,c,r=.026):
        m.beam(a,c,r,iron,4)
    y = F-1.48
    for j,z in enumerate(floors[:-1]):
        for t in (y,y+1):
            b(1.26,t,z,4.78,.09,.105,iron)
            rail((-1.13,t,z+1.1),(3.65,t,z+1.1),.039)
        for x in (-1.13,3.65):
            rail((x,y,z+1.1),(x,y+1,z+1.1))
            rail((x,y,z),(x,F-.35,z-.58),.046)
        n = 26 if fine else 5
        for i in range(n+1):
            x = -1.13+4.78*i/n
            b(x,y,z+.08,.036,.044,1.02,iron)
            if fine:
                b(x,y+.5,z,.048,1,.07,iron)
        if fine:
            for x in (-1.13,3.65):
                for i in range(1,6):
                    b(x,y+i/6,z,.04,.04,1.1,iron)
            rail((-1.13,y,z+.34),(3.65,y,z+.34))
        rise = floors[j+1]-z
        for t in (y+.09,y+.74):
            rail((-.12,t,z+.1),(2.51,t,z+rise+.1),.076)
            rail((-.12,t,z+.85),(2.51,t,z+rise+.85),.035)
        if fine:
            for i in range(15):
                b(-.12+2.63*i/15,y+.415,z+.1+rise*i/15,.204,.65,.046,iron)
    if fine:
        for x in (-1.11,-.59):
            b(x,y-.09,4.32,.05,.055,2.62,iron)
        for i in range(9):
            b(-.85,y-.09,4.37+i*.30,.52,.047,.04,iron)

    # Courtyard wall and membrane roof. Keep all coping inside party lines.
    for z in floors[:-1]:
        for x in (-2.3,0,2.3):
            face(x,z+.21,1.45,2.47,room_window("475660",x,R,z+.21),y=R)
            b(x,R+.045,z+.09,1.64,.19,.12,cream)
            if fine:
                b(x,R+.064,z+1.44,1.47,.09,.08,slate)
                b(x,R+.04,z+2.68,1.63,.13,.19,"754e42")
    for x in (-3.75,3.75):
        b(x,0,roof,.21,25.31,.31,"80736a",top=cream)
    b(0,R-.12,roof,7.28,.22,.29,cream)
    b(0,F+.095,roof,7.28,.19,.27,cream)
    b(-1.96,-5.8,roof,2.97,4.06,1.87,brick("987866"))
    b(-1.96,-5.8,roof+1.87,3.13,4.22,.16,"ded7c7")
    b(-1.14,-10.29,roof,2.23,2.08,.42,slate)
    b(-1.14,-10.29,roof+.42,2.38,2.23,.1,cream,top="54585b")
    for x,y in ((1.45,-8.9),(1.48,-7.24),(-2.51,2.6),(-2.51,4.27)):
        b(x,y,roof,1.03,1.19,.64,"c0b9ad")
        m.column(x,y,roof+.64,.41,.09,slate,8)
        if fine:
            m.column(x,y,roof+.73,.13,.04,iron,6)
            for i in range(3):
                b(x,y-.61,roof+.13+.13*i,.81,.048,.055,shade)
    if fine:
        for y in (6.2,7.5,8.8):
            m.column(2.88,y,roof,.108,.82,iron,8)
            m.column(2.88,y,roof+.82,.17,.09,slate,8)
