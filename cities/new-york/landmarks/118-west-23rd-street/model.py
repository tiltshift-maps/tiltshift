"""The Milan, looking across 23rd Street. Local north is the street side."""
from art import brick, glass, metal, room_window

PLACE = dict(name="The Milan", at=[-73.99372585, 40.74298565],
             angle=-28.981485, group="building", replace=[[0, 0, 3, 3]],
             view=[0, 8, 23, 18.95, 53, -124])

W = 11.4645
stone = brick("c4a899")
edge = "e0cabb"
shadow = brick("92786c")
sash = metal("34343c")
rail = metal("787575")
deck = "9c938c"


def build(m):
    def block(x, back, front, z, width, height, paint, **kw):
        assert front > back and width > 0 and height > 0
        m.box(x, (back+front)/2, z, width, front-back, height, paint, **kw)

    def face(x, y, z, w, h, paint, reverse=False):
        assert w > 0 and h > 0
        a, b = x+w/2, x-w/2
        if reverse:
            a, b = b, a
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), paint)

    # Low service wing runs to the rear lot line. The slab above ends
    # at its inside edge. No windows on the two party walls.
    block(0,-14.82,14.48,0,2*W,5.7,stone,top=deck,bottom=False)
    block(0,-.76,12.5,5.7,2*W,16.62,shadow,top=deck,bottom=False)
    block(0,-.76,9.04,22.32,2*W,22.58,stone,top=deck,bottom=False)

    # Paired shopfronts and the inset brass and glass lobby.
    for j in range(-2,3):
        x = j*4.46
        lobby = j == -1
        tint = metal("b49567") if lobby else sash
        face(x,14.52,.14,4.15,4.88,tint)
        for k in (-1,0,1):
            u = x+1.32*k
            face(u,14.56,.23,1.23,2.94,room_window("374852",u,14.56,.23))
            if m.detail:
                face(u,14.6,3.28,1.23,.59,glass("647482"))
                if k == 0:
                    block(u,14.57,14.68,.23,.07,2.94,tint)
                    block(u+.18,14.56,14.77,1,.055,.61,edge)
        block(x,14.48,14.8,3.96,4.19,.92,tint)
        if lobby:
            block(x,14.7,15.72,3.91,4.25,.14,metal("a68c64"))
    for j in range(6):
        block((j-2.5)*4.46,14.48,14.82,0,.629,5.22,stone)
    block(0,14.48,14.82,5.22,2*W,.48,stone)

    # Five arcades with two stacked double-height voids in bays 2 and 4.
    for j in range(6):
        block((j-2.5)*4.46,12.5,14.82,5.7,.629,16.62,stone)
    block(0,9.04,14.82,22.32,2*W,.48,stone,top=edge)

    def guard(x,y,z,w):
        # Flat vertical steel pickets between the curb and the handrail.
        n = 13 if m.detail else 3
        for k in range(n+1):
            face(x+(k/n-.5)*(w-.13),y,z,.045 if m.detail else .075,.52,rail)
        block(x,y-.07,y+.07,z+.49,w,.1,rail)

    def window(x,y,z,w,h,picture=False,rear=False):
        paint = room_window("596b7b" if picture else "394751",x,y,z)
        sign = -1 if rear else 1
        if m.detail:
            face(x,y+.025*sign,z-.09,w+.19,h+.18,sash,rear)
        face(x,y+.06*sign,z,w,h,paint,rear)
        if m.detail:
            for side in (-1,1):
                face(x+side*w*.265,y+.1*sign,z,.085,h,sash,rear)
                if picture:
                    for f in (.34,.68):
                        face(x+side*w*.392,y+.1*sign,z+h*f,w*.215,.075,sash)
            if not picture:
                face(x,y+.14*sign,z+h*.72,w,.075,sash,rear)

    for j in range(-2,3):
        x = j*4.46
        for i in range(6):
            z = 5.7+i*2.77
            window(x,12.5,z+.48,3.52,2.09)
            if abs(j)==1 and i in (2,4):
                continue
            block(x,12.5,14.82,z,3.831,.49,stone,top=edge)
            guard(x,14.62,z+.49,3.78)
            if j==0:
                block(x,12.5,14.23,z+.49,.14,2.28,brick("985f51"))

    # Low coping around the terrace, including returns against the tower.
    block(0,14.56,14.82,22.8,2*W,.46,stone,top=edge)
    for side in (-1,1):
        block(side*(W-.13),9.34,14.56,22.8,.26,.46,stone,top=edge)
    for j in range(-2,3):
        guard(j*4.46,14.68,23.26,4.46)

    # Setback slab. Three cantilever stacks alternate with picture windows.
    for j in range(6):
        block((j-2.5)*4.46,9.04,9.34,22.8,.629,22.1,stone)
    for i in range(8):
        z = 22.8+i*2.76
        for j in range(-2,3):
            x = j*4.46
            if abs(j)==1:
                block(x,9.04,9.36,z+.26,3.831,.16,edge)
                block(x,9.04,9.12,z+.45,3.8,2.25,sash)
                window(x,9.12,z+.58,3.61,1.98,True)
            else:
                window(x,9.04,z+.33,3.48,2.17)
                if i:
                    block(x,9.04,10.48,z,3.76,.24,edge)
                    block(x,10.29,10.48,z+.24,3.76,.46,stone)
                    guard(x,10.38,z+.7,3.68)
                    for side in (-1,1):
                        block(x+side*1.79,9.04,10.29,z+.24,.14,.87,stone)
    block(0,9.04,10.48,44.9,2*W,.5,stone,top=edge)

    # The rear fenestration is inferred. Keep a solid spine below the lift.
    for i in range(14):
        z = 5.7+i*2.8
        for x in (-9.42,-6.15,-2.99,2.99,6.15,9.42):
            window(x,-.76,z+.58,2.32,1.79,rear=True)
            if m.detail:
                block(x,-.97,-.76,z+.45,2.58,.13,edge)

    def rim(x,b,f,w,z,h,t):
        for y in (b,f-t):
            block(x,y,y+t,z,w,h,stone,top=edge)
        for side in (-1,1):
            block(x+side*(w-t)/2,b+t,f-t,z,t,h,stone,top=edge)

    rim(0,-.76,9.04,2*W,44.9,.5,.19)
    rim(0,-14.82,-.76,2*W,5.7,.3,.18)
    block(-.4,-.76,7.24,44.9,8.73,6.1,stone,top="766f6e")
    rim(-.4,-.76,7.24,8.73,51,1.7,.3)
    # The OTI view shows a round cap to one side inside the high screen.
    m.column(1.03,2.75,51,1.83,.98,metal("857973"),16)
    m.column(1.03,2.75,51.98,1.9,.72,metal("afa9a3"),16,upper=.13)
    for x,y,w,d,h in [(-2.8,4,1.65,3,1.25),(-2.8,1.3,1.6,1.4,.84),
                      (-8,3.6,2,3,.88),(7,1.5,2.1,1.6,.8),
                      (6,-4.1,5,1.7,1.03),(-5,-4,4,2,1.35),(-8,-10,2,3,.7)]:
        base = 51 if abs(x)<3 else (44.9 if y>0 else 5.7)
        block(x,y-d/2,y+d/2,base,w,h,rail,top="cdc7bd")
        if m.detail:
            m.column(x,y,base+h,.53,.12,sash,10)
            for a in range(3):
                face(x,y+d/2+.035,base+.16+a*.15,w*.78,.065,sash)
    if m.detail:
        for y in (-12,-8,-6):
            block(0,y,y+.18,5.7,20,.1,"ada49a")
        for x in (-10.1,9.6):
            block(x,.6,7,44.9,.33,.23,metal("a9a49d"))
