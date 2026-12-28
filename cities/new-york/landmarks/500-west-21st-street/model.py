"""500 West 21st. Local y runs uptown along Tenth Avenue."""
from math import sin, cos, pi
from art import glass, clear_glass, room_window, metal, lit

PLACE = dict(name="500 West 21st Street", at=[-74.00563499, 40.74625048],
             angle=-28.89, group="building", detail=52,
             view=[0, 0, 11, 19.02, 60, -109], replace=[[0, 0, 5, 5]])

stone = "eee7db"
steel = metal("343943")
edge = metal("50545b")
paver = "c9beb0"
X, Y = 14.91, 27.79
back, step = X - 21.336, -Y/2


def build(m):
    # A full retail plinth carries the garden between the flats and the viaduct.
    base = [(-X,-Y), (X,-Y), (X,Y), (-X,Y)]
    m.prism(base, 0, 4.3, stone, cap="838977")
    south, avenue, north, west = m.walls(base)
    for wall, count in [(south,4), (avenue,8), (north,4)]:
        spacing = wall.length/count
        for i in range(count):
            s = (i+.5)*spacing
            lobby = wall is north and i == 2
            garage = wall is north and i == 3
            width = spacing-.84
            wall.panel(s, .09, width+.2, 3.83, steel)
            wall.panel(s, .18, width, 3.58, room_window(
                "988e81" if garage else "86a4ad", *wall.pt(s,.18)), .08)
            if m.detail:
                divisions = 9 if lobby else 3 if garage else 4
                for k in range(1, divisions):
                    wall.panel(s+width*(k/divisions-.5), .14, .09, 3.66, steel, .13)
                for z in ([1,2,3] if garage else [3.13]):
                    wall.panel(s,z,width,.09,steel,.15)
                wall.panel(s-spacing/2+.19,0,.38,1.05,"beafa1",.06)
            if lobby:
                wall.box(s,3.65,spacing+.45,1.85,.29,steel,.83)
                for sign in [-1,1]:
                    wall.box(s+sign*(width/2+.25),2.28,.15,.19,.83,lit("ffdda6"),.16)

    # Three-storey grids, with continuous steel fins between casements.
    def grid(w, groups, z, height, floors=3):
        pitch = w.length/groups
        for j in range(groups):
            center = pitch*(j+.5)
            span = pitch-.72
            units = 3 if pitch > 6 else 2
            u = span/units
            w.panel(center,z+.24,span,height-.48,steel)
            for k in range(floors):
                h = (height-.48)/floors
                sill = z+.32+k*h
                for i in range(units):
                    s = center+u*(i-(units-1)/2)
                    tint = ("537282","465e70","617a89")[(i+j+k)%3]
                    w.panel(s,sill,u-.13,h-.18,room_window(tint,*w.pt(s,sill)),.082)
                if m.detail:
                    for f in (.23,.75):
                        w.panel(center,sill+f*(h-.18),span,.045,edge,.119)
            if m.detail:
                for i in range(units):
                    w.panel(center+u*(i-(units-1)/2),z+.25,.052,height-.5,edge,.14)
                    if i:
                        w.box(center-span/2+i*u,z+.15,.108,.22,height-.30,steel,.145)
                w.box(center,z+.18,span,.19,.095,edge,.11)

    lower = [(back,-Y),(X,-Y),(X,Y),(back,Y)]
    upper = [(back,step),(X,step),(X,Y),(back,Y),
             (back,18),(3,18),(3,6),(back,6)]
    for ring, z, counts in [(lower,4.3,[3,8,3,8]), (upper,12.73,[3,6,3,2,2,2,2,3])]:
        m.prism(ring,z,z+8.43,stone,cap=paver)
        for w,n in zip(m.walls(ring),counts):
            grid(w,n,z,8.43)

    # Dark penthouse with curved returns and a slim projecting metal cornice.
    def sweep(y, start):
        return [(11.05+2.68*cos(start+i*pi/12),y+2.68*sin(start+i*pi/12))
                for i in range(7)]
    crown = [(-5.65,step+1.1),(6,step+1.1)] + sweep(step+3.1,-pi/2)
    crown += sweep(Y-3.1,0) + [(6,Y-1.1),(-5.65,Y-1.1),
                              (-5.65,18.6),(3.45,18.6),(3.45,5.4),(-5.65,5.4)]
    m.prism(crown,21.16,24.38,steel,cap=paver)
    for w in m.walls(crown):
        n = max(1,round(w.length/2.15))
        width = w.length/n
        for i in range(n):
            s = (i+.5)*width
            w.panel(s,21.29,width-.09,2.62,room_window("465e70",*w.pt(s,21.29)))
            if m.detail:
                w.panel(s,21.29,.05,2.62,steel,.09)
        if m.detail:
            w.box(w.length/2,24,w.length,.18,.28,edge,.07)
            w.panel(w.length/2,23.45,w.length,.064,steel,.095)
        for i in range(3,n,3):
            w.box(i*width,21.16,.55,.53,3.37,stone,.09)

    # Garden parapets and the planted south terrace.
    for w,z in [(west,4.3),(m.wall((-X,-Y),(back,-Y)),4.3),
                (m.wall((back,Y),(-X,Y)),4.3),
                (m.wall((back,-Y),(X,-Y)),12.73),
                (m.wall((X,-Y),(X,step)),12.73),
                (m.wall((back,step),(back,-Y)),12.73)]:
        w.panel(w.length/2,z,w.length,.89,clear_glass("91a8aa"))
        w.box(w.length/2,z+.89,w.length,.1,.08,steel)
        if m.detail:
            n = round(w.length/2)
            for i in range(n):
                w.panel((i+.5)*w.length/n,z,.07,.89,edge,.09)
    for x,y,z,w,d in [(-10.8,0,4.3,6.8,53),(.8,-23.9,12.73,13,6)]:
        m.box(x,y,z,w,d,.32,"687751")
        for i in range(5 if z>10 else 15):
            a = x if z<10 else x+(i-2)*2.4
            b = y+(i-7)*3.45 if z<10 else y
            r = 1.12+.17*(i%4)
            color = ["557448","789359","637d50"][i%3]
            if m.detail:
                m.column(a,b,z+.32,.105,1.45,"685444",5)
                m.ellipsoid(a,b,z+1.85,r,r*.85,r*1.15,color,7,4)
            else:
                m.column(a,b,z+.32,r,r*1.65+.23,color,6,.55)

    # Low trellis and planters on the quieter side of the terrace.
    if m.detail:
        for x in (-4,1):
            for y in (-20,-16):
                m.box(x,y,12.73,.12,.12,2.37,steel,top=False,bottom=False)
            # Seat the slats at 15.28 with a small projection past each post.
            m.box(x,-18,15.10,.18,4.20,.18,steel)
        for i in range(11):
            m.box(-1.5,-20+i*.4,15.28,5.3,.14,.13,edge)
        for x in (6,10):
            m.box(x,-16,12.73,3.6,.85,.45,"9b9386")
            m.box(x,-16,13.18,3.45,.74,.55,"65824c")

    # Mechanical enclosure, fan bank, raised service runs and exhausts.
    m.box(2,-3,24.38,4.8,12,2.82,edge,top="aaa69f")
    if m.detail:
        for side in (-1,1):
            for i in range(7):
                m.box(2+side*2.4,-3,24.7+i*.37,.14,11.8,.11,steel)
        m.box(2,-3,27.2,4.52,11.65,.08,"c8c1b5")
        for y in (-6,-2,2):
            m.box(2,y,27.28,2.6,1.7,.12,edge)
    else:
        m.box(2,-3,27.2,4.52,11.65,.2,"c8c1b5")
    m.box(-2.7,-3,24.38,4.3,11,1.28,steel)
    for y in (-6.7,-3,.7):
        for x in (-3.67,-1.73):
            m.column(x,y,25.66,.79,.16,edge,10,cap="232931")
            if m.detail:
                m.column(x,y,25.82,.24,.08,"999896",8)
    m.box(1,22,24.38,11,1.35,.72,"9e978d")
    m.box(6,-1,24.38,1.12,15,.57,"a19c95")
    for x,y in [(7,19),(8,12),(9,2),(2,-10)]:
        m.box(x,y,24.38,1.7,2,1.03,"d6cec1",top=edge)
