"""Joined brownstones. Local x runs uptown and the avenue is at negative y."""
from art import brick, glass, metal, room_window

PLACE = dict(name="178–180 Fifth Avenue", at=[-73.99017846, 40.74129065],
             angle=61, group="building", frame=365, view=[-.75, -14.9, 12.4, 20.55, 38, -26],
             detail=62, replace=[[0, 0, 3, 3]])

stone = "ae7059"
trim = "935744"
edge = "ce9273"
shade = "603e38"
wood = "55352f"
iron = metal("433f40")
roof = "c6bfb2"


def build(m):
    # Quantized CityGML walls, with clearance for the compiled 182 frontage.
    main = [(-6.45,-15.25), (4.94,-15.22), (4.94,-.64),
            (4.96,10.16), (-6.48,10.17), (-6.47,-.54)]
    m.prism(main, 0, 21.94, brick("996957"), roof)
    m.prism([main[4], main[3], (4.96,14.16), (-6.45,14.12)], 0, 6.5,
            brick("91604c"), "9d958a")

    def block(x, y, z, w, d, h, paint):
        m.box(x, y, z, w, d, h, paint, bottom=False)

    def pediment(x, y, z, w, rise):
        # Built-up rakes with a recessed triangular tympanum.
        a, b, c = (x-w/2,y,z), (x,y,z+rise), (x+w/2,y,z)
        m.tri(a,c,b,trim)
        for p,q in ((a,b),(b,c)):
            for dy,dz,t,col in [(0,0,.18,shade),(-.06,.15,.09,edge)]:
                if m.detail or not dz or z > 20:
                    u,v = [(i,j+dy,k+dz) for i,j,k in (p,q)]
                    m.beam(u,v,t, col, 4)
        m.tri((x-w/2,y+.1,z),(x,y+.1,z+rise),(x+w/2,y+.1,z),trim)

    front = m.wall((0,-15.25),(1,-15.25))
    # The two commercial openings share a continuous cast metal fascia.
    for x in (-3.68,2.03):
        front.panel(x,0,5.45,4.84,iron,.05)
        for i in range(4):
            u = x+(i-1.5)*1.21
            door = i in (1,2)
            front.panel(u,.12 if door else .38,1.12,2.86 if door else 2.60,
                        glass("44636a" if door else "587580"),.11)
            front.panel(u,3.09,1.12,.59,glass("374754"),.11)
            if m.detail and door:
                block(u+(.43 if i==1 else -.43),-15.43,1,.055,.09,.72,metal("c7ab83"))
        block(x,-15.39,3.78,5.36,.23,.96,"785044" if x<0 else "393233")
    for x in (-6.25,-.76,4.74):
        block(x,-15.4,0,.34,.32,4.94,wood)
        block(x,-15.46,0,.4,.37,.45,shade)
    for z,d,h,col in [(4.77,.35,.27,shade),(5.04,.55,.24,wood),(5.28,.78,.13,edge)]:
        block(-.755,-15.36,z,11.36,d,h,col)

    for x in (-3.6,2.09):
        ornate = x < 0
        y = -15.5 if ornate else -15.28
        wall = m.wall((0,y),(1,y))
        block(x,y+.15,5.41,5.69,.30,16.51,stone)
        # Faceted wooden show window and three independently framed transoms.
        wall.panel(x,5.44,4.87,4.66,wood,.045)
        bay = [(x-2.14,y-.12),(x-1.14,y-.53),(x+1.14,y-.53),(x+2.14,y-.12)]
        for i,(a,b) in enumerate(zip(bay,bay[1:])):
            facet = m.wall(a,b)
            u = facet.length/2
            pane = room_window("63808a",x+(i-1)*1.6,y,5.76)
            facet.panel(u,5.45,2*u,3.66,wood,0)
            facet.panel(u,5.76,2*u-.18,3.08,pane,.035)
            wall.panel(x+(i-1)*1.42,9.18,1.29,.67,pane,.09)
            if m.detail:
                facet.panel(u,7.71,2*u-.14,.066,wood,.075)
                facet.box(u,8.91,2*u,.17,.13,trim,.04)
        m.cap(bay,9.11,shade)
        for a,b in bay:
            block(a,b,5.42,.15,.16,3.7,trim)
            if m.detail:
                for z in (5.46,8.73):
                    block(a,b,z,.23,.23,.23,edge)
        for s in (-1,1):
            block(x+s*2.46,y-.1,5.47,.21,.24,4.71,shade)
        for z,w,d,h,col in [(10,5.1,.3,.43,trim),(10.43,5.33,.48,.17,shade),
                            (10.60,5.48,.61,.13,edge),(15.33,5.65,.35,.14,trim),
                            (19.41,5.66,.29,.44,trim),(19.85,5.66,.42,.105,edge),
                            (21.14,5.67,.41,.27,shade),(21.41,5.67,.62,.34,trim),
                            (21.75,5.67,.85,.18,edge)]:
            block(x,y-.055,z,w,d,h,col)
        for side in (-1,1):
            u = x+side*1.34
            for z,h in ((10.85,3.09),(15.52,2.95),(20.01,.94)):
                attic = z>20
                w = 1.31 if attic else 1.42
                wall.panel(u,z-.06,w+.17,h+.16,shade,.045)
                wall.panel(u,z,w,h,room_window("526978",u,y,z),.083)
                if m.detail:
                    wall.panel(u,z,.054,h,wood,.122)
                    if not attic:
                        wall.panel(u,z+h*.53,w,.07,wood,.12)
                for sign in (-1,1):
                    j = u+sign*(w/2+.15)
                    block(j,y-.09,z-.08,.16,.23,h+.26,trim)
                    if m.detail and not attic:
                        block(j,y-.22,z,.058,.07,h+.05,edge)
                        block(j,y-.14,z-.43,.21,.29,.24,trim)
                        if ornate:
                            block(j,y-.18,z+h-.21,.19,.31,.38,shade)
                            block(j,y-.24,z+h+.09,.26,.38,.23,trim)
                if not attic:
                    block(u,y-.13,z-.17,1.98,.38,.14,edge)
                    block(u,y-.08,z+h+.12,1.94,.24,.24,trim)
                    block(u,y-.16,z+h+.36,2.21,.49,.16,shade)
                    if m.detail:
                        block(u,y-.18,z+h+.52,2.26,.54,.07,edge)
                    if ornate and z<12:
                        pediment(u,y-.32,z+h+.58,2.09,.43)
            if m.detail and ((side==1 and ornate) or (side==-1 and not ornate)):
                z = 15.55 if ornate else 10.88
                block(u,y-.28,z,.78,.48,.45,"bcb6a9")
                wall.panel(u,z+.08,.63,.28,iron,.54)
        if m.detail:
            for i in range(17):
                block(x+(i-8)*.32,y-.26,21.14,.145,.26,.29,trim)
            for i in range(9):
                block(x+(i-4)*.58,y-.29,5.04,.21,.3,.2,trim)
        if ornate:
            pediment(x,y-.28,21.94,5.38,1.14)

    # Rear elevation above the low extension.
    rear = m.wall((0,10.17),(-1,10.17))
    for u in (-4.92,-2.18,.66,3.4):
        for z,h in ((7,2.46),(11.1,2.66),(15.81,2.55),(19.94,1.04)):
            rear.panel(-u,z,1.28,h,room_window("465866",u,10.17,z),.05)
            rear.box(-u,z-.11,1.54,.21,.13,"bc8d73",.08)
            if m.detail:
                rear.panel(-u,z+h*.57,1.3,.08,wood,.1)
                rear.box(-u,z+h,1.53,.2,.18,trim,.06)
    for u in (-6.29,4.78):
        block(u,-2.51,21.94,.23,25.29,.30,trim)
    block(-.76,10,21.94,11.06,.21,.27,trim)
    block(-.76,-2.55,21.94,.18,24.91,.18,"998675")
    for u,v,w,d in [(-3.47,-2.4,1.57,3.25),(-3.89,-10.26,1.04,1.24),
                    (1.93,-8.33,.94,1.62),(2.29,.86,1.12,1.73)]:
        block(u,v,21.94,w,d,.23,iron)
        block(u,v,22.17,w-.19,d-.19,.09,glass("78868b"))
        if m.detail:
            block(u,v,22.26,.07,d,.055,"dad3c4")
            for j in (-1,0,1):
                block(u,v+j*d*.24,22.26,w,.065,.055,"dad3c4")
    for u,v in [(-1.3,6.7),(.06,7.5),(-1.38,-11.3),(-.2,2.44)]:
        block(u,v,21.94,.76,1.54,.82,brick("905c49"))
        block(u,v,22.76,.9,1.66,.12,"d7cbb6")
    for u in (-4.68,-2.42,.26,2.36):
        block(u,12.11,6.5,1.25,1.75,.74,"aea99d")
        block(u,12.11,7.24,.98,1.45,.08,iron)
