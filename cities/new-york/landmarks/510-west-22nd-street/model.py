"""512W22. Local y runs along the High Line toward 22nd Street."""
from math import hypot
from art import metal, glass, room_window

PLACE = dict(name="512 West 22nd Street", group="building",
             at=[-74.00569131, 40.74702584], angle=-28.8771,
             replace=[[0, 0, 3, 3]], view=[0, 2, 22, 18.88, 55, -118])

zinc = metal("575c62")
rib = metal("878888")
sash = metal("252732")
clay = "30313c"
stone = "c2b9a8"
green = "65814c"


def rounded(nodes):
    # Quadratic turns allow the loggias to turn inward as well as out.
    path = []
    for i, (x, y, r) in enumerate(nodes):
        if not r:
            path.append((x, y))
            continue
        a, b = nodes[i-1][:2]
        c, d = nodes[(i+1) % len(nodes)][:2]
        u, v = r/hypot(a-x, b-y), r/hypot(c-x, d-y)
        for t in (0, .25, .5, .75, 1):
            p, q = u*(1-t)**2, v*t*t
            path.append((x+p*(a-x)+q*(c-x), y+p*(b-y)+q*(d-y)))
    return path


def build(m):
    # Clipped to the two west party surfaces at their actual registrations.
    base = [(-22.719,-26.287),(15,-26.285),(15.613,33.769),
            (-6.825,33.759),(-6.83,29.648),(-6.887,15.127),
            (-6.897,2.203),(-7.49,2.203),(-7.909,-3.323),(-22.666,-3.305)]
    m.prism(base, 0, 5.6, zinc, cap=stone)

    def panel(a, b, lo, hi, paint):
        m.quad((*a,lo), (*b,lo), (*b,hi), (*a,hi), paint)

    def facade(a, b, lo, hi, old=False):
        x,y = a
        dx,dy = b[0]-x,b[1]-y
        length = hypot(dx,dy)
        nx,ny = dy/length,-dx/length

        def at(t, offset=0):
            return x+t*dx+offset*nx,y+t*dy+offset*ny

        if (old and nx < -.98 and x < -20) or (nx < -.98 and y > 2 and lo < 17):
            panel(a,b,lo,hi,zinc)
            return
        count = max(1,round(length/(2.05 if old else 1.75)))
        for i in range(count):
            center = at((i+.5)/count)
            shade = ("51677a","60798e","576f86")[(i+round(lo))%3]
            paint = room_window(shade,*center,lo)
            panel(at(i/count),at((i+1)/count),lo,hi,paint)
            if m.detail:
                width = .23 if old and i%3==0 else .085
                panel(at(i/count,.045),at(i/count+width/length,.045),
                      lo,hi,zinc if width>.1 else sash)
        if m.detail:
            for h in (.29,.75):
                z = lo+(hi-lo)*h
                panel(at(0,.07),at(1,.07),z,z+.06,sash)

    # Entrance, gallery and sectional door. North faces toward decreasing x.
    for x,w in [(10.9,7.4),(2.6,4.2),(-3.5,4.6)]:
        panel((x+w/2,33.81),(x-w/2,33.81),.16,4.27,glass("394550"))
        if m.detail:
            for j in range(-2,3):
                m.box(x+j*w/4,33.87,.16,.09,.1,4.15,metal("897865"))
            for j in range(1,6 if x<0 else 2):
                m.box(x,33.89,.15+j*(.7 if x<0 else 3),w,.09,.09,rib)
        if x>0:
            m.box(x,34.67,3.45,w+.48,2.2,.24,sash)
            m.box(x,34.7,3.39,w-.24,1.85,.06,metal("af8059"))
            for side in (-1,1):
                m.beam((x+side*w*.42,35.68,3.68),(x,33.8,5.12),.045,rib)
    if m.detail:
        for j in range(111):
            x = -6.7+j*.2
            h = 4.34 if any(abs(x-c)<w for c,w in [(10.9,3.8),(2.6,2.2),(-3.5,2.4)]) else .25
            panel((x+.08,33.83),(x,33.83),h,5.54,rib)
    facade((-22.6,-26.34),(14.9,-26.34),.38,4.5,True)
    facade((15.06,-26.28),(15.67,33.7),.38,4.45,True)

    # West garage wing, east stair and the moving line of the cantilevers.
    for level in range(2,12):
        z = 5.6+(level-2)*3.92
        west = -22.71 if level==2 else -23.08
        if level<=5:
            ex = (10,10,12,12)[level-2]
            sy = (-23,-23,-20,-16)[level-2]
            nodes = [(west,-26.28,0),(-9,-26.28,0),(-9,sy,0),
                     (ex,sy,1.7),(ex,-5,1.6)]
            if level>=4:
                nodes += [(15,-5,1.8),(15,27,2.4)]
            else:
                nodes += [(ex,27,2)]
            nodes += [(-6.84,27,0),(-6.897,2.21,0),(-7.5,2.21,0),
                      (-7.91,-3.33,0),(-22.66,-3.33,0)]
        else:
            nodes = [(-21,-18,2.1)]
            if level==8:
                nodes += [(11,-18,2),(11,-11,1.6),(15,-11,1.8)]
            else:
                nodes += [(15,-18,2.4)]
            if level in (7,8):
                nodes += [(15,15,2.1),(10,15,1.8),(10,27,2)]
            elif level==11:
                nodes += [(15,3,2.2)]
            else:
                nodes += [(15,27,2.4)]
            nodes += [(-6.8,3 if level==11 else 27,2),
                      (-6.8,-4,0),(-21,-4,1.8)]
        ring = rounded(nodes)
        lip = z+2.66
        for a,b in zip(ring,ring[1:]+ring[:1]):
            old = level<=5 and (min(a[1],b[1])<-5.01 or min(a[0],b[0])<-7)
            facade(a,b,z,lip,old)
            panel(a,b,lip,z+3.92,zinc if old else clay)
            if m.detail:
                dx,dy = b[0]-a[0],b[1]-a[1]
                k = .055/hypot(dx,dy)
                if old:
                    for i in range(int(hypot(dx,dy)/.39)):
                        t = i*.39/hypot(dx,dy)
                        x,y = a[0]+t*dx+k*dy,a[1]+t*dy-k*dx
                        panel((x,y),(x+k*dx,y+k*dy),lip,z+3.92,rib)
                else:
                    for h in (.12,.44,.76,1.08):
                        panel((a[0]+k*dy,a[1]-k*dx),(b[0]+k*dy,b[1]-k*dx),
                              lip+h,lip+h+.07,rib)
        if level in (6,9):
            m.cap(ring,z,"948c7f")
        if level in (3,4,5,6,7,10,11):
            m.cap(ring,z+3.92,stone)

    # Round supports visible in the corner voids.
    for x,y,start,end in [(13,23,2,4),(13,23,7,9),(13,-15,8,9),
                          (13,-14,2,6),(4,-16.8,5,6),(-4,-16.8,5,6)]:
        m.column(x,y,5.6+3.92*(start-2),.37,3.92*(end-start),stone,8,cap=False)

    for i in range(32 if m.detail else 8):
        step = 1 if m.detail else 4
        y = -4+(i+.5)*step*.72
        z = 5.6+(i+1)*step*.245
        m.box(11.85,y,z-.36,3.7,step*.72,.36,stone)
        if m.detail:
            m.box(13.32,y,z,.7,.72,.35+(i%4)*.1,green,bottom=False)
    m.beam((11.8,-4,5.6),(11.8,19,13.15),.29,zinc)
    m.box(12,20,13.16,4,2,.28,stone)
    m.beam((13.48,-4,6.5),(13.48,19,14.34),.07,metal("96684b"))

    # Planted terraces, with a clear paved border and a walk to the core.
    def bed(x,y,z,w,d):
        m.box(x,y,z,w,d,.26,green,bottom=False)
        if m.detail:
            for i in range(int(max(w,d)/1.7)):
                u = x-w*.39+(i*2.3)%(w*.78)
                v = y-d*.39+(i*3.7)%(d*.78)
                m.column(u,v,z+.25,.69,.42+.18*(i%3),
                         ("859952","486741","728847")[i%3],6,upper=.47)
    bed(1,-21.8,13.44,15,1.2)
    bed(1,-18.9,17.36,16,1.35)
    bed(-15,-24.3,21.28,10,1.6)
    bed(4,31.7,5.6,18,1.4)
    bed(14.4,7,5.6,1.25,25)
    bed(12.8,20,25.2,1.4,7)
    bed(12.5,-14,29.12,1.6,4)
    bed(5,19,40.88,14,11)
    bed(11,8,40.88,4,8)
    bed(11,-7,44.8,5,16)
    bed(-4,-15,44.8,23,3.4)
    bed(-17,-9,44.8,5,4)
    for x,y,z,w,d in [(14.3,-7,44.8,.09,17),(-3,-17.3,44.8,34,.09),
                      (14.25,15,40.88,.09,20),(4,26.2,40.88,17,.09),
                      (4,33,5.6,20,.09)]:
        m.box(x,y,z+.94,w,d,.09,sash)
        if m.detail:
            for i in range(-5,6):
                m.box(x+i*w/10,y+i*d/10,z,.06,.06,.95,zinc)
        else:
            # Keep each post centered under the cap and inside the deck edge.
            spans = 6 if w > 30 else 4
            for i in range(spans+1):
                t = i/spans-.5
                m.box(x+t*(w-.09),y+t*(d-.09),z,.09,.09,.94,zinc,
                      top=False,bottom=False)
    # Stepped, vertically seamed zinc service enclosure and cooling fans.
    m.prism([(-15,-11),(3,-11),(3,2.6),(-6,2.6),(-6,-5),(-15,-5)],
            44.8,48.5,zinc,cap="a09c92")
    m.box(-1.5,9.3,40.88,9,13.4,6.5,zinc,bottom=False)
    m.box(-1.5,11,47.38,7.7,7,2,"979a99",bottom=False)
    for x in (-3.4,.4):
        m.column(x,10,49.38,1.48,.3,sash,12)
        m.column(x,10,49.68,.36,.14,rib,8)
        if m.detail:
            for j in range(3):
                m.box(x,10,49.69,2.6,.22,.05,rib,angle=j*1.047)
    m.box(-10,-8,48.5,6,2.6,.82,metal("619891"))
    for y in (-8,-4,0,5):
        m.box(-1,y,48.5 if y<2 else 47.38,3,2.5,.9,"c4c1b4")
    if m.detail:
        for i in range(66):
            x = -15+i*.27
            panel((x,-11.06),(x+.07,-11.06),44.8,48.5,rib)
