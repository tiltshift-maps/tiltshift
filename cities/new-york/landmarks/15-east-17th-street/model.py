"""Cleverdon & Putzel's narrow store and loft on the north side of 17th."""
from art import ashlar, brick, metal, glass, room_window

F = -10.584
W = 3.763
PLACE = dict(name="15 East 17th Street", at=[-73.99104895, 40.73763336],
             group="building", angle=-28.9, frame=320, view=[0,-9.8,15,20.85,38,23],
             replace=[[0,0,2,2]])


def build(m):
    iron = metal("262830")
    stone, light, shade = "dccbb3", "f3e5cf", "b9a78f"
    skin = brick("e2d8c8")
    m.box(0,0,0,2*W,-2*F,23.14,brick("998376"),top="afa79a",bottom=False)

    def front(x,z,w,h,d,c):
        m.box(x,F-d/2,z,w,d,h,c,bottom=True)

    def pane(x,z,w,h,d,c):
        l,r,y = x-w/2,x+w/2,F-d
        m.quad((l,y,z),(r,y,z),(r,y,z+h),(l,y,z+h),c)

    def dentils(x,z,w,n,d):
        if m.detail:
            for i in range(n):
                front(x+w*((i+.5)/n-.5),z,.48*w/n,.135,d,light)

    # Two tall commercial stages, stepped ironwork and glazed entry leaves.
    front(0,0,6.15,8.24,.045,iron)
    for side in (-1,1):
        x = side*3.405
        front(x,0,.716,8.28,.17,ashlar("dbd1c1"))
        front(x,0,.75,.34,.23,shade)
        if m.detail:
            for j in range(16):
                front(x,.38+.485*j,.69,.455,.195,stone)
    for i,(x,w) in enumerate([(-1.69,2.52),(.57,1.7),(2.32,1.18)]):
        pane(x,2.68,w,.86,.08,glass("85918e"))
        pane(x,.36,w,2.15,.081,room_window("476061",x,F,.36))
        if m.detail and i:
            front(x-.31,.32,.075,2.24,.123,iron)
            front(x+.38,1,.055,.43,.18,metal("c3975d"))
    for x in (-.36,1.56):
        front(x,0,.13,3.62,.16,iron)
    front(0,3.64,6.18,.62,.18,stone)
    front(0,4.26,7.49,.16,.34,light)
    dentils(0,4.125,7.25,19,.28)
    for i,(x,w) in enumerate([(-2.33,1.25),(0,3.18),(2.33,1.25)]):
        d = .105 if i==1 else .075
        pane(x,4.56,w,2.93,d,room_window("456078",x,F,4.56))
        front(x,6.74,w,.096,d+.04,iron)
        if i==1:
            front(0,4.45,.09,3.14,.165,iron)
        if i!=1:
            front(x*.707,4.42,.114,3.17,.21,iron)
    front(0,7.6,7.49,.64,.19,stone)
    if m.detail:
        for z in (3.69,7.68):
            for s in (-1,1):
                x=s*2.99
                front(x,z,.59,.43,.24,shade)
                for j in range(3):
                    m.beam((x-s*j*.19,F-.21,z+.21),(x-s*j*.19,F-.31,z+.21),
                           .2-j*.042,light,8)
    dentils(0,8.105,7.35,17,.29)
    front(0,8.24,7.52,.19,.36,light)

    # Pale banded brick over the shop. Each centre doublet shares a head.
    front(0,8.43,2*W,14.71,.048,skin)
    for row,z in enumerate((8.58,12.47,16.12,19.84)):
        h = (2.49,2.59,2.34,2.41)[row]
        if m.detail:
            for j in range(7):
                for s in (-1,1):
                    for x,w in ((1.52,.52),(3.37,.74)):
                        front(s*x,z+j*.35,w,.27,.08,"e6ddcf")
        if row==1:
            front(0,z-.22,7.51,.19,.24,stone)
        for x,w in ((-2.4,1.2),(0,2.47),(2.4,1.2)):
            front(x,z,w,h,.097,iron)
            for cx in ([x] if x else [-.623,.623]):
                pane(cx,z+.085,1.055,h-.17,.12,room_window("40576d",cx,F,z))
                front(cx,z+h*.53,1.08,.077,.148,iron)
            head = z+h
            if row==0 and x:
                m.prism([(x-.62,F-.19),(x+.62,F-.19),(x+.62,F),(x-.62,F)],
                        head,head+.38,stone,roof=[(x-.82,F-.19),(x+.82,F-.19),
                                                (x+.82,F),(x-.82,F)])
                front(x,head-.045,.24,.5,.24,light)
            else:
                front(x,head,w+.28,.225,.2,stone)
                front(x,head+.225,w+.42,.105,.29,light)
                if row>=2:
                    dentils(x,head+.084,w+.15,7 if x else 12,.255)
            if row==2:
                front(x,z-.16,w+.36,.16,.32,light)
                front(x,z-.52,w+.12,.36,.17,stone)
                dentils(x,z-.295,w+.1,5 if x else 10,.26)
                if m.detail:
                    pane(x,z-.48,w-.14,.14,.196,shade)
        if row==0:
            for s in (-1,1):
                front(s*1.366,z,.24,h,.213,stone)
                for dz in (0,1.43,2.25):
                    front(s*1.366,z+dz,.344,.21,.267,light)
        if row in (0,2):
            # Segmental hood on three, gabled hood on five.
            n = (12 if m.detail else 6) if row==0 else 2
            def profile(i):
                t = 2*i/n-1
                return 1.47*t,head+.33+.54*(1-(t*t if row==0 else abs(t)))
            for j in range(n):
                a,b = profile(j),profile(j+1)
                y = F-.22
                m.quad((a[0],y,head+.30),(b[0],y,head+.30),
                       (b[0],y,b[1]),(a[0],y,a[1]),shade)
                m.beam((a[0],y,a[1]),(b[0],y,b[1]),.12,light,6)
    front(0,23.09,7.52,.08,.14,stone)

    # Rear service windows facing the narrow court.
    for z in (1,5,8.8,12.6,16.3,20):
        for x in (-2.21,0,2.21):
            m.box(x,-F+.038,z,1.24,.076,2.14,iron)
            m.box(x,-F+.085,z+.1,1.06,.055,1.94,room_window("4c6066",x,-F,z))
            if m.detail:
                m.box(x,-F+.09,z+1,1.14,.12,.08,iron)
                m.box(x,-F+.07,z-.12,1.42,.23,.12,shade)

    # Registered roof break, with the stair return extending to the west.
    ring = [(1.2,F),(W,F),(W,-3.34),(-1.19,-3.34),(-1.19,-5.7),(1.2,-5.7)]
    m.prism(ring,23.14,26.7,brick("847065"),cap="675f58")
    for x in (-3.66,3.66):
        y = F if x<0 else -3.34
        m.box(x,(y-F)/2,23.14,.202,-F-y,.66,brick("9a8576"),top=stone)
    m.box(0,10.47,23.14,7.1,.22,.66,stone)
    m.box(-1.18,F+.11,23.14,4.68,.22,.66,skin)
    m.box(-1.18,F+.1,23.8,4.75,.32,.09,light)
    for x,y,w,d,h in [(-2.18,4.9,1.28,2.5,.89),(-2.18,7.13,1.28,1.42,.74),
                      (2.46,8.64,1.51,1.12,.65),(-2.36,-4.65,1.1,1.8,1.03)]:
        m.box(x,y,23.14,w,d,h,metal("777671"),top="b0aca2")
        if m.detail:
            m.column(x,y,23.14+h,.39,.07,iron,10)
            for i in range(5):
                m.box(x,y-d/2,23.27+i*.093,w*.8,.07,.045,iron)
