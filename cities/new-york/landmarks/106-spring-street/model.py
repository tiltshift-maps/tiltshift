from art import brick, glass, metal, room_window

PLACE = dict(name="106 Spring Street", at=[-73.99991883, 40.72337245],
             angle=-32.73878, group="building", replace=[[0, 0, 5, 5]],
             view=[1, 1, 13, 19.65, 54, -103])

# Clockwise from the intersection when walking down Mercer, reversed for extrusion.
CORNER = (10.946, 11.306)
PLAN = [(10.951, -11.482), CORNER, (-11.115, 11.306),
        (-11.110, -9.851), (-8.551, -9.851), (-8.551, -11.482)]
BUFF = "dbad72"
CREAM = "efdfc6"
IRON = metal("303b42")
SHOP = "1c3535"
SHADE = "705340"


def storefront(m, w, mercer):
    half = w.length / 2
    w.panel(half, 0, w.length, 5.45, CREAM)
    w.panel(half, 0, w.length, .57, "917867", .06)
    for i in range(1, 8):
        if m.detail:
            w.panel(half, .57 + i*.55, w.length, .055, "ae9981", .07)
    step = (w.length - 1.1) / 6
    for i in range(6):
        s = .55 + step*(i+.5)
        door = i == (0 if mercer else 2)
        width = step - (.97 if door else .8)
        w.box(s, 0, width+.23, .15, 4.55, SHOP, .09)
        w.panel(s, 3.42, width, .88, glass("415354"), .19)
        sill = .14 if door else .55
        w.panel(s, sill, width, 3.2-sill, room_window("496368", *w.pt(s, sill)), .2)
        if m.detail:
            w.box(s, 3.23, width+.35, .26, .14, SHOP, .19)
            w.box(s, .02, width+.22, .35, .12, IRON, .19)
            for sign in (-1, 1):
                w.box(s+sign*width/2, .13, .12, .18, 3.1, SHOP, .18)
                if door:
                    w.box(s+sign*.15, 1, .05, .09, .7, "c59e63", .27)
        if door or i in (2, 3):
            w.box(s, .12, .1, .1, 4.26, SHOP, .21)


def elevation(m, w, mercer):
    half = w.length/2
    storefront(m, w, mercer)
    # Each three-light arcade rises through three floors to a round head.
    pitch = (w.length-1.12)/3
    for g in range(3):
        mid = .56 + pitch*(g+.5)
        unit = (pitch-.63)/3
        for j in (-1, 0, 1):
            s = mid+j*unit
            width = unit-.51
            for floor, (z, h) in enumerate(((5.68, 3.04), (10, 3.13), (14.12, 3.04),
                                             (18.14, 3.26), (22.54, 2.73))):
                pane = room_window(("63808a", "55717b", "75909a")[(j+floor+g)%3], *w.pt(s, z))
                face = w.arch if floor == 3 else w.panel
                face(s, z-.09, width+.24, h+.21, "503e33", .06)
                face(s, z, width, h, pane, .095)
                if m.detail:
                    w.panel(s, z+h*.58, width+.08, .093, "373434", .125)
                    w.box(s, z-.15, width+.34, .25, .11, "edc593", .13)
                    if floor in (1, 2):
                        w.panel(s, z+h+.2, width, .54, "bb8859", .066)
                        for dx in (-.45, 0, .45):
                            x = s+dx
                            m.quad(w.pt(x-.21,z+h+.47,.1), w.pt(x,z+h+.25,.1),
                                   w.pt(x+.21,z+h+.47,.1), w.pt(x,z+h+.69,.1), BUFF)
                    if floor == 3:
                        w.box(s, 21.46, .26, .32, .45, "f0cf9f", .14)
        for sign in (-1, 1):
            x = mid+sign*unit/2
            w.box(x, 5.5, .62, .4, 3.52, BUFF, .14)
            if m.detail:
                for i in range(4):
                    w.box(x, 5.69+i*.82, .64, .42, .37, CREAM, .15)
                for z, h, r in ((9.65, 11, .29), (22.34, 2.96, .21)):
                    m.column(*w.xy(x, .09), z, r, h, BUFF, 8)
                    for dz, radius in ((0, r+.05), (h-.19, r+.08)):
                        m.column(*w.xy(x, .09), z+dz, radius, .19, "f1cb97", 8)
    for k in range(4):
        x = .56+k*pitch
        w.box(x, 5.49, 1.1, .46, 3.53, BUFF, .14)
        w.box(x, 9.57, 1.06, .39, 12.44, BUFF, .11)
        w.box(x, 22.26, 1, .4, 3, BUFF, .12)
        if m.detail:
            for i in range(4):
                w.box(x, 5.69+i*.82, 1.12, .48, .37, CREAM, .15)
            for z, width, h in ((18.54,.28,.45),(18.99,.56,.49),(19.48,.9,1.92),(21.4,1.22,.35)):
                w.box(x,z,width,.26,h,"c38b58",.37)
            for dx in (-.48,.48):
                w.box(x+dx,19.87,.17,.2,1.56,"f0c990",.53)
            m.beam(w.pt(x,20.64,.48),w.pt(x,20.64,.63),.44,"e7b67d",8)
            w.panel(x,22.72,.68,2.22,"c58f5c",.34)
    for z,h,d,c in ((4.55,.93,.38,CREAM),(5.48,.14,.49,"e4c9a8"),
                    (8.98,.54,.42,CREAM),(9.52,.17,.57,SHADE),
                    (21.95,.36,.48,"edc48c"),(25.24,1.11,.48,IRON),
                    (26.35,.35,.89,metal("48535b"))):
        w.box(half + (d/2 if mercer else -d/2),z,w.length+d,d,h,c,d/2)
    if m.detail:
        for z,d,c in ((4.94,.44,"c7af92"),(9.36,.62,"ccac83"),(22.23,.63,BUFF),
                      (25.36,.6,"748087"),(26.17,.72,"657078"),(26.64,.98,"839097")):
            w.box(half + (d/2 if mercer else -d/2),z,w.length+d,d,.09,c,d/2)
        for i in range(26):
            w.box((i+.5)*w.length/26,25.92,.26,.56,.43,IRON,.56)


def escape(m, w):
    s = w.length/2
    for i,z in enumerate((5.48,9.65,13.85,17.9,22.24,26.7)):
        w.box(s,z,5.38,1.45,.13,IRON,1.02)
        w.box(s,z+1.11,5.38,.075,.075,IRON,1.72)
        count = 24 if m.detail else 4
        for j in range(count+1):
            w.box(s-2.65+5.3*j/count,z+.13,.052,.06,1,IRON,1.72)
        for dx in (-2.65,2.65):
            w.box(s+dx,z+.13,.06,.06,1,IRON,.34)
            w.box(s+dx,z+1.11,.07,1.43,.07,IRON,1.02)
        if i == 5:
            break
        rise = (4.17,4.2,4.05,4.34,4.46)[i]
        for out in (.78,1.57):
            m.beam(w.pt(s+1.64,z+.12,out),w.pt(s-1.64,z+rise,out),.09,IRON,4)
            if m.detail:
                m.beam(w.pt(s+1.64,z+1,out),w.pt(s-1.64,z+rise+.94,out),.043,IRON,4)
        if m.detail:
            for j in range(1,16):
                w.box(s+1.64-3.28*j/16,z+rise*j/16,.24,.83,.065,IRON,1.17)
    for dx in (-.26,.26):
        w.box(s-2+dx,1.86,.065,.08,3.62,IRON,1.76)
    if m.detail:
        for i in range(11):
            w.box(s-2,1.89+i*.32,.56,.08,.05,IRON,1.76)


def roof(m):
    # Registered CityGML faces, aligned to the footprint at the outer edges.
    pale = "d5cfc0"
    m.prism([(-11.11,-9.851),(-8.551,-9.851),(-8.551,-11.482),
             (-4.64,-11.482),(-11.11,-4.65)],26,26.3,"988675",pale)
    hut = [(-11.11,-4.65),(-4.64,-11.482),(-2.35,-9.27),(-8.92,-2.05),(-11.09,-4.11)]
    m.prism(hut,26,30.04,brick("9e715b"))
    m.prism(hut,30.04,30.2,"afa99c",pale)
    m.box(-5.95,1.74,26,3.2,3.36,3.4,"b5afa2",top=pale)
    for x,y,w,d in ((-2,-9.44,2.35,1.43), (8.57,-8.78,1.73,2.45), (-6,5,2,1.7)):
        m.box(x,y,26,w,d,.38,"8f908c")
        m.box(x,y,26.38,w-.17,d-.17,.12,glass("627980"))
        if m.detail:
            for j in (-1,0,1):
                m.box(x+j*w/4,y,26.5,.065,d,.06,"ddd6c5")
    m.column(.45,-.55,26,1.06,.37,"716e66",10)
    m.dome(.45,-.55,26.36,.91,.55,glass("4d656e"),10,3)
    x,y = -9.43,-8.48
    m.column(x,y,26.3,.92,.68,IRON,12)
    m.column(x,y,26.98,1.22,2.55,"a87e5d",16)
    m.column(x,y,29.53,1.33,.63,"88705d",16,upper=.06)
    if m.detail:
        for i in range(4):
            m.column(x,y,27.16+.71*i,1.24,.065,IRON,16)


def build(m):
    m.prism(PLAN,0,26,brick("d6aa78"),"ded9c9")
    for i in (0,1):
        wall = m.wall(PLAN[i],PLAN[i+1])
        elevation(m,wall,i==0)
        if i==0:
            escape(m,wall)
    roof(m)
