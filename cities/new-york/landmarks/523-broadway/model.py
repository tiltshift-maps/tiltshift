"""The northern three bays of the surviving hotel fragment. Broadway is -Y."""
from art import ashlar, brick, glass, metal, window

PLACE = dict(name="523 Broadway – St. Nicholas Hotel North Wing",
             at=[-73.99923653, 40.72295656], angle=56.492, group="building",
             frame=320, view=[0,-13.9,12.6,20.92,38,-57], detail=58,
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(2.65,-13.52),(3.787,-13.52),(3.787,14.16),(2.65,14.16)]])

F, R = -14.168, 6.69
iron = metal("303135")
edge = metal("565353")
bronze = metal("604b40")
stone = ashlar("c6bba7")
sill = "dbcfb8"
masonry = brick("906254")


def build(m):
    b = m.box
    # The narrow reveal leaves space for deep jambs on Broadway.
    def front(x,z,w,h,t,projection=0,depth=.22):
        b(x,F-projection+depth/2,z,w,depth,h,t)

    def pane(x,y,z,w,h,t):
        m.quad((x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h),t)

    def shell(y0,y1,h,cap):
        m.prism([(-3.7877,y0),(3.787,y0),(3.787,y1),(-3.7877,y1)],0,h,masonry,cap)

    shell(F+.235,R,21.4,"bcb7ad")
    shell(R,14.168,7.3,"928b80")
    # Shop door, display windows and the separate loft vestibule.
    front(0,0,7.574,5.46,iron,-.19,.05)
    for j,(x,w) in enumerate(((-2.87,1.19),(-1.11,1.86),(.87,1.62),(2.73,1.63))):
        door = j in (0,2)
        z = .16 if door else .53
        tint = window("897666") if j==1 else glass("42535a")
        pane(x,F-.02,z,w,3.47-z,tint)
        pane(x,F-.02,3.62,w,.87,glass("687276"))
        front(x,0,w,z,edge,.05)
        front(x,3.47,w,.15,iron,.08)
        if door:
            front(x,z,.085,3.35,iron,.09)
            if m.detail:
                for dx in (-.105,.105):
                    front(x+dx,1,.038,.56,metal("b89062"),.14,.06)
        elif m.detail:
            front(x,.42,w,.08,bronze,.1)
        if m.detail:
            front(x,4,w,.045,iron,.04)
    for x,w in [(-3.625,.323),(-2.15,.26),(-.065,.26),(1.795,.235),(3.664,.245)]:
        front(x,0,w,4.52,iron,.105,.32)
        if m.detail:
            front(x,0,w+.065,.38,edge,.145)
            front(x,4.29,w+.065,.19,edge,.145)
    for z,h,d,t in [(4.47,.15,.16,edge),(4.62,.57,.08,iron),(5.19,.13,.21,edge),
                    (5.32,.17,.36,iron),(5.49,.26,.03,stone)]:
        front(0,z,7.574,h,t,d,d+.24)
    if m.detail:
        for i in range(27):
            front((i-13)*.275,5.1,.105,.17,iron,.24)
        for x in (-1.15,.87,2.89):
            m.beam((x,F-.09,4.97),(x,F-.57,4.8),.033,edge)
            m.column(x,F-.57,4.68,.135,.13,"c5bca4",8,.05)

    # Progressively shorter rectangular openings. One tint per complete sash.
    floors = [(5.75,3.43),(10.35,2.97),(14.5,2.44),(18.05,1.88)]
    for i,(z,h) in enumerate(floors):
        for x,w in [(-3.45,.674),(3.45,.674),(-1.245,1.245),(1.245,1.245)]:
            front(x,z,w,h,stone,0,.24)
        top = floors[i+1][0] if i<3 else 21.4
        front(0,z+h,7.574,top-z-h,stone,0,.24)
        for j,x in enumerate((-2.49,0,2.49)):
            tint = window if (i,j) in ((1,0),(3,2)) else glass
            pane(x,F+.174,z,1.26,h,iron)
            pane(x,F+.14,z+.07,1.115,h-.15,tint(["4c626a","536974","627983"][(i+j)%3]))
            front(x,z-.086,1.43,.115,sill,.115,.335)
            front(x,z+h*.5,1.16,.075,iron,-.069,.09)
            if m.detail:
                front(x,z+.04,.042,h-.1,edge,-.086,.06)
                for f in (.25,.75):
                    front(x,z+h*f,1.13,.04,edge,-.09,.07)
            if i:
                pane(x,R+.02,z,1.34,h,"483c39")
                pane(x,R+.05,z+.09,1.12,h-.17,
                     (window if (i,j)==(2,1) else glass)("50636a"))
                b(x,R+.07,z-.09,1.47,.2,.11,"b7a693")
                if m.detail:
                    b(x,R+.08,z+h/2,1.14,.07,.07,edge)
    # Deep brown cornice with a pair of hanging consoles.
    for z,h,d,t in [(20.53,.15,.14,bronze),(20.68,.63,.19,bronze),
                    (21.31,.2,.58,iron),(21.51,.3,.68,bronze),
                    (21.81,.13,.81,"977b63"),(21.94,.17,.88,bronze)]:
        front(0,z,7.574,h,t,d,d+.24)
    for x in (-1.245,1.245):
        for z,h,d,w in [(20.08,.19,.26,.22),(20.27,.61,.35,.31),
                        (20.88,.24,.52,.37),(21.12,.22,.64,.42)]:
            front(x,z,w,h,bronze,d,d+.03)
        if m.detail:
            for dx in (-.1,.1):
                m.beam((x+dx,F-.32,20.46),(x+dx,F-.6,21.22),.064,"92765b",6)
    if m.detail:
        for i in range(31):
            front((i-15)*.24,21.12,.13,.21,bronze,.34)
    escape(m,floors)
    roof(m)


def escape(m,floors):
    b = m.box
    for i,(s,h) in enumerate(floors):
        z = s-.13
        b(1.24,F-.99,z-.09,4.69,.1,.13,iron)
        b(1.24,F-.54,z+.87,4.69,.05,.05,iron)
        b(1.24,F-.99,z+.87,4.69,.055,.055,iron)
        for x in (-1.08,3.56):
            b(x,F-.5,z+.87,.055,1,.055,iron)
            b(x,F-.5,z-.09,.08,1,.12,iron)
        for j in range(29 if m.detail else 9):
            x = -1.08+4.64*j/(28 if m.detail else 8)
            b(x,F-.99,z,.035 if j%7 else .062,.04,.88,iron)
        if m.detail:
            for k in range(9):
                b(1.24,F-.07-k*.105,z-.035,4.64,.055,.04,edge)
            for x in (-.98,.14,1.26,2.38,3.5):
                m.beam((x,F,z-.67),(x,F-.92,z-.06),.035,iron,4)
        if i==3:
            continue
        rise = floors[i+1][0]-s
        for y in (F-.24,F-.89):
            m.beam((-.28,y,z),(2.4,y,z+rise),.088,iron,4)
            m.beam((-.28,y,z+.83),(2.4,y,z+rise+.83),.029,edge,4)
        if m.detail:
            for j in range(1,18):
                b(-.28+j*2.68/18,F-.565,z+rise*j/18,.18,.71,.055,iron)
    for x in (2.91,3.51):
        b(x,F-1.1,4.55,.052,.052,7.1,iron)
    for j in range(23 if m.detail else 0):
        b(3.21,F-1.1,4.64+.31*j,.6,.044,.044,edge)


def roof(m):
    b = m.box
    for x in (-3.69,3.69):
        b(x,-3.65,21.4,.186,20.59,.38,masonry,top="baa891")
        b(x,10.43,7.3,.186,7.46,.3,masonry)
    b(0,R-.1,21.4,7.56,.2,.35,masonry)
    b(0,14.06,7.3,7.56,.2,.29,masonry)
    b(0,F+.32,21.4,7.56,.25,.63,bronze)
    for x,y,z in [(-.18,-3.5,21.4),(.18,10.2,7.3)]:
        b(x,y,z,2.12,2.9,.22,edge)
        for sign in (-1,1):
            a=x+sign*.98
            m.quad((a,y-1.33,z+.22),(a,y+1.33,z+.22),
                   (x,y+1.33,z+.59),(x,y-1.33,z+.59),glass("53676a"))
            if m.detail:
                for j in range(6):
                    v=y-1.33+j*.532
                    m.beam((a,v,z+.22),(x,v,z+.59),.044,iron,4)
        for v in (y-1.33,y+1.33):
            m.tri((x-.98,v,z+.22),(x+.98,v,z+.22),(x,v,z+.59),edge)
    b(-2.68,4.45,21.4,1.51,3.79,1.38,masonry,top="cdc5b7")
    b(-2.68,4.45,22.78,1.64,3.9,.13,"aba595")
    for y in (-.75,1.06,2.87,4.68):
        b(2.51,y,21.4,1.34,1.49,.22,iron)
        b(2.51,y,21.62,1.14,1.32,.72,"aba598")
        m.column(2.51,y,22.34,.44,.07,edge,10)
        if m.detail:
            m.column(2.51,y,22.41,.13,.05,"908c80",8)
    if m.detail:
        b(2.98,-7.83,21.4,.18,10.7,.105,"928e86")
        for x in (-1.22,1.34):
            m.column(x,5.8,21.4,.17,.68,edge,8)
