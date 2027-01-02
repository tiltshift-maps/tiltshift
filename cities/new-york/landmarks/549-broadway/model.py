"""Rouss's four triplets on Broadway. Local +Y crosses the block to Mercer."""
from art import brick, glass, metal, room_window, rectangle

PLAN = [(-14.7419,-31.0299),(14.7294,-31.0299),
        (14.7424,31.0292),(-14.7292,31.0291)]
PLACE = dict(name="Charles Broadway Rouss Building", at=[-73.99864557,40.72393053],
             angle=56.690942, group="building", view=[0,-16,24,19.36,56,-43],
             detail=76, replace=[[0,0,3,3]])

IVORY = "eddfc8"
STONE = "d5c1a7"
SHADE = "aa927d"
SLATE = metal("515865")
IRON = metal("49453f")
RED = brick("a15c44")
DECK = "d2c8b7"


def build(m):
    b = m.box
    fine = m.detail
    m.prism(PLAN,0,41.6,brick("ab806a"),cap=DECK)

    def panel(x,y,z,w,h,t):
        r = w/2 if y < 0 else -w/2
        m.quad((x-r,y,z),(x+r,y,z),(x+r,y,z+h),(x-r,y,z+h),t)

    def front(x,z,w,h,out,t):
        b(x,-31.01-out/2,z,w,out+.06,h,t)

    # The two-storey orders diminish towards the attic.
    front(0,0,29.44,10.45,.04,SHADE)
    front(0,10.45,29.44,31.15,.04,STONE)
    levels = [0,5.1,10.55,14.55,18.55,22.45,26.35,30.05,33.75,37.05,40.35]
    for j,z in enumerate(levels[:-1]):
        sill = z + (.22 if j < 2 else .32)
        h = levels[j+1]-sill-(1.16 if j == 1 else .54 if j%2 else .34)
        for k,x in enumerate((-10.56,-3.52,3.52,10.56)):
            for i in (-1,0,1):
                u = x+1.99*i
                door = j == 0 and (k,i) in ((0,0),(2,1),(1,-1))
                low = 0 if door else sill
                pane = room_window("405669" if j<2 else "52697b",u,-31,sill)
                panel(u,-31.1,low,1.78,sill+h-low,pane)
                if fine:
                    panel(u,-31.15,sill+h*(.78 if not j else .48),1.79,.09,IRON)
                    if door:
                        front(u,0,.085,3.08,.21,STONE)
                        front(u,3.08,1.79,.13,.21,STONE)
            if fine:
                for u in (x-.995,x+.995):
                    panel(u,-31.22,sill,.22,h,IVORY)
                    panel(u,-31.27,sill,.34,.19,STONE)
                    panel(u,-31.27,sill+h-.14,.36,.2,IVORY)
                panel(x,-31.37,sill-.18,6.04,.17,IVORY)
                if j==0:
                    for n in range(19):
                        panel(x+.30*(n-9),-31.24,4.69,.14,.46,IVORY)
        if j>1:
            front(0,z-.19,29.45,.37,.38 if j%2 else .58,IVORY)
            if fine:
                front(0,z-.34,29.44,.14,.31,STONE)
                front(0,z+.18,29.44,.09,.44,STONE)

    for x in (-14.08,-7.04,0,7.04,14.08):
        front(x,0,1.26,9.35,.39,STONE)
        for i,z in enumerate(levels[2:10:2]):
            end = levels[4+i*2]
            front(x,z+.18,1.04,end-z-.37,.34,IVORY)
            if fine:
                front(x,end-.79,1.24,.53,.45,STONE)
                front(x,end-.4,1.29,.20,.51,IVORY)
                for n in range(7):
                    if i==3:
                        panel(x+.12*(n-3),-31.4,z+.3,.035,end-z-1.2,STONE)
                    else:
                        panel(x,-31.4,z+.48+n*(end-z-1.45)/7,.97,.055,SHADE)
        if fine:
            for n in range(13):
                panel(x,-31.49,.15+n*.68,1.28,.60,IVORY)
            front(x,8.96,1.3,.48,.52,IVORY)
    for z,h,d,t in [(4.58,.14,.42,IVORY),(5.13,.16,.44,IVORY),
                    (9.39,.89,.51,STONE),(10.28,.24,.8,IVORY),
                    (40.11,.35,.55,STONE),(41.23,.47,1.13,IVORY),
                    (41.70,.17,1.24,STONE)]:
        front(0,z,29.46,h,d,t)
    for n in range(21):
        front(1.40*(n-10),40.46,.37,.77,.95,IVORY)
        if fine:
            front(1.40*(n-10),40.94,.47,.28,1.05,STONE)

    # Blank raised central crest and twin slate pavilions with recessed lights.
    front(0,41.87,7.14,.97,.75,IVORY)
    for x,w,z,h in [(0,7.45,42.84,.21),(0,5.6,43.05,.25),(0,2,43.3,.19)]:
        front(x,z,w,h,.87,STONE)
    for x in (-10.92,10.92):
        b(x,-25.44,41.6,7.58,11.16,3.2,RED)
        m.prism(rectangle(x,-25.44,7.58,11.16),44.8,48.7,SLATE,
                roof=rectangle(x,-25,7.42,8.3))
        front(x,41.76,7.54,3.04,.12,IVORY)
        front(x,44.74,7.58,.25,.38,STONE)
        for i in (-1,0,1):
            u = x+2.18*i
            tint = room_window("49586a",u,-31,42)
            panel(u,-31.19,42.06,1.72,1.65,tint)
            for n in range(8):
                a = 1.72*n/8-.86
                h = (.86**2-a*a)**.5
                g = max(0,.86**2-(a+.215)**2)**.5
                m.quad((u+a,-31.19,43.71),(u+a+.215,-31.19,43.71),
                       (u+a+.215,-31.19,43.71+g),(u+a,-31.19,43.71+h),tint)
        # Projecting triangular dormer returns into the slope.
        pts = [(x-2.7,44.98),(x+2.7,44.98),(x,49)]
        m.tri(*[(u,-31.24,v) for u,v in pts],IVORY)
        m.tri((x-2.7,-28.94,44.98),(x,-28.94,49),(x+2.7,-28.94,44.98),STONE)
        for i in (1,2):
            l,r = pts[i],pts[(i+1)%3]
            m.quad((l[0],-31.24,l[1]),(l[0],-28.94,l[1]),
                   (r[0],-28.94,r[1]),(r[0],-31.24,r[1]),STONE)
        panel(x,-31.29,45.28,1.55,1.65,glass("323f49"))
        if fine:
            for u in (x-.88,x+.88):
                front(u,45,.23,2.02,.39,IVORY)
            front(x,47.02,2.18,.19,.4,STONE)

    # Mercer brick elevation, with the raised end of the north service wing.
    b(0,30.99,0,29.45,.18,41.6,RED)
    for j,z in enumerate(levels[:-1]):
        for k in range(13):
            x = -13.2+k*2.2
            panel(x,31.14,z+.39,1.33,levels[j+1]-z-1.12,
                  room_window("384958",x,31,z))
            if fine:
                panel(x,31.18,z+.24,1.58,.15,STONE)
                panel(x,31.19,z+(levels[j+1]-z)*.51,1.36,.09,IRON)
        if j%2==0 or j==1:
            b(0,31.13,z,29.44,.33,.22,STONE if j<3 else "803e2e")
    b(0,31.07,41.2,29.46,.54,.45,"894836")

    # Registered CityGML roof steps, including the dogleg round the terrace.
    m.prism([(-7.6,1),(6.57,1),(6.34,25.1),(-1.4,25.1),(-1.4,17.7),
             (-8.68,17.7),(-8.68,8.9),(-7.6,8.9)],41.6,45,"ae9d88",cap="e3ded2")
    b(-12.36,29.12,41.6,4.68,3.79,4.4,RED,top=DECK)
    m.prism([(7.13,-19.86),(14.73,-19.86),
             (14.74,26.85),(9.16,26.85),(9.16,25.8),(7.53,25.8),
             (7.53,30.41),(6.3,30.41),(6.78,-19.86)],41.6,48.7,RED,cap="93877c")
    m.prism([(7.53,25.8),(9.16,25.8),(9.16,26.85),(14.74,26.85),
             (14.74,31.02),(7.53,31.02)],41.6,51.1,RED,cap=SLATE)
    b(4.34,-7.4,41.6,5.34,13.55,10.7,"988777",top="bdb3a6")
    for x,y,z,w,d in [(10.9,-9,48.7,2.8,10),(11.6,10,48.7,3,7),
                      (-5,13,45,5.3,6.5),(-4,-24,41.6,2.7,6)]:
        b(x,y,z,w,d,.66,IRON,top=metal("819699"))
        if fine:
            for i in (-1,0,1):
                b(x,y+i*d/4,z+.66,w,.12,.09,"cbc5b7")
    b(-4,-6,41.6,6.9,7,4.4,"988a7f",top="d6d1c6")
    for y in (-7.55,-4.45):
        m.column(-4,y,46,1.42,.25,IRON,12)
        if fine:
            for i in range(3):
                b(-4,y,46.25,.36,2.55,.07,"969da1",angle=i*1.0472)
            m.column(-4,y,46.32,.33,.1,SLATE,8)
    for y,t in [(-1,"987457"),(16,"a3a6a6")]:
        b(10.4,y,48.7,3.94,3.94,.6,IRON)
        m.column(10.4,y,49.3,1.86,2.46,t,10)
        m.column(10.4,y,51.76,1.86,.53,SLATE,10,upper=.08)
        if fine:
            for z in (49.4,50.45,51.5):
                m.column(10.4,y,z,1.93,.085,IRON,10)
    # Glazing facing the terrace and low coping.
    for i in range(8):
        y = 2+i*1.99
        x = -7.66 if i<4 else -8.74
        m.quad((x,y+.8,42),(x,y-.8,42),(x,y-.8,44.53),(x,y+.8,44.53),
               room_window("596e74",x,y,42))
    b(-14.55,3.4,41.6,.32,46,.85,STONE)
    b(-1.6,30.82,41.6,.34,16.7,.68,STONE,angle=1.57079633)
