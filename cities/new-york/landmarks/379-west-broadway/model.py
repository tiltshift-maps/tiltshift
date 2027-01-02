"""Through loft. Local -Y faces West Broadway and +X follows the street south."""
from art import brick, glass, metal, circle, rectangle, room_window

PLACE = dict(name="379–381 West Broadway", group="building",
             at=[-74.002179, 40.72356663], angle=-122.664094,
             replace=[[0, 0, 3, 3]], view=[0, -28, 11, 19.65, 45, 115], frame=320)

IRON = metal("292f36")
SLATE = metal("495553")
PEARL = "eee8db"
ZINC = metal("939b97")
DECK = "cdc9be"
D = 30.064


def elevation(m, sign):
    # Facade coordinates run left to right from either sidewalk.
    def trim(x, z, width, height, depth, paint, out=0):
        assert min(width, height, depth) > 0
        m.box(sign*x, -sign*(D+out+depth/2), z, width, depth, height, paint)

    def pane(x, z, w, h, tint, out=.043):
        assert min(w, h) > 0
        a, b = sign*(x-w/2), sign*(x+w/2)
        y = -sign*(D+out)
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), tint)

    base = IRON if sign == 1 else PEARL
    frame = SLATE if sign == 1 else metal("42655f")
    trim(0, 0, 16.85, 6, .023, base)
    for z, h, depth in [(4.94,.18,.38),(5.12,.62,.25),(5.74,.26,.51)]:
        trim(0,z,16.84,h,depth,base)

    for i in range(7):
        x = (i-3)*2.73
        trim(x,0,.34,4.94,.32,base)
        trim(x,0,.46,.71,.39,base)
        trim(x,4.62,.48,.32,.42,base)
        if m.detail:
            trim(x,4.49,.41,.13,.37,base)
            trim(x,.71,.42,.12,.36,base)
            for dx in (-.128,.128):
                trim(x+dx,.85,.047,3.6,.365,base)
            for dz in (2.08,2.33):
                m.box(sign*x,-sign*(D+.327),dz,.154,.154,.154,base,.785)
        if i == 6:
            continue
        x += 1.365
        door = i in ((1,5) if sign == 1 else (0,4))
        floor = .65 if door else .94
        pane(x,floor,2.36,4.91-floor,room_window("586d76",sign*x,-sign*D,floor))
        trim(x,3.57,2.39,.16,.16,base)
        trim(x,3.73,.094,1.21,.155,base)
        if door:
            trim(x,.65,.09,2.92,.145,base)
            for k in range(4):
                trim(x,k*.16,2.36,.16,1.48-.29*k,IRON)
            if m.detail:
                for dx in (-.14,.14):
                    trim(x+dx,1.51,.041,.58,.21,ZINC)
                for dx in (-1.11,1.11):
                    for d,z in [(1.36,.16),(.43,.64)]:
                        trim(x+dx,z,.055,.85,.055,IRON,d-.027)
                    m.beam((sign*(x+dx),-sign*(D+1.36),1.01),
                           (sign*(x+dx),-sign*(D+.43),1.49),.044,IRON)
        else:
            trim(x,.74,2.39,.20,.234,base)
            if m.detail:
                trim(x,1,.061,2.57,.126,base)

    levels = [(6.16,3.75),(11.16,3.31),(15.81,2.96),(20.01,2.54)]
    for row,(z,h) in enumerate(levels):
        for i in range(6):
            x = (i-2.5)*2.698
            tint = ("627984","798e93","526973","879497")[(row*3+i*i+i//2)%4]
            pane(x,z,1.72,h,room_window(tint,sign*x,-sign*D,z))
            if m.detail:
                trim(x,z-.16,1.98,.16,.22,frame)
                trim(x,z+h,2.02,.26,.21,frame)
                trim(x,z+h+.26,2.14,.095,.32,frame)
                trim(x,z+h-.09,1.82,.09,.139,frame)
                for dx in (-.873,.873):
                    trim(x+dx,z,.102,h-.09,.13,frame)
                    trim(x+dx,z-.29,.157,.13,.156,frame)
                trim(x,z,.052,h-.09,.089,frame)
                trim(x,z+h*.49,1.644,.079,.115,frame)
            else:
                pane(x,z-.16,1.98,.16,frame)
                pane(x,z+h,2.02,.26,frame)
                pane(x,z+h*.49,1.72,.085,frame,.076)

        # Stacked iron galleries with end returns, braces and ladder.
        trim(0,z,5.92,.106,1.14,IRON)
        trim(0,z+1.02,5.92,.058,.062,IRON,1.078)
        n = 24 if m.detail else 6
        for j in range(n+1):
            trim((j/n-.5)*5.86,z+.106,.041,.914,.041,IRON,1.083)
        for side in (-1,1):
            trim(side*2.93,z+1.02,.06,.058,1.078,IRON)
            if m.detail:
                for d in (.32,.68):
                    trim(side*2.93,z+.106,.04,.914,.04,IRON,d)
                for x in (side*2.51,side*.68):
                    m.beam((x,-sign*D,z-.71),(x,-sign*(D+1.03),z),.044,IRON,4)
        if row:
            low = levels[row-1][0]
            for dx in (-.31,.31):
                trim(-.67+dx,low,.064,z-low,.076,IRON,1.068)
            steps = 13 if m.detail else 6
            for k in range(1,steps):
                if m.detail:
                    trim(-.67,low+(z-low)*k/steps,.57,.046,.047,IRON,1.08)
                else:
                    pane(-.67,low+(z-low)*k/steps,.6,.053,IRON,1.10)

    for z,h,d in [(23.12,.16,.28),(23.28,1.23,.19),(24.51,.32,.77),(24.83,.70,.86)]:
        trim(0,z,16.86,h,d,SLATE)
    for i in range(7):
        x = (i-3)*2.704
        trim(x,23.28,.30,1.23,.48,SLATE)
        if m.detail:
            trim(x,24.15,.37,.36,.633,SLATE)
            trim(x,24.34,.433,.17,.719,SLATE)
            for dx in (-.086,.086):
                trim(x+dx,23.41,.052,.74,.53,IRON)
            if i < 6:
                for z in (23.5,24.03):
                    trim(x+1.352,z,2.38,.06,.24,SLATE)


def roof(m):
    # Registered south stair head and grouped services.
    m.box(5.53,-5.62,25.5,5.78,5.88,3.43,"aaa499",top=DECK)
    m.box(5.53,-5.62,28.93,5.81,5.94,.17,DECK)
    for x,y,w,d in [(-3.2,-6,7.5,5.61),(-3.6,2,6.5,3.7),(2,1,2.32,5)]:
        m.box(x,y,25.5,w,d,.26,IRON)
        for i in (-1,0,1):
            u = x+i*w*.305
            m.box(u,y,25.76,w*.26,d*.86,1.21,ZINC)
            if m.detail:
                for v in (y-d*.21,y+d*.21):
                    m.column(u,v,26.97,min(.66,w*.112),.09,IRON,10)
                    m.column(u,v,27.06,min(.21,w*.05),.08,ZINC,8)
    # Hipped skylight with ridge and two small flush roof lights.
    m.box(.28,10.1,25.5,5.28,7.96,.45,SLATE)
    m.prism(rectangle(.28,10.1,5.28,7.96),25.95,27.28,glass("52626a"),
            roof=rectangle(.28,10.1,.36,3.9),cap=ZINC)
    if m.detail:
        for side in (-1,1):
            for j in (-1,0,1):
                m.beam((.28+side*2.64,10.1+j*3.98,25.95),
                       (.28+side*.18,10.1+j*1.95,27.28),.063,ZINC,4)
    for x,y in [(4,-17),(-4,26)]:
        m.box(x,y,25.5,1.66,2.57,.32,ZINC,top=glass("60707a"))

    x,y = 5.84,3.96
    for a in (-1.02,1.02):
        for b in (-1.02,1.02):
            m.box(x+a,y+b,25.5,.25,.25,2.1,IRON)
    m.box(x,y,27.6,2.94,2.94,.25,IRON)
    n = 16 if m.detail else 10
    m.column(x,y,27.85,1.74,3.41,"99765b",n)
    m.cap(circle(x,y,1.74,n,0),27.85,IRON)
    m.column(x,y,31.26,1.84,.89,"715945",n,upper=.08)
    for z in (27.85,28.44,29.23,30.17,31.15) if m.detail else (27.85,31.15):
        m.column(x,y,z,1.78,.093,IRON,n,cap=False)


def build(m):
    ring = [(-8.4523,-D),(8.4393,-D),(8.4523,D),(-8.4394,D)]
    m.prism(ring,0,25.5,brick("ad5744"),cap=DECK)
    for sign in (1,-1):
        elevation(m,sign)
        m.box(sign*8.26,0,25.5,.34,60.12,.29,"99675a")
        m.box(0,sign*29.91,25.5,16.18,.28,.29,SLATE)
    roof(m)
