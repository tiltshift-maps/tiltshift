from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="124 Hudson Street", at=[-74.00821878,40.72033797],
             angle=-7.48, group="building", replace=[[0,0,3,3]],
             view=[-2,1,15,19.46,56,137], frame=386)

clay = brick("d69766")
stone = ashlar("ecc18d")
iron = metal("343841")
coping = "f6d49d"
deck = "bba995"
tar = "696667"


def build(m):
    # Walk from the northwest corner down Hudson and around the garden.
    W, E, N, S = -12.395, 20.725, 18.06, -25.60
    base = [(W,N),(W,S),(3.50,-25.615),(3.50,-.49),(16.605,-.49),
            (16.605,9.71),(E,9.71),(E,N)]
    seventh = [(W,N),(W,7.73),(-9.31,7.73),(-9.31,-21.92),
               (-5.35,-21.92),(-5.35,S),(3.5,-25.615),(3.5,-.49),
               (16.605,-.49),(16.605,12.4),(18.95,12.4),(18.95,15.74),
               (E,15.74),(E,N)]
    eighth = [(-9.31,14.8),(-9.31,-21.92),(1.45,-21.92),(1.45,-12.83),
              (3.5,-12.83),(3.5,-.49),(16.605,-.49),(16.605,13.55),
              (-3.43,13.55),(-3.43,14.8)]
    ninth = [(-6.54,9.12),(-6.54,-19.15),(1.45,-19.15),(1.45,-12.83),
             (3.5,-12.83),(3.5,-.49),(12.18,-.49),(12.18,9.12)]
    m.prism(base,0,22.4,clay,deck)
    m.prism(seventh,22.4,26.1,clay,deck)
    m.prism(eighth,26.1,29.4,clay,deck)
    m.prism(ninth,29.4,33.6,clay,tar)
    m.box(19.83,14.07,22.4,1.77,3.34,8.7,clay,top=tar)
    m.box(18.665,11.055,22.4,4.10,2.69,.40,clay,top=tar)
    m.box(.96,-3.25,33.6,5.08,14.56,3.02,clay,top=tar)

    def lights(w,s,z,b,h,grid=True):
        assert b>1 and h>1 and b/2<=s<=w.length-b/2
        pane = room_window(("547183","465f70","638092")[round(s+z)%3],*w.pt(s,z))
        if m.detail:
            w.panel(s,z,b,h,iron,.045)
            w.panel(s,z+.105,b-.21,h-.21,pane,.105)
            for dx in ([-.225*b,.225*b] if grid else [0]):
                w.panel(s+dx,z+.06,.085,h-.12,iron,.16)
            w.panel(s,z+h*.55,b-.08,.075,iron,.165)
        else:
            w.panel(s,z,b-.10,h-.10,pane,.09)

    def belt(w,end,z,h,reach):
        w.box(end/2,z,end,reach,h,stone,reach/2)
        if m.detail:
            w.box(end/2,z+h,end,reach+.15,.105,coping,(reach+.15)/2)
            w.box(end/2,z-.105,end,reach*.72,.105,"ba8256",reach*.36)

    def street(w,count,north):
        step = w.length/count
        turn = w.length if north else 10.33
        belt(w,w.length,5.14,.58,.30)
        belt(w,w.length,18.68,.83,.42)
        if not north:
            belt(m.wall(w.xy(turn),w.b),w.length-turn,21.72,.56,.45)
        belt(w,turn,25.27,.72,.46)
        for j in range(count):
            s = step*(j+.5)
            loft = north or j<2
            b = step*(.714 if loft else .62)
            # Alternating granite and brick retail piers and inset double doors.
            door = j==count-1 or (north and j==5) or (not north and j==0)
            w.panel(s,.05,step-1.15,5,iron,.05)
            w.panel(s,.22,step-1.42,4.48,glass("344756"),.12)
            if m.detail:
                w.panel(s,3.39,step-1.29,.17,iron,.18)
                w.panel(s,.14,.11,3.25,iron,.18)
                if door:
                    for sign in (-1,1):
                        w.panel(s+sign*.17,1.05,.065,1.06,coping,.22)
                        w.panel(s+sign*.96,.12,.13,3.25,iron,.19)
            for floor in range(4):
                z = 5.91+floor*3.30
                lights(w,s,z,b,2.68 if floor==3 else 2.34)
                if loft and floor<3:
                    w.panel(s,z+2.34,b,.96,metal("46444a"),.05)
                    if m.detail:
                        w.panel(s,z+2.51,b-.33,.62,iron,.115)
                        for k in range(6):
                            w.panel(s+(k-2.5)*.37,z+2.6,.17,.44,"626064",.17)
                elif m.detail and not loft:
                    w.box(s,z-.115,b+.14,.24,.115,"be8154",.12)
            if loft:
                lights(w,s,19.68,b,2.35)
                w.panel(s,22.03,b,.95,iron,.06)
                lights(w,s,22.98,b,2.25)
            else:
                for shift in (-.91,.91):
                    lights(w,s+shift,19.65,1.35,1.99,False)
            if not north and s>turn:
                continue
            if j and m.detail:
                w.panel(j*step,17.51,step-b,1.03,ashlar("dfd2bd"),.085)
                for z in (8.9,12.2,15.5):
                    w.box(j*step,z,.15,.20,.15,iron,.10)
        for j in range(count+1):
            span = .62 if j in (0,count) else 1.24
            s = min(max(j*step,span/2),w.length-span/2)
            w.box(s,0,span,.24,5.02,"99918a",.12)
            for z in (1.35,2.43,3.51):
                w.panel(s,z,span,.49,clay,.29)
            if m.detail:
                w.box(s,4.58,span+.09,.34,.34,stone,.17)

    hudson = m.wall(base[0],base[1])
    ericsson = m.wall(base[-1],base[0])
    street(hudson,10,False)
    street(ericsson,8,True)
    for w,a,b,n in [(hudson,.77,12.8,3),(ericsson,12.5,32.35,5),
                    (hudson,39.45,43.35,1)]:
        w.box((a+b)/2,4.94,b-a,2.58,.17,iron,1.29)
        if m.detail:
            w.box((a+b)/2,5.11,b-a,2.20,.08,metal("778187"),1.46)
            for j in range(n+1):
                s = a+.24+(b-a-.48)*j/n
                m.wire(w.pt(s,5.14,2.42),w.pt(s,8.96,.06),.036,iron)

    # Recessed wings, garden elevations and upper terrace rooms.
    def rows(a,b,n,levels,width):
        wall = m.wall(a,b)
        for z in levels:
            for j in range(n):
                lights(wall,(j+.5)*wall.length/n,z,width,2.14,False)

    rows((-9.31,7.73),eighth[1],8,[22.94],2.18)
    rows(eighth[0],eighth[1],10,[26.65],2.15)
    rows(eighth[-3],eighth[-2],5,[26.65],2.53)
    rows(ninth[0],ninth[1],7,[30.11],2.28)
    rows(ninth[-1],ninth[0],4,[30.11],2.75)
    garden = [6.12,9.42,12.72,16.02,19.66,22.94,26.64,30.18]
    rows((3.5,S),(3.5,-12.83),3,garden[:6],2.42)
    rows((1.45,-19.15),(1.45,-12.83),2,garden[6:],1.95)
    rows((3.5,-12.83),base[3],3,garden,2.35)
    rows(base[3],ninth[-2],2,garden,2.65)
    rows(ninth[-2],base[4],1,garden[:7],2.36)
    rows(base[4],base[5],3,garden[:7],1.93)

    # Terrace edges, chimney stacks and screened plant.
    for ring,z,indices in [(base,22.4,[0,1]),(seventh,26.1,[0,-1]),
                           (eighth,29.4,[0,-3]),(ninth,33.6,[0,-1])]:
        for i in indices:
            w = m.wall(ring[i],ring[(i+1)%len(ring)])
            length = 33.33 if z==22.4 and i==0 else w.length
            s = w.length-length/2
            w.box(s,z,length,.23,.47,clay,-.115)
            if m.detail:
                w.box(s,z+.47,length,.29,.095,coping,-.115)
    for x,y,z,h in [(-8.16,13.67,29.4,2.54),(-8.15,-20.73,29.4,2.27),
                    (-5.57,8.12,33.6,1.83)]:
        m.box(x,y,z,1.85,1.88,h,clay,top=tar)
        if m.detail:
            for i in (-.43,0,.43):
                m.column(x+i,y,z+h,.14,.76,metal("a4a6a6"),6)
    m.box(2.8,4.98,33.6,15.78,1.66,.89,glass("94b1ad"))
    m.box(7.34,2.71,33.6,6.64,2.86,.84,glass("acc3bc"))
    if m.detail:
        for j in range(15):
            m.box(-4.55+j*1.05,4.98,34.49,.08,1.68,.065,iron)
        for j in range(6):
            m.box(4.43+j*1.13,2.71,34.44,.09,2.87,.07,iron)
    for x,y,n,dx,dy,z in [(-4.9,-17.93,14,0,1.55,33.6),
                           (-3.12,-17.93,13,0,1.55,33.6),
                           (4.58,.24,5,1.56,0,33.6),
                           (.88,-9.53,8,0,1.71,36.62)]:
        # Keep the measured high point of the headhouse.
        for i in range(n):
            u,v = x+i*dx,y+i*dy
            if z<36:
                m.box(u,v,z,1.24,1.23,.82,metal("999998"),top="bab9af")
            if m.detail or z>36:
                m.column(u,v,z+(.82 if z<36 else 0),.44,.18 if z>36 else .1,iron,8)
