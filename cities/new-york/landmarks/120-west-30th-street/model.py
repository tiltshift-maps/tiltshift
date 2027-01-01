from art import ashlar, brick, glass, metal, room_window

# Street is local north. The long west boundary splays toward 122.
SW, SE = (-7.136, -15.824), (8.761, -15.828)
NE, NW = (8.771, 14.895), (-10.301, 14.899)
PLACE = dict(name="Satellite Academy High School", group="building",
             at=[-73.99055793, 40.74742847], angle=-28.97,
             frame=340, view=[-.6, 5, 14, 19.62, 30, -122], replace=[[0, 0, 2, 2]],
             buildingCut=[[(-7.26, -14.56), (-6.67, -14.56),
                           (-9.62, 14.86), (-10.289, 14.86)]])

sand = brick("c39a70")
common = brick("996850")
cream = ashlar("e7d4b4")
buff = ashlar("d0b58e")
iron = metal("393f43")
lip = metal("78695a")
red = metal("893f32")
zinc = metal("9ca4a3")


def build(m):
    # Low rear strip, classroom block and raised west roof.
    w, e = (-7.342, -13.82), (8.762, -13.82)
    m.prism([SW, SE, e, w], 0, 6.9, common, "817e77")
    m.prism([w, e, NE, NW], 0, 23.8, common, "aaa49a")
    high = [(-8.14, -2.54), (-.03, -2.13), (-1.09, 13.35), (-9.94, 13.34)]
    m.prism(high, 23.8, 28.4, brick("ac8569"), "e4deca")
    for wall in m.walls(high):
        wall.box(wall.length/2, 28.4, wall.length, .18, .15, cream)
    front = m.wall(NE, NW)
    mid = front.length/2
    front.panel(mid, 0, front.length, 5.25, ashlar("d6cdbb"), .04)
    front.panel(mid, 5.25, front.length, 18.55, sand, .04)

    # Three original storefront spans. Separate recessed school portal at the east.
    for c, width, divisions in [(1.94, 2.14, 2), (5.17, 3.53, 2),
                                (9.87, 5.1, 3), (15.41, 5.23, 3)]:
        door = c == 1.94
        sill = .08 if door else .32
        front.panel(c, sill, width, 4.35-sill, iron, .09)
        for j in range(divisions):
            s = c + width*((j+.5)/divisions-.5)
            front.panel(s, sill+.14, width/divisions-.14, 3.97-sill,
                        glass("49616a" if door else "67818a"), .14)
            if m.detail and door:
                front.box(s, .96, .76, .09, .08, zinc, .21)
        front.box(c, 2.81 if door else 3.22, width, .09, .12, iron, .17)
        if door:
            for s in (c-1.27, c+1.27):
                front.box(s, 0, .4, .65, 4.18, cream, .31)
                for z in (0, 3.68):
                    front.box(s, z, .49, .74, .2, red, .32)
            front.box(c, 4.15, 3.08, .78, .23, cream, .31)
            front.box(c, 4.38, 3.28, .88, .22, red, .34)
            front.box(c, 4.6, 3.44, 1, .11, red, .36)
        else:
            front.box(c, 4.16, width, .17, .4, iron, .1)
            if m.detail:
                for j in range(4):
                    front.panel(c, 4.19+j*.09, width-.1, .03, lip, .22)
    front.box(mid, 5.07, 19.03, .39, .22, cream, .17)

    # Paired sash lights under individual pale heads, grouped in threes.
    for floor in range(5):
        z = 5.84+3.59*floor
        front.box(mid, z-.16, 19, .29, .16, cream, .14)
        for g in range(3):
            for j in (-1, 0, 1):
                s = mid + (g-1)*6.01 + j*1.89
                pane = room_window(("536876", "637b85", "50616b")[(floor+j+2*g)%3],
                                   *front.pt(s, z))
                front.panel(s, z, 1.35, 2.69, iron, .09)
                front.panel(s, z+.12, 1.12, 2.45, pane, .14)
                front.box(s, z+2.69, 1.57, .24, .27, buff, .12)
                if m.detail:
                    front.box(s, z+1.42, 1.19, .08, .1, iron, .2)
                    front.box(s, z+2.63, 1.37, .29, .09, lip, .14)
                    for side in (-.71, .71):
                        front.box(s+side, z, .09, .17, 2.67, buff, .11)
                    front.box(s, z+2.7, .28, .29, .31, cream, .15)
    for z, depth, height, paint in [(23.23,.36,.16,buff), (23.39,.53,.15,lip),
                                    (23.54,.44,.51,buff), (24.05,.89,.17,cream),
                                    (24.22,1.07,.13,lip), (24.35,1.15,.15,cream)]:
        front.box(mid, z, 19.04, depth, height, paint, depth/2-.07)
    if m.detail:
        for i in range(34):
            front.box(.44+i*.55, 23.65, .25, .51, .4, cream, .45)

    back = m.wall(w, e)
    for floor in range(4):
        z = 9.34+3.59*floor
        for i in range(7):
            s = 1.53+2.17*i
            back.panel(s, z, 1.31, 2.42, iron)
            back.panel(s, z+.1, 1.09, 2.23, room_window("50616a", *back.pt(s,z)), .09)
            if m.detail:
                back.box(s, z-.1, 1.52, .25, .12, buff, .1)
                back.panel(s, z+1.25, 1.19, .11, iron, .14)
    for wall in (back, m.wall(e,NE), m.wall(NW,w)):
        wall.box(wall.length/2, 23.8, wall.length, .22, .43, common, -.12)
        wall.box(wall.length/2, 24.23, wall.length, .26, .1, buff, -.12)

    for i in range(3):
        x, y = -4.25-i*.34, .18+i*4.13
        m.box(x,y,28.4,1.65,1.74,.09,lip, top=glass("615e57"))
        if m.detail:
            m.box(x,y,28.49,.07,1.74,.06,zinc)
    m.box(-4.48,-9.16,23.8,4.53,6.24,2.79,common,top="898885")
    m.box(-4.48,-9.16,26.59,4.71,6.4,.19,zinc)
    for x,y in [(-4.5,-4.3), (4.1,8.9), (5.2,.45)]:
        m.box(x,y,23.8,2.75,2.1,1.29,zinc,top="cac8bb")
        for dx in (-.61,.61):
            m.column(x+dx,y,25.09,.5,.11,iron,10)
            if m.detail:
                m.column(x+dx,y,25.2,.16,.09,zinc,8)
        if m.detail:
            for i in range(5):
                m.box(x,y+1.08,24+i*.18,2.46,.08,.08,iron)
    m.box(.55,-6.46,23.8,1,7,.93,zinc)
    m.box(-.92,-3.45,23.8,1.94,1,.93,zinc)
    m.box(7.15,4.6,23.8,1.65,3.45,3.21,buff,top="797775")
    # Round rear plant with dark cap and a short support frame.
    for x in (4.38,6.62):
        for y in (-11.3,-9.1):
            m.box(x,y,23.8,.26,.26,1.03,iron)
    m.column(5.5,-10.2,24.83,1.97,3.16,metal("81796c"),16)
    m.column(5.5,-10.2,27.99,2.06,.56,iron,16,upper=.21)
    if m.detail:
        for z in (25,26.3,27.74):
            m.column(5.5,-10.2,z,2,.1,iron,16,cap=False)
