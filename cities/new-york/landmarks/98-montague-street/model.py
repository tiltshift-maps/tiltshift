"""Hotel Bossert, looking back down Hicks from Montague."""
from math import pi, cos, sin
from art import ashlar, brick, metal, glass, room_window

PLACE = dict(name="Hotel Bossert", at=[-73.9957887, 40.69482038],
             angle=-20.06625, group="building", replace=[[0, 0, 4, 4]],
             view=[0, 2, 25, 18.87, 56, 163])

ivory = "ebdec8"
buff = "cabbab"
shadow = "a89684"
iron = "283039"
lead = metal("65676a")
tile = brick("dfd3bf")
stone = ashlar("d6c7b4")


def build(m):
    fine = m.detail
    # Slight shear between long and short edges in the pack projection.
    def p(x, y):
        return (x - .00073*y, y)

    w, d = 11.775, 29.44
    ground = [p(-w,-d), p(w,-d), p(w,d), p(-w,d)]
    m.prism(ground, 0, 6.9, stone, lead)
    # Two deep slots plus the narrower opening north of the core.
    def comb(left, bottom, top):
        return [p(left,bottom), p(w,bottom), p(w,-17.43), p(-2.44,-17.43),
                p(-2.44,-12.89), p(8.85,-12.89), p(8.85,-2.4),
                p(1.24,-2.4), p(1.24,-.03), p(.37,-.03),
                p(.37,1.89), p(8,1.89), p(8,12.94), p(0,12.94),
                p(0,17.31), p(w,17.31), p(w,top), p(left,top)]

    body = comb(-w,-d,d)
    for lo, hi, paint in [(6.9,12.7,stone),(12.7,39.3,tile),(39.3,46.9,stone)]:
        m.prism(body,lo,hi,paint,lead if hi == 46.9 else False)
    upper = comb(-9.87,-24.27,24.13)
    m.prism(upper,46.9,50.1,buff,"a99b8d")
    south = comb(-6.56,-24.27,24.13)[:10]+[p(-6.56,-.03)]
    m.prism(south,50.1,54.1,stone,lead)
    m.prism([(-5.35,-3.06),(-3.08,-3.06),(-3.08,-7),(-.45,-7),
             (-.45,-3.06),(.35,-3.06),(.35,-.03),(-5.35,-.03)],
            54.1,58.9,buff,"b5afa3")
    m.box(-3.7,13.54,50.1,5.6,10.55,4.9,stone,top="b0a99e")
    # Tank and beveled support house.
    m.prism([(-5.15,2.9),(-3.8,1.89),(-.2,1.89),(-.2,7.42),
             (-3.8,7.42),(-5.15,6.2)],50.1,55.7,buff,lead)
    n = 16 if fine else 10
    m.column(-2.74,4.6,55.7,2.04,2.43,"89694f",n)
    m.column(-2.74,4.6,58.13,2.13,.77,"ae8761",n,upper=.1)
    if fine:
        for z in (55.75,56.36,57.02,57.95):
            m.column(-2.74,4.6,z,2.09,.08,iron,n)
    for x,y,z in [(8,26.5,46.9),(7,-26.8,46.9),(-3,21,50.1)]:
        m.box(x,y,z,3.7,1.8,1.46,"b7b5ac",top="dedbd0")
        if fine:
            for dx in (-1,0,1):
                m.column(x+dx,y,z+1.46,.42,.14,iron,8)
    for x,y in [(5,-21.2),(-2,-21.2),(5,-6.5),(-2,-9.8)]:
        m.box(x,y,54.1,1.45,1.7,.68,buff,top=lead)

    def pane(a,s,z,b,h,detail=False,keystone=False):
        color = room_window("405362",*a.pt(s,z))
        if detail:
            a.panel(s,z-.09,b+.2,h+.18,iron,.045)
            a.panel(s,z,b,h,color,.09)
            if not fine:
                # Keep the sill face and the Montague keystones at street scale.
                a.panel(s,z-.22,b+.47,.15,buff,.275)
                if keystone:
                    a.panel(s,z+h+.13,.32,.29,ivory,.255)
                return
            a.panel(s,z+h*.51,b,.088,iron,.13)
            a.box(s,z-.22,b+.47,.31,.15,buff,.12)
            a.panel(s,z+h+.12,b+.36,.15,shadow,.08)
            a.box(s,z+h+.13,.32,.29,.29,ivory,.11)
        else:
            a.panel(s,z,b,h,color,.06)

    # Court returns, with the party-wall portions left plain below adjoining roofs.
    for j,count in [(1,3),(2,6),(3,2),(4,5),(5,4),(6,3),(10,3),
                    (11,4),(12,3),(13,2),(14,5),(15,4)]:
        a = m.wall(body[j],body[j+1])
        for i in range(count):
            for k in range(10):
                z = 10.1+3.35*k
                if j==1 and z<17.2:
                    continue
                pane(a,(i+.5)*a.length/count,z,1.12,1.92)
    for ring,h,indices in [(upper,47.4,[0,16,17]),(south,50.86,[0,4,5,9,10])]:
        for j in indices:
            a = m.wall(ring[j],ring[(j+1)%len(ring)])
            count = round(a.length/2.45)
            for i in range(count):
                pane(a,(i+.5)*a.length/count,h,1.72,2.13)

    if fine:
        # Pale coping follows the three exposed edges of each setback.
        for ring,z,ids in [(upper,50.1,[16,17]),(south,54.1,[0,1,2,3,4,5,10])]:
            for j in ids:
                a = m.wall(ring[j],ring[(j+1)%len(ring)])
                a.box(a.length/2,z,a.length,.21,.24,ivory,-.04)
        for x in (-4.9,-2.4):
            m.box(x,14,55,1.44,2.54,.26,lead,top=glass("536370"))
        for x in (-4.8,-4.1,-3.4):
            m.box(x,-3.1,56.3,.58,.13,1.42,lead)
        for y in (-d,d):
            m.column(*p(-w,y),9.8,.36,35.78,ivory,10)
        for j,count in [(1,3),(5,4),(11,4),(15,3)]:
            a = m.wall(upper[j],upper[j+1])
            for i in range(count):
                a.panel((i+.5)*a.length/count,47.4,1.37,2.13,glass("475766"))

    def balcony(a,s,z,b):
        a.box(s,z-.31,b,.92,.28,buff,.4)
        # Iron returns and upright pickets survive the detail switch.
        def rail(t,u,v):
            m.wire(a.pt(*t),a.pt(*u),v,iron)
        l,r = s-b/2+.09,s+b/2-.09
        rail((l,z+.6,.79),(r,z+.6,.79),.055)
        for side in (l,r):
            rail((side,z+.6,0),(side,z+.6,.79),.05)
            if fine:
                a.box(side,z-.73,.28,.61,.42,shadow,.27)
        steps = round(b/(.28 if fine else .7))
        for i in range(steps+1):
            t = l+(r-l)*i/steps
            rail((t,z-.04,.79),(t,z+.6,.79),.034 if fine else .052)

    for index in (2,3,0):
        a = m.wall(ground[index],ground[(index+1)%4])
        mid = a.length/2
        front, long = index==2,index==3
        def course(z,depth,h,paint):
            a.box(mid,z,a.length,depth,h,paint,depth/2-.03)
        course(9.06,.74,.57,ivory)
        course(12.51,.33,.23,buff)
        course(39.03,.52,.36,ivory)
        if fine:
            course(45.98,1.07,.61,buff)
            course(46.59,1.26,.35,ivory)
        else:
            course(45.98,1.22,.96,ivory)
        if fine:
            for z in (1.05,5.92,8.76,38.78,45.34):
                course(z,.28,.17,ivory)
            course(9.63,.85,.15,shadow)
            course(45.61,.48,.3,shadow)
            teeth = 49 if long else 20
            for i in range(teeth):
                t = (i+.5)*a.length/teeth
                a.box(t,45.66,.4,.91,.32,ivory,.44)
                if i%4==0:
                    a.box(t,46.94,.65,.48,.42,buff,.36)
                    a.box(t,47.36,.34,.37,.24,ivory,.36)

        # Tall fanlights and a low mezzanine behind the entrance order.
        bays = 15 if long else 5
        for i in range(bays):
            s = (i+.5)*a.length/bays
            door = front and i==2
            b = 3.16 if door else (2.23 if front and i in (1,3) else 2.51)
            z = .12 if door else 1.24
            if fine:
                a.arch(s,z-.09,b+.43,5.83-z,ivory,.055)
                a.arch(s,z,b+.16,5.7-z,iron,.11)
            a.arch(s,z,b,5.6-z,room_window("334653",*a.pt(s,z)),.16,8 if fine else 3)
            pane(a,s,6.55,3.29 if front and i in (1,2,3) else 1.82,1.84)
            if fine:
                spring = 5.6-b/2
                a.panel(s,spring,b,.14,iron,.21)
                for t in (-.24,0,.24):
                    a.panel(s+t*b,z,.1,spring-z,iron,.22)
                    a.panel(s+t*b,6.55,.1,1.84,iron,.11)
                    m.wire(a.pt(s,spring,.22),a.pt(s+b*.5*sin(t*pi),spring+b*.5*cos(t*pi),.22),.04,iron)
                a.box(s,5.54,.48,.42,.38,buff,.2)
                if not front:
                    a.box(s-1.74,1.23,.37,.32,7.53,ivory,.12)

        if front:
            a.box(mid,8.78,15.8,1.86,.78,ivory,.92)
            for t in (-6.75,-3,3,6.75):
                x,y = a.xy(mid+t,1)
                m.box(x,y,0,1.36,1.38,1.35,buff)
                m.column(x,y,1.35,.59,7.08,ivory,12 if fine else 7,upper=.51)
                m.column(x,y,8.43,.64,.35,buff,10 if fine else 5)
            balcony(a,mid,6.38,4.55)
            # Burgundy barrel canopy on two street posts.
            for t in (-1.72,1.72):
                m.column(*a.xy(mid+t,3.94),0,.075,3.41,iron,6)
            a.box(mid,3.31,4.4,4.19,.46,"872e3b",2.08)
            for i in range(8):
                def edge(j,out):
                    return a.pt(mid+2.2*cos(j*pi/8),3.77+.96*sin(j*pi/8),out)
                m.quad(edge(i,4.17),edge(i+1,4.17),edge(i+1,0),edge(i,0),"a53e4a")
                m.tri(a.pt(mid,3.77,4.17),edge(i,4.17),edge(i+1,4.17),"963343")

        # Paired rooms, single rooms and interleaved narrow service lights.
        groups = ([(-26.9,1),(-22.2,2),(-17.55,1),(-12.5,1),(-8.6,1),
                   (-4.3,1),(0,1),(4.3,1),(8.6,1),(12.5,1),(17.55,1),
                   (22.2,2),(26.9,1)] if long else
                  [(-9.52,1),(-4.9,1),(0,2),(4.9,1),(9.52,1)])
        slots = [-19.53,-10.55,-2.15,2.15,10.55,19.53] if long else [-7.2,7.2]
        for k in range(10):
            z = 10.12+3.31*k if k<8 else 39.96+(k-8)*3.12
            for t in slots if fine else ():
                a.panel(mid+t,z+.21,.59,1.32,glass("393e41"))
            for t,num in groups:
                for shift in ((-.96,.96) if num==2 else (0,)):
                    pane(a,mid+t+shift,z,1.42 if k<8 else 1.62,1.96,k<8,keystone=front)
                if k==1 or (k==7 and (num==2 or abs(t) in (9.52,26.9,17.55,4.3))):
                    balcony(a,mid+t,z-.07,4.15 if num==2 else 2.37)
                if k==8 and fine:
                    for side in (-1,1):
                        a.box(mid+t+side*(1.27 if num==1 else 2.02),39.42,.29,.24,5.9,ivory,.1)
                    a.panel(mid+t,42.19,.76,.55,buff,.07)
