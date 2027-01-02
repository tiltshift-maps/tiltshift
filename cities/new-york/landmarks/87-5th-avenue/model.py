"""87–89 Fifth. Local +x runs downtown, +y into the lot."""
from art import brick, ashlar, metal, room_window, glass

PLACE = dict(name="87–89 Fifth Avenue", group="building", at=[-73.99215712, 40.7374537],
             angle=-118.9, replace=[[0, 0, 1.6, 2]], view=[-1.16, -14.7, 27, 19.66, 32, 98],
             frame=320, anchor=[-1.16, -10, 46])

L, R, F = -9.84, 7.513, -15.561
C = (L+R)/2
W = R-L
stone, ivory, buff = ashlar("d5bfa4"), "efd9b8", brick("c7a786")
iron, cap, shade = metal("373438"), metal("495355"), "776153"
bays = [C+i*3.32 for i in range(-2, 3)]
sills = [6.04, 10.78, 14.76, 18.56, 22.36, 26.16, 29.96, 33.91, 38.08, 41.64]


def build(m):
    # One recessed backing behind the Fifth Avenue stonework.
    ring = [(L,F+.31), (R,F+.31), (R,20.95), (-1.516,20.95),
            (-1.516,5.355), (L,5.355)]
    m.prism(ring, 0, 45.6, brick("a67b64"), cap="c4c0b6")
    front = m.wall((0,F), (1,F))

    def face(x,z,w,h,color,out=0):
        assert w > 0 and h > 0
        front.panel(x,z,w,h,color,out)

    def block(x,z,w,h,color,out=.14,back=.0):
        assert w > 0 and h > 0 and out+back > 0
        m.box(x,F+(back-out)/2,z,w,back+out,h,color)

    def course(z,h,out,color=ivory):
        block(C,z,W,h,color,out)

    def surround(z,top,openings,color):
        last = L
        for x,w in openings:
            left = x-w/2
            block((last+left)/2,z,left-last,top-z,color,0,.31)
            last = x+w/2
        block((last+R)/2,z,R-last,top-z,color,0,.31)

    def sash(x,z,w,h,i,j):
        tint = room_window(["405360","566570","455664"][(i+2*j)%3],x,F,z)
        face(x,z,w,h,iron,-.24)
        face(x,z+.11,w-.21,h-.22,tint,-.19)
        face(x,z,.115,h,iron,-.14)
        if m.detail:
            block(x,z+.5*h,w,.075,iron,-.09,.2)
            for edge in (-1,1):
                block(x+edge*(w/2-.05),z,.1,h,iron,-.07,.25)
            if (i*7+j*3)%13 == 2:
                block(x+.5,z+.06,.76,.36,"a99d8a",.15,.21)
                face(x+.5,z+.11,.63,.22,shade,.17)

    # Shop, north passage and south lobby.
    openings = [(C-6.64,2.2),(C,8.6),(C+6.64,2.2)]
    surround(0,5.46,openings,stone)
    for x,w in openings:
        face(x,0,w,5.46,iron,-.25)
    for sign in (-1,1):
        x = C+sign*6.64
        face(x,.15,1.83,3.9,glass("27363b"),-.2)
        block(x,3.36,2.18,.13,iron,-.08,.24)
        block(x,4.16,2.4,1.3,stone,0,.24)
        block(x,4.84,3.19,.25,ivory,.53)
        for side in (-1,1):
            a = x+side*1.23
            block(a,0,.26,4.18,stone,.19)
            block(a,4.1,.34,.74,ivory,.39)
            if m.detail:
                block(a,4.54,.42,.23,stone,.49)
                block(a,.82,.12,3.26,ivory,.23)
                block(x+side*.11,1.06,.045,.89,"ad9064",-.09,.22)
        if sign == 1:
            p = front.pt(x-1.6,5.09,.39), front.pt(x+1.6,5.09,.39), front.pt(x,5.79,.39)
            m.tri(*p,stone)
            for a in p[:2]:
                m.beam(a,p[2],.115,ivory,4)
            m.tri(front.pt(x-.97,5.19,.42),front.pt(x+.97,5.19,.42),front.pt(x,5.59,.42),shade)

    block(C,0,8.6,.46,iron,.14,.28)
    for i in range(4):
        x = C+(i-1.5)*2.11
        face(x,.47,1.97,3.65,room_window("506570",x,F,.47),-.11)
        if m.detail:
            block(x,3.43,2.05,.1,iron,.05,.17)
    block(C,4.17,8.6,1.29,iron,.15,.29)
    block(C,4.18,8.74,.16,cap,.8)
    m.quad(front.pt(C-4.37,4.34,.8),front.pt(C+4.37,4.34,.8),
           front.pt(C+4.1,4.81,.15),front.pt(C-4.1,4.81,.15),iron)
    block(C,5.21,8.7,.13,cap,.3)
    if m.detail:
        for i in range(1,4):
            block(C+(i-2)*2.11,.36,.12,3.81,iron,.09,.22)
        for x,w in [(L+.72,1.44),(C-4.92,1.21),(C+4.92,1.21),(R-.72,1.44)]:
            block(x,0,w,.69,shade,.09)
            block(x,.69,w,.13,ivory,.16)
            for k in range(6):
                face(x,1.03+k*.55,w,.035,shade,.025)

    block(C,5.46,W,.58,stone,0,.31)
    surround(6.04,9.16,[(bays[0],2.23),(C,9.18),(bays[-1],2.23)],stone)
    for j,x in enumerate(bays):
        if j in (0,4):
            sash(x,6.04,2.23,3.12,0,j)
        else:
            sash(C+(j-2)*3.06,6.04,3.06,3.12,0,j)
    for x in (C-1.53,C+1.53):
        block(x,6.04,.21,3.12,iron,.03,.24)
    block(C,9.16,W,1.62,stone,0,.31)
    if m.detail:
        for k in range(5):
            for x,w in ((L+.67,1.34),(C-5.05,.91),(C+5.05,.91),(R-.67,1.34)):
                face(x,6.36+k*.59,w,.038,shade,.025)
    course(9.58,.15,.19)
    course(9.98,.32,.48)
    course(10.3,.12,.55,stone)

    for i,z in enumerate(sills[1:],1):
        h = 2.49 if i < 7 else 2.35
        surround(z,z+h,[(x,2.31) for x in bays],buff)
        top = sills[i+1] if i < 9 else 45.6
        block(C,z+h,W,top-z-h,buff,0,.31)
        for j,x in enumerate(bays):
            sash(x,z,2.31,h,i,j)
            if m.detail or i>=7:
                block(x,z-.15,2.65,.15,ivory,.19)
            else:
                face(x,z-.15,2.65,.15,ivory,.05)
            if m.detail:
                for s in (-1,1):
                    block(x+s*1.235,z,.16,h,stone,.095)
                    if i>=8:
                        block(x+s*.89,z-.44,.25,.29,ivory,.15)
                if i!=7:
                    block(x,z+h,2.63,.16,ivory,.11)
            if i==7:
                # Shallow segmental transom, radial joints and dropped keys.
                tint = room_window(["405360","566570","455664"][(i+2*j)%3],x,F,z)
                for k in range(6):
                    def arch(n,d,out):
                        u = (n-3)/3
                        return front.pt(x+1.155*u,z+h+.36*(1-u*u)+d,out)
                    m.tri(front.pt(x,z+h,.04),arch(k+1,0,.04),arch(k,0,.04),tint)
                    m.quad(arch(k,0,.1),arch(k+1,0,.1),arch(k+1,.28,.1),
                           arch(k,.28,.1),stone if k%2 else ivory)
                block(x,z+h+.24,.32,.55,ivory,.19)
                block(x,z+h-.08,2.31,.08,iron,.07,.22)
        if i in (1,7) and m.detail:
            for k in range(5):
                for j in range(6):
                    face(C+(j-2.5)*3.32,z+.16+.51*k,.65,.13,ivory,.03)

    for z in (14.05,37.24):
        course(z,.23,.34)
        course(z+.23,.12,.41,stone)
    course(44.28,.18,.26,cap)
    course(44.46,.72,.22,iron)
    course(45.18,.22,.85,cap)
    course(45.4,.2,.98,iron)
    for k in range(19):
        block(C+(k-9)*.91,44.49,.24,.69,cap,.7,-.21)
    if m.detail:
        for k in range(53):
            block(C+(k-26)*.32,9.78,.16,.2,ivory,.3)
            block(C+(k-26)*.32,45.01,.15,.17,"657271",.41,-.21)

    # Two exposed walls of the court. The east end abuts the return of 85.
    for wall,n in [(m.wall((-1.516,20.95),(-1.516,5.355)),5),
                   (m.wall((-1.516,5.355),(L,5.355)),3)]:
        for i,z in enumerate(sills):
            for j in range(n):
                s = (j+.5)*wall.length/n
                paint = room_window("435359",*wall.pt(s,z))
                wall.panel(s,z,1.78,2.23,paint,.045)
                wall.panel(s,z,.12,2.23,shade,.082)
                if m.detail:
                    wall.panel(s,z+1.15,1.78,.08,iron,.11)
                    wall.box(s,z-.14,2,.2,.14,stone,.06)
    # Escape tower at the western end of the exposed return.
    for z in sills:
        m.box(-7.95,5.88,z-.34,2.9,1.14,.13,iron)
        for x in (-9.35,-7.95,-6.55):
            m.box(x,6.39,z-.21,.065,.065,.94,iron)
        m.box(-7.95,6.39,z+.73,2.87,.085,.07,iron)
        if m.detail:
            for x in (-9.35,-6.55):
                m.box(x,5.84,z+.73,.07,1.05,.07,iron)
            for k in range(1,10,2):
                m.box(-9.35+k*.28,6.39,z-.21,.04,.04,.94,iron)
    for a,b in zip(sills,sills[1:]):
        m.beam((-9.16,6.08,a-.21),(-6.74,6.08,b-.28),.1,iron,4)

    # Surveyed headhouse, low coping and estimated rooftop services.
    m.box(-7.42,-13.43,45.6,4.84,4.26,2.6,shade,top=cap)
    for a,b in zip(ring[1:],ring[2:]+ring[:1]):
        wall = m.wall(a,b)
        wall.box(wall.length/2,45.6,wall.length,.17,.35,"a09485",-.09)
    m.box(-6.85,-6.32,45.6,2.13,4.4,1.18,"988775",top="bcb4a8")
    for y in (-5.1,-1.6,10.9,15.93):
        m.box(3.1,y,45.6,2.6,1.63,.45,cap)
        m.box(3.1,y,46.05,2.32,1.37,.14,glass("697879"))
        if m.detail:
            for x in (2.5,3.1,3.7):
                m.box(x,y,46.19,.08,1.4,.07,"bfc1bb")
    for x,y in ((-5.3,1.5),(5.1,-3.3)):
        m.column(x,y,45.6,1.28,1.34,iron,12,cap=False)
        m.column(x,y,46.94,1.28,.21,cap,12)
        m.column(x,y,47.15,1.24,2.66,"96765d",12)
        if m.detail:
            for z in (47.38,48.4,49.46):
                m.column(x,y,z,1.27,.065,iron,12)
        m.column(x,y,49.81,1.24,.65,"c5b399",12,upper=.09)
