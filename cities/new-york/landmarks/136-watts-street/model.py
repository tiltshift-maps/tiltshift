"""Western loft of the Watts Street pair. Local x follows the street."""
from art import brick, glass, metal, room_window

PLACE = dict(name="136–140 Watts Street", at=[-74.00990923, 40.72430771],
             group="building", angle=-7.648, replace=[[0, 0, 1.6, 1.6]],
             view=[0, -4.6, 12.1, 19.88, 32, 31])

W, E, F = -9.241, 8.957, -8.473
PLAN = [(W,F), (E,F), (E,8.932), (-1.168,8.932), (-1.168,7.861), (W,7.861)]
STONE, EDGE, SHADE = "cfb99b", "ead8bc", "917965"
IRON = metal("383a40")
BUFF = brick("c4a57f")


def build(m):
    m.prism(PLAN, 0, 22.88, BUFF, cap="dedbd0")
    front = m.wall((0,F), (1,F))
    center = (W+E)/2
    width = E-W

    def course(z, h, projection, paint, x=center, span=width):
        front.box(x, z, span, projection+.04, h, paint, projection/2-.02)

    # Rock-faced plinth, water tables and the two orders of the street wall.
    for z,h,p,c in [(0,.55,.09,STONE),(4.14,.29,.19,STONE),
                    (7.75,.21,.22,SHADE),(7.96,.31,.31,EDGE),
                    (11.45,.16,.11,STONE),(14.98,.16,.11,STONE),
                    (18.39,.28,.22,STONE),(18.67,.13,.29,EDGE),
                    (21.75,.24,.22,STONE),(21.99,.22,.42,SHADE),
                    (22.21,.18,.54,EDGE),(22.39,.68,.14,BUFF),
                    (23.07,.14,.21,EDGE)]:
        course(z,h,p,c)
    if m.detail:
        for z in (.55,4.43,7.64,11.61,15.14,18.28,21.63):
            course(z,.085,.16,EDGE)
        for i in range(42):
            course(21.78,.31,.37,EDGE,W+.28+i*.43,.21)
            course(18.56,.13,.26,EDGE,W+.28+i*.43,.15)

    # A paired end bay, four evenly spaced lights and half of the shared portal.
    for x in (-8.84,-4.42,6.59,8.73):
        wide = .68 if x < 8 else .4
        for z,h in ((.56,3.55),(4.48,3.13),(8.29,3.12),(18.83,2.75)):
            course(z,h,.14,STONE,x,wide)
        for z in (3.83,7.37,11.1,21.29):
            course(z,.22,.25,EDGE,x,wide+.05)
            if m.detail:
                course(z-.11,.11,.21,SHADE,x,wide-.03)
                for k in (-1,1):
                    course(z-.24,.22,.28,STONE,x+k*wide*.29,.12)
        if m.detail:
            for k in range(9):
                course(.68+k*.77,.16,.21,EDGE,x,wide+.05)
            for k in (-1,0,1):
                course(8.43,2.47,.175,SHADE,x+k*wide*.25,.055)
    for z in (11.68,15.21):
        for x,span in ((-6.63,5.12),(7.7,2.49)):
            course(z,.23,.14,STONE,x,span)

    bays = (-7.57,-5.71,-2.91,-.25,2.41,5.07,7.75)
    for floor,(z,h) in enumerate(((4.87,2.45),(8.64,2.31),(12.14,2.32),
                                  (15.65,2.31),(19.17,2.05))):
        for i,x in enumerate(bays):
            w = 1.08 if i in (0,1,6) else 1.22
            pane = room_window(("476071","526673","405464")[(i+floor)%3],
                               *front.pt(x,z))
            front.panel(x,z-.09,w+.22,h+.2,"473b34",.046)
            front.panel(x,z,w,h,pane,.081)
            front.panel(x,z+h*.49,w,.077,IRON,.119)
            course(z-.17,.14,.18,EDGE,x,w+.31)
            if m.detail:
                course(z+h+.11,.19,.115,STONE,x,w+.28)
                for k in (-1,1):
                    front.panel(x+k*(w/2+.026),z,.062,h,IRON,.119)
                front.panel(x,z+h-.055,w,.055,IRON,.119)
                front.panel(x,z-.025,w,.055,IRON,.119)

    for x in bays[2:6]:
        front.panel(x,.98,1.49,2.96,IRON,.055)
        front.panel(x,1.12,1.26,2.67,glass("405765"),.085)
        course(.85,.17,.2,EDGE,x,1.65)
        if m.detail:
            for k in range(-4,5):
                front.panel(x+.135*k,1.12,.041,2.67,IRON,.122)
            front.panel(x,3.06,1.32,.1,IRON,.129)

    # Broad loading opening and narrower glazed entry with high transom.
    for x,w in ((-6.63,3.56),(7.75,1.49)):
        course(0,4.06,.13,IRON,x,w)
        front.panel(x,.17,w-.26,2.64,glass("30414a"),.17)
        front.panel(x,2.97,w-.26,.91,glass("596a70"),.17)
        course(4.04,.1,.34,SHADE,x,w+.13)
        if m.detail:
            for k in (-1,0,1):
                front.panel(x+k*w*.23,2.97,.065,.91,IRON,.205)
            front.panel(x,.17,.08,2.64,IRON,.205)
            if x < 0:
                for k in range(7):
                    front.panel(x,.34+k*.36,w-.26,.05,IRON,.214)
            else:
                for k in (-1,1):
                    course(1.06,.51,.265,EDGE,x+.14*k,.047)

    # Walls visible above 142 Watts and in the narrow rear light court.
    west = m.wall((W,7.861),(W,F))
    west.panel(8.16,16.65,16.28,6.2,brick("aa896d"),.034)
    for s in (3.2,12.7):
        west.panel(s,18.99,1.21,2.28,"917560",.07)
        west.panel(s,19.1,1,2.05,brick("bc9c79"),.102)
    court = m.wall((E,-.32),(E,8.932))
    for z in (4.89,8.65,12.15,15.66,19.17):
        for s in (1.75,4.4,7.05):
            court.panel(s,z,1.27,2.16,IRON,.04)
            court.panel(s,z+.1,1.07,1.94,room_window("495866",*court.pt(s,z)),.08)
            if m.detail:
                court.panel(s,z+1,.99,.08,IRON,.115)

    roof(m)


def roof(m):
    for x in (W+.115,E-.115,-1.19):
        m.box(x,-.33,22.88,.23,16.28,.33,SHADE)
    for x,y,w in ((-5.2,7.74,8.02),(3.9,8.81,10.05)):
        m.box(x,y,22.88,w,.23,.29,STONE)
    # Registered stair/elevator volume with a lighter service frame at the front.
    m.box(.18,-2.76,22.88,3.36,5.53,2.55,brick("ab8e71"))
    m.box(.18,-2.76,25.43,3.56,5.74,.17,"d4cfc2")
    m.box(.18,-2.7,25.6,2.23,4.57,.09,"898780")
    for x in (-1.14,1.5):
        for y in (-8,-5.61):
            m.box(x,y,22.88,.14,.15,2.51,IRON)
        m.box(x,-6.8,25.39,.19,2.57,.17,"a9aba8")
    for y in (-8,-5.61):
        m.box(.18,y,25.35,2.64,.16,.16,"a9aba8")
    for x in (-1.14,1.5):
        m.beam((x,-8,25.47),(.36-x,-5.61,25.47),.07,"d6d4cb")
    for x,y in ((3.9,6.2),(6.65,6.2),(3.9,2.6),(6.65,-1.1)):
        m.box(x,y,22.88,1.48,1.62,.22,"aeaaa0")
        m.box(x,y,23.1,1.29,1.43,.21,glass("93a6ab"))
        if m.detail:
            m.box(x,y,23.31,.08,1.42,.06,EDGE)
            m.box(x,y,23.31,1.28,.07,.05,EDGE)
    if m.detail:
        for i in range(6):
            m.box(.18,-5.54,23.56+i*.16,1.24,.09,.08,IRON)
