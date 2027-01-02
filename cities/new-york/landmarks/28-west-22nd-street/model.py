"""Schickel & Ditmars loft. Local north faces the street, east is viewer left."""
from art import ashlar, brick, glass, metal, room_window, clear_glass

PLACE = dict(name="28–30 West 22nd Street", group="building",
             at=[-73.99183031, 40.74139437], angle=-29.01,
             view=[0, 11.4, 11.4, 20.17, 28, -158], frame=320,
             replace=[[0, 0, 4, 4]])

F = 13.33
stone = ashlar("d9b79c")
light = "efcfaf"
shadow = "a87f67"
bronze = metal("483d39")
iron = metal("837e78")
slate = metal("546062")
buff = "c99f80"


def build(m):
    box = m.box
    box(0, 0, 0, 15.76, 2*F, 23.27, brick("996953"), top="827c76")

    def face(x, z, w, h, paint, reach, start=-.03):
        assert w > 0 and h > 0 and reach > start
        box(x, F+(reach+start)/2, z, w, reach-start, h, paint)

    # Stone courses frame three stacked openings. Keep reveals behind the piers.
    bays = [(-4.39, 4.98), (0, 2.12), (4.39, 4.98)]
    piers = [-7.38, -1.42, 1.42, 7.38]
    for x in piers:
        face(x, 0, .96, 22.73, stone, .19)
        if m.detail:
            for i in range(15):
                face(x, .05+i*.54, .95, .501, "dab89c", .242, .16)
            face(x, 19.86, .65, 2.36, shadow, .225, .13)
            face(x, 19.93, .54, 2.22, light, .25, .16)
            face(x, 20.14, .35, 1.8, buff, .28, .18)

    for floor, (z,h) in enumerate([(4.53,2.89),(8.92,2.79),(12.53,2.75),
                                    (16.08,2.71),(19.72,2.61)]):
        for x,w in bays:
            face(x,z,w,h,bronze,.055)
            n = 4 if x else 2
            gap = .135 if x else .1
            step = w/n
            for j in range(n):
                u = x-w/2+step*(j+.5)
                tint = room_window(("496272","425666","587180")[(j+floor)%3],u,F,z)
                face(u,z+.09,step-gap,h-.18,tint,.085,.02)
                if m.detail and (not x or j in (0,3)):
                    face(u,z+h*.54,step-.06,.069,iron,.128,.04)
            for j in range(1,n):
                u = x-w/2+j*step
                major = x and j != 2
                face(u,z,.155 if major else .076,h,iron,.185 if major else .123,.026)
                if major and m.detail:
                    face(u,z+.14,.063,h-.38,"c5b7a8",.218,.12)
                    for t,width,ht in [(0,.23,.14),(h-.26,.21,.14),(h-.12,.29,.12)]:
                        face(u,z+t,width,ht,light,.246,.11)
            top = z+h
            end = [8.92,12.53,16.08,19.72,22.73][floor]
            face(x,top,w,end-top,stone,.164)
            face(x,z-.11,w+.08,.11,light,.275,.1)
            if floor in (1,2,3) and m.detail:
                face(x,top+.13,w-.17,.40,shadow,.18,.11)
                face(x,top+.17,w-.27,.31,"debda1",.211,.14)

    # Curved head over the shared lobby and flanking scroll consoles.
    face(0,0,2.12,4.53,stone,.16)
    face(0,0,2.05,3.39,bronze,.22)
    for x in (-.47,.47):
        face(x,.17,.81,2.43,glass("374650"),.245,.12)
        if m.detail:
            face(x*.26,.95,.047,.57,light,.30,.2)
    face(0,2.77,1.83,.49,glass("504638"),.25,.14)
    for j in range(-5,6):
        u = j*.19
        t = 3.31-.21*u*u
        face(u,t,.19,.29,bronze,.262,.17)
        face(u,t+.29,.19,.165,light,.34,.15)
    face(0,3.68,.34,.44,buff,.37,.14)
    face(0,4.04,3.56,.26,light,.57)
    for x in (-1.42,1.42):
        face(x,3.09,.34,.93,buff,.38,.19)
        face(x,3.65,.45,.38,light,.50,.21)
        if m.detail:
            m.ellipsoid(x,F+.45,3.78,.23,.19,.2,shadow,8,4)

    for x,w in (bays[0],bays[2]):
        face(x,0,w,4.53,bronze,.106)
        face(x,3.69,w,.56,metal("392f2e"),.255,.06)
        face(x,4.25,w,.135,iron,.35,.04)
        door = x if x>0 else x+.54
        for sign in (-1,1):
            u = door+sign*.45
            face(u,.13,.8,2.61,glass("394e53"),.143,.06)
            edge = x+sign*w/2
            inside = door+sign*.94
            width = abs(edge-inside)-.12
            face((edge+inside)/2,.36,width,3.18,
                 room_window("547076",x,F,sign),.194,.05)
            if m.detail:
                face(inside,.07,.095,3.54,bronze,.232,.07)
                face(u-sign*.32,.89,.043,.63,buff,.21,.09)
                face((edge+inside)/2,.21,width+.07,.15,iron,.222,.07)
        face(door,2.87,1.72,.64,glass("465255"),.157,.06)

    # Frieze, cartouches, intermediate string course and metal crown.
    for z,h,d,c in [(8.31,.16,.38,shadow),(8.47,.23,.51,light),
                    (19.04,.16,.34,buff),(19.2,.15,.43,light),
                    (22.49,.23,.37,iron),(22.91,.22,.65,slate),
                    (23.13,.18,.76,iron)]:
        face(0,z,15.75,h,c,d)
    for x in piers:
        face(x,7.25,.27,1.05,buff,.4,.14)
        face(x,7.78,.49,.55,light,.48,.2)
        face(x,8.13,.63,.19,shadow,.53,.24)
    for x in (-4.39,4.39):
        m.ellipsoid(x,F+.205,7.97,.53,.21,.33,light,10 if m.detail else 6,5 if m.detail else 3)
        if m.detail:
            m.ellipsoid(x,F+.39,7.98,.31,.076,.225,buff,8,4)
            for s in (-1,1):
                for j in range(4):
                    m.ellipsoid(x+s*(.55+j*.19),F+.21,7.86+.071*j,
                                .16,.11,.105,light,6,3)
    for i in range(17):
        x = (i-8)*.91
        face(x,22.56,.24,.35,slate,.54,.15)
        if m.detail:
            face(x,22.78,.33,.13,iron,.61,.23)
            if i<16:
                face(x+.455,22.74,.15,.17,iron,.43,.12)

    # Rear industrial sash, facing the mid-block court.
    for i in range(6):
        z = [1.04,4.93,8.91,12.56,16.14,19.71][i]
        for j in range(7):
            x = (j-3)*2.1
            tint = room_window("445661",x,-F,z)
            if m.detail:
                box(x,-F-.016,z,1.4,.09,2.26,tint)
            else:
                m.wall((-7.88,-F),(7.88,-F)).panel(x+7.88,z,1.4,2.26,tint,.04)
            if m.detail:
                box(x,-F-.062,z-.13,1.61,.23,.13,buff)
                box(x,-F-.061,z+1.22,1.43,.071,.089,bronze)
                box(x,-F-.037,z+2.26,1.57,.15,.17,shadow)

    roof = 23.27
    for x in (-7.62,7.62):
        box(x,0,roof,.29,26.64,.42,brick("916554"),top="c5b8ab")
    box(0,-13.15,roof,15,.34,.41,iron)
    box(0,13.12,roof,15,.32,.29,iron)
    box(0,7.11,roof,14.78,10.75,.17,"b5aca1")
    box(0,12.31,23.44,14.6,.062,1.02,clear_glass("82adb3"))
    for i in range(11):
        box((i-5)*1.45,12.31,23.44,.068,.125,1.09,slate)
    box(0,12.31,24.53,14.64,.112,.065,iron)
    if m.detail:
        for i in range(9):
            box(0,2.8+i*1.05,23.425,14.73,.029,.033,"968e83")
    box(-.76,-1.65,roof,3.98,5.98,3.06,"938780")
    box(-.76,-1.65,26.33,4.21,6.22,.16,"c6c2b9")
    box(-.61,1.35,roof,1.28,.12,2.33,slate)
    for x,y in [(-6,8.8),(-6,10.4),(5.92,8.42)]:
        m.column(x,y,23.44,.37,.64,iron,8,cap="c9c4ba")
    for x,y,n in [(5.62,-10.9,5),(3.38,-10.9,5),(-5.78,-9,3),(3.54,-.55,2)]:
        for j in range(n):
            v = y+j*1.63
            box(x,v,roof,1.33,1.39,.76,"959897",top="b8bcb9")
            if m.detail:
                m.column(x,v,24.03,.48,.068,slate,10)
                m.column(x,v,24.098,.16,.05,iron,8)
                for k in range(3):
                    box(x,v-.705,23.43+k*.14,1.07,.045,.069,slate)
