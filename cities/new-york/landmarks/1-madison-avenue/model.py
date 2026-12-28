"""One Madison Avenue, looking across 23rd Street from the park side."""
from art import ashlar, glass, metal, room_window

PLACE = dict(name="One Madison Avenue", at=[-73.98688922, 40.74088217],
             group="building", angle=-29.1, replace=[[0, 0, 6, 6]],
             view=[-5, 0, 65, 17.38, 53, 105], detail=80)

# NYC BUILDING, in a frame nearly parallel to the cross streets
PLAN = [(-68.780,-29.868), (-67.811,-29.866), (-39.384,-29.802),
        (-39.395,-24.944), (-0.419,-24.857), (31.013,-24.787),
        (31.024,-29.646), (60.325,-29.580), (60.194,30.200),
        (60.194,30.239), (57.725,30.233), (8.600,30.124),
        (5.085,30.116), (-8.028,30.087), (-43.371,30.008),
        (-42.550,8.131), (-68.863,8.072), (-68.788,-26.103)]
stone = ashlar("e1d9c8")
steel = metal("394450")
rim = metal("a3b2b6")
dark = glass("263643")


def corner(x,y):
    return (-55.924+x+.000873*y, 18.989+y-.000873*x)


def joint(east, south, relief=False):
    # Fit just the hidden return to the assembled clock tower. Axes differ
    # by .05 degrees. Allow a few mm for the two mesh quantization grids.

    # End the masonry on the quantized face of the 24th St connector.
    ring = PLAN[:11] + [(8.63,30.125),(5.07,30.08),PLAN[13],corner(east,11.03)]
    if relief:
        # Recess the return for the piers and glazing between them.
        for a,b,depth in [(10.5,9.9,13.39),(9.03,4.31,13.15),
                          (3.75,3.15,13.39),(2.36,-2.36,13.15),
                          (-3.15,-3.75,13.39),(-4.31,-9.03,13.15),
                          (-9.9,-10.5,13.39)]:
            if depth == east:
                continue
            ring.extend([corner(east,a),corner(depth,a),corner(depth,b),corner(east,b)])
    ring.append(corner(east,-south))
    if relief:
        for a,b,depth in [(12.13,11.53,11.76),(10.31,4.93,11.525),
                          (4.24,3.64,11.76),(2.69,-2.69,11.525),
                          (-3.64,-4.24,11.76),(-4.93,-10.31,11.525),
                          (-11.53,-12.13,11.76)]:
            if depth == south:
                continue
            ring.extend([corner(a,-south),corner(a,-depth),corner(b,-depth),corner(b,-south)])
    return ring + [corner(-12.925,-south),PLAN[-1]]


def podium(m):
    # Both nominal and terrain-adjusted elevations lie within these pockets.
    base = joint(13.055,11.425)
    # Shallow clearance behind the clock tower's lower arcade panels.
    arcade = base[:15] + [corner(13.055,9.3),corner(13.105,9.3),
              corner(13.105,-9.3),corner(13.055,-9.3),base[15],
              corner(10.3,-11.425),corner(10.3,-11.48),
              corner(-10.3,-11.48),corner(-10.3,-11.425)] + base[16:]
    belt = joint(13.365,11.67)
    upper = joint(13.055,11.425,True)
    m.prism(arcade,0,14.55,stone)
    m.prism(belt,14.55,16.15,stone)
    m.prism(joint(13.39,11.76),16.15,17.2,stone,cap=False)
    # Between the belts and roof leave room for continuous thin spandrel
    # panels. Return to the pier-by-pier fit above the last panel.
    recessed = joint(13.15,11.525,True)
    m.prism(recessed,17.2,36,stone,cap=False,bottom=True)
    m.prism(upper,36,38,stone,cap="c7c1b4")
    # Two projecting ends, a deep lobby frontage and the Madison curtain bay
    for a,b,n in [(0,2,5),(2,3,1),(3,5,13),(5,6,1),(6,7,5),
                  (7,9,11),(9,14,19),(16,0,7)]:
        w = m.wall(base[a], base[b])
        L = w.length
        pitch = (L-1.5)/n
        spans = [(0,51.45),(55.25,L)] if a == 9 else [(0,L)]
        for left,right in spans:
            center = (left+right)/2
            w.box(center, 37.7, right-left, .42, .68, "eee6d7")
            w.panel(center, 0, right-left, .52, "918c83")
            w.panel(center, 9.55, right-left, .19, "aea899")
        west = a == 16
        for i in range(n):
            s = .75 + pitch*(i+.5)
            if (west and i < 3) or (a == 9 and abs(s-53.35)<4.2):
                continue
            width = pitch*(.32 if i in (0,n-1) else .56)
            w.panel(s, 10, width+.26, 26.15, steel)
            for j in range(7):
                z = 10.12 + j*3.72
                w.panel(s,z,width,2.91,room_window("425865",*w.pt(s,z)),.12)
            if m.detail:
                w.panel(s-width/2,10,.15,26,"19212b",.18)
                w.panel(s+width/2,10,.13,26,rim,.18)
            if (a == 0 and i < 3) or (a == 3 and 5 <= i <= 7):
                continue
            w.panel(s,.35,pitch-.95,8.1,steel)
            if m.detail:
                w.panel(s,.46,pitch-1.3,5.1,dark,.14)
                w.panel(s,6.52,pitch-1.4,1.85,glass("62747c"),.14)
                w.panel(s,.5,.14,5.1,rim,.22)
        if a in (0,3,16):
            s = L/2 if a == 3 else .75+pitch*1.5
            width = pitch*3-.52
            h = 36 if west else 8.8
            w.panel(s,.1,width,h,glass("38556a"),.24)
            for i in range(1,6):
                w.panel(s+width*(i/6-.5),.12,.14,h,steel,.34)
            w.panel(s,5.28,width,.92,steel,.36)
            if west:
                for j in range(8):
                    w.panel(s,9.72+j*3.72,width,.18,steel,.4)
            for sign in (-1,1):
                w.box(s+sign*width*.17,0,.74,.88,8.7,steel,.55)
            if a:
                w.box(s,5.24,width,3.5,.34,metal("655548"),1.88)
            w.panel(s,.1,4,4.25,dark,.42)
            w.panel(s,0,.22,4.35,rim,.52)


def build(m):
    podium(m)
    # Garden levels and exposed transfer truss
    m.box(5,3,38,84,34,11.8,glass("354a55"))
    if m.detail:
        for wall in m.walls([(-37,-14),(47,-14),(47,20),(-37,20)]):
            for i in range(round(wall.length/3)):
                wall.panel(1.4+i*3,38,.16,11.7,rim,.14)
    for z in (43.7,49.3):
        m.box(5,2,z,88,38,.46,steel)
    for i in range(9):
        x = -37+i*9.33
        m.box(x,-15,38,.75,1,11.3,steel)
        for side in (-1,1):
            m.beam((x+4.66,-15,38.1),(x+4.66+side*4.6,-15,43.8),.48,steel,4)
    for x,y,d in [(-57,-26,16),(-65,-10,4),(-9,-22,53),(43,-26,20),(1,27,65)]:
        m.box(x,y,38,d,1.6,.6,"89796b")
        m.box(x,y,38.6,d,1.43,.77,"688052")
    if m.detail:
        # Low planting groups leave the glazed Madison return visible.
        for x,y in [(-59,-17),(-53,-17),(-49,-7),(-46,1),(52,14),(52,7)]:
            m.box(x,y,38,4,2,.48,"938571")
            m.box(x,y,38.48,3.8,1.85,.95,"748b58")
            m.column(x-.6,y,39.4,1.15,1.38,"577146",7,upper=.72)
    # Projected blue front, secondary returns flanking the north service core
    slab = [(-38,-18),(49,-18),(49,4),(43,4),(43,19),(21,19),
            (21,22),(-22,22),(-22,18),(-32,18),(-32,4),(-38,4)]
    m.prism(slab,49.8,122,glass("507387"),cap="d3d6d3",bottom=True)
    for k,(w,n) in enumerate(zip(m.walls(slab),[18,5,1,3,5,0,0,0,2,3,1,5])):
        L=w.length
        if not n:
            w.panel(L/2,49.9,L,72,metal("939696"))
            if m.detail:
                for j in range(1,15):
                    w.panel(L/2,50+j*4.8,L,.11,steel,.13)
            continue
        pitch=L/n
        for i in range(n):
            s=pitch*(i+.5)
            for j in range(15):
                z=50.2+j*4.8
                color = ("779eb2","81a9be","7199af")[(i+2*k)%3]
                paint=room_window(color,*w.pt(s,z))
                w.panel(s,z,pitch-.17,3.65,paint,.105)
        if m.detail:
            for i in range(n*3+1):
                w.panel(i*pitch/3,49.85,.145 if i%3==0 else .075,72,steel,.21)
            for j in range(16):
                w.panel(L/2,50+j*4.8,L,.14,steel,.18)
        w.panel(L/2,121.55,L,.39,rim,.25)
    # Rooftop amenity level behind a continuous glazed parapet
    m.box(4,1,122,76,32,8,glass("496b80"),top="d3d6d3")
    for w in m.walls([(-34,-15),(42,-15),(42,17),(-34,17)]):
        w.panel(w.length/2,129.4,w.length,.55,rim,.15)
        if m.detail:
            for i in range(1,round(w.length/2)):
                w.panel(i*2,122,.12,7.4,steel,.14)
    # Open fan well, louvered south screen, circular west landing and east frame
    m.box(-1,9,130,38,15,8.5,metal("838987"),top="384650")
    for x,y,b,d in [(-1,1.6,38,.4),(-1,16.4,38,.4),(-19.8,9,.4,14),(17.8,9,.4,14)]:
        m.box(x,y,138.5,b,d,3.5,rim)
    sides = 12 if m.detail else 5
    for i in range(6):
        x=-16+6*i
        m.column(x,9,138.5,2.85,1.4,rim,sides,cap="394450")
        if m.detail:
            m.column(x,9,139.9,2.42,.2,steel,sides)
        if m.detail:
            m.column(x,9,140.1,.65,.27,rim,8)
    m.box(0,-6,130,38,8,4.4,steel)
    if m.detail:
        for j in range(7):
            m.box(0,-10.15,130.4+j*.55,38,.35,.13,rim)
    m.column(-29,-6,130,5,.46,"aaa99e",16 if m.detail else 8)
    m.column(-29,-6,130.46,4.5,.14,"dedbcf",16 if m.detail else 8)
    m.box(31,-6,130,20,11,2.2,metal("727f84"))
    for i in range(5):
        x=21+5*i
        m.box(x,-6,132.2,.4,11,2,rim)
        if m.detail and i<4:
            m.beam((x,-11,134),(x+5,-1,134),.21,rim,4)
