"""London Towne House. Local +x down West 22nd toward Eighth Avenue."""
from art import brick, glass, metal, room_window

PLACE = dict(name="London Towne House", at=[-74.00151502, 40.74547002],
             angle=-28.91, group="building", view=[0, 0, 23, 18.95, 59, 177],
             detail=100, replace=[[0, 0, 3, 3]])

# Clockwise survey runs, clockwise around each roof. The two terraces take
# the remaining area between the high and low wings at street level.
west = [(-24.15,-15.9), (-24.16,2.75), (-26.22,2.75), (-26.21,13.71),
        (-15,13.71), (-15,12.08), (3.77,12.08), (3.77,-7.2),
        (-7.64,-7.2), (-7.64,-8.41), (-8.76,-9.03), (-10,-9.03), (-10,-15.9)]
east = [(3.77,12.08), (7.16,12), (7.16,9.79), (20.49,9.8), (20.49,12.24),
        (31.13,12.24), (31.14,1.75), (30.01,.81), (30.01,-4.3),
        (26.56,-4.3), (26.56,-8.46), (19.58,-8.46), (19.58,-9.12),
        (18.67,-9.94), (3.77,-9.95), (1.07,-9.95), (1.07,-7.2), (3.77,-7.2)]
front = [west[4], (4.12,13.71), (4.12,14.55), (6.52,14.55), east[1], east[0], west[5]]
back = [east[16], east[15], east[14], (3.78,-15.9)] + west[:7:-1]
ivory = brick("e8e4d9")
coping = "f9f6ec"
steel = metal("a6acae")
slate = metal("464850")


def build(m):
    box = m.box
    for ring, height, cap in [(west,44.2,"d4d1c5"), (east,33.8,"e2dbca"),
                              (front,6.8,"aaa598"), (back,3.8,"948e83")]:
        m.prism(ring[::-1], 0, height, ivory, cap=cap)

    def face(ring, k):
        return m.wall(ring[(k+1) % len(ring)], ring[k])

    # A narrow kitchen light, paired sashes and wider living room groups.
    def rooms(ring, k, bays, first=1, end=16):
        w = face(ring, k)
        for floor in range(first, end):
            z = 4.39 + (floor-1)*2.64
            for j,(s,n) in enumerate(bays):
                width = (.83,1.77,2.57,3.5,4.32)[n-1]
                tint = ("536879","465867","70818a","627582")[(floor*7+j*3+k)%4]
                w.panel(s,z,width,1.57,room_window(tint,*w.pt(s,z+.785)),.055)
                if m.detail:
                    w.panel(s,z-.07,width+.12,.085,"958f86",.085)
                    w.panel(s,z+.71,width,.055,"d4d3cd",.09)
                    for a in range(1,n):
                        w.panel(s+width*(a/n-.5),z,.07,1.57,"e1dfd6",.1)
                    if n >= 3:
                        w.panel(s,z-.24,.46,.085,"817f78",.065)

    rooms(west,3,[(1.62,2),(4.36,1),(6.77,1),(9.57,2)])
    rooms(west,2,[(1.69,2),(5.33,2),(9.05,2)])
    rooms(west,0,[(1.57,2),(4.57,2),(7.49,2),(10.6,2),(13.67,2),(16.95,2)])
    living = [(2.33,4),(6.89,4),(11.5,4),(16.1,4)]
    rooms(west,5,living,2)
    rooms(front,0,[(s+.35,n) for s,n in living],1,2)
    rooms(west,6,[(2.4,2),(5.7,2),(10.8,1),(15.2,2),(17.9,1)],12)
    rooms(west,7,[(1.85,2),(5.64,3),(9.47,2)],2)
    rooms(west,11,[(1.7,2),(4.85,2)],2)
    rooms(west,12,[(2,2),(5.2,2),(9.2,2),(12.3,2)],6)
    for k,bays in [
        (0,[(1.64,2)]), (2,[(1.63,2),(5,4),(9.23,4),(12.35,1)]),
        (4,[(1.6,2),(4.54,2),(7.1,1),(9.33,2)]),
        (5,[(1.6,2),(5.4,3),(8.84,2)]), (7,[(2.54,2)]),
        (9,[(2,2)]), (10,[(1.6,2),(4.87,3)]),
        (13,[(1.43,2),(4.67,3),(8.3,2),(11.18,2),(13.6,2)])]:
        rooms(east,k,bays,1,12)

    # Ninth Avenue shops turn the corner. Break up the glazing with piers.
    for k,count in [(0,5),(1,1),(2,3),(3,3)]:
        w = face(west,k)
        size = w.length/count
        w.box(w.length/2,2.96,w.length,.16,.69,slate,.06)
        for i in range(count):
            s = size*(i+.5)
            w.panel(s,.22,size-.37,2.71,glass("354650"),.07)
            if m.detail:
                w.box(s,2.47,size-.32,.18,.09,steel,.11)
                for d in [-1,1]:
                    w.panel(s+d*size*.22,.23,.085,2.64,steel,.14)
        w.box(w.length/2,3.65,w.length,.39,.15,coping,.13)

    # Recess between the two east returns. Dark stone portal and folded hood.
    wall = face(east,2)
    wall.panel(6.7,0,13.2,3.66,coping,.06)
    wall.panel(9.63,.06,7.13,3.34,"28262a",.12)
    for s in [1.56,4.42,6.98,8.45,9.92]:
        wall.panel(s,.15 if s>6 else .74,1.39 if s>6 else 2.3,
                   2.82 if s>6 else 1.87,glass("465059"),.18)
    wall.box(9.6,3.17,7.4,2.78,.27,steel,1.39)
    wall.box(9.6,3.44,7.46,2.83,.065,coping,1.4)
    wall.box(3.67,0,6.9,.95,.41,slate,.54)
    wall.box(3.67,.41,6.81,.81,.36,"647043",.54)
    for w in [face(east,4),face(front,0)]:
        for j in range(3):
            w.panel(1.8+3.25*j,.76,2.18,1.93,glass("566671"))
    face(front,0).panel(15.35,.1,4.65,2.97,"4a4846")
    if m.detail:
        for j in range(9):
            face(front,0).panel(15.35,.25+.31*j,4.6,.045,"868481",.08)
        for s in [7.3,10.5]:
            for d in [.36,2.44]:
                wall.box(s,0,.06,.06,.93,steel,d)
            wall.box(s,.93,.07,2.15,.07,steel,1.4)

    # Western communal terrace wraps the tank and the low service house.
    deck = [(-25.98,3),(-25.98,13.49),(-15.22,13.49),(-15.22,11.85),
            (3.54,11.85),(3.54,-1.8),(-6.63,-1.8),(-6.63,4.4),(-20,4.4),(-20,3)]
    m.prism(deck[::-1],44.2,44.29,"ba8975")
    box(-10.65,.33,44.2,8.22,7.42,5.7,ivory,top="716c66")
    box(-3.6,-.05,44.2,5.88,3.48,2.7,ivory,top="b7b3a9")
    for x in [-14.52,-6.78]:
        box(x,.33,49.9,.48,7.42,3.9,ivory)
    for y in [-3.13,3.79]:
        box(-10.65,y,49.9,7.26,.5,3.9,ivory)
    m.column(-11.05,.24,49.9,2.49,3.88,"877764",20)
    m.column(-11.05,.24,53.78,2.66,.78,metal("706b62"),20,.12)
    for ring,h,indices in [(west,44.2,[0,1,2,3,4,5,6,7,8,9,10,11,12]),
                           (east,33.8,range(14)),(front,6.8,range(4)),(back,3.8,[1,2,3])]:
        for k in indices:
            w=face(ring,k)
            w.box(w.length/2,h,w.length,.2,.52,coping,-.1)
    box(14,8.34,33.8,12.8,2.23,.11,"744e46")
    box(25.8,9.52,33.8,10.08,4.63,.11,"744e46")
    for x,y in [(-23,11),(-17,8),(1,8),(1,2),(-4,8)]:
        box(x,y,44.29,2.35,.84,.55,"835c49")
        box(x,y,44.84,2.2,.76,.65,"647447")
    for x,y in [(8,-3),(12,-4),(15,-3),(18,3),(24,5),(26,3),(21,-4)]:
        box(x,y,33.8,1.17,1.27,.42,"afa99d")
        m.column(x,y,34.22,.33,.76,steel,8)
        if m.detail:
            m.column(x,y,34.98,.45,.16,"5a5e5c",8)
    if m.detail:
        for x in [-20,-17,-14]:
            box(x,-11,44.2,2,2.6,.93,"a8a59e")
            m.column(x,-11,45.13,.74,.12,slate,12)
        for x in [-21,-18,-15,-12,-9]:
            box(x,9,44.29,1.94,.75,.36,"e7d6bf")
            box(x-.72,9,44.65,.48,.75,.37,"f6ebd6")
