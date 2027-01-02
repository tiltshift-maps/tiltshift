"""Gladstone, looking across West 21st. Local +y faces the street."""
from art import brick, metal, glass, window, room_window

PLACE = dict(name="Gladstone Gallery — 530 West 21st Street",
             at=[-74.00674071, 40.74686167], angle=-28.88, group="building",
             replace=[[0, 0, 2, 2]], view=[0, 12, 8, 20.1, 31, -119])


def build(m):
    roman = brick("554f50")
    iron = metal("38363b")
    zinc = metal("89898b")
    roof = "989693"
    edge = metal("66656a")

    def block(a, b, c, d, z, h, paint):
        assert b > a and d > c and h > 0
        m.box((a+b)/2, (c+d)/2, z, b-a, d-c, h, paint)

    # West return follows the generated gallery next door up to its front.
    # The back hall and the office stack share a transverse wall at y=4.04.
    # 529 Arts' compiled face runs from y=-14.710 to -14.715.
    # Meet it at the hall only, retaining the surveyed upper setbacks.
    rear = -14.71
    hall = [(-7.13,rear),(7.67,rear),(7.67,4.04),
            (-7.12,4.04),(-7.12,3.83),(-7.09,-5.93)]
    m.prism(hall, 0, 8.32, brick("736964"), cap=roof)
    stack = [(-7.12,4.04),(7.67,4.04),(7.67,13.25),
             (-7.08,13.25)]
    m.prism(stack, 0, 15.02, roman, cap=roof)
    # Deep bronze loading leaves and independent glass entrance.
    def front(a, b, z, top):
        block(a,b,13.25,13.94,z,top-z,roman)

    front(-7.67,-3.12,0,4.1)
    front(5.48,7.67,0,4.1)
    front(-7.67,7.67,4.1,7.55)
    front(-7.67,-5.4,7.55,9.05)
    front(.31,7.67,7.55,9.05)
    front(-7.67,7.67,9.05,10.98)
    front(-7.67,-5.4,10.98,12.48)
    front(5.48,7.67,10.98,12.48)
    front(-7.67,7.67,12.48,15.02)
    block(-3.12,5.48,13.25,13.35,0,4.1,iron)
    block(.31,1.14,13.35,13.93,0,4.1,metal("686366"))
    for i in range(4):
        x = 1.17+i*1.07
        for z,h in ((.06,2.5),(2.59,1.44)):
            block(x,x+1.04,13.35,13.43,z,h,metal(("645c5a","605957")[i%2]))
    for a,b in ((-2.94,-1.29),(-1.14,.16)):
        block(a,b,13.35,13.41,.18,2.31,glass("334652"))
        block(a,b,13.35,13.41,2.64,1.21,glass("465966"))
    if m.detail:
        block(-3.12,.31,13.35,13.94,0,.07,zinc)
        for x in (-1.06,3.29):
            block(x,x+.05,13.41,13.57,.95,.58,zinc)
        for x in (-3.12,5.41):
            block(x,x+.07,13.35,13.94,0,4.1,iron)
        block(-3.05,5.41,13.35,13.9,4.02,.08,iron)

    # Both slot windows terminate at the same broad metal pier.
    for z, end in ((7.55,.31),(10.98,5.48)):
        block(-5.4,end,13.25,13.59,z,1.5,iron)
        block(-3.53,-3.07,13.59,13.81,z,1.5,edge)
        bays = [(-5.32,-3.56),(-3.04,.23)]
        if end > 1:
            bays += [(.34,2.83),(2.88,5.41)]
        for a,b in bays:
            pane = window("38495a") if z > 10 and a == .34 else glass("2e404f")
            block(a,b,13.59,13.65,z+.07,1.36,pane)
        if m.detail:
            for x in (-5.4,end-.07):
                block(x,x+.07,13.59,13.92,z,1.5,edge)
            block(-5.33,end-.07,13.59,13.93,z,.055,zinc)
            block(-5.33,end-.07,13.59,13.93,z+1.44,.06,iron)

    # Roof edge and high stair volume, offset to the viewer's right.
    block(-7.67,7.67,13.65,13.94,15.02,.18,edge)
    block(-7.04,7.67,4.04,4.24,15.02,.18,edge)
    for x in (-7.04,7.47):
        block(x,x+.2,4.24,13.65,15.02,.18,edge)
    block(-6.91,-3.03,4.32,12.87,15.02,3.05,metal("565355"))
    block(-6.96,-2.98,4.27,12.92,18.07,.13,zinc)
    for y in (5.45,8.19,10.93):
        block(-3.03,-2.98,y,y+1.23,16.22,.92,room_window("526577",-3,y,16.22))
    for z in (8.99,12.04):
        for x in (-4.9,-1.74,1.42,4.58):
            block(x-1.26,x+1.26,3.96,4.04,z,1.55,iron)
            block(x-1.18,x+1.18,3.9,3.96,z+.08,1.39,window("415668") if x == 1.42 and z < 10 else glass("415668"))
            if m.detail:
                block(x-.04,x+.04,3.84,3.9,z+.08,1.39,edge)

    # Behind the office parapet, plant and a short bank of roof lights.
    for x in (2.5,4.48):
        block(x,x+1.84,10.76,12.75,15.02,.81,"c3bdb0")
        m.column(x+.92,11.76,15.83,.65,.1,iron,12)
        if m.detail:
            m.column(x+.92,11.76,15.93,.2,.06,zinc,10)
            for i in range(5):
                block(x+.15,x+1.69,12.75,12.8,15.15+i*.12,.05,edge)
    block(.67,5.33,5.48,7.95,15.02,.42,edge)
    for i in range(6):
        x = .77+i*.75
        block(x,x+.67,5.58,7.85,15.44,.08,glass("8ba2aa"))
    if m.detail:
        block(.67,5.33,6.68,6.76,15.52,.06,zinc)
    for y in (5.3,7.1,11.6):
        m.column(-5.08,y,18.2,.23,.24,edge,10)
        m.column(-5.08,y,18.44,.31,.09,iron,10)

    # Single sloping gallery light with continuous standing seams.
    block(-7.13,7.67,rear,rear+.25,8.32,.28,edge)
    for x in (-7.08,7.41):
        block(x,x+.24,rear+.25,4.04,8.32,.28,edge)
    block(-5.78,6.36,-11.87,1.83,8.32,.19,iron)
    def slope(x,y):
        return (x,y,8.51+(y+11.87)*.053)
    for a,b in [((-5.78,1.83),(-5.78,-11.87)),((6.36,-11.87),(6.36,1.83)),
                ((6.36,1.83),(-5.78,1.83))]:
        m.quad((*a,8.45),(*b,8.45),slope(*b),slope(*a),edge)
    m.quad(slope(-5.78,-11.87),slope(6.36,-11.87),slope(6.36,1.83),
           slope(-5.78,1.83),glass("647b83"))
    for i in range(13):
        if m.detail or i%3 == 0:
            x = -5.78+12.14*i/12
            m.beam(slope(x,-11.87),slope(x,1.83),.065,edge,4)
    if m.detail:
        for y in (-11.87,-8.45,-5.02,-1.59,1.83):
            m.beam(slope(-5.78,y),slope(6.36,y),.05,zinc,4)
