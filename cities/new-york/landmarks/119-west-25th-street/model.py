"""125 W 25th, the five-bay loft on lot 24."""
from art import brick, glass, metal, room_window

PLACE = dict(name="125 West 25th Street", group="building",
             at=[-73.99276388, 40.74480857], angle=-28.982,
             view=[0, -7, 24, 19.22, 50, 14], replace=[[0, 0, 3, 3]])

red = brick("ae6050")
russet = brick("924a3b")
iron = metal("352f32")
zinc = metal("716965")
stone = "bb9981"
roof = "bcb9ac"
plan = [(-15.465,-13.858), (15.276,-13.858), (15.276,-2.092),
        (12.146,-2.092), (12.146,2.374), (15.276,2.374),
        (15.276,13.889), (-15.464,13.889), (-15.464,3.368),
        (-11.879,3.368), (-11.879,-2.179), (-15.464,-2.179)]


def loft(m, wall, x, z, w, crown=False, front=False):
    h = 2.61 if not crown else 2.12
    assert w > .5
    pane = room_window("637981" if front else "50656d", *wall.pt(x,z))
    wall.panel(x,z-.09,w+.24,h+.24,iron,.035)
    wall.panel(x,z,w,h,pane,.075)
    if crown:
        # Rounded shoulders below a raised rectangular center.
        for dz, width, height in [(0,w-.14,.32),(.32,w-.55,.22),(.54,w*.59,.39)]:
            wall.panel(x,z+h+dz,width+.22,height,iron,.04)
            wall.panel(x,z+h+dz,width,height,pane,.075)
    if front or m.detail:
        for f in (-.2,.2):
            wall.panel(x+w*f,z,.105,h+(.93 if crown else 0),iron,.115)
        if front:
            wall.box(x,z-.14,w+.37,.36,.15,zinc,.13)
        else:
            wall.panel(x,z-.13,w+.31,.105,zinc,.10)
    if m.detail:
        rows = 7 if crown else 6
        for j in range(1,rows):
            wall.panel(x,z+j*.43,w if j<6 else w-.55,.055,zinc,.185)
        if front:
            for j in (1,2,4,5,6,8,9):
                wall.panel(x+w*(j/10-.5),z,.055,h+(.92 if crown and 3<j<7 else 0),zinc,.155)


def frontage(m):
    face = m.wall(*plan[:2])
    mid = face.length/2
    # Three-storey curtain wall, with a separate east lobby and hanging canopy.
    for i,(x,w) in enumerate(((3.1,4.68),(15.37,17.25),(27.61,4.72))):
        face.panel(x,.04,w+.18,11.84,iron,.04)
        count = 9 if i==1 else 3
        for row,(z,h) in enumerate(((.19,3.97),(4.76,3.22),(8.58,3.18))):
            for j in range(count):
                t = x+w*((j+.5)/count-.5)
                tint = room_window("425b60",*face.pt(t,z))
                face.panel(t,z,w/count-.085,h,tint,.08)
                if m.detail:
                    face.panel(t,z+h*.72,w/count-.08,.055,zinc,.125)
            if row:
                face.panel(x,z-.52,w,.43,glass("333e40"),.09)
        if m.detail:
            for j in range(1,count):
                face.box(x+w*(j/count-.5),.13,.07,.19,11.66,zinc,.09)
    for x in (.35,6.09,24.64,30.39):
        width = .66 if x<1 or x>30 else 1.05
        face.box(x,0,width,.27,.65,zinc,.085)
        for z in (4.23,8.02,11.49):
            face.box(x,z,width,.29,.34,stone,.08)
        if m.detail:
            for z in (2.43,6.18,9.79):
                face.panel(x,z,width,.11,stone,.065)
    for x in (3.1,8.65,27.61):
        face.box(x,.05,2.46,.26,3.32,iron,.115)
        for side in (-1,1):
            face.panel(x+.58*side,.2,1.065,3.03,glass("53656b"),.28)
            if m.detail:
                face.box(x+.13*side,.94,.055,.16,.83,stone,.31)
    face.box(27.61,4.24,5.31,2.98,.19,iron,1.43)
    for x in (25.59,29.63):
        m.beam(face.pt(x,4.34,2.67),face.pt(x,6.19),.063,zinc)
    face.box(mid,11.88,30.71,.52,.49,zinc,.21)
    face.box(mid,12.37,30.73,.77,.13,"ccc1ad",.33)
    if m.detail:
        for j in range(11):
            face.box(mid+(j-5)*2.81,12.01,.19,.72,.21,iron,.34)

    for j in range(5):
        x = mid+(j-2)*5.94
        w = 4.47 if j in (1,2,3) else 3.88
        for floor in range(9):
            z = 12.83+3.675*floor
            loft(m,face,x,z,w,floor==8,True)
            if floor and j in (1,2,3):
                face.panel(x,z-.84,w+.26,.62,russet,.038)
                if m.detail:
                    for n in range(-3,4):
                        face.panel(x+n*.59,z-.68,.255,.26,iron,.088)
                        face.panel(x+n*.59,z-.61,.12,.12,zinc,.14)
        if m.detail:
            face.box(x,41.74,w+.47,.42,.19,russet,.17)
    for j in range(6):
        x = mid+(j-2.5)*5.94
        width = .91 if j in (0,5) else 1.07
        face.box(x,12.5,width,.24,30.96,red,.08)
        for z in (12.58,41.54,43.42):
            face.box(x,z,width+.11,.38,.175,russet,.15)
    face.box(mid,45.42,30.72,.47,.17,russet,.11)
    if m.detail:
        for j in range(25):
            face.box(mid+(j-12)*1.22,45.62,.15,.23,.24,stone,.068)


def penthouse(m):
    west = [(-15.464,-8.16),(-10.15,-8.16),(-10.15,-4.69),
            (-11.879,-4.69),(-11.879,-2.179),(-15.464,-2.179)]
    east = [(10.33,-7.23),(15.276,-7.23),(15.276,-2.092),
            (11.86,-2.092),(11.86,-4.60),(10.33,-4.60)]
    upper = [(-11.879,-4.69),(-10.15,-4.69),(-10.15,-2.86),
             (9.10,-2.86),(9.10,8.54),(-3.13,8.54),(-3.13,6.88),
             (-8.61,6.88),(-8.61,13.889),(-15.464,13.889),
             (-15.464,3.368),(-11.879,3.368)]
    for outline,z in ((west,48.6),(east,48.2),(upper,49.5)):
        m.prism(outline,45,z,red,roof)
    for a,b,n in ((upper[2],upper[3],9),(upper[3],upper[4],5),(upper[4],upper[5],5)):
        face = m.wall(a,b)
        step = (face.length-.54)/n
        for i in range(n):
            x = .27+(i+.5)*step
            face.panel(x,45.13,step-.1,3.31,room_window("556d77",*face.pt(x,45.13)))
            if m.detail:
                face.panel(x,47.72,step-.09,.085,iron,.09)
    # Perimeter upstands, leaving the service core flush against the rear.
    for a,b in ((0,1),(1,2),(4,5),(6,7),(10,11)):
        wall = m.wall(plan[a],plan[b])
        length = wall.length if a!=6 else 23.88
        wall.box(length/2,45,length,.26,1.06 if a==0 else .64,red,-.13)
        wall.box(length/2,46.06 if a==0 else 45.64,length,.31,.09,zinc,-.13)
    m.box(-6.4,1.81,49.5,3.54,6.34,.59,zinc,top="aaa9a2")
    m.box(-12.21,9.15,49.5,3.27,6.13,.51,metal("84898a"))
    m.box(-12.84,5.02,49.5,4.48,1.77,.28,glass("44757b"))
    if m.detail:
        for y in (7.43,9.15,10.87):
            m.column(-12.21,y,50.01,.76,.08,iron,12)
        for j in range(6):
            m.box(-6.4,-.7+j,50.09,3.16,.12,.04,iron)
        for x in (10.86,12.26,13.66):
            m.box(x,-6.23,48.2,1,1.32,.61,zinc)
            m.column(x,-6.23,48.81,.39,.1,iron,10)
        for x in (-2,0,2,4,6):
            m.box(x,7.39,49.5,1.18,1.46,.32,"98968f")
        for x in range(-12,13,3):
            m.column(x,-11,45,.2,.44,zinc,8)


def build(m):
    m.prism(plan,0,45,red,roof)
    frontage(m)
    for a,b,centers,w in ((1,2,(3.9,8.7),3.64),(5,6,(8.3,),3.62),
                          (6,7,(2.98,9.1,15.36,21.59,27.72),4.18)):
        wall = m.wall(plan[a],plan[b])
        # The east lot covers the second floor. Keep glass above its roof.
        for j in range(1 if a in (1,4) else 0,11):
            for x in centers:
                loft(m,wall,x,12.83+(j-2)*3.675,w)
    penthouse(m)
