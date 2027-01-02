"""John Kellum's narrow iron front between the masonry lofts on Mercer."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window

PLACE = dict(name="18 Mercer Street", at=[-74.00180212, 40.72051324],
             group="building", angle=-122.93, replace=[[0, 0, 2, 2]],
             view=[.07, -11.9, 13.7, 20.58, 24, 135], frame=320)


def build(m):
    ivory, edge, shade = "e5d4b9", "f3e6ce", "b7a285"
    iron, coal = metal("565352"), "393838"
    masonry = brick("957065")
    # Street lip on the photogrammetric line, party walls in the registered block.
    main = [(-3.32,-12.53),(3.47,-12.53),(3.47,-11.94),(4.16,-11.94),
            (4.17,5.93),(4.18,9.58),(-2.63,9.56),(-2.63,-11.97),(-3.32,-11.97)]
    wing = [(-2.63,9.56),(4.18,9.58),(4.18,12.25),(-.17,12.27),
            (-.19,14.47),(-2.63,14.47)]
    m.prism(main, 0, 25.01, masonry, "afa08b")
    m.prism(wing, 0, 7.7, masonry, "817f77")
    box = m.box
    fine = m.detail

    def front(x, z, w, h, reach, paint):
        assert min(w, h, reach) > 0
        box(x, -12.51-reach/2, z, w, reach, h, paint)

    # High plinth, two grilles and a panelled center door under a deep fanlight.
    front(.07, 0, 6.77, .49, .24, coal)
    front(.07, .49, 6.76, 24.53, .06, ivory)
    front(.07, .49, 1.65, 2.49, .11, shade)
    front(.07, 3, 1.61, 1.56, .12, glass("45565a"))
    for j in range(3):
        front(.07, .16*j, 1.73, .16, .77-.18*j, iron)
    if fine:
        for x in (-.32,.46):
            for z in (.63,1.73):
                front(x,z,.7,1.03,.14,ivory)
                front(x,z+.06,.59,.91,.16,"c7b395")
        front(.16,1.4,.07,.38,.22,iron)
        front(.07,3.8,1.56,.06,.17,shade)
    for x in (-1.94,2.08):
        front(x,.6,1.58,.59,.13,coal)
        front(x,1.29,1.58,3.26,.14,room_window("40565c",x,-12.65,1.29))
        front(x-.02,1.27,.1,3.3,.19,ivory)
        front(x,2.91,1.62,.1,.21,ivory)
        front(x,1.18,1.66,.11,.22,edge)
        if fine:
            for i in range(12):
                for sign in (-1,1):
                    a = x-.66+i*.12
                    m.beam((a-.105*sign,-12.67,.58),(a+.105*sign,-12.67,1.21),
                           .019,ivory,4)
    for x in (-3.04,-.94,1.08,3.18):
        w = .49 if abs(x)>2 else .39
        front(x,.49,w,4.12,.31,ivory)
        front(x,.5,w+.08,.15,.36,edge)
        front(x,4.37,w+.07,.22,.37,edge)
        if fine:
            for i in range(-2,3):
                front(x+i*.068,.7,.032,3.6,.335,shade)
    front(.07,4.59,6.76,.36,.33,ivory)
    front(.07,4.95,6.77,.1,.41,edge)

    def opening(x,z,h,index):
        # Segmental head and its two raised mouldings share the same spring line.
        r, rise = .688, .33
        spring = z+h-rise
        pane = room_window(("527080","637f8b","4d6672")[index],x,-12.64,z)
        def point(k,extra,y):
            a = pi*k/n
            return (x+(r+extra)*cos(a),y,spring+(rise+extra)*sin(a))
        n = 10 if fine else 5
        front(x,z,1.376,h-rise,.13,pane)
        for k in range(n):
            m.tri((x,-12.64,spring),point(k,0,-12.64),point(k+1,0,-12.64),pane)
        for u,v,y,c in [(0,.09,-12.69,shade),(.09,.15,-12.73,edge)][:2 if fine else 1]:
            for k in range(n):
                m.quad(point(k,u,y),point(k,v,y),point(k+1,v,y),point(k+1,u,y),c)
                if fine:
                    m.quad(point(k,v,y),point(k,v,-12.56),point(k+1,v,-12.56),point(k+1,v,y),c)
            for side in (-1,1):
                front(x+side*(r+(u+v)/2),z,v-u,h-rise,-12.51-y,c)
        front(x,z+h*.44,1.38,.078,.21,iron)
        if fine:
            front(x,z,.043,h,.17,ivory)
            front(x,z-.09,1.65,.09,.24,edge)

    for row,(base,height) in enumerate([(5.05,4.35),(9.4,4.12),(13.52,3.9),(17.42,3.66)]):
        for j,x in enumerate((-1.95,.07,2.09)):
            opening(x,base+.38,height-.84,(j+row)%3)
        for x in (-3.11,3.25):
            front(x,base,.38,height-.25,.26,ivory)
            if fine:
                front(x,base+.31,.43,.15,.32,edge)
                front(x,base+height-.66,.43,.41,.34,edge)
        for x in (-.94,1.08):
            m.column(x,-12.68,base,.149,height,ivory,10 if fine else 6,upper=.113)
            for dz,r,h in ((.28,.195,.11),(height-.49,.17,.17),(height-.32,.21,.12)):
                m.column(x,-12.68,base+dz,r,h,edge,10 if fine else 6)
        front(.07,base+height-.23,6.72,.23,.32,edge)
        if fine:
            for j in range(18):
                front(-2.82+j*.34,base+height-.39,.13,.16,.38,ivory)
    # Attic lights above the four tall arcades.
    for x in (-1.95,.07,2.09):
        front(x,21.48,1.32,2.57,.14,room_window("668594",x,-12.65,21.48))
        front(x,22.64,1.36,.08,.2,iron)
        front(x,21.32,1.61,.16,.26,edge)
        if fine:
            front(x,21.48,.054,2.57,.18,ivory)
            for side in (-1,1):
                front(x+side*.74,21.48,.16,2.64,.23,edge)
    for z,h,d,c in [(21.08,.2,.43,ivory),(24.1,.18,.26,shade),(24.28,.42,.36,ivory),
                    (24.7,.2,.55,edge),(24.9,.26,.65,ivory)]:
        front(.07,z,6.77,h,d,c)
    if fine:
        for j in range(15):
            front(-3.01+j*.44,24.32,.19,.38,.49,edge)
        front(2.34,9.76,.78,.46,.58,"999995")
        front(2.34,9.81,.68,.36,.61,iron)

    # Court face and low return.
    for z in (10.04,14.15,18.03,21.73):
        for x in (-1.43,.76,2.95):
            box(x,9.61,z,1.24,.12,2.35,room_window("475c67",x,9.61,z))
            box(x,9.66,z-.13,1.43,.24,.13,shade)
            if fine:
                box(x,9.7,z+1.13,1.26,.07,.082,iron)
                box(x,9.69,z,.056,.065,2.35,iron)
    for x in (-2.53,4.07):
        box(x,-1.17,25,.17,21.42,.47,masonry)
        box(x,-1.17,25.47,.2,21.45,.09,"cec3ac")
    box(.76,9.45,25,6.4,.18,.5,masonry)
    box(.07,-12.16,25,6.74,.46,.52,ivory)
    # Roof access, low curbs, terrace and mechanical cluster.
    box(-1.21,-8.95,25,2.27,3.73,2.72,"b7ac99")
    box(-1.21,-8.95,27.72,2.42,3.91,.15,"e2e0d6")
    box(-1.14,-7.06,25.02,1.04,.13,2.21,iron)
    box(1.93,-8.84,25,3.8,3.59,1.23,"a9a69b")
    box(1.93,-8.84,26.23,3.94,3.7,.17,"ede9dc")
    box(.65,4.95,25,5.71,6.85,.15,"aa805e")
    for x in (-1.82,3.13):
        box(x,.05,25,1.28,2,.48,iron)
        box(x,.05,25.48,1.34,2.06,.11,"dddcd3")
        if fine:
            for y in (-.42,.52):
                m.column(x,y,25.59,.38,.065,coal,10)
    if fine:
        for i in range(15):
            box(.65,1.76+.44*i,25.15,5.64,.033,.026,"856950")
        for y in (2.38,7.54):
            box(.78,y,25.15,2.64,.57,.39,"795846")
            box(.78,y,25.54,2.4,.41,.21,"788155")
