from art import metal, room_window, brick, window

PLACE = dict(name="Manhattan Mini Storage — 41 East 21st Street",
             group="building", at=[-73.98794879, 40.73943535], angle=-29.438,
             replace=[[0, 0, 2, 2]],
             view=[0, -12, 11, 19.68, 46, 30])


def build(m):
    # Distances into the lot are from the street plane.
    w, depth = 15.355, 29.43
    west = -14.795  # clear command 58 along its full street return
    slate = metal("373c45")
    joint = metal("535964")
    dark = metal("222831")
    zinc = metal("b7bbc0")
    yellow = metal("ffb425")
    roof = "dedad0"
    party = brick("977267")

    def block(a, b, front, back, z, upper, paint, **kw):
        assert a < b and front < back and z < upper
        m.box((a+b)/2, (front+back)/2-depth/2, z, b-a, back-front,
              upper-z, paint, **kw)

    # The 39.7 m party wall ends at local y 11.001. Its 6.5 m wing
    # flares slightly east. Above it recover the surveyed back corner.
    turn = 25.73
    block(west, w, 7, turn, 0, 17.4, party, top=roof)
    block(-14.76, w, turn, 28.685, 0, 4.36, party)
    block(-8.88, w, 28.685, depth, 0, 4.36, party)
    block(-14.76, w, turn, depth, 4.36, 6.55, party)
    block(-w, w, turn, depth, 6.55, 17.4, party, top=roof)
    block(west, w, .075, 7, 5.5, 17.4, joint, top=roof)
    block(-12.7, -3.76, .075, 14.82, 17.4, 26.44, party, top=roof)
    block(-3.76, 11.62, .075, 7, 17.4, 22.45, party, top=roof)
    block(11.62, w, .075, 9, 17.4, 19.9, party, top=roof)

    # A recessed pair of drive-in openings, sharing one loading hall.
    block(west, -1.46, .075, 7, 0, 5.5, slate)
    block(5.9, w, .075, 7, 0, 5.5, slate)
    block(1.8, 2.64, 0, .85, 0, 5.5, slate)
    block(-1.46, 5.9, .075, 7, 5.17, 5.5, slate)
    block(-1.46, 5.9, .08, 7, 0, .17, "867b6f")
    block(-1.46, 5.9, 6.91, 7, .065, 5.17, "b7b4a6")
    for a,b in [(-1.46, -1.37), (5.81, 5.9)]:
        block(a,b,.19,6.91,.065,5.17,"d0cdc3")
    for x in (-1.45, 1.8, 2.64, 5.9):
        m.column(x, -14.66, 0, .165, .36, yellow, 10)
        m.column(x, -14.66, .36, .165, .13, yellow, 10, upper=.075)
    for x in (-.8, 5.25):
        m.light(x, -12.8, 3.6, 4, "ffd697", False)
        block(x-.09,x+.09,4.7,4.88,.065,1.32,yellow)
        block(x-.12,x+.12,1,4,5.1,5.17,window("e6ddbf"))
    if m.detail:
        for i in range(7):
            block(-1.35,5.8,.3+i*.9,.37+i*.9,5.04,5.1,dark)
        for i in range(19):
            x = -1.3+i*.38
            block(x,x+.04,6.86,6.91,1.32,5.1,zinc)

    # Two sizes of folded metal cassettes, with staggered pale courses
    # over the display bay and scattered charcoal blanks over the office.
    def panel(a,b,z,h,tint,projection=0):
        block(a,b,-projection,.075,z,z+h,tint)

    def silver(a,b,h,n,rows):
        dx, dz = (b-a)/n, (h-5.5)/rows
        palette = ("babdc2","c6c8cc","c0c4c9","b5bac1","c2c5ca")
        if not m.detail:
            block(a,b,0,.075,5.5,h,zinc)
        for j in range(rows):
            for i in range(n):
                x,z = a+i*dx, 5.5+j*dz
                accent = (i*13+j*17+(j%3)*6+(i%5)*3)%41 < 5 and j>0 and n>3
                tint = slate if accent else metal(palette[(i*3+j*7+i*j)%5])
                if not m.detail:
                    if accent:
                        block(x,x+dx,-.035,0,z,z+dz,slate)
                    continue
                gap = .018
                panel(x+gap,x+dx-gap,z+gap,dz-2*gap,tint,.035 if accent else 0)

    silver(west,-12.7,17.4,3,7)
    silver(-3.76,11.62,22.45,18,10)
    silver(11.62,w,19.9,4,8)
    for j in range(58):
        z = 3.35+j*.395
        steps = [0, 2+(j%3), 6+(j%2), 10]
        for k,(l,r) in enumerate(zip(steps,steps[1:])):
            pale = (j*7+k*11)%19 < 3
            tint = metal("eeeee9" if pale else ("484c53","50545b","424750")[(k+j)%3])
            if m.detail or pale:
                block(-12.69+l*.892,-12.71+r*.892,-.045,.075 if m.detail else .02,z,z+.37,tint)
    if not m.detail:
        block(-12.7,-3.76,.02,.075,3.35,26.26,slate)
    for a,b,h in [(west,-12.7,17.4),(-12.7,-3.76,26.44),
                  (-3.76,11.62,22.45),(11.62,w,19.9)]:
        block(a,b,-.09,.075,h-.16,h,joint)

    # Display, office, steel service doors and double entrance.
    for a,b in [(-11.3,-5.2),(7.9,13.6)]:
        dx = (b-a)/4
        block(a-.13,b+.13,-.055,.075,0,3.34,dark)
        for i in range(4):
            x = a+dx*i
            pane = room_window("566875",x+dx/2,-14.4,.14)
            block(x+.04,x+dx-.04,-.1,-.055,.14,3.23,pane)
            if m.detail:
                block(x,x+dx,-.145,-.1,2.7,2.78,dark)
                if a>0 and i<2:
                    block(x,x+dx,-.15,-.1,1,1.075,dark)
                    block(x+.12,x+.16,-.22,-.15,.86,1.18,zinc)
    for x in (-14.2,-2.85,14.3):
        block(x-.53,x+.53,-.04,.075,0,2.73,dark)
        block(x-.43,x+.43,-.08,-.04,.04,2.56,joint)
        if m.detail:
            block(x+.24,x+.38,-.145,-.08,1,1.08,zinc)
    for a,b in [(west,-12.7),(-3.76,w)]:
        block(a,b,-1.02,.075,5.41,5.72,yellow)
        if m.detail:
            block(a,b,-1.075,-1.02,5.69,5.75,metal("ffd368"))
    if m.detail:
        for x in (-2.84,6.61):
            block(x-.46,x+.46,-.05,.075,4.14,4.92,zinc)
            for j in range(6):
                block(x-.39,x+.39,-.095,-.05,4.2+j*.11,4.27+j*.11,dark)
        for x in (-13.7,10.55):
            block(x-.09,x+.09,-.73,.04,8.1,10.96,slate)

    # Membrane edges, grouped condenser cabinets, pipe curbs and fan collars.
    for a,b,y,h in [(-w,w,depth,17.4),(-12.7,-3.76,14.82,26.44),
                    (-3.76,11.62,7,22.45),(11.62,w,9,19.9)]:
        if h < 26:
            block(a,b,y-.2,y,h,h+.14,"cdc5b9")
    for x,y,h,count in [(-1.8,4,22.45,3),
                        (8.3,5.4,22.45,2),(-11,24,17.4,2),
                        (8,22,17.4,2),(11,14,17.4,1)]:
        for i in range(count):
            u = x+1.56*i
            base = h
            block(u-.69,u+.69,y-1,y+1,base,base+.23,joint)
            block(u-.61,u+.61,y-.92,y+.92,base+.23,base+.87,zinc)
            if m.detail:
                for j in range(4):
                    block(u-.5,u+.5,y-.965,y-.92,base+.32+j*.12,base+.37+j*.12,slate)
            m.column(u,y-14.715,base+.87,.46,.09,joint,12,cap=dark)
            if m.detail:
                m.column(u,y-14.715,base+.96,.16,.055,zinc,8)
