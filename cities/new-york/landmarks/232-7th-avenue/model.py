"""Synergy Chelsea. Local x runs uptown, y into the block."""
from art import glass, metal, room_window, clear_glass

PLACE = dict(name="Synergy Chelsea", at=[-73.99559291, 40.74461711],
             group="building", angle=61.02, frame=320, view=[0,-4,28,19.02,50,-29],
             replace=[[0,0,2,2]])

L, R, F = -9.636, 8.673, -8.262
B, J, E = 6.892, 4.381, 11.666
stone = "deceb8"
alum = metal("aab4be")
dark = metal("313e49")
sash = metal("71818e")
vent = "27313a"


def build(m):
    def plan(front):
        return [(L,front),(R,front),(R,E),(J,E),(J,B),(L,B)]

    # Retail, limestone grid and recessed metal-clad crown
    # Command 87's three measured wall runs, in local coordinates.
    # Return to the survey line independently over each adjoining roof.
    street = (7.9413,F)
    step = (7.9296,-5.8107)
    corner = (7.9195,.3994)
    rear = (7.9207,E)
    front_end = (R,-5.8081)
    rear_end = (R,.4162)
    tail = [(J,E),(J,B),(L,B)]
    base = [(L,F),street,step,corner,rear] + tail
    middle = [(L,F),street,step,corner,rear_end,(R,E)] + tail
    terrace = [(L,F),(R,F),front_end,step,corner,rear_end,(R,E)] + tail
    crown_start = (7.9284,-5.1)
    lower = [(L,-5.1),crown_start,corner,rear_end,(R,E)] + tail
    m.prism(base,0,4.8,dark,False)
    m.prism(base,4.8,7.4,stone,False)
    m.prism(middle,7.4,37.5,stone,False)
    m.prism(terrace,37.5,38.9,stone,"aaa49a")
    m.prism(lower,38.9,40.2,alum,False)
    m.prism(plan(-5.1),40.2,51.82,alum,"bdbbb3")
    for z,ring,tint in [(7.4,[corner,rear,(R,E),rear_end],stone),
                        (37.5,[street,step,front_end,(R,F)],stone),
                        (40.2,[crown_start,corner,rear_end,(R,-5.1)],alum)]:
        m.quad(*[(*pt,z) for pt in ring],tint)
    avenue = m.wall((L,F),(R,F))
    crown = m.wall((L,-5.1),(R,-5.1))
    back = m.wall((J,B),(L,B))

    def bay(w,x,z,width,h,i,grille=0,seed=None):
        assert width > (.22 if not grille else 1.14) and h > .735
        tint = room_window(("628ea1","76a2b3","557f93","7294a3")[i%4],*w.pt(x if seed is None else seed,z))
        w.panel(x,z,width,h,tint,.06)
        if grille:
            cx = x+grille*(width/2-.57)
            w.panel(cx,z,1.12,.67,vent,.103)
            if m.detail:
                for j in range(4):
                    w.panel(cx,z+.1+.14*j,1.06,.035,sash,.13)
        if m.detail:
            w.panel(x,z+.66,width,.075,dark,.14)
            for dx in ([-width/2+.035,width/2-.035] +
                       ([-width/2+1.12,width/2-1.12] if width>2.55 else [])):
                w.panel(x+dx,z,.067,h,sash,.165)
            w.box(x,z-.09,width,.13,.09,sash,.05)

    # Three fine-grained rows, then five tall openings with alternating PTACs.
    edges = [.32,3.25,6.9,10.35,14.0,17.99]
    for j,(a,b) in enumerate(zip(edges,edges[1:])):
        # Fit only the terminal opening and pier. Retain original room keys.
        seed = (a+b)/2
        span = b-a-.48
        if j == 4:
            b -= .732
        x = (a+b)/2
        width = b-a-.48
        for i in range(3):
            z = 4.98+i*3.1
            count = 3 if j==2 else 2
            for k in range(count):
                s = x+((k+.5)/count-.5)*width
                avenue.panel(s,z,width/count-.22,2.81,sash)
                bay(avenue,s,z+.65,width/count-.22,2.13,i+j+k,
                    seed=seed+((k+.5)/count-.5)*span)
        avenue.panel(x,14.34,width,24.0,sash)
        for i in range(8):
            z = 14.44+3.05*i
            bay(avenue,x,z,width,2.79,i+2*j,(0,-1,1,-1,1)[j],seed)
            if m.detail:
                avenue.panel(x,z+2.86,width,.055,alum,.095)
    for x in edges[:-1]+[edges[-1]-.732]:
        avenue.box(x,4.83,.39,.19,33.98,stone,.065)
    if m.detail:
        for i in range(21):
            avenue.panel(8.784,5.6+1.55*i,17.548,.024,"ae9d89",.02)
    avenue.box(8.784,4.15,17.558,.29,.59,stone,.08)
    avenue.box(8.784,3.47,17.548,.51,.64,dark,.22)
    # Paired shop fronts and deeply shaded right-hand entrance
    for a,b,n in [(.43,7.25,4),(7.66,13.63,4),(14.12,17.218,3)]:
        step = (b-a)/n
        for k in range(n):
            x = a+step*(k+.5)
            door = k==(n-1 if n==4 else 1)
            avenue.panel(x,.09 if door else .35,step-.1,2.4 if door else 2.14,
                         glass("365461" if door else "486b79"),.07)
            avenue.panel(x,2.58,step-.1,.82,glass("304959"),.07)
            if door and m.detail:
                avenue.box(x-.35,.89,.046,.12,.86,alum,.13)
        avenue.box(a-.2,0,.32,.38,3.46,dark,.15)
    avenue.box(15.634,3.22,3.798,1.76,.31,metal("242d35"),.8)
    if m.detail:
        for i in range(4):
            avenue.panel(8.784,3.81+i*.076,17.528,.034,alum,.5)

    # Back windows are inferred. The narrow return carries the service core.
    for i in range(15):
        for j,x in enumerate((1.85,5.07,8.81,12.12)):
            bay(back,x,5.15+3.1*i,2.31,2.41,i+3*j)
    for side in (m.wall((R,-5.1),(R,E)),m.wall((L,B),(L,-5.1))):
        for i in range(8):
            start = 5.52 if side.a[0] == R and i == 0 else 0
            side.panel((side.length+start)/2,39.1+i*1.6,side.length-start,.045,sash)
        if m.detail:
            for j in range(1,int(side.length/2.3)+1):
                sill = 40.25 if side.a[0] == R and j <= 2 else 38.95
                side.panel(j*2.3,sill,.034,51.75-sill,sash,.055)
    south = m.wall((L,B),(L,F))
    for i in range(9):
        south.panel(7.57,11.3+3.1*i,15.13,.05,"b9a995")
    # Projecting stair pier to the left of the glazed balcony stack
    m.box(-8.07,-3.82,38.9,2.94,3.18,15.7,metal("929eab"))
    for i in range(4):
        z = 39.1+3.11*i
        for j,x in enumerate((4.97,8.48,11.71,15.77)):
            bay(crown,x,z,3.08,2.82,j+i,(-1,0,0,1)[j])

    def guard(w,z):
        length = w.length
        w.panel(length/2,z,length,.98,clear_glass("7daab7"),0)
        w.box(length/2,z+.98,length,.082,.07,dark)
        n = max(1,round(length/1.8))
        for j in range(n+1):
            w.box(.045+(length-.09)*j/n,z,.06,.06,1.0,sash)

    guard(m.wall((-9.42,-8.09),(8.46,-8.09)),38.9)
    for i in range(4):
        z = 39.02+3.11*i
        m.box(.49,-5.99,z,7.28,1.9,.18,dark,top=alum)
        a,b = (-3.06,-6.87),(4.04,-6.87)
        for p,q in [((-3.06,-5.11),a),(a,b),(b,(4.04,-5.11))]:
            guard(m.wall(p,q),z+.18)

    # Membrane roof, perimeter curbs, mechanical return and paired tank drums
    for w in m.walls(plan(-5.1)):
        w.box(w.length/2,51.82,w.length,.18,.44,"d6d7d5",-.09)
    m.box(6.49,5.68,51.82,3.74,11.4,3.12,alum,top="91999d")
    m.box(6.49,5.68,54.94,3.39,11.09,.16,"c9c8c2")
    m.box(-5.85,4.71,51.82,5.54,2.38,1.33,sash)
    m.box(-5.85,4.71,53.15,5.19,2.09,.2,metal("64918c"))
    if m.detail:
        for x in (-7.44,-5.85,-4.26):
            m.column(x,4.71,53.35,.62,.1,dark)
    for y in (-.95,2.75):
        n = 16 if m.detail else 10
        m.column(.26,y,51.82,1.69,1.14,dark,n)
        m.column(.26,y,52.96,1.56,3.55,"b79273",n)
        for h in ([0,.62,1.31,2.05,2.84,3.45] if m.detail else [0,3.45]):
            m.column(.26,y,52.96+h,1.6,.09,dark,n)
        m.column(.26,y,56.51,1.62,.78,metal("806252"),n,upper=.09)
