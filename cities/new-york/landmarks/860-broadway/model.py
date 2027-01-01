from art import ashlar, brick, glass, metal, room_window

# Broadway, bevel, 17th, east party wall, 18th and the return around the court.
P = [(-26.25,-1.48), (-25.22,-12.24), (-22.78,-15.74), (-3.29,-26.56),
     (24.49,23.51), (11.30,30.83), (-1.50,7.76), (.98,6.38),
     (-5.77,-5.79), (-8.25,-4.42)]
PLACE = dict(name="860 Broadway (Butler Building)", at=[-73.98979766,40.73724449],
             group="building", view=[-7,-6,14,18.98,57,54], replace=[[0,0,1,1]],
             buildingCut=[[P[0],(-26.09,-2.65),(-8.35,-5.60),P[9]],
                          [P[6],(-.80,7.38),(12,30.43),P[5]]])

buff = brick("d7be9e")
stone = ashlar("eee7d9")
iron = metal("47363a")
rim = "faf1dc"
slate = metal("69686a")


def street(m, w, count, rear=False):
    L = w.length
    mid = L/2
    def course(z, h, depth, color):
        w.box(mid,z,L+depth*.32,depth,h,color,depth*.44)

    course(5.78,.32,.32,stone)
    course(27.43,.22,.24,stone)
    course(27.65,1.04,.16,iron)
    course(28.69,.32,.64,slate)
    course(29.01,.22,.73,rim)
    if not rear:
        course(14.54,.34,.4,"aa9887")
        course(19.18,.19,.3,stone)
        course(6.1,.84,.18,stone)
    if m.detail:
        course(5.58,.20,.2,"b7ad9f")
        course(28.42,.16,.39,"96786b")
        for i in range(round(L/.39)):
            w.box((i+.5)*L/round(L/.39),28.53,.16,.2,.18,iron,.29)
        for i in range(round(L/1.43)):
            x = (i+.5)*L/round(L/1.43)
            w.panel(x,27.81,.91,.51,"65474a",.18)
            w.panel(x,27.9,.4,.33,"86625a",.20)
            if not rear:
                w.arch(x,29.64,.54,.57,stone,.03,5)
        if not rear:
            for x in ([.54,L-.54] + ([mid] if count==6 else [])):
                w.box(x,0,1.02,.18,5.58,stone,.08)
                for k in range(1,8):
                    w.panel(x,k*.65,1.02,.055,"998e82",.19)
                w.box(x,5.07,1.17,.34,.26,rim,.14)

    for i in range(count):
        x = mid if count==1 else (i//3+.5)*L/(count//3) + (i%3-1)*L/(8 if count==6 else 4)
        width = 1.57 if rear else 2.31 if count==1 else min(2.33,L/(9 if count==6 else 4.5))
        door = count==1 or (count==3 and i==0) or (rear and i>=4)
        w.panel(x,.08,width,4.69,iron,.045)
        w.panel(x,.11 if door else .42,width-.24,3.48 if door else 3.17,
                glass("344651" if door else "536471"),.084)
        w.panel(x,3.79,width-.2,.89,slate,.09)
        if m.detail:
            if count==1:
                for side in (-1,1):
                    w.box(x+side*1.28,.05,.21,.26,4.8,rim,.13)
                w.box(x,4.32,2.51,.22,.46,stone,.17)
            if door:
                w.panel(x,.1,.12,3.5,iron,.12)
                w.panel(x,2.83,width,.13,iron,.12)
                w.box(x,4.83,width+.45,.34,.21,stone,.13)
            for k in range(-3,4):
                w.panel(x+k*width/8,3.8,.045,.89,stone,.13)
            if not rear:
                for k in range(6):
                    w.arch(x+(k-2.5)*width/6,6.21,width/9,.57,iron,.19,4)
        for j,z in enumerate([6.83,11.01,15.51,19.92,24.04]):
            h = [3.18,2.97,3.0,2.91,2.78][j]
            tint = ("52616b","697783","485762")[(i+2*j)%3]
            depth = -1.2 if count==6 and not rear else 0
            pane = room_window(tint,*w.pt(x,z,depth))
            w.panel(x,z,width,h,iron,.05)
            w.panel(x,z+.1,width-.22,h-.22,pane,.095)
            w.panel(x,z,.128,h,iron,.14)
            if m.detail:
                w.panel(x,z+h*.49,width,.092,iron,.15)
                w.box(x,z-.08,width+.14,.22,.11,stone,.095)
                if rear:
                    w.arch(x,z+h-.84,width,.99,iron,.06,6)
                elif j in (1,3,4) and (i+j)%3==0:
                    w.panel(x,z+h-.64,width-.24,.52,"ada59c",.12)
    if rear:
        landings = [6.5,10.7,15.2,19.6,23.7]
        thickness = .15
        for j,z in enumerate(landings):
            top = z + thickness
            w.box(mid,z,5.0,1.09,thickness,iron,.55)
            w.box(mid,z+.99,5,.09,.09,iron,1.05)
            for k in range(-2,3):
                w.box(mid+k*1.2,top,.075,.075,.99-thickness,iron,1.05)
            if m.detail:
                for k in range(-7,8):
                    if k % 4:
                        w.panel(mid+k*.30,top,.05,.99-thickness,iron,1.06)
            if j:
                lower = landings[j-1] + thickness
                for d in (.31,.91):
                    m.beam(w.pt(mid-1.6,lower,d),w.pt(mid+1.6,top,d),.076,iron,4)
                if m.detail:
                    steps = round((top-lower)/.24)
                    for k in range(1,steps):
                        t = k/steps
                        w.box(mid-1.6+3.2*t,lower+(top-lower)*t-.04,
                              .21,.6,.04,iron,.61)


def roof(m):
    # Correct the two CityGML roof houses to the same registration as the walls.
    for ring,h in [([(-10.70,-3.99),(-18.82,-2.67),(-19.26,-5.55),(-11.14,-6.92)],32.8),
                   ([(11.24,24.08),(8.43,25.64),(3.24,16.33),(6.11,14.76)],34.6)]:
        m.prism(ring,29.35,h,slate,"d6d2c6")
    axis = m.wall(P[3],P[4])
    def unit(x,y,z,w,d,h,c):
        m.box(*axis.xy(x,-y),z,w,d,h,c,axis.angle,bottom=False)
    for x in (10,26):
        unit(x,5,29.35,5.2,1.48,.37,slate)
        unit(x,5,29.72,5,1.3,.12,glass("768791"))
        if m.detail:
            for i in range(-3,4):
                unit(x+i*.68,5,29.84,.08,1.36,.08,rim)
    for x,y in [(45,2.8),(32,12.55)]:
        m.column(*axis.xy(x,-y),29.35,1.38,1.19,iron,12)
        m.column(*axis.xy(x,-y),30.54,1.75,3.26,"99755a",16)
        m.column(*axis.xy(x,-y),33.8,1.88,.8,slate,16,.16)
        if m.detail:
            for j in range(4):
                m.column(*axis.xy(x,-y),30.9+j*.8,1.79,.08,iron,16,cap=False)
    for x,y in [(40,3),(40,6),(47,7),(50,7),(17,10)]:
        unit(x,y,29.35,3.7,2.22,1.47,slate)
        unit(x,y,30.82,3.8,2.32,.13,"c1bfb7")
        if m.detail:
            for dx in (-.87,.87):
                m.column(*axis.xy(x+dx,-y),30.95,.71,.1,iron,8)
    if m.detail:
        for i in range(13):
            unit(17+i*1.55,7,29.35,.72,.67,.39,slate)


def build(m):
    m.prism(P,0,5.9,stone,False)
    m.prism(P,5.9,29.35,buff,"dbd8ce")
    for i,w in enumerate(m.walls(P)):
        w.box(w.length/2,29.35,w.length,.28,.65,stone,-.14)
        if i in (0,1,2,4):
            street(m,w,{0:3,1:1,2:6,4:6}[i],i==4)
        elif i in (3,5,7,9):
            # Exposed upper party walls and inward-looking court elevation.
            w.panel(w.length/2,5.9,w.length,23.45,brick("a06b58"),.035)
            if i==7:
                for x in (2,4.1,9.8,11.9):
                    for z in (7,11.2,15.6,20,24.2):
                        w.panel(x,z,1.26,2.58,room_window("475158",*w.pt(x,z)),.09)
    roof(m)
