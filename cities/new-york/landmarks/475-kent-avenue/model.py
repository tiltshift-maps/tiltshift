"""475 Kent, former La Rosa daylight factory. Dimensions in local metres."""
from art import glass, metal, room_window, brick

PLACE = dict(name="475 Kent Williamsburg Lofts", at=[-73.96808944, 40.70738956],
             angle=0, group="building", view=[-2, 8, 21, 19.0, 44, 157], frame=320,
             detail=52, replace=[[0, 0, 3, 3]])

# Counterclockwise from southwest. C and D delimit the east return.
A, B, C, D = (-17.44,-8.86), (13.12,-7.86), (12.56,8.70), (15.98,9.06)
E, F = (18.35,25.05), (-18.74,30.56)
tower = [A,B,C,D,E,F]
wing = [(-16.63,-33.51),(13.56,-26.80),(10.37,-12.68),
        (23.47,-9.72),(26.03,7.56),D,C,B,A]
attic = [(-12.2,-8.69),B,C,(15.25,9.0),(16.85,20.1),(-13.1,24.55)]
stone, trim, shadow = "d5d0c3", "eee7d6", "aba798"
iron, sash = metal("383d44"), metal("252d35")
gravel = "b1aba3"


def loft(m, wall, count, level, z, height, face):
    pitch = wall.length/count
    for i in range(count):
        s = (i+.5)*pitch
        entry = level == 0 and face == 5 and i == 3
        width = pitch - (.98 if level else 1.1)
        h = height - (1.16 if level else .91)
        sill = z + (.69 if level else .14)
        if entry:
            width, sill, h = 2.55, .03, 3.86
        tint = ("506472","607684","526774","617581")[(i*7+level*3+face)%4]
        pane = room_window(tint,*wall.pt(s,sill))
        if m.detail:
            wall.panel(s,sill-.10,width+.19,h+.19,sash,.05)
        wall.panel(s,sill,width,h,pane,.105)
        if m.detail:
            for k in (-1,1):
                wall.panel(s+k*width/6,sill,.103,h,sash,.16)
            for k in (.25,.5,.75):
                wall.panel(s,sill+h*k,width,.066,sash,.17)
            wall.panel(s,sill-.14,width+.25,.09,iron if level<2 else trim,.14)
        if entry:
            for k in (-1,1):
                wall.box(s+k*1.56,0,.4,.51,3.97,iron,.24)
                wall.box(s+k*1.56,0,.57,.65,.41,sash,.3)
            wall.box(s,3.96,4.1,1.48,.25,sash,.68)
            wall.box(s,4.21,4.23,1.6,.11,metal("868781"),.69)
            wall.panel(s,.04,.1,3.78,iron,.21)


def build(m):
    m.prism(wing,0,6.5,brick("565359"),cap="58595c")
    m.prism(tower,0,8.8,iron,cap=False)
    m.prism(tower,8.8,39.6,stone,cap=gravel)
    m.prism(attic,39.6,43.54,"c2bfb5",cap="c9c0b4")

    # One mitred parapet around the terrace. The attic itself closes
    # the remaining perimeter from the south wall through B and C.
    outside = [attic[3], D, E, F, A, attic[0]]
    inside = [(-12.22,-8.45), (-17.21,-8.61), (-18.49,30.28),
              (18.08,24.85), (15.77,9.28), (15.30,9.24)]
    m.prism(outside + inside,39.6,40.14,stone)

    for f, (wall,n) in enumerate(zip(m.walls(tower),(6,3,0,3,7,7))):
        mid = wall.length/2
        for z,h,depth,color in [(8.43,.28,.48,sash),(8.71,.17,.72,iron),
                                (35.42,.28,.53,trim),(38.98,.3,.59,shadow),
                                (39.28,.32,.92,trim)]:
            wall.box(mid,z,wall.length+.18,depth,h,color)
        if not n:
            continue
        for j in range(2 if f in (0,1) else 0,10):
            z,h = (0,4.85) if j==0 else (4.85,3.95) if j==1 else (8.8+(j-2)*3.8,3.8)
            loft(m,wall,n,j,z,h,f)
        for i in range(n+1):
            s = .23 if i==0 else wall.length-.23 if i==n else i*wall.length/n
            w = .48 if i in (0,n) else .78
            wall.box(s,8.88,w,.25,26.54,"ded9cd",.08)
            if m.detail:
                wall.box(s,35.07,w+.16,.39,.35,trim,.13)
                wall.box(s,34.84,w-.15,.31,.23,shadow,.1)
                if f>=3:
                    for j in range(15):
                        wall.panel(s,.51+j*.52,w,.059,"222830",.11)
        if f in (4,5):
            wall.box(mid,4.76,wall.length,.39,.14,sash)
    for f,(wall,n) in enumerate(zip(m.walls(attic),(5,3,0,2,6,6))):
        if n:
            loft(m,wall,n,10,39.6,3.94,f)
        wall.box(wall.length/2,43.54,wall.length,.22,.43,trim,-.11)

    # Low garage, service yard and folded roof behind the Kent parapet.
    for f in (1,2,3,4,8):
        wall = m.wall(wing[f],wing[(f+1)%len(wing)])
        wall.box(wall.length/2,6.5,wall.length,.26,.48,iron,-.14)
        for i in range(4 if f==8 else 2):
            s = (i+.5)*wall.length/(4 if f==8 else 2)
            if f==8:
                wall.panel(s,.22,5.15,4.23,sash,.06)
                wall.panel(s,.33,4.85,3.94,glass("455964"),.12)
                if m.detail:
                    for k in (-1,0,1):
                        wall.panel(s+k*1.2,.34,.1,3.93,iron,.19)
                    wall.panel(s,3,4.86,.11,iron,.19)
            else:
                wall.panel(s,.08,3.92,3.87,iron,.08)
                wall.panel(s,4.36,3.9,.89,glass("425159"),.09)
    m.box(-5,-18,6.5,21,11,.32,metal("46484a"),.032)
    if m.detail:
        for i in range(13):
            m.box(-5,-23+i*.82,6.82,21,.09,.07,metal("696968"),.032)

    # Service enclosures, fan bank and open equipment support.
    for x,y,w,d,z,h in [(-14,10,3.8,5,39.6,4.8),(6,7,5.7,8,43.54,2.49),
                         (10,17,6.2,4.6,43.54,1.29),(-10,15,2.6,8,43.54,.86)]:
        m.box(x,y,z,w,d,h,"99968f",.032,top="d8d4cb",bottom=False)
    for x in (8,10,12):
        m.column(x,17,44.83,.81,.19,iron,10)
    for x in (-6,-3,0,3,6):
        m.box(x,-5.8,43.54,1,2,.47,metal("827e76"),-.38)
    for x in (-6,-3):
        for y in (4,7,10):
            m.box(x,y,43.54,.16,.16,2.6,iron)
        m.box(x,7,46.14,.16,6.15,.15,iron)
    for y in (4,5.5,7,8.5,10):
        m.box(-4.5,y,46.29,3.16,.15,.11,iron)
