from art import brick, ashlar, metal, glass, room_window

PLACE = dict(name="349 Broadway", at=[-74.00431953, 40.71714883],
             angle=-30.88, group="building", replace=[[0, 0, 3, 3]],
             view=[14, -3, 20, 19.15, 43, -36], frame=332)

# Leonard runs along local X. The two short northern contacts and west
# wall use the adjoining finished surfaces, including the slight skew.
PLAN = [(-22.182, -4.598), (24.175, -4.594), (24.483, 4.065),
        (6.858, 4.134), (-14.439, 4.135), (-14.535, 6.116),
        (-23.335, 6.15)]
sand = brick("ceb69e")
stone = ashlar("bcaa98")
ivory = "e4cdb1"
belt = "96765e"
iron = metal("39373a")
shade = "59473e"
roof = "998e83"


def street(m, wall, count):
    step = wall.length / count
    # Dark joints below the three projecting courses.
    for z, h, depth, tint in [(9.25,.64,.38,stone), (9.89,.26,.62,belt),
                              (14.48,.34,.43,belt), (35.53,.42,.46,stone),
                              (40.16,.74,.28,stone), (40.9,.31,.52,belt)]:
        wall.box(wall.length/2, z, wall.length-.08, depth, h, tint, .04)
        if m.detail:
            wall.box(wall.length/2, z-.12, wall.length-.14, depth*.8,
                     .12, shade, .03)
    if m.detail:
        teeth = count*5
        for j in range(teeth):
            wall.panel((j+.5)*wall.length/teeth,40.29,.24,.41,ivory,.21)
            wall.panel((j+.5)*wall.length/teeth,14.54,.19,.19,ivory,.28)

    for i in range(count):
        x = (i+.5)*step
        inner = count > 3 and 3 <= i < count-3
        if inner:
            wall.panel(x,14.85,step-.19,20.58,belt,.025)
        for floor in range(7):
            z = 10.55+floor*4.26
            w = 1.42 if not inner else 1.72
            pane = room_window(("43515a","53616a","384449")[(i+floor)%3],
                               *wall.pt(x,z))
            if floor == 6:
                wall.arch(x,z,1.82,3.43,ivory,.06,n=8)
                wall.arch(x,z,w,3.22,pane,.105,n=8)
                if m.detail:
                    wall.box(x,z+3.1,.28,.21,.46,stone,.08)
                    for side in (-1,1):
                        wall.panel(x+side*.89,z+2.38,.41,.13,belt,.12)
            else:
                wall.panel(x,z-.09,w+.22,3.15,shade,.065)
                wall.panel(x,z,w,2.91,pane,.11)
                if m.detail and floor in (1,2,3,4) and not inner:
                    wall.box(x,z+3.12,w+.32,.19,.22,stone,.035)
                    wall.panel(x,z+3,.24,.37,ivory,.16)
            if m.detail:
                wall.panel(x,z+1.34,w,.105,iron,.15)
                wall.box(x,z-.14,w+.3,.23,.14,belt,.06)
                if inner:
                    wall.panel(x,z,.085,2.91,iron,.15)

        # Tall shopfront glazing, separate Leonard lobby and corner entry.
        entry = i == (1 if count == 3 else 3)
        width = step-.54
        assert width > 1
        wall.panel(x,.38,width,3.32,glass("34454b"),.06)
        wall.panel(x,5.3,width,3.74,room_window("50606a",*wall.pt(x,5.3)),.07)
        wall.box(x,3.74,width+.08,.33,1.04,iron if entry else "783e32",.11)
        if m.detail:
            for z,h in ((.4,3.26),(5.31,3.7)):
                wall.panel(x,z,.105,h,iron,.13)
                wall.panel(x,z+h-.9,width,.11,iron,.14)
            if entry:
                for dx in (-.79,.79):
                    wall.box(x+dx,.12,.14,.22,3.59,iron,.08)
                wall.box(x,3.69,2.34,1.15,.18,iron,.49)
            else:
                wall.box(x,.04,width,.23,.31,belt,.05)
    for i in range(count+1):
        x = min(wall.length-.26,max(.26,i*step))
        wall.box(x,4.98,.43,.39,4.24,stone,.06)
        if m.detail:
            wall.box(x,8.79,.57,.47,.41,ivory,.13)
            wall.box(x,5.04,.54,.43,.35,belt,.11)
            wall.box(x,.08,.38,.29,3.61,stone,.06)
    if count > 3:
        for i in (3,count-3):
            wall.box(step*i,14.84,.55,.35,20.63,stone,.06)


def escape(m, wall):
    x = wall.length*.5
    for j in range(7):
        z = 10.12+j*4.26
        wall.box(x,z,3.96,1.22,.15,iron,.56)
        wall.box(x,z+1.08,3.96,.09,.09,iron,1.12)
        for k in range(-6,7,1 if m.detail else 3):
            wall.box(x+k*.32,z+.14,.055,.065,.95,iron,1.12)
        for side in (-1,1):
            wall.box(x+side*1.92,z+1.08,.07,1.08,.07,iron,.55)
        if j < 6:
            for d in (.28,.94):
                m.beam(wall.pt(x-1.48,z+.14,d),wall.pt(x+1.48,z+4.3,d),.074,iron,4)
            if m.detail:
                for k in range(1,14):
                    wall.box(x-1.48+2.96*k/14,z+.14+4.16*k/14,.24,.72,.065,iron,.61)


def build(m):
    m.prism(PLAN,0,9.25,stone,False)
    m.prism(PLAN,9.25,41.2,sand,roof)
    street(m,m.wall(*PLAN[:2]),15)
    street(m,m.wall(*PLAN[1:3]),3)
    escape(m,m.wall(*PLAN[:2]))
    court = m.wall(*PLAN[3:5])
    for i in range(5):
        s = 2.4+i*4.18
        for j in range(7):
            z = 10.55+4.26*j
            court.panel(s,z,1.39,2.68,room_window("414c53",*court.pt(s,z)),.06)
            if m.detail:
                court.panel(s,z+1.3,1.39,.1,iron,.11)
                court.box(s,z-.19,1.64,.24,.19,"924f3b",.05)
    end = m.wall(*PLAN[4:6])
    for j in range(7):
        z = 10.55+4.26*j
        end.panel(1,z,.97,2.54,room_window("424954",*end.pt(1,z)),.05)
        if m.detail:
            end.panel(1,z+1.26,.97,.09,iron,.09)
    for i in range(2,7):
        edge = m.wall(PLAN[i], PLAN[(i+1)%7])
        edge.box(edge.length/2,41.2,edge.length-.18,.16,.42,belt,-.1)
    # Three raised survey planes. The back plant and tank sit at opposite
    # ends of the wider return. Keep the deck inside the party walls.
    m.box(-.62,-.09,41.2,11.43,7.03,4.2,brick("ab8770"),top="b4a498")
    m.box(16.39,2.3,41.2,12.53,2.33,2.6,stone,top="d4c8b9")
    m.box(-19.91,-1.72,41.2,3.37,5.55,2.1,stone,top="bcaa99")
    for x in (-4,-1.9,.2,2.3):
        m.column(x,-2.35,45.4,.22,.76,iron,8)
        if m.detail:
            m.column(x,-2.35,46.16,.31,.14,"dbd1c3",8)
    for x in (-15.9,-13.8,8.1):
        m.box(x,-1,41.2,1.66,2.6,1.48,"ada99e",top="dedad2")
        if m.detail:
            for y in (-1.55,-.45):
                m.column(x,y,42.68,.46,.09,iron,10)
    for y in (-3,-.6,1.8):
        m.box(23.57,y,41.2,.21,.21,3.94,iron)
        m.box(23.72,y,43.12,.24,.53,1.77,"ddd7cc")
    x,y = -20.29,3.3
    m.box(x,y,41.2,3.44,3.44,1.44,brick("966951"))
    n = 16 if m.detail else 10
    m.column(x,y,42.64,1.57,3.85,"795a45",n)
    if m.detail:
        for z in (42.77,43.6,44.7,45.98):
            m.column(x,y,z,1.61,.09,iron,n)
    m.column(x,y,46.49,1.57,.76,metal("534945"),n,upper=.08)
