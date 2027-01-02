"""Edge's North Sixth and Kent pharmacy corner. Block axes along the two streets."""
from art import brick, glass, metal, room_window

W, E, S = -32.703, 22.581, -17.424
N = 24.263
PLACE = dict(name="Edge Community Apartments – 27 North 6th Street",
             at=[-73.96244275, 40.72015272], angle=-39.494809, group="building",
             view=[-2, -1, 12, 19.06, 47, -18], detail=85, replace=[[0, 0, 3, 3]])

russet, buff = brick("954f40"), brick("ddbf97")
tin, shadow = metal("b6b9b1"), metal("38373a")
roof = "918c87"


def windows(m, wall, pattern, count, height, street=False):
    step = (height-5.58)/count
    pitch = (wall.length-.6)/len(pattern)
    for i, kind in enumerate(pattern):
        s = .3+(i+.5)*pitch
        width = min(pitch-.48, 2.36 if kind == 'T' else 1.21)
        for j in range(count):
            z = 5.08+j*step
            h = step-.61
            tint = room_window("567182", *wall.pt(s,z))
            if m.detail:
                wall.panel(s,z-.08,width+.16,h+.16,shadow,.046)
            wall.panel(s,z,width,h,tint,.089)
            vent = min(.97,width*.88)
            wall.panel(s,z,vent,.49,shadow,.126)
            if m.detail:
                wall.panel(s,z+.49,width,.065,tin,.16)
                wall.panel(s,z-.08,width+.14,.09,tin,.16)
                if kind == 'T':
                    for sign in [-1,1]:
                        wall.panel(s+sign*(vent/2+.034),z,.068,h,tin,.146)
                if street:
                    for k in range(3):
                        wall.panel(s,z+.11+k*.11,vent-.08,.037,"605d59",.153)


def frontage(m,a,b,height,rows,pattern,clay,shops,entry=-1):
    w = m.wall(a,b)
    L = w.length
    w.panel(L/2,0,L,height,clay,0)
    w.panel(L/2,0,L,.62,shadow,.04)
    w.box(L/2,height-.16,L,.28,.16,tin)
    # Return the coping down the inner side of the roof parapet.
    w.panel(L/2,height-.57,L,.41,clay,-.12)
    windows(m,w,pattern,rows,height,True)
    # Ground-floor bays, recessed dark surrounds and an aluminium transom.
    for i in range(shops):
        s = (i+.5)*L/shops
        d = L/shops-.84
        door = i == entry
        bottom = .06 if door else .47
        w.panel(s,bottom,d,3.42-bottom,shadow,.085)
        w.panel(s,bottom+.1,d-.23,3.19-bottom,room_window("384d58",*w.pt(s,1)),.129)
        w.panel(s,2.55,d,.115,tin,.17)
        if m.detail:
            for k in range(1,4):
                w.panel(s+d*(k/4-.5),bottom,.082,3.37-bottom,tin,.174)
            if door:
                for sign in [-1,1]:
                    w.panel(s+sign*.14,1,.06,.69,tin,.225)
    # Pale and dark diaper work, repeated above the shops and beneath the coping.
    light, dark = ("e6cca8","673d33") if clay == russet else ("734337","cdaf87")
    for i in range(len(pattern)):
        s = (i+.5)*L/len(pattern)
        for z in [3.89,height-.94]:
            d = L/len(pattern)-.63
            w.panel(s,z,d,.52,dark,.05)
            if m.detail:
                for k in range(10):
                    for row in range(3):
                        if (k+row)%2:
                            w.panel(s+d*((k+.5)/10-.5),z+row*.173,d/10,.173,light,.098)


def build(m):
    # Roof polygons share tier boundaries. Street skins are supplied by frontage().
    west = [(W,S),(-11.65,S),(-11.65,-11.11),(-6.25,-11.11),(-6.25,1.106),
            (-8.797,1.106),(-8.797,2.445),(-32.709,2.445)]
    middle = [(-11.65,S),(7.42,S),(7.42,-11.56),(20.46,-11.56),(20.46,-2.15),
              (22.577,-2.15),(22.569,N),(9.22,N),(9.22,18.16),(7.83,18.16),
              (7.83,9.75),(9.13,9.75),(9.13,1.106),(-6.25,1.106),
              (-6.25,-11.11),(-11.65,-11.11)]
    corner = [(7.42,S),(E,S),(22.577,-2.15),(20.46,-2.15),(20.46,-11.56),(7.42,-11.56)]
    court = [(-2.53,1.106),(9.13,1.106),(9.13,9.75),(7.83,9.75),(7.83,18.16),
             (9.22,18.16),(9.22,N),(6.273,N),(6.272,25.96),(.12,25.96),
             (.12,23.369),(-2.536,23.369)]
    link = [(-4.42,23.369),(.12,23.369),(.12,25.96),(6.272,25.96),
            (6.272,27.47),(-4.421,27.47)]
    for ring,h,skip in [(west,25.1,[0]),(middle,19.9,[0,5]),(corner,17,[0,1]),
                        (court,4.4,[]),(link,19.7,[])]:
        deck = h if ring in (court,link) else h-.55
        m.cap(ring,deck,roof if ring != court else "b6aa97")
        for i,w in enumerate(m.walls(ring)):
            if i not in skip:
                w.panel(w.length/2,0,w.length,h,russet,0)
                if deck < h:
                    w.box(w.length/2,h-.14,w.length-.04,.18,.14,tin,-.09)
                    w.panel(w.length/2,deck,w.length,.42,russet,-.15)

    fronts = [
        ((W,S),(-18.08,S),25.1,7,'ssTsT',russet,2,1),
        ((-18.08,S),(-11.65,S),25.1,7,'Ts',buff,1,-1),
        ((-11.65,S),(-3.34,S),19.9,5,'ssT',russet,2,-1),
        ((-3.34,S),(7.42,S),19.9,5,'TssT',buff,2,-1),
        ((7.42,S),(E,S),17,4,'TsTsT',russet,3,2),
        ((E,S),(22.577,-2.15),17,4,'TsTs',russet,4,0),
        ((22.577,-2.15),(22.573,12),19.9,5,'sTsT',buff,4,-1),
        ((22.573,12),(22.569,N),19.9,5,'TsTs',russet,3,-1)]
    for i,f in enumerate(fronts):
        frontage(m,*f)
        if i in (0,5):
            continue
        w = m.wall(*f[:2])
        h = min(f[2],fronts[i-1][2])
        w.box(.21,.62,.39,.33,h-.65,russet,.052)
        if m.detail:
            for k in range(int((h-.78)/.32)):
                w.panel(.21,.69+.32*k,.39,.135,"e1c29d",.255)

    m.box(-21.735,S-.81,3.12,4.32,1.75,.14,metal("80999c"))
    for x in [-23.6,-19.87]:
        m.beam((x,S,3.76),(x,S-1.56,3.22),.048,shadow)

    # Residential faces looking into the court and over the pharmacy terrace.
    for ring,index,n,levels,h in [(west,6,8,7,25.1),(west,3,4,7,25.1),
                                  (middle,12,6,5,19.9),(middle,7,2,5,19.9),
                                  (middle,9,3,5,19.9),(middle,11,3,5,19.9)]:
        windows(m,m.wall(ring[index],ring[index+1]),'Ts'* (n//2)+'s'*(n%2),levels,h)
    for a,b,n in [(middle[2],middle[3],4),(middle[3],middle[4],3),
                  (west[1],west[2],2)]:
        w = m.wall(a,b)
        for j in range(n):
            s = w.length*(j+.5)/n
            z = 17.36 if n!=2 else 20.4
            w.panel(s,z,1.45,1.48,room_window("597485",*w.pt(s,z)),.08)

    # Service rooms, paired cooling housings and vented elevator overrun.
    for x,y,d,l,z,h in [(-15.37,-3.04,6.3,10.45,25.1,28.4),
                        (14.93,-4.31,2.28,4.84,19.9,22.9),
                        (15.69,13.54,2.2,5.33,19.9,23.8),
                        (10.88,13.63,2.35,5.02,19.9,24.3)]:
        m.box(x,y,z-.55,d,l,h-z+.55,"aaa39a",top="c1c5c0")
        if m.detail:
            m.box(x,y,h-.16,d+.21,l+.21,.15,tin,top=False)
            for j in range(6):
                m.wall((x-d/2,y-l/2),(x+d/2,y-l/2)).panel(d/2,h-1.3+j*.16,d*.73,.096,shadow,.07)
    for x,y,z in [(-26,-5,25.1),(-21,-13,25.1),(1,-8,19.9),(10,-4,19.9),(17,4,19.9)]:
        m.box(x,y,z-.55,1.92,2.21,1.27,tin)
        if m.detail:
            m.column(x,y,z+.72,.67,.23,shadow,10)
            m.column(x,y,z+.95,.24,.12,tin,8)
