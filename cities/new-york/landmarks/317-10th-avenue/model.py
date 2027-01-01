"""317 Tenth Avenue. Local x follows the row northward."""
from art import brick, metal, glass, room_window

PLACE = dict(name="317 Tenth Avenue", at=[-74.00198249, 40.75116396],
             angle=60.768317, group="building", detail=52,
             view=[0, -7, 9.5, 20.86, 57, -55], replace=[[0, 0, 3, 4]])

PLAN = [(-3.6995,-9.2916),(3.7202,-9.2916),(3.7177,6.1829),
        (2.5294,7.3076),(2.5289,10.2023),(-2.6128,10.2022),
        (-2.6124,7.3075),(-3.702,6.3777)]
IRON = metal("373437")
STONE = "c6b392"


def build(m):
    m.prism(PLAN, 0, 17.41, brick("a04f3d"), cap="cec8b7")
    front, _, _, _, back, *_ = m.walls(PLAN)
    # Individual heads rise out of a continuous narrow stone course.
    for floor in range(4):
        z = 4.32 + 3.03*floor
        front.panel(3.71,z+1.67,7.41,.16,STONE,.025)
        front.box(3.71,z-.12,7.41,.14,.11,"775046",.055)
        for j,s in enumerate((.99,2.8,4.62,6.43)):
            front.box(s,z+1.8,1.36,.15,.27,STONE,.06)
            for side in (-.59,.59):
                front.panel(s+side,z+1.66,.18,.24,STONE,.066)
            front.panel(s,z,1.02,1.86,IRON,.08)
            tint = room_window(("55606a","434955","697278")[(floor+j)%3],
                               *front.pt(s,z))
            front.panel(s,z+.08,.84,1.69,tint,.108)
            front.panel(s,z+.9,.91,.065,IRON,.138)
            if m.detail:
                front.box(s,z-.065,1.18,.25,.105,"a59984",.105)
                for dx in (-.49,.49):
                    front.box(s+dx,z,.075,.095,1.84,IRON,.105)
                if (floor,j) in ((0,0),(0,2),(2,2),(3,1)):
                    front.box(s,z+.05,.69,.39,.39,"b2aca0",.29)
                    for k in range(4):
                        front.panel(s,z+.12+k*.068,.56,.035,IRON,.505)
                if floor in (1,2):
                    front.box(s,z+2,.34,.22,.2,"726252",.14)
        for s in (.87,2.56,4.25):
            back.panel(s,z,1,1.83,"624941")
            back.panel(s,z+.08,.82,1.65,room_window("526069",*back.pt(s,z)),.07)
            back.box(s,z-.1,1.13,.19,.12,"997a63",.075)
            if m.detail:
                back.panel(s,z+.94,.9,.06,IRON,.103)
    # Ribbed olive fascia terminates beside the neighbor's ornamental crown.
    front.box(3.71,15.96,7.41,.19,1.45,metal("797749"),.085)
    for i in range(7):
        front.box(3.71,16.02+i*.211,7.41,.12,.065,"535438",.19)
    front.box(3.71,17.35,7.41,.36,.12,"87805a",.115)

    # Shop display, entrance, narrow return and separate house door.
    front.box(3.71,0,7.41,.17,3.93,"372e2b",.07)
    for j,(s,w) in enumerate(((.89,1.28),(2.48,1.61),(4.15,1.43),(5.47,.91),(6.69,1.04))):
        door = j in (1,4)
        sill = .21 if door else .57
        front.panel(s,.08,w,3.27,"765342" if door else IRON,.18)
        front.panel(s,sill,w-.17,2.64-sill,glass("435056"),.21)
        front.panel(s,2.76,w-.17,.45,glass("5e6460"),.21)
        if m.detail:
            front.box(s-w/2,.05,.085,.18,3.36,IRON,.23)
            if door:
                front.box(s+.31,.91,.04,.09,.43,"d0af75",.27)
            else:
                front.box(s,.47,w,.21,.09,"ac9473",.22)
    front.box(3.71,3.49,7.4,.34,.46,"503831",.14)
    front.box(3.71,3.94,7.41,.47,.1,"342e2b",.2)
    for a,b in ((.06,3.36),(3.43,5.98)):
        m.quad(front.pt(a,2.92,1.04),front.pt(b,2.92,1.04),
               front.pt(b,3.47,.24),front.pt(a,3.47,.24),"333039")
        front.box((a+b)/2,2.73,b-a,.08,.2,"302d32",1.04)
        front.panel((a+b)/2,2.735,b-a,.038,"c7bc9e",1.1)

    # Low white coping follows both clipped shoulders of the rear extension.
    for wall in m.walls(PLAN)[1:]:
        wall.box(wall.length/2,17.41,wall.length,.16,.23,"e0dacc",-.081)
    m.box(-.55,.7,17.41,1.62,2.23,1.46,"998477")
    m.box(-.55,.7,18.87,1.77,2.38,.13,"dad6c6")
    m.box(-.54,-.43,17.48,.84,.06,1.22,IRON)
    for x,y in ((-3.22,-6.6),(3.26,3.7),(-2.16,8.4)):
        m.box(x,y,17.41,.6,.88,.82,brick("985a47"))
        m.box(x,y,18.23,.7,.98,.12,"c3b59c")
        if m.detail:
            m.column(x,y,18.35,.18,.22,IRON,8)
    if m.detail:
        for y in (-7,-4,4,7):
            m.column(1.44,y,17.41,.12,.53,"898783",8)
            m.column(1.44,y,17.94,.18,.08,"acaea9",8)
        for y in (-5.3,5.45):
            m.box(.36,y,17.41,.92,1.13,.18,"807d76")
            m.box(.36,y,17.59,.78,.99,.07,glass("7d9096"))
