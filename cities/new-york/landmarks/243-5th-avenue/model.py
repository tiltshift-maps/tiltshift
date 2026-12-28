"""Pelham's corner loft building. Local west is Fifth, north is East 28th."""
from art import ashlar, brick, glass, metal, room_window, circle

PLACE = dict(name="245 Fifth Avenue", at=[-73.98707232, 40.74436086],
             angle=-29.4, group="building", view=[0, 0, 51, 18.15, 48, 158],
             detail=92, replace=[[0, 0, 5, 5]])

buff = brick("c69871")
limestone = ashlar("eee0ca")
trim, shade, iron = "f4e5cb", "99775e", "38363b"
deck = "736e68"
W, E, S, N = -18.55, 19.22, -13.65, 12.52
tail = [(15.03,S),(15.03,-14.92),(16.06,-14.92),(16.06,-17.12),(E,-17.12)]
plan = [(W,S),*tail,(E,N),(W,N)]


def build(m):
    # Four deep glazed loft levels with a taller retail floor.
    m.prism(plan, 0, 17.8, limestone, cap=False)
    fifth = m.wall((W,N),(W,S))
    side = m.wall((E,N),(W,N))
    for wall, bays in [(fifth,4),(side,7)]:
        pitch = wall.length/bays
        def molding(x,z,width,depth,h,color,out):
            if m.detail:
                wall.box(x,z,width,depth,h,color,out)
                return
            # At overview scale keep the exposed front, ends and top.
            # Stop at the facade to avoid coplanar cuts into the party wall.
            a,b = x-width/2,x+width/2
            front = out+depth/2
            ring = [wall.xy(a,front),wall.xy(b,front),wall.xy(b),wall.xy(a)]
            for i in (0,1,3):
                u,v = ring[i],ring[(i+1)%4]
                m.quad((*u,z),(*v,z),(*v,z+h),(*u,z+h),color)
            m.cap(ring,z+h,color)

        def belt(z,h,d,color):
            molding(wall.length/2,z,wall.length,d,h,color,.04)
        belt(0,1.12,.16,"978a80")
        belt(5.46,.24,.52,trim)
        belt(17.34,.46,.58,shade)
        belt(17.66,.17,.78,trim)
        belt(58.65,.48,.64,shade)
        belt(59.09,.2,.85,trim)
        for i in range(bays):
            x = pitch*(i+.5)
            lobby = wall is fifth and i == 2
            service = wall is side and i == 1
            for floor,z in enumerate([.14,5.95,9.93,13.92]):
                width = pitch-1.04
                height = 4.67 if not floor else 2.91
                grille = (wall is side and not i or wall is fifth and i == 3) and floor in (2,3)
                wall.panel(x,z,width,height,iron,.105)
                if grille:
                    if m.detail:
                        for j in range(8):
                            wall.panel(x,z+.2+j*.34,width,.07,"827971",.16)
                    continue
                paint = room_window("536372",*wall.pt(x,z))
                wall.panel(x,z+.09,width-.21,height-.23,paint,.16)
                if m.detail:
                    for j in (-1,0,1):
                        wall.panel(x+j*width/4,z,.095,height,iron,.2)
                    wall.panel(x,z+height-.82,width,.11,iron,.21)
                    if floor:
                        wall.box(x,z-.12,width+.15,.38,.15,trim,.1)
                    else:
                        wall.panel(x,z+3.78,width,.78,iron,.23)
            if lobby or service:
                span = 4.6 if lobby else 2.35
                h = 9.8 if lobby else 5.3
                for sign in (-1,1):
                    u = x+sign*span/2
                    molding(u,0,.65,.88,h,limestone,.35)
                    molding(u,5,.91,1.02,.24,trim,.35)
                    if m.detail:
                        wall.box(u,1.2,.17,.25,h-1,trim,.83)
                molding(x,4.81,span,.81,.64,trim,.32)
                wall.panel(x,.07,span-.62,4.71,glass("34444b"),.26)
                wall.panel(x,2.64,span-.62,.19,metal("c9bdaa"),.3)
                if lobby:
                    m.column(*wall.xy(x,.26),0,.93,2.64,glass("455860"),12,cap=None if m.detail else False)
                    m.column(*wall.xy(x,.26),2.57,.98,.13,metal("cdc2af"),12)
                if m.detail:
                    for sign in (-1,1):
                        m.beam(wall.pt(x+sign*span/2,h,.55),wall.pt(x,h+.7,.55),.14,trim)
                        wall.panel(x+sign*.84,0,.09,2.65,iron,.37)
            if m.detail:
                for j in (1,2):
                    for k in range(7):
                        wall.panel(x+(k-3)*.55,9.23+3.98*(j-1),.35,.38,"ccbaa3",.06)

    def lights(wall, start, end, rows, groups, crown=False, count=3, ribs=True):
        step = wall.length/groups
        rise = (end-start)/rows
        width = min(1.49,(step-.62)/count*.81)
        for i in range(groups):
            mid = step*(i+.5)
            if ribs and m.detail and i:
                wall.box(i*step,start,.51,.31,end-start,buff,.07)
            for j in range(count):
                x = mid+(j-(count-1)/2)*(step-.66)/count
                for r in range(rows):
                    peak = crown and r == rows-1
                    z = start+r*rise+.55
                    h = min(2.38,rise-(1.45 if peak else 1.12))
                    pane = room_window("526579",*wall.pt(x,z))
                    if m.detail or ribs:
                        wall.panel(x,z-.08,width+.17,h+.17,iron,.04)
                    if m.detail:
                        wall.panel(x,z+h*.53,width,.089,iron,.13)
                    wall.panel(x,z,width,h,pane,.085)
                    if peak and m.detail:
                        y = z+h+.1
                        wall.panel(x,y,width+.3,end-y,trim,.05)
                        m.tri(wall.pt(x-width/2,y,.11),wall.pt(x+width/2,y,.11),
                              wall.pt(x,end-.24,.11),iron)
                        for sign in (-1,1):
                            u = x+sign*(width/2+.08)
                            m.quad(wall.pt(u,y,.15),wall.pt(x,end-.21,.15),
                                       wall.pt(x,end+.04,.15),wall.pt(u,y+.19,.15),limestone)
                        wall.panel(x,end-.22,.13,.38,trim,.14)

    m.prism(plan,17.8,62.6,buff,deck)
    for wall,n in [(fifth,4),(side,7)]:
        lights(wall,17.8,59.2,11,n)
        lights(wall,59.2,62.6,1,n,True)
    # Party walls remain blind below the rooflines. Light courts face south and east.
    lights(m.wall((8.98,S),(14.84,S)),5.6,62.6,15,1,ribs=False)
    lights(m.wall((E,-11.5),(E,1.1)),6,62.6,15,2,ribs=False)
    lights(m.wall((E,1.2),(E,N)),47,62.6,4,2,ribs=False)

    # Alternating clipped corner, shoulder, and rear returns of the survey terraces.
    stages = [
        (73.6,3,[(-16.29,S),*tail,(E,10.37),(-2.74,10.37),(-2.74,N),
                 (-12.98,N),(-12.98,11.14),(-17.65,6.43),(W,6.43),(W,-.89),(-16.29,-.89)]),
        (80.2,2,[(-14.72,S),*tail,(E,8.57),(-2.76,8.57),(-2.76,10.09),
                 (-13.55,10.09),(-16.62,6.79),(-16.62,-.89),(-14.72,-.89)]),
        (86.3,2,[(-13.06,S),*tail,(E,6.96),(-2.76,6.96),(-2.76,8.57),
                 (-13,8.57),(-13,6.12),(-14.73,6.12),(-14.73,-.81),(-13.06,-.81)]),
        (89.6,1,[(-11.36,S),(11.51,S),(11.51,-6.7),(17.35,-6.7),(17.35,5.17),
                 (11.18,5.17),(11.18,3.44),(2.76,3.44),(2.76,5.09),(-11.36,5.09)])]
    m.prism([(W,6.43),(-17.65,6.43),(-12.98,11.14),(-12.98,N),(W,N)],62.6,63.2,buff,deck)
    m.prism([(-2.74,10.37),(E,10.37),(E,N),(-2.74,N)],62.6,63.8,buff,deck)
    base = 62.6
    for top,rows,ring in stages:
        m.prism(ring,base,top,buff,deck)
        for w in m.walls(ring):
            if w.length < 4 or (w.a[1] < -14 and w.sn < .9):
                continue
            street = w.cs < -.5 or w.sn < -.9
            if w.sn > .9:
                w = m.wall((w.a[0],-11.5),w.b) if w.a[0]==E else w
            if w.cs > .9 and w.a[1]==S:
                if base < 73: continue
                w = m.wall(w.a,(10.8,S))
            lights(w,base,top,rows,max(1,round(w.length/5.6)),street,
                   2 if w.length<5 else 3,street)
            if street and not m.detail:
                w.panel(w.length/2,top-.48,w.length,.48,trim)
            if m.detail and street:
                w.box(w.length/2,top-.08,w.length,.34,.14,trim,.04)
        base = top
    # Stair and lift houses and the separate notched rear stack.
    stack = [(14.41,S),*tail,(E,-11.58),(17.11,-11.58),(17.11,-13.24),(14.41,-13.24)]
    m.prism(stack,86.3,89.1,buff,deck)
    house = [(-3.11,S),(11.51,S),(11.51,-3.81),(-1.63,-3.81),(-1.63,-10.43),(-3.11,-10.43)]
    m.prism(house,89.6,93.5,buff,deck)
    m.prism([(-3.11,S),(5.7,S),(5.7,-7.34),(3.76,-7.34),(3.76,-3.81),
             (-1.63,-3.81),(-1.63,-10.43),(-3.11,-10.43)],93.5,97.2,buff,deck)
    for x,y,r in [(8,-.65,1.55),(-7,-7,.81),(-7,-9,.68),(14,-4,.76),(15.8,-4,.65)]:
        m.box(x,y,89.6,2.25*r,2.25*r,1.13,metal("b4b5af"),bottom=m.detail)
        if m.detail:
            m.column(x,y,90.73,r,.23,iron,8)
            for a in (.4,1.97):
                m.box(x,y,90.96,2*r,.17,.09,"cec9bc",a)
    # Octagonal lantern with narrow recessed panels and a copper cap.
    x,y = -6.59,.29
    ring = circle(x,y,3.47,8,.49)
    m.prism(ring,89.6,103.65,buff,cap=False)
    for w in m.walls(ring):
        for s in (.8,1.85):
            w.panel(s,92,.68,10.6,shade)
            if m.detail:
                w.panel(s,96,.45,6.4,"65544b",.08)
                w.box(s-.48,90,.15,.25,13.4,limestone)
    m.column(x,y,103.45,3.65,.38,trim,8,cap=None if m.detail else False,phase=.49)
    m.column(x,y,103.83,3.69,2.77,metal("72a79a"),8,.12,phase=.49)
