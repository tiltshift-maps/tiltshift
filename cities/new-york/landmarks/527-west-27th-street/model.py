"""Jardim, looking along the garden from West 27th."""
from art import brick, glass, leaf, metal, room_window

SW, SE = (-14.212,-30.615), (14.953,-30.493)
NW, NE = (-15.859,29.628), (15.019,30.325)
PLACE = dict(name="Jardim", group="building", at=[-74.00344042,40.75109575],
             angle=-28.85, frame=320, view=[-5,-9,18,18.92,39,13],
             replace=[[0,0,2,2]])

def build(m):
    stone, clay, rim = 'd4cabc', brick('795145'), metal('635349')
    dark, slab = metal('373a3b'), 'bcb3a7'
    def west(y):
        return (-14.212-1.647*(y+30.615)/60.243,y)
    def east(y):
        return (14.953+.066*(y+30.493)/60.818,y)
    def pane(w,s,z,b,h,n=2):
        assert b>.22 and h>.22
        tint = ('476370','385461','567583','43606b')[int(s*4+z*7)%4]
        w.panel(s,z,b,h,room_window(tint,*w.pt(s,z)),.065)
        if m.detail:
            for k in range(n+1):
                w.panel(s-b/2+k*b/n,z,.064,h,dark,.11)
            for a in (z,z+h-.085):
                w.panel(s,a,b,.085,rim,.125)
    def rail(w,start,end,z):
        count = max(2,round((end-start)/(.23 if m.detail else 1.05)))
        for i in range(count+1):
            a=start+(end-start)*i/count
            m.wire(w.pt(a,z),w.pt(a,z+.91),.026,dark)
        m.wire(w.pt(start,z+.91),w.pt(end,z+.91),.045,dark)

    # Through-block gallery podium and gated drive
    # Follow command 94 from south to north with about 12 mm clearance.
    # Leave its reentrant corner open to the survey line beside the court.
    pier = [SW, (-14.17,-28.734), (-14.14,-26.4)]
    flank = [pier[-1], (-14.129,-25.571), (-14.144,-23.082),
             (-14.153,-18.663), (-14.141,-14.7)]
    court = [(-14.104,-1.64), west(-1.64), west(6.55)]
    north = [(-15.218,9), (-15.155,28.89), west(28.90), NW]
    boundary = pier + flank[1:] + court + north
    m.prism([SE,NE] + boundary[::-1],0,5,slab,'b3a797')

    def party_wall(path, opposite, split, top, finish, roof=None):
        # Restore the surveyed edge above the neighboring roof, closing
        # the underside of the small projection along the party wall.
        lo, hi = west(path[0][1]), west(path[-1][1])
        m.prism(opposite + path[::-1],5,split,finish,cap=False)
        m.prism(opposite + [hi,lo],split,top,finish,roof)
        edge = path[:-1] if path[-1] == hi else path + [hi]
        m.cap(edge if edge[0] == lo else [lo] + edge,split,finish)
    for a,b,direction in [(SW,SE,1),(NE,NW,-1)]:
        w=m.wall(a,b)
        gate=w.length-3.45 if direction==1 else 3.45
        w.panel(gate,.08,5.3,4.12,'382923')
        if m.detail:
            for i in range(17):
                w.panel(gate,.2+i*.23,5.26,.036,rim,.09)
            for dx in (-2.72,2.72):
                w.box(gate+dx,0,.18,.34,4.32,stone,.1)
            w.box(gate,4.32,5.62,.34,.22,stone,.1)
        for offset,width in [(5.4,7.8),(12.1,4.6),(18.8,7.55)]:
            s=offset if direction==1 else w.length-offset
            w.panel(s,.1,width,4.18,dark)
            for j in range(3):
                w.panel(s+(j-1)*width/3,.18,width/3-.1,3.9,glass('34474b'),.095)
            if m.detail:
                w.panel(s,3.3,width,.1,rim,.15)
                w.box(s,4.28,width+.2,.48,.14,stone,.16)

    # Sul. Wide concrete returns enclose six L-shaped corner terraces.
    back,corner=-14.7,-26.4
    party_wall(flank, [(1,corner),(1,back)], 18.3,37.2,clay,'a5998f')
    party_wall(pier, [(-11.65,-30.604),(-11.65,corner)], 14,31.6,stone)
    m.box(.65,-26.79,5,.7,.78,26.6,stone,bottom=False)
    side=m.wall((1,corner),(1,back))
    rear=m.wall((1,back),west(back))
    for i in range(8):
        z=5+3.92*i
        for j in range(2):
            pane(side,2.58+4.42*j,z+.43,4.32,2.98)
        for j in range(3):
            pane(rear,3.55+3.83*j,z+.43,3.34,2.98,2)
        if i>=6:
            high=m.wall(west(corner),(1,corner))
            for j in range(3):
                pane(high,3.2+4.4*j,z+.4,3.94,3)
            continue
        x=-3.25 if i<4 else -2.55
        m.box((-11.65+x)/2,-28.18,z+.81,x+11.65,3.56,3.11,'5a5652')
        front=m.wall((-11.65,-29.96),(x,-29.96))
        for j in range(2):
            pane(front,front.length*(.25+.5*j),z+.86,front.length/2-.08,3,2)
        pane(m.wall((x,-29.96),(x,corner)),1.78,z+.86,3.4,3)
        pane(m.wall((x,corner),(.3,corner)),(.3-x)/2,z+.86,.3-x-.12,3)
        rail(m.wall((x,-30.39),(.86,-30.39)),0,.86-x,z+.81)
        rail(m.wall((.86,-30.39),(.86,-27.18)),0,3.21,z+.81)
    for i in range(6):
        m.box(-5.325,-28.49,5+i*3.92,12.65,4.18,.81,stone,bottom=i>0)
    m.box(-5.325,-30.11,30.64,12.65,.94,.96,stone)
    m.box(.65,-28.41,30.64,.7,2.46,.96,stone)

    # Norte. Deep umber street screen with scattered folded metal planters.
    party_wall(north, [east(9),NE], 11.1,25.4,clay,'968c80')
    street=m.wall(NE,NW)
    for i in range(6):
        z=5.5+3.27*i
        for j in range(12):
            s=1.6+j*2.51
            b=(1.18,1.93,1.46,1.84,1.13)[(j*3+i*2)%5]
            pane(street,s,z,b,2.45,1 if b<1.5 else 2)
            if m.detail:
                for sign in (-1,1):
                    street.box(s+sign*(b/2+.086),z-.04,.15,.21,2.55,clay,.085)
            v=(j*7+3*i+i*j)%11
            if v<5:
                h=.48 if v<3 else 1.05
                street.box(s,z-.15,b+.09,h*.65,h,metal('b2a396'),h*.31,top='564841')

    m.prism([west(9),east(9),east(26),west(26)],25.4,39.4,stone,'ada296')
    # Concrete frame and alternating shaded bays on garden and upper street
    for wall,first,count,z0,step in [(m.wall(west(9),east(9)),0,10,5,3.4),
                                    (m.wall(east(26),west(26)),6,4,25.4,3.4)]:
        bay=(wall.length-.56)/6
        for i in range(count):
            z=z0+i*step
            trim = .03 if z < 11.1 else 0
            wall.box((wall.length+trim)/2,z,wall.length-.12-trim,1.43,.36,stone,.695)
            for j in range(6):
                s=.28+(j+.5)*bay
                terrace=(i+first,j) in ((9,2),(8,3),(4,2)) or (j==0 and i%4!=1) or (j==1 and i%3==0) or (j==5 and i%3==1)
                pane(wall,s,z+.4,bay-.35,2.96,4)
                if terrace:
                    a=s-bay/2+.12
                    rail(m.wall(wall.xy(a,1.3),wall.xy(a+bay-.24,1.3)),0,bay-.24,z+.36)
                    if (i+j)%2:
                        wall.box(s,z+.36,bay-.24,.23,.46,metal('945a42'),1.28)
                elif m.detail:
                    wall.panel(s,z+.43,bay-.42,.1,slab,.14)
            for j in range(7):
                if m.detail:
                    wall.box(.28+j*bay,z+.36,.26,1.39,3.04,stone,.68)
                else:
                    wall.panel(.28+j*bay,z+.36,.26,3.04,stone,1.38)
        wall.box(wall.length/2,z0+count*step,wall.length-.12,1.44,.4,stone,.7)
    # Roof courts, service enclosures and cooling bank
    for x,y,z,w,d,h in [(-6,-21,37.2,6,4,2.4),(-6,19,39.4,8,6,1.75),(3,19,39.4,10,4.4,1.2)]:
        m.box(x,y,z,w,d,h,slab,top='d3cdc2',bottom=False)
        if m.detail:
            for k in range(4):
                m.wall((x-w/2,y-d/2),(x+w/2,y-d/2)).panel(w/2,z+.23+k*.19,w-.6,.09,dark)
    for i in range(0,7,1 if m.detail else 2):
        for y in ((18,20) if m.detail else (19,)):
            m.column(-1+i*1.35,y,40.6,.52,.21,dark,10 if m.detail else 5)
    for x,y,z,w,d in [(-6,-20.55,37.2,13.8,11.2),(-.25,17.45,39.4,29.8,16.6)]:
        for sign in (-1,1):
            m.box(x,y+sign*d/2,z,w+.2,.2,.55,stone,bottom=False)
            m.box(x+sign*w/2,y,z,.2,d-.2,.55,stone,bottom=False)
        for j in range(3):
            m.box(x-4+j*3.4,y-d/2+1.85,z,2.65,1.95,.3,rim,top=glass('465767'),bottom=False)
    if m.detail:
        # Low continuous planting, path joints and a stair hood.
        for j in range(9):
            m.box(5.38,-26+j*3.9,5,7.9,.045,.03,'8b8278',bottom=False)
        m.box(6,-19,5,3.7,4,.55,rim,top='574f4b',bottom=False)
        m.box(6,-19,5.55,3.2,3.55,.24,glass('405561'),bottom=False)
        for j in range(11):
            m.ellipsoid(12,-27+2*j,5.78,1.4,1.23,.83,leaf(('626f44','788653')[j%2]),6,4)
        for j in range(7):
            m.ellipsoid(-7+(j%3-1)*3,-11+2.6*j,7,2.45,2.4,2.44,leaf(('687749','516444')[j%2]),7,4)
    # Raised wooded courtyard and stepped planting along the east walk
    for x,y,w,d in [(-7,-3,13,21),(4,-10,7,3),(12,-17,3,23),(5,4,8,3)]:
        m.box(x,y,5,w,d,.46,'938578',top='596443',bottom=False)
        for i in ((0,1,2,3) if m.detail or x<0 else (0,3)):
            a=x+(.24 if i%2 else -.24)*w
            b=y+(.25 if i>1 else -.25)*d
            r=2.53 if x<0 else 1.02
            m.column(a,b,5.46,.16,r,'695040',5)
            m.ellipsoid(a,b,5.46+r*1.45,r,r,1.25*r,leaf(('586f44','788348','48654b','83935a')[i]),7 if m.detail else 4,4 if m.detail else 3)
