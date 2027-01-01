from art import ashlar, brick, metal, glass, room_window

PLACE = dict(name="915 Broadway", at=[-73.98999828, 40.73982576],
             group="building", angle=-29.5, replace=[[0, 0, 4, 4]],
             view=[1, 0, 38, 18.52, 46, -103])

buff = brick("d1b999")
stone = ashlar("e5dac6")
trim = "efdfc4"
bronze = metal("493e37")
roof = "c2bcb0"
back = brick("ad896d")

# Street edges in order from the southern end of Broadway to the west.
front = [(26.04,-8.53),(19.82,9.77),(16.29,12.05),(-14.5,12.03)]
shoulder = [(23.05,-8.54),(18.52,5.95),(15.56,9.16),(-14.5,8.96)]
crown = [(19.47,-8.54),(15.69,1.83),(17.9,2.73),(16.89,6.31),
         (13.29,8.23),(9.68,7.65),(9.68,6.11),(-14.5,6.07)]
rear = [(-19.55,-15.83),(-5.62,-15.83),(-5.62,-8.54),(-.93,-8.54)]


def sash(w, s, z, width, h, arch=False, fine=True):
    paint = room_window("465567", *w.pt(s,z))
    if arch:
        w.arch(s,z,width,h,paint,.113,6)
    else:
        w.panel(s,z,width,h,paint,.105)
    if fine and w.model.detail:
        w.panel(s,z-.08,width+.16,h+.15,"685347",.052)
        w.panel(s,z+h*.53,width,.082,bronze,.15)
        w.panel(s,z-.12,width+.25,.13,trim,.16)


def arcade(w, pairs, z, step, count, pointed=False):
    pitch = w.length/pairs
    for i in range(pairs):
        c = (i+.5)*pitch
        if w.model.detail:
            w.box(c-pitch/2+.09,z,.3,.32,count*step+.38,stone)
            w.arch(c,z+(count-1)*step+.36,pitch*.84,step-.2,stone,.065,8)
            w.panel(c,z+.25,.2,step*count-1.36,trim,.09)
            for j in range(count-1):
                for d in (-.23,.23):
                    w.panel(c+d*pitch,z+(j+1)*step-.7,.83,.78,"baa282",.06)
        for j in range(count):
            for d in (-.19,.19):
                sash(w,c+d*pitch,z+j*step+.56,min(1.35,pitch*.29),step-1.38,j==count-1)
        top = z+count*step
        w.box(c,top-.06,pitch*.43,.36,.32,buff)
        if pointed:
            w.box(i*pitch+.15,top-.42,.36,.48,1.14,stone)
            w.model.tri(w.pt(i*pitch-.03,top+.72,.24),
                        w.pt(i*pitch+.33,top+.72,.24),
                        w.pt(i*pitch+.15,top+1,.24),trim)
    w.box(w.length/2,top-.31,w.length,.46,.21,stone)


def storefront(w, n, side=False):
    for i in range(n):
        p = w.length/n
        c = p*(i+.5)
        if side and i==n-1:
            w.arch(c,0,2.7,4.42,bronze,.09)
            w.panel(c,0,2.23,3.26,glass("304256"),.14)
            for z in (5,8.7):
                w.panel(c,z,2.1,2.55,glass("59646a"),.09)
            continue
        for j,z in enumerate((.16,4.65,8.08)):
            w.panel(c,z,p-.74,(4.35,3.32,3.48)[j],glass("304555"),.09)
            if w.model.detail:
                for d in (-1,1):
                    w.panel(c+d*(p-.74)/6,z,.094,(4.35,3.32,3.48)[j],bronze,.17)
        w.box(p*i+.13,0,.6,.48,11.86,stone)
        for z in (3.38,4.43,7.82,10.75):
            w.panel(c,z,p-.71,.28,bronze,.19)
        if i in (0,n-2):
            w.panel(c,0,1.92,3.35,bronze,.23)
            for d in (-.45,.45):
                w.panel(c+d,.16,.78,2.95,glass("52646b"),.28)


def build(m):
    # Straight parcel edge to 141 Fifth, with the court open behind their return.
    west_corner = (-19.56,12.03)
    middle = shoulder
    base = rear+front+[west_corner]
    m.prism(base,0,11.9,stone,False)
    m.prism(base,11.9,50.6,buff,roof)
    m.prism(rear+middle+[(-14.5,12.03),west_corner],50.6,61.1,buff,roof)
    middle = [(21.4,-8.54),(17.9,1.2),(19.66,2.3)]+middle[1:]
    m.prism(rear+middle+[(-14.5,12.03),(-19.56,12.03)],61.1,66.2,buff,roof)
    m.prism(rear+middle+[(-19.56,8.96)],66.2,67.2,buff,roof)
    m.prism(rear+crown+[(-19.56,6.07)],67.2,74.8,buff,roof)

    # Lower west riser and the narrow intermediate step along Broadway
    m.prism([(-19.56,6.07),(-14.5,6.07),(-14.5,8.96),(-19.56,8.96)],
            67.2,78.3,buff,roof)
    for k,(a,b,n) in enumerate(zip(front,front[1:],(4,1,7))):
        w = m.wall(a,b)
        if k==1:
            c=w.length/2
            w.box(c,.1,3.52,.42,4.55,stone)
            w.arch(c,.1,2.8,4.12,bronze,.26)
            w.arch(c,.12,2.36,3.76,glass("253543"),.32)
            for d in (-1.13,0,1.13):
                w.panel(c+d,.1,.095,2.69,metal("a08c68"),.39)
            w.box(c,4.41,3.74,.6,.26,trim)
            for z in (5.79,8.91,12.63):
                w.panel(c,z,2.55,2.06,glass("505b60"),.12)
        else:
            storefront(w,3 if not k else 5)
        for z in (11.84,42.78):
            w.box(w.length/2,z,w.length,.67,.35,stone,top=bronze)
        for i in range(n):
            p=w.length/n
            for j in range(9):
                if k==1 and not j:
                    continue
                for d in (-.18,.18):
                    sash(w,(i+.5+d)*p,12.66+3.36*j,1.19,2.08)
            if m.detail and i:
                w.box(i*p,12.19,.23,.22,30.59,"ddc7a8")
        arcade(w,n,43.13,3.735,2)

    west = m.wall(front[-1],west_corner)
    storefront(west,1,True)
    for j in range(9):
        for s in (1.6,3.46):
            sash(west,s,12.66+j*3.36,1.18,2.08)
    arcade(west,1,43.13,3.735,2)
    arcade(west,1,50.6,3.9,4,True)
    for a,b,n in zip(middle[2:],middle[3:],(1,1,7)):
        arcade(m.wall(a,b),n,50.6,4.15,4)
    arcade(m.wall((23.05,-8.54),(19.66,2.3)),2,50.6,3.5,3)
    arcade(m.wall(middle[0],middle[1]),2,61.1,3.05,2)
    for i,n in ((0,2),(2,1),(3,1),(4,1),(6,6)):
        arcade(m.wall(crown[i],crown[i+1]),n,67.2,3.8,2,True)

    service = m.wall((-14.5,8.96),(-19.56,8.96))
    arcade(service,1,66.2,4,3,True)

    # Exposed rear court and service piers
    for a,b,n,start in [(rear[0],rear[1],6,4),(rear[1],rear[2],3,4),
                        (rear[2],crown[0],12,0),((-19.56,6.07),rear[0],9,13)]:
        w=m.wall(a,b)
        low = 55.4 if n==9 else 11.92
        w.panel(w.length/2,low,w.length,74.74-low,back,.034)
        if m.detail:
            for i in range(1,n,3):
                w.panel(i*w.length/n,low,.32,74.74-low,"b39376",.068)
            w.box(w.length/2,74.49,w.length,.28,.31,stone)
        for i in range(n):
            if i in (2,7) and n>=6:
                continue
            for j in range(start,17):
                z = 12.66+3.36*j if j<9 else 43.83+3.87*(j-9)
                sash(w,(i+.5)*w.length/n,z,1.11,1.93,fine=True)

    # Mechanical penthouses, tank platform and the tank's shallow conical cap
    for x,y,w,d,h in [(-17.03,2.84,5.06,6.46,80.8),
                      (12.46,-5.77,7.86,5.54,81.1),
                      (-1.18,-3.36,10.05,4.02,79.2),
                      (-9.2,-7.91,6.6,3.16,79.2)]:
        m.box(x,y,74.8,w,d,h-74.8,back,top="aaa59a",bottom=False)
        if m.detail:
            wall=m.wall((x+w/2,y+d/2),(x-w/2,y+d/2))
            wall.panel(w/2,75.35,w-.97,2.4,metal("68645d"))
            for j in range(5):
                wall.panel(w/2,75.55+j*.44,w-.96,.09,"a39b8b",.11)
    m.box(-9.2,-12.63,74.8,6.6,6.28,1.05,back,top=roof)
    m.column(-9.2,-13,75.85,1.85,4.42,"937257",12)
    m.column(-9.2,-13,80.27,1.97,.83,metal("685141"),12,upper=.1)
    if m.detail:
        for z in (76.2,77.6,79.8):
            m.column(-9.2,-13,z,1.91,.1,bronze,12)
