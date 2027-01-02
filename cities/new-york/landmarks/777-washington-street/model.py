"""Washington and Jane, with a screened upper garden and a sunken rear court."""
from art import brick, glass, metal, room_window

PLACE = dict(name="777 Washington Street", at=[-74.00788624, 40.73798767],
             angle=0, group="building", view=[-1, 1, 7, 19.65, 54, 119],
             frame=405, detail=52, replace=[[0, 0, 4, 4]])

nw, sw, se = (-12.40, 10.44), (-13.72, -10.87), (9.46, -11.03)
elbow, tip, ne = (9.50, -5.08), (14.16, -5.11), (14.26, 10.25)
clay = brick("b25c44")
iron = metal("292f32")
stone = "baafa0"


def street(m, w, bays):
    # Cut the skin into brick courses around the actual openings.
    cuts = sorted({0, 14.3} | {h for _, z, _, height, *_ in bays for h in (z, z+height)})
    for lo, hi in zip(cuts, cuts[1:]):
        start = 0
        for s, z, b, h, *_ in sorted(bays):
            if z <= lo and hi <= z+h:
                if s-b/2 > start:
                    w.panel((start+s-b/2)/2, lo, s-b/2-start, hi-lo, clay, 0)
                start = s+b/2
        w.panel((start+w.length)/2, lo, w.length-start, hi-lo, clay, 0)

    for s, z, b, h, nx, nz in bays:
        depth = .42 if nx <= 0 else .16
        l, r, t = s-b/2, s+b/2, z+h
        rim = [(l,z), (r,z), (r,t), (l,t)]
        for i, (a,c) in enumerate(rim):
            u,v = rim[(i+1)%4]
            m.quad(w.pt(a,c), w.pt(u,v), w.pt(u,v,-depth), w.pt(a,c,-depth),
                   stone if i == 0 else brick("824336"))
        w.panel(s,z,b,h,iron,-depth)
        if nx == 0:
            w.box(s,z,b,.62,.45,stone,-.25)
            for i in range(12):
                m.column(*w.xy(l+(i+.5)*b/12,-.24),z+.43,.32,1.65+.14*(i%3),
                         ("40553c","526448","465c40")[i%3],6,upper=.22)
            continue
        if nx < 0:
            w.panel(s,z+.12,b-.23,h-.24,"393637",-.38)
            w.panel(s,z+h-.87,b-.23,.75,glass("546368"),-.34)
            w.box(s-.48,z+1,.06,.16,.74,stone,-.31)
            continue
        paint = glass("394748") if z < 1 else room_window("506368",*w.pt(s,z))
        w.panel(s,z+.1,b-.2,h-.2,paint,-.12)
        if z == 0:
            w.panel(s,0,b-.14,2.85,"252728",-.085)
            w.panel(s,2.8,b,.14,iron,-.035)
        if m.detail:
            w.box(s,z-.06,b+.09,.24,.08,stone,-.045)
        for i in range(1,nx):
            if m.detail or (i%2 == 0 and b>2):
                w.panel(l+i*b/nx,z,(.083 if i%2 == 0 else .048),h,iron,-.025)
        for i in range(1,nz):
            if m.detail or (i%3 == 0 and h>3):
                w.panel(s,z+i*h/nz,b,.055,iron,-.06)
    w.box(w.length/2,14.3,w.length,.36,.09,stone,-.13)


def build(m):
    west, north = m.wall(nw,sw), m.wall(ne,nw)
    # Along Washington from the corner, then along Jane towards Washington.
    street(m,west,[
        (3.6,.32,2.8,.68,4,1),(3.6,2.45,2.8,6.35,4,15),(3.6,10.6,2.8,2.5,4,5),
        (10,10.6,2.7,2.5,4,5),(10,6.35,2.7,2.45,4,5),(10.97,0,4.65,4.91,7,8),
        (17.16,2.45,5.98,2.46,10,5),(17.16,10.6,5.98,2.5,0,0),
        *[(s,6.35,b,2.45,n,5) for s,b,n in [(14.8,1.26,2),(17.16,2.53,4),(19.52,1.26,2)]],
        *[(s,.32,1.48,.68,2,1) for s in (14.91,17.16,19.41)]])
    jane = [(24,2.45,2.78,6.35,4,15),(22.4,10.6,5.99,2.5,10,5),
            (16.7,2.45,2.6,6.35,4,15),(16.7,10.6,2.6,2.5,4,5),
            (12.45,0,2.1,4.91,-1,1)]
    for s,b in [(2.65,2.55),(6.05,1.32),(8.1,1.32),(12.45,2.1)]:
        for z in (6.35,10.6):
            jane.append((s,z,b,2.45,4 if b>2 else 2,5))
        if s<10:
            jane.append((s,2.45,b,2.46,4 if b>2 else 2,5))
    jane.extend((s,.32,b,.68,3,1) for s,b in [(2.65,2.45),(7,2.4),(16.7,2.5),(21,2.4),(24,1.4)])
    street(m,north,jane)

    # The west wall rises past the garden deck. Return the brick around its edge.
    a = west.xy(12.74)
    b,c,d,e,f = (-4.96,-2.34),(-5,-8.41),(1.04,-8.45),(1.09,-.65),(14.18,-.74)
    g=(1.02,-10.972)
    m.cap([nw,a,b,c,d,e,f,ne],14.3,"a69e90")
    m.cap([a,sw,g,d,c,b],8.8,"938575")
    m.cap([d,g,se,elbow,tip,f,e],1.9,"706762")
    for p,q,lo,hi in [(sw,g,0,8.8),(g,se,0,1.9),(se,elbow,0,1.9),
                      (elbow,tip,0,1.9),(tip,f,0,1.9),(f,ne,0,14.3),
                      (g,d,1.9,8.8),(a,b,8.8,14.3),(b,c,8.8,14.3),
                      (c,d,8.8,14.3),(d,e,1.9,14.3),(e,f,1.9,14.3)]:
        w=m.wall(p,q)
        w.panel(w.length/2,lo,w.length,hi-lo,clay,0)
    # Return of the upper street screen along the southern party line
    end = m.wall(sw,g)
    end.box(2.52,8.8,5.04,.3,5.5,clay,-.15)
    end.box(2.52,14.3,5.04,.35,.09,stone,-.16)
    # Recessed court and garden-facing lights
    for p,q,n in [(e,f,5),(d,e,3),(b,c,2),(a,b,3)]:
        w=m.wall(p,q)
        for z in ([2.55,6.4,10.5] if p in (e,d) else [10.5]):
            for i in range(n):
                s=w.length*(i+.5)/n
                w.panel(s,z,1.93,2.72,iron,.035)
                w.panel(s,z+.1,1.73,2.52,room_window("4c6063",*w.pt(s,z)),.075)
                if m.detail:
                    w.panel(s,z,.07,2.72,iron,.11)
                    w.panel(s,z+1.87,1.93,.06,iron,.14)

    # Terrace screens, planted troughs and service headhouse
    m.box(-5.83,1.45,14.3,3.37,3.37,3.18,"968e82")
    m.box(-5.83,1.45,17.48,3.48,3.48,.12,stone)
    if m.detail:
        for x in (-7.515,-4.145):
            for i in range(10):
                m.box(x,.06+.31*i,14.3,.075,.055,3.18,"776f65")
        for i in range(9):
            m.box(-5.83,-.25,15.2+i*.125,1.55,.08,.064,iron)
    for x in (-6.85,-5.8):
        m.column(x,1.2,17.6,.19,.83,metal("777573"),8)
        m.column(x,1.2,18.43,.27,.1,iron,8)
    for x,y,w,h,z in [(-.9,5.63,6.3,3.65,14.3),(7,5.63,4,3.65,14.3),
                      (-10.3,-6.9,4.1,4.7,8.8)]:
        m.box(x,y,z,w,h,.23,"706b63")
        m.box(x,y,z+.23,w-.26,h-.26,.14,glass("849596"))
        if m.detail:
            for i in range(-2,3):
                m.box(x+i*w/6,y,z+.37,.065,h-.12,.06,iron)
    for i in range(6):
        x=-2+i*1.65
        m.box(x,2.7,14.3,1.15,.94,.67,"cbc4b7")
        m.column(x,2.7,14.97,.37,.07,iron,8)
    for p,q in [((-11,8.8),(-11,-.95)),((-11,8.8),(10,8.8))]:
        rail=m.wall(p,q)
        for i in range(1 if not m.detail else 5):
            rail.box(rail.length/2,15.43-i*.21,rail.length,.065,.06,iron)
        for i in range(int(q[1]>0),15):
            rail.box(rail.length*i/14,14.3,.07,.07,1.16,iron)
    for x,y,n,dx,dy,z in [(-9.6,.2,5,0,1.6,14.3),(-8,8.15,11,1.6,0,14.3),
                          (-11.7,-3.25,5,1.36,0,8.8)]:
        for i in range(n):
            u,v=x+i*dx,y+i*dy
            m.box(u,v,z,1.3,1.3,.55,"766457")
            m.column(u,v,z+.55,.71,1.14+(i*7%5)*.26,
                     ("526b43","698051","566d47")[i%3],7,upper=.37)
