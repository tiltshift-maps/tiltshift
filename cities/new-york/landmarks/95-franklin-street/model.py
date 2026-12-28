from art import ashlar, brick, metal, glass, room_window

PLACE = dict(name="93–95 Franklin Street", at=[-74.00514347, 40.71798439],
             group="building", angle=-30.86, replace=[[0, 0, 2, 2]],
             frame=395, view=[.1, 9.5, 18, 20.09, 44, -103])

stone = ashlar("d9ccb4")
cream, edge, shade = "eddfc5", "c6b79f", "87796a"
iron, sash = metal("605c50"), "b6ae98"
roof, coping = "534f4e", metal("b7b2a7")
side = brick("b19b86")


def build(m):
    # Local north faces Franklin. The last stretch of the return meets
    # projecting piers on the existing Church Street rear elevation.
    wing = [(.03, -16.126), (6.838, -16.128), (6.837, -5.82),
            (-8.234, -5.82), (-8.234, -7.318), (-.138, -7.319),
            (-.138, -10.41), (.03, -10.41)]
    m.prism(wing, -.35, 15.1, side, "817369")
    m.prism([(-8.234,-5.82),(6.837,-5.82),(6.836,12.212),(-8.236,12.215)],
            -.35, 27.5, side, roof)
    front = m.wall((6.836,12.212),(-8.236,12.215))
    def band(z, depth, h, paint):
        front.box(7.536, z, 15.07, depth+.03, h, paint, depth/2-.015)

    band(0,.055,5.05,iron)
    band(5.05,.08,22.42,stone)
    # Double doors in the eastern pair and the raised school entry.
    for j in range(6):
        s = 1.536 + 2.4*j
        door = j in (0,1,3)
        front.panel(s,3.62,1.84,.95,glass("425151"),.09)
        front.panel(s,.89,1.88,2.49,room_window("46565a",*front.pt(s,.89)),.09)
        if door:
            front.box(s,.1,.095,.09,3.4,iron,.13)
            if m.detail:
                for sign in (-1,1):
                    front.box(s+sign*.16,1.04,.042,.06,.39,metal("c4af84"),.18)
        if m.detail:
            front.box(s,3.44,2,.12,.12,sash,.12)
            front.box(s,.79,2,.12,.09,sash,.12)
            front.box(s,1.94,1.88,.05,.05,iron,.13)
    # Shallow landing and iron guard in front of the western shop bays.
    front.box(11.52,0,6.48,1.05,.34,edge,.62)
    for j in range(2):
        front.box(8.75,0,1.61,.26,.24-.12*j,cream,1.26+.26*j)
    if m.detail:
        for s in (9.65,10.89,12.13,13.37,14.61):
            front.box(s,.34,.056,.056,.92,iron,1.09)
        for z in (.72,1.23):
            front.box(12.13,z,5.02,.056,.055,iron,1.09)
            front.box(9.65,z,.056,.92,.055,iron,.63)
    for j in range(7):
        s = .336+2.4*j
        x,y = front.xy(s,.32)
        front.box(s,0,.62,.57,.71,edge,.32)
        m.column(x,y,.71,.226,3.61,cream,12 if m.detail else 7,upper=.18,cap=False)
        m.column(x,y,4.32,.19,.39,edge,8,upper=.33,cap=False)
        front.box(s,4.71,.66,.62,.18,cream,.32)
        if m.detail:
            for z,r in ((.7,.29),(.83,.255),(4.26,.22),(4.56,.31)):
                m.column(x,y,z,r,.085,cream,10)
            for dx in (-.205,0,.205):
                front.box(s+dx,4.46,.085,.12,.22,cream,.57)
            for dx in (-.11,0,.11):
                front.panel(s+dx,.94,.028,3.26,edge,.532 if dx==0 else .5)
    for z,d,h,c in [(4.88,.56,.29,edge),(5.17,.77,.14,cream),(5.31,.84,.1,edge),
                    (6.04,.29,.13,cream),(26.31,.3,.16,cream),(27.02,.67,.23,edge),
                    (27.25,.84,.17,cream),(27.42,.88,.08,coping)]:
        band(z,d,h,c)
    for j in range(7):
        s = .336+2.4*j
        front.box(s,26.47,.23,.5,.56,cream,.32)
        if m.detail:
            front.box(s,26.85,.32,.6,.16,edge,.35)
            front.box(s,5.41,.29,.16,.63,edge,.15)
    if m.detail:
        for k in range(52):
            w = .58 if k%2 else .36
            for s in (w/2,15.072-w/2):
                front.box(s,5.46+k*.4,w,.14,.345,cream,.137)
        for k in range(39):
            front.box(.3+k*.38,5.055,.13,.17,.14,cream,.61)

    for row,(z,h) in enumerate([(6.18,3.52),(10.99,3.04),(15.17,2.92),
                                (19.22,2.8),(23.12,2.42)]):
        if row:
            band(z-.15,.245,.15,cream)
        for j in range(6):
            s = 1.736 + 2.32*j
            pane = room_window(("475760","52626a","40505a")[(row+j)%3],*front.pt(s,z))
            front.panel(s,z,1.59,h+.1,shade,.115)
            front.panel(s,z,1.283,h,pane,.154)
            front.box(s,z+h+.17,1.96,.34,.16,shade,.235)
            front.panel(s,z+h*.49,1.32,.087,sash,.191)
            if m.detail:
                for sign in (-1,1):
                    front.box(s+sign*.754,z,.16,.14,h+.18,cream,.19)
                    front.box(s+sign*.65,z,.057,.09,h,sash,.163)
                    front.panel(s+sign*.51,z-.33,.18,.19,edge,.16)
                front.panel(s,z,.046,h,sash,.193)
                for k in (.245,.75):
                    front.panel(s,z+h*k,1.28,.039,sash,.191)
                front.box(s,z+h,1.72,.18,.17,edge,.19)
                front.box(s,z+h+.33,2.04,.43,.088,cream,.272)
                front.box(s,z-.156,1.82,.29,.11,edge,.196)

    # Setback apartment, raised glazed strip and high eastern enclosure.
    m.box(.97,.995,27.5,11.73,13.63,3.1,ashlar("ab9f90"),top=roof,bottom=False)
    m.box(3.92,2.41,30.6,5.83,7.42,3.2,ashlar("998f82"),top=roof,bottom=False)
    m.box(.75,9.4,27.5,7.22,3.18,2.1,iron,top=glass("73858d"),bottom=False)

    def lights(wall, count, z, h, width):
        for i in range(count):
            s = (i+.5)*wall.length/count
            wall.panel(s,z,width,h,room_window("475964",*wall.pt(s,z)),.055)
            if m.detail:
                wall.panel(s,z,.064,h,iron,.088)
                wall.box(s,z-.11,width+.18,.19,.11,edge,.079)
                wall.panel(s,z+h*.64,width,.06,sash,.094)

    rear = m.wall((-8.234,-5.82),(6.837,-5.82))
    for z in (15.65,19.61,23.6):
        lights(rear,6,z,2.63,1.64)
    for z in (1.1,6.22,11.06):
        lights(m.wall((-8.234,-7.318),(-.138,-7.319)),3,z,2.85,1.5)
        lights(m.wall((.03,-16.126),(6.838,-16.128)),3,z,2.85,1.34)
    lights(m.wall((4.36,10.99),(-2.86,10.99)),6,27.64,1.78,1.09)
    lights(m.wall((-4.895,-5.82),(6.835,-5.82)),5,27.93,2.26,1.77)
    lights(m.wall((-4.895,7.81),(-4.895,-5.82)),5,27.94,2.28,1.87)

    for x,y,w,d,z in [(-.7,3.197,15.07,18.03,27.5),(.97,.995,11.73,13.63,30.6),
                      (3.92,2.41,5.83,7.42,33.8)]:
        for sign in (-1,1):
            m.box(x,y+sign*(d-.15)/2,z,w,.15,.2,coping,bottom=False)
            m.box(x+sign*(w-.15)/2,y,z,.15,d-.3,.2,coping,bottom=False)
    for i in range(7):
        m.box(-2.83+i*1.193,9.4,29.6,.056,3.18,.08,iron)
    for i in range(4):
        for j in range(3):
            x,y = 1.79+i*1.38,-4.97+j*1.24
            m.box(x,y,30.6,1.04,.96,.66,metal("979b97"),bottom=False)
            if m.detail:
                m.column(x,y,31.26,.332,.05,iron,8)
                m.column(x,y,31.31,.12,.03,coping,6)
    for x,y,z in [(-3.43,5.84,30.6),(4.6,1.5,33.8),(-2.7,3.27,30.6)]:
        m.box(x,y,z,.96,1.32,.11,edge,bottom=False)
        m.box(x,y,z+.11,.79,1.15,.08,glass("81959b"),bottom=False)
