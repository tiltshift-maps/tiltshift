"""410 West 23rd. Local north faces the street, east is left in elevation."""
from art import brick, glass, metal, room_window

PLACE = dict(name="410 West 23rd Street", group="building",
             at=[-74.00195145, 40.74650955], angle=-29.06448,
             view=[0, 3, 14, 20.21, 36, -145], frame=320,
             replace=[[0, 0, 3, 3]])

F = 9.093
iron = metal("493a36")
trim = "ceb59b"
masonry = brick("996354")


def build(m):
    box = m.box
    plan = [(-14.450,-F), (14.448,-F), (14.450,F), (-14.448,F)]
    m.prism(plan, 0, 22.3, masonry, "c3beb0")

    # The two split bays give access to the iron stairs.
    def panel(x, z, w, h, color, out=.04, side=1):
        y = side*(F+out)
        a, b = x+side*w/2, x-side*w/2
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), color)

    def sash(x, z, width, side=1, grille=True, height=1.84):
        tint = room_window("52626a", x, side*F, z)
        panel(x,z,width,height,tint,.075,side)
        if m.detail:
            panel(x,z-.065,width+.15,height+.16,"392f2c",.035,side)
            panel(x,z+height*.46,width,.075,iron,.11,side)
            if width > 1.2:
                panel(x,z,.085,height,iron,.12,side)
            box(x,side*(F+.092),z-.125,width+.23,.24,.115,trim)
        if grille:
            panel(x,z-.61,.95,.44,"b79e87",.04,side)
            panel(x,z-.56,.84,.35,"483f39",.08,side)
            if m.detail:
                for dx in (-.16,.16):
                    panel(x+dx,z-.56,.032,.35,"928576",.12,side)

    for floor in range(5):
        z = 5.54+3.12*floor
        for x in (12.55,5.12,1.3,-2.53,-12.52):
            sash(x,z,1.57)
        sash(-9.58,z,.79)
        for x, direction in ((8.83,-1),(-6.28,1)):
            for dx in (-.92,.92):
                sash(x+dx,z,.78,grille=False)
            h = z-.21
            box(x,F+.59,h,3.52,1.19,.12,iron)
            box(x,F+1.16,h+1.06,3.55,.064,.062,iron)
            for dx in (-1.73,1.73):
                box(x+dx,F+1.16,h,.064,.064,1.1,iron)
                if m.detail:
                    box(x+dx,F+.59,h+1.06,.06,1.15,.062,iron)
            if m.detail:
                for j in range(-8,9):
                    box(x+j*.195,F+1.16,h+.1,.034,.034,.97,iron)
            if floor:
                for y in ([.28,.91] if m.detail else [.65]):
                    m.beam((x+direction*1.15,F+y,h-3.02),
                           (x-direction*1.15,F+y,h+.05),.085,iron,4)
                if m.detail:
                    for j in range(1,13):
                        box(x+direction*(1.15-2.3*j/13),F+.6,
                            h-3.02+3.07*j/13,.23,.68,.055,iron)
        for x in (-12.53,-9.22,-5.86,-2.65,4.96,8.57,12.36):
            if floor == 0 and x > 1.07:  # 400 West 23rd rear return rises 7.5 m
                continue
            sash(x,z,1.68,-1)
        sash(.32,z,.87,-1,False)

    # Street level, from apartments to vestibule to two display windows.
    for x in (-13.5,-11.63,-9.58,-7.19,-5.38,-2.53):
        sash(x,1.86,1.57 if x == -2.53 else .78,grille=x in (-11.63,-9.58,-2.53),height=2.08)
    for x in (-12.55,-2.53):
        panel(x,.12,1.72,.68,"413735")
        if m.detail:
            for j in range(4):
                panel(x,.19+j*.15,1.72,.036,"89776a",.09)
    panel(1.3,0,4.15,3.84,"493933")
    panel(1.58,.58,2.02,2.69,iron,.086)
    for x in (1.1,2.06):
        panel(x,.87,.81,2.12,glass("809390"),.125)
    for j in range(3):
        box(1.58,F+.15+j*.23,.4-j*.2,2.23,.3,.2,"897268")
    box(1.3,F+.91,3.43,4.22,1.85,.73,"963846")
    for x in (-.72,3.32):
        box(x,F+1.75,0,.072,.072,3.46,metal("bda788"))
    for x in (6.54,11.78):
        panel(x,.08,3.99,3.64,iron)
        panel(x,.64,3.7,2.15,glass("688085"),.09)
        panel(x-.99,.12,.91,2.61,glass("394d53"),.13)
        box(x,F+.2,2.93,4.05,.48,.98,"8f3339" if x<10 else "483937")
        if m.detail:
            for dx in (-1.51,-.49,.67):
                panel(x+dx,.23,.08,2.63,iron,.17)
            box(x+.66,F+.15,.46,2.52,.34,.15,trim)
    box(11.78,F+.48,3.05,1.97,.12,.73,"d38948")
    for x in (-12.4,-9.17,-5.86,-2.65):
        sash(x,1.38,1.55,-1,False)
    panel(.08,.05,1.82,2.9,iron,.04,-1)

    # Light roof membrane divided by low seams, with a higher front parapet.
    for side in (-1,1):
        h = .84 if side==1 else .39
        box(0,side*(F-.14),22.3,28.89,.28,h,masonry)
        box(0,side*(F-.14),22.3+h,28.89,.38,.09,trim)
        box(side*14.31,0,22.3,.26,17.62,.4,masonry,top=trim)
        box(side*5.86,0,22.3,.15,17.62,.17,"968981")
    house = [(.56,-2.69),(2.87,-2.69),(2.87,1.17),
             (4.03,1.17),(4.03,3.54),(.56,3.54)]
    m.prism(house,22.3,25.3,brick("825344"),"696462")
    box(.52,.1,22.31,.1,1.15,2.21,iron)
    for x,y in ((-9,1),(-7.4,.5),(5.2,-1),(6.6,-1.1),(8.6,.6),(-4,-2.5)):
        m.column(x,y,22.3,.34,.61,metal("938b80"),8)
        m.column(x,y,22.91,.44,.16,"ded8c7",8)
    for x,y in ((-3,1),(4,4.8),(10,-4)):
        box(x,y,22.3,1.48,1.26,.35,"817976",top=glass("899a9c"))
    if m.detail:
        for x in (-10,-2,6):
            box(x,6.21,22.31,7.52,4.49,.04,"b3aea2")
            for j in range(-3,4):
                box(x+j,6.21,22.35,.044,4.49,.035,"dad4c7")
