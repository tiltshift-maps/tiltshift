"""Emmet Building, looking into the corner of Madison and East 29th."""
from math import pi, sin, cos
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Emmet Building", at=[-73.98511906, 40.74433567],
             angle=-28.590594, group="building", replace=[[0, 0, 4, 4]],
             view=[-4, 1, 36, 18.86, 43, 99])

stone = ashlar("dfd4bf")
ivory = "f4e9d1"
shade = "b3a38f"
iron = metal("384044")
slate = metal("46505b")
plan = [(-14.162,-15.717), (9.698,-15.717), (9.698,-5.028),
        (16.121,-5.028), (16.121,11.542), (16.122,14.143),
        (13.304,14.143), (-14.161,14.142)]


def arcade(m, w, s):
    # Shallow elliptical arch spanning the paired showroom floors.
    w.panel(s, 47, 5.68, 5.38, iron, .08)
    n = 14 if m.detail else 8
    def point(i, r, depth):
        a = i*pi/n
        return w.pt(s+(2.84+r)*cos(a), 52.38+(1.95+r)*sin(a), depth)
    for i in range(n):
        m.tri(w.pt(s,52.38,.08), point(i,0,.08), point(i+1,0,.08), iron)
        for r, width, color, depth in [(0,.29,ivory,.27),(.29,.11,shade,.24)]:
            m.quad(point(i,r,depth),point(i,r+width,depth),
                   point(i+1,r+width,depth),point(i+1,r,depth),color)
    if m.detail:
        for i in range(2,n,2):
            w.box(s+3*cos(i*pi/n),52.2+2.12*sin(i*pi/n),.32,.25,.44,stone,.29)
        w.box(s,54.03,.56,.52,.82,ivory,.28)


def street(m, w, avenue):
    mid = w.length/2
    groups = [mid-6.14,mid,mid+6.14]
    ends = [2.98,w.length-2.98]
    piers = [.43,mid-9.21,mid-3.07,mid+3.07,mid+9.21,w.length-.43]

    def sash(s,z,width,height,central=False):
        pane = room_window("4b606b" if central else "53616a", *w.pt(s,z))
        if m.detail and not central:
            w.panel(s,z-.12,width+.25,height+.27,"534942",.085)
            w.panel(s,z-.16,width+.38,.13,shade,.21)
        w.panel(s,z,width,height,pane,.15)
        if m.detail:
            w.panel(s,z+height*.48,width,.105,iron,.195)

    # Limestone shopfront with iron mezzanine screens and two end portals.
    for j,s in enumerate(groups):
        w.panel(s,.21,5.4,8.59,iron,.06)
        for k in range(4):
            x = s+(k-1.5)*1.29
            sash(x,.54,1.16,3.12,True)
            sash(x,6.28,1.16,2.29,True)
            if m.detail:
                w.panel(x,3.85,1.13,1.05,glass("67564c"),.17)
                w.panel(x,5.24,1.08,.72,"45564e",.17)
        if avenue and j==2:
            w.box(s,3.64,5.22,.45,.19,iron,.24)
    for j,s in enumerate(ends):
        main = avenue and j==1
        frame = metal("b38b51") if main else iron
        w.panel(s,.02,3.17,5.23,shade if main else iron,.06)
        w.panel(s,.04,2.96,3.4,frame,.13)
        for side in (-1,1):
            w.panel(s+.69*side,.22,1.24,2.92,glass("3c4648"),.2)
            sash(s+.88*side,6.18,1.34,2.38)
        if not main:
            w.panel(s,3.68,2.87,1.35,glass("655950"),.18)
        w.box(s,5.38,3.64,.74,.53,stone,.18)
        if m.detail:
            for k in range(-2,3):
                w.box(s+.65*k,5.02,.29,.44,.48,ivory,.22)
    for i,s in enumerate(piers):
        strong = i in (0,1,4,5)
        w.box(s,0,1.03,.62,9,stone,.12)
        if m.detail:
            for d in (-.32,0,.32):
                w.box(s+d,.55,.19,.19,7.61,"928f78" if not strong else ivory,.45)
            for z,h,b in [(0,.65,1.28),(8.19,.57,1.26),(8.76,.3,1.55)]:
                w.box(s,z,b,1,h,stone,.15)
        w.box(s,9.95,.79,.64,45.1,stone,.075)
        if m.detail:
            for d in (-.27,.27):
                w.box(s+d,13.32,.15,.21,29.45,ivory,.39)
            for z in (10.1,12.48,42.52,46,54.45,57.39):
                w.box(s,z,1.19,.97,.44,ivory,.16)
                w.box(s,z-.48,.67,.65,.48,stone,.32)

    for s in groups:
        w.panel(s,13.35,5.57,29.12,iron,.052)
        for k in range(4):
            x = s+(k-1.5)*1.34
            sash(x,10.34,1.05,2.15)
            for floor in range(8):
                z = 13.62+3.64*floor
                sash(x,z,1.07,2.5,True)
                if m.detail and floor<7:
                    w.panel(x,z+2.72,.92,.61,"45464a",.12)
            if m.detail:
                w.arch(x,41.57,1.21,1.18,shade,.17,6)
                w.arch(x,41.56,.94,.99,iron,.21,6)
            sash(x,43.65,1.04,2.34)
            for z,h in [(47.38,2.74),(51.38,1.91 if k in (0,3) else 2.62)]:
                sash(x,z,1.08,h,True)
        for k in (-1,0,1):
            x = s+k*1.34
            w.box(x,13.38,.29,.54,29.12,stone,.09)
            if m.detail:
                w.box(x,13.44,.12,.13,28.19,ivory,.37)
                w.box(x,41.53,.46,.6,.4,ivory,.16)
                w.box(x,43.33,.26,.58,2.81,stone,.15)
                w.panel(x,47.12,.17,6.11,metal("272b31"),.23)
        arcade(m,w,s)
    for s in ends:
        for d in (-.89,.89):
            sash(s+d,10.34,1.17,2.15)
            for floor in range(8):
                z = 13.62+3.64*floor
                sash(s+d,z,1.17,2.5)
                if m.detail and floor<7:
                    w.panel(s+d,z+2.83,1.29,.53,shade,.06)
                    w.panel(s+d,z+2.89,1.14,.41,stone,.11)
            for z in (43.65,47.41,51.39):
                sash(s+d,z,1.17,2.41)
    for s in sorted(groups+ends):
        for d in (-.86,.86):
            sash(s+d,55.48,1.16,1.81)
        if m.detail:
            for k in (-2,-1,0,1,2):
                w.box(s+k*1.04,57.07,.27,.67,.81,ivory,.18)
        # Paired attic lights and stepped dormers rising through the slate.
        w.box(s,58.37,3.92,1.18,3.29,stone,-.51)
        for d in (-.77,.77):
            sash(s+d,58.75,1.21,2.16)
        w.box(s,61.55,4.19,1.5,.31,ivory,-.49)
        for k in range(3):
            w.box(s,61.86+k*.39,2.96-k*.88,1.34,.39,stone,-.48)
        if m.detail:
            for d in (-1.73,1.73):
                w.box(s+d,58.51,.39,.63,3.7,ivory,.04)
                w.box(s+d,62.21,.23,.39,.51,stone,.04)

    for z in (9.55,12.89,42.88,46.39,54.84,57.94):
        reach = .88 if z in (9.55,57.94) else .64
        w.box(mid,z,w.length+reach,reach+.16,.45,stone,reach/2-.08)
        if m.detail:
            w.box(mid,z-.18,w.length+.49,.74,.18,shade,.23)
            w.box(mid,z+.38,w.length+reach+.16,reach+.27,.16,ivory,reach/2)


def build(m):
    m.prism(plan,0,57.7,brick("aa8b78"),"867973")
    north = m.wall(plan[5],plan[7])
    west = m.wall(plan[7],plan[0])
    for w in (north,west):
        w.panel(w.length/2,0,w.length,58.4,stone,.025)
        w.panel(w.length/2,58.4,w.length,2.7,brick("a36049"),.025)
        street(m,w,w is west)

    # Exposed service elevations above the lower cross-street neighbor.
    for a,b,start,count in [(3,5,4,8),(1,2,0,4),(2,3,0,2)]:
        w = m.wall(plan[a],plan[b])
        for i in range(start,12):
            for j in range(count):
                s = (j+.5)*w.length/count
                z = 13.7+3.64*i
                w.panel(s,z,1.12,2.17,room_window("536068",*w.pt(s,z)),.06)
                if m.detail:
                    w.panel(s,z-.14,1.38,.16,shade,.11)

    # Lower court, intermediate deck and L-shaped street roof.
    deck = [plan[0],(3.65,-15.717),(3.65,-12.6),(1.45,-12.6),
            (1.45,-11.15),(8,-11.15),(8,-3.8),(12.75,-3.8),
            (12.75,-5.028),plan[3],plan[5],plan[7]]
    m.prism(deck,57.7,61.1,brick("a96350"),"ad7861")
    def rim(x,y):
        return [(x,-15.717),(.62,-15.717),(.62,-10.68),(-7.5,-10.68),
                (-7.5,-11.36),(-10,-11.36),(-10,1.96),(.34,1.96),
                (.34,10.12),(16.12,10.12),(16.12,y),(x,y)]
    m.prism(rim(-14.16,14.14),61.1,65.2,slate,"58595d",roof=rim(-12.57,12.55))
    m.box(13.02,2.3,61.1,5.53,5.12,4.3,brick("987766"),top="646369")
    m.box(14.39,6.26,61.1,3.02,2.8,4.3,brick("987766"),top="646369")
    for i,y in enumerate((-7.8,-3.68)):
        x = -2.02 if i==0 else -.71
        width = 10.4 if i==0 else 13.02
        m.box(x,y,61.1,width,3.96,.68,iron)
        for d in (-1,1):
            m.quad((x+d*width/2,y+2*d,61.78),(x-d*width/2,y+2*d,61.78),
                   (x-d*width/2,y,63.27),(x+d*width/2,y,63.27),metal("94b9ab"))
            if m.detail:
                for j in range(1,10):
                    u = x+width*(j/10-.5)
                    m.beam((u,y+2*d,61.81),(u,y,63.3),.055,iron,4)
        for d in (-1,1):
            u=x+d*width/2
            m.tri((u,y-2*d,61.78),(u,y+2*d,61.78),(u,y,63.27),iron)
    m.box(-4.96,6.01,61.1,9.45,7.48,3.46,brick("947262"),top="575860")
    m.box(5.78,4.04,61.1,4.19,4.19,.84,iron)
    m.column(5.78,4.04,61.94,1.94,3.25,"997659",16)
    m.column(5.78,4.04,65.19,2.1,.70,metal("b89d79"),16,upper=.12)
    if m.detail:
        for z in (62.3,63.34,64.41,65):
            m.column(5.78,4.04,z,1.99,.09,iron,16)
        for i in range(4):
            m.box(-8.53,-3.16-1.96*i,61.1,1.64,1.58,1.04,"bdb8aa")
            m.column(-8.53,-3.16-1.96*i,62.14,.56,.12,iron,8)
        # Standing seams on the two street pitches and coping around the flat.
        for w in (west,north):
            for i in range(1,30):
                m.beam(w.pt(i,61.1,.01),w.pt(i,65.21,-1.59),.046,metal("68727a"),4)
        outline = rim(-12.57,12.55)
        for a,b in zip(outline,outline[1:]+outline[:1]):
            w = m.wall(a,b)
            w.box(w.length/2,65.2,w.length,.19,.22,metal("777779"),-.08)
