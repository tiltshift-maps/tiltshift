"""Oppenheim Collins, Fulton at Lawrence. Local y runs up Lawrence."""
from math import cos, sin, pi
from art import ashlar, metal, glass, room_window

PLACE = dict(name="Oppenheim Collins Building", group="building",
             at=[-73.9858636, 40.69128544], angle=-2.769,
             replace=[[0, 0, 4, 4]], view=[-8, -8, 11, 18.92, 58, 72])

# Clockwise from the start of the straight Fulton wall to Lawrence.
BEND = [(-22.599,-21.348),(-23.266,-21.179),(-23.916,-20.951),
        (-24.544,-20.666),(-25.144,-20.327),(-25.713,-19.937),
        (-26.245,-19.497),(-26.736,-19.012),(-27.182,-18.486),
        (-27.581,-17.923),(-27.928,-17.327),(-28.22,-16.702),
        (-28.456,-16.055),(-28.624,-15.634),(-28.951,-14.905),
        (-29.13,-14.417),(-29.523,-13.08)]
WEST = (-29.526,24.879)
TIP = (8.075,-35.01)
EAST = (36.331,-9.118)
BACK = (36.329,19.947)
STONE = ashlar("b7b4ae")
TRIM = "d3cec2"
IRON = metal("524e49")
SHADOW = "393838"
BRONZE = metal("85796a")


def bay(m, wall, x, width, index):
    # Two stacked Chicago windows in one iron frame, then paired attic lights.
    p = wall.panel
    w = width*.75
    p(x, 7.3, w+.3, 10.55, SHADOW, .05)
    for level, z in enumerate((7.54, 13.25, 20.18)):
        paint = room_window(("57717b", "70868a", "516978")[(index+level)%3],
                            *wall.pt(x, z))
        if level == 2:
            p(x, 20, w+.28, 2.86, "68635d", .05)
            for side in (-1,1):
                p(x+side*w*.26, z, w*.44, 2.45, paint, .105)
            if m.detail:
                wall.box(x,20,.19,.2,2.8,TRIM,.115)
            continue
        if index in (12,14):
            p(x,z,w,4.2,IRON,.11)
            if m.detail:
                for j in range(12):
                    p(x,z+.12+j*.34,w,.12,"262a2c",.16)
        else:
            p(x,z,w,4.2,paint,.11)
            if m.detail:
                for dz in (.99,2.93):
                    p(x,z+dz,w,.09,IRON,.17)
                for side in (-1,1):
                    wall.box(x+side*w*.28,z,.12,.16,4.2,IRON,.16)
                    wall.box(x+side*w*.28,z+3.92,.2,.22,.23,BRONZE,.19)
    if not m.detail:
        p(x,11.81,w+.08,1.32,IRON,.16)
        return
    wall.box(x,11.81,w+.08,.24,1.32,IRON,.11)
    if m.detail:
        for side in (-1,1):
            wall.box(x+side*(w/2+.14),7.26,.17,.34,10.68,STONE,.16)
        wall.box(x,17.8,w+.54,.34,.21,TRIM,.14)
        for j in range(10):
            p(x+w*(j-4.5)/10,12.41,w*.075,.56,"857f74",.25)
        for z in (11.88,12.21,13.01):
            wall.box(x,z,w+.2,.37,.1,BRONZE,.16)
        # Open balustrade with square end blocks and turned stone pickets.
        for j in range(7):
            s = x+w*(j-3)/7
            wall.box(s,19.84,.105,.15,.82,TRIM,.55)
            wall.box(s,20.09,.19,.21,.23,STONE,.55)
        for j in range(5):
            wall.box(x+width*(j-2)/5,18.55,.28,.68,.45,TRIM,.34)
        wall.box(x+width*.43,19.85,width*.24,.3,.85,STONE,.52)
        wall.box(x+width*.43,24.1,.57,.44,.82,TRIM,.05)


def store(m, wall, x, width, n, door, surround, fascia, z=5.22):
    if m.detail:
        wall.box(x,0,width,.21,7.22,surround,.095)
        wall.box(x,z,width-.04,.38,7.32-z,fascia,.32)
    else:
        wall.panel(x,0,width,7.22,surround,.07)
        wall.panel(x,z,width-.04,7.32-z,fascia,.21)
    if not n:
        return
    step = (width-.52)/n
    for i in range(n):
        s = x+(i-(n-1)/2)*step
        sill = .08 if i == door else .42
        wall.panel(s,sill,step-.24,z-sill-.28,
                   room_window("395560",*wall.pt(s,sill)),.244)
        if m.detail:
            wall.box(s,3,step-.19,.1,.14,IRON,.27)
            wall.box(s,.09,.08,.12,z-.36,IRON,.27)
            if i == door:
                for side in (-1,1):
                    wall.box(s+.16*side,1,.05,.15,.72,TRIM,.35)
            else:
                wall.box(s,.04,step-.08,.3,.34,SHADOW,.18)


def crown(m, wall):
    length = wall.length
    x = length/2
    for z, depth, h, paint in [(18.96,.86,.38,IRON),(19.34,1,.46,TRIM),
                               (20.62,.75,.2,STONE),(23.21,.58,.48,TRIM),
                               (23.69,.31,.86,STONE),(24.55,.46,.16,TRIM)]:
        wall.box(x,z,length,depth+.22,h,paint,(depth-.22)/2)
    if m.detail:
        for z,d,h,paint in [(7.18,.36,.15,TRIM),(18.34,.34,.21,IRON),
                            (19.45,1.04,.1,BRONZE),(23.04,.4,.14,SHADOW),
                            (24,.34,.26,"978f80")]:
            wall.box(x,z,length,d,h,paint,d/2)


def north_wall(m, west):
    # Use the union of both 388 Bridge meshes so the two LODs can switch
    # independently. The survey line rounds to 19.945 on the 5 mm grid.
    face = 19.945
    east = BACK[0]
    def skin(a,b,lo,hi):
        m.quad((*b,lo),(*a,lo),(*a,hi),(*b,hi),STONE)

    def course(lo,hi,pockets=(),floor=True,ceiling=True):
        left = (west,face)
        for path in pockets:
            a,b = (path[0][0],face),(path[-1][0],face)
            skin(left,a,lo,hi)
            outline = [a]+path+[b]
            for u,v in zip(outline,outline[1:]):
                skin(u,v,lo,hi)
            if floor:
                m.cap(outline,lo,STONE)
            if ceiling:
                m.cap(outline,hi,STONE)
            left = b
        skin(left,(east,face),lo,hi)

    # Five glazing panels, narrow mullions and four deeper intermediate piers.
    def bays(transom=False):
        for i in range(5):
            x = 13.72+4.5*i
            y = 19.90-.0075*i
            if transom:
                yield [(x,y-.09),(x+3.67,y-.095)]
            else:
                yield [(x,y),(x+1.75,y),(x+1.75,y-.055),
                       (x+1.92,y-.055),(x+1.92,y-.005),(x+3.67,y-.005)]
            if i<4:
                yield [(x+3.755,y-.185),(x+4.415,y-.185)]

    course(0,.335)
    course(.335,4.405,bays(),ceiling=False)
    course(4.405,4.59,bays(True),False,False)
    for upper,lower in zip(bays(),bays(True)):
        if len(upper)>2:
            for z in (4.405,4.59):
                m.cap(lower+upper[::-1],z,STONE)
    course(4.59,6.09,bays(),floor=False)
    # Sloped ends follow the returns of the three projecting belts.
    base = 6.09
    for lo,hi,x0,x1,y in [(6.27,6.625,13.02,36.12,19.675),
                          (10.83,11.175,13.25,35.89,19.90),
                          (14.465,15.21,13.11,36.03,19.765)]:
        course(base,lo)
        course(lo,hi,[[(x0,19.94),(13.3,y),(35.81,y-.035),(x1,19.94)]])
        base = hi
    course(base,23.9)


def build(m):
    start = BEND[::-1]+[TIP,(8.073,-9.118),EAST]
    end = [(-7.714,19.947),(-7.714,22.759),(-20.928,22.759),
           (-20.928,24.88),WEST]
    ring = start+[BACK]+end
    m.cap(ring,23.9,"ada89f")
    perimeter = end+start+[BACK]
    for a,b in zip(perimeter,perimeter[1:]):
        m.quad((*a,0),(*b,0),(*b,23.9),(*a,23.9),STONE)
    north_wall(m,end[0][0])
    f = m.wall(BEND[0],TIP)
    l = m.wall(WEST,BEND[-1])
    b = m.wall(EAST,BACK)
    for wall,n,offset in [(f,8,0),(l,9,8),(b,7,17)]:
        crown(m,wall)
        span = wall.length/n
        for i in range(n):
            bay(m,wall,(i+.5)*span,span,i+offset)
    sand = ashlar("b5a28c")
    blue = metal("418fa1")
    store(m,f,6.3,12.6,3,1,sand,blue,5.08)
    store(m,f,16.75,8.3,2,1,TRIM,"c5c1bc")
    store(m,f,(20.9+f.length)/2,f.length-20.9,3,1,IRON,"343638")
    store(m,l,6,12,4,2,"968579","685e56")
    store(m,l,15,6,2,1,"716a63","433e40")
    store(m,l,(18+l.length)/2,l.length-18,0,None,sand,"793d46")
    store(m,b,7,14,4,1,"978777","59514c")
    store(m,b,(14+b.length)/2,b.length-14,4,2,"867f77","374951")
    # Wrap display base and entablature continuously around the radius.
    # Sweep courses on common normals to keep the round cornice seamless.
    path = BEND[::-1]
    normals = [m.wall(path[max(i-1,0)],path[min(i+1,16)]) for i in range(17)]
    def offset(i,d,z):
        x,y = path[i]
        return (x+d*normals[i].sn,y-d*normals[i].cs,z)
    profile = [(0,18.96),(.86,18.96),(.86,19.34),(1,19.34),(1,19.8),
               (0,19.8),(0,20.62),(.75,20.62),(.75,20.82),(0,20.82),
               (0,23.21),(.58,23.21),(.58,23.69),(.31,23.69),(.31,24.55),
               (.46,24.55),(.46,24.71),(-.22,24.71),(-.22,23.9)]
    if not m.detail:
        profile = [(0,19),(.9,19),(.9,19.8),(0,19.8),(0,23.21),
                   (.42,23.21),(.42,24.71),(-.22,24.71),(-.22,23.9)]
    for i in range(16):
        for k,(a,c) in enumerate(zip(profile,profile[1:])):
            if k in ((5,9) if m.detail else (3,)):
                continue
            m.quad(offset(i,*a),offset(i+1,*a),offset(i+1,*c),offset(i,*c),
                   IRON if k<2 else STONE if k==13 else TRIM)
        w = m.wall(BEND[i+1],BEND[i])
        mid = w.length/2
        if not m.detail:
            w.panel(mid,0,w.length+.03,5.08,sand,.08)
            w.panel(mid,5.08,w.length+.08,2.24,
                    blue if i<4 else "354258" if i<12 else "793d46",.21)
            continue
        w.box(mid,0,w.length+.05,.28,5.08,sand,.09)
        w.box(mid,5.08,w.length+.12,.5,2.24,
              blue if i<4 else "354258" if i<12 else "793d46",.24)
    for i,j in [(0,3),(3,11),(11,16)]:
        w = m.wall(BEND[j],BEND[i])
        # Move the flat frame forward to clear the arc behind it.
        face = m.wall(w.xy(0,.49 if i==3 else .13),w.xy(w.length,.49 if i==3 else .13))
        bay(m,face,face.length/2,face.length,25+i)
    crest = m.wall(BEND[10],BEND[4])
    for width,h,out in [(3.9,.42,.22),(3.1,.84,.33),(2.25,1.18,.44)]:
        crest.box(crest.length/2,24.18,width,.56,h,TRIM,out)
    if m.detail:
        for j in range(16):
            t = j*pi/8
            crest.box(crest.length/2+.62*cos(t),24.39+.62*sin(t),
                      .21,.18,.21,BRONZE,.78)
    if m.detail:
        # Repairs to the roof membrane run in two directions at the corner.
        m.cap([(-18,-22),(-11,-25),(-2,-4),(-9,-1)],23.96,"c4bfb4")
        m.cap([(-24,6),(-10,6),(-10,17),(-24,17)],23.96,"bbb7ae")
        for i in range(12):
            y = -19+i*1.89
            x = -16+i*.8
            m.quad((x,y,24),(x+5.5,y-2.45,24),(x+5.5,y-2.4,24),
                   (x,y+.05,24),"a29e96")
    roof(m)


def roof(m):
    def block(x,y,u,v,z,base=23.9):
        m.box((x+u)/2,(y+v)/2,base,u-x,v-y,z-base,"968e82",
              top="c3bdb2",bottom=False)
        if m.detail and z < 30.9:
            for k in range(1,int((v-y)/1.5)):
                m.box((x+u)/2,y+1.5*k,z,u-x,.05,.035,"958f87")
    m.prism([(-27.34,17.97),(-7.52,17.97),(-7.52,19.947),
             (-7.714,19.947)]+[(-7.714,22.759),(-20.928,22.759),
             (-20.928,24.88),(-27.34,24.88)],23.9,26.9,"988f82","a9a39a")
    block(-.49,2.25,10.86,19.94,28.2)
    block(1.28,8.4,8.35,14.87,30.9,28.2)
    block(14.94,-2.33,29,14.81,30.3)
    m.prism([(14.7,14.81),(31.23,14.81),(31.23,16.55),
             (33.83,16.55),(33.83,19.93),(14.7,19.93)],23.9,28.4,"978e83","aaa69d")
    block(30.41,-9.118,33.85,-4.04,27.9)
    block(9.97,-8.2,15.28,-4.13,28.3)
    for x,y,n,rows in [(-26,0,3,4),(-6,12,2,2)]:
        m.box(x+(n-1)*1.07,y+(rows-1)*1.27,23.9,n*2.14,rows*2.54,.32,IRON)
        if not m.detail:
            m.box(x+(n-1)*1.07,y+(rows-1)*1.27,24.22,n*2.14-.3,rows*2.54-.3,
                  1.23,"989793",top="bbb9ae")
            continue
        for i in range(n):
            for j in range(rows):
                u,v = x+i*2.14,y+j*2.54
                m.box(u,v,24.22,1.76,2.13,1.23,metal("989793"),top="ccc9bc")
                if m.detail:
                    m.column(u,v,25.45,.68,.1,SHADOW,10)
                    m.column(u,v,25.55,.21,.08,BRONZE,6)
    if m.detail:
        for x,y in [(-13,-18),(-12,-16),(-14,-15),(-12,-13),(-16,11),(32,10)]:
            m.column(x,y,23.9,.34,1.03,IRON,8)
            m.column(x,y,24.93,.54,.25,"c9c5bd",8)
