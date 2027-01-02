"""Merchants' Exchange, facing Fifth (+x) and West 17th (+y)."""
from math import sin, cos, pi
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="114 Fifth Avenue (Merchants’ Exchange Building)",
             at=[-73.99277922, 40.7379259], angle=-29.093, group="building",
             view=[4, 2, 40, 18.25, 58, -106], replace=[[0, 0, 3, 3]])

E, N, W, S = 25.593, 12.596, -27.582, -14.513
plan = [(E,S), (E,N), (W,N), (W,-10.965), (-7.093,-10.965),
        (-7.093,-7.406), (-1.232,-7.406), (-1.232,S)]
lime, buff, ivory = ashlar("d6c6af"), "bbaa94", "f2e3cb"
iron, sill = metal("393c3d"), "eadcc3"


def build(m):
    fine = m.detail
    for z, top, finish in [(0,20.6,lime), (20.6,62.6,brick("baaa98")),
                           (62.6,66.8,ashlar("cfbda3")), (66.8,80.2,ashlar("eadbc3"))]:
        m.prism(plan,z,top,finish,cap="d6d3c7" if top==80.2 else False)

    # Continuous corner mouldings, terminating flush at the party wall.
    def belt(z, reach, h, color):
        m.prism([(E-.1,S),(E+reach,S),(E+reach,N+reach),(W,N+reach),
                 (W,N-.1),(E-.1,N-.1)],z,z+h,color,bottom=True)

    for z,d,h in [(15.55,.61,.68),(20.18,.37,.42),(62.13,.43,.47),
                  (66.05,.79,.75),(79.32,.31,.39)]:
        belt(z,d,h,sill)
        if fine:
            belt(z-.18,d*.67,.18,buff)
            belt(z+h,d+.09,.13,ivory)

    def pane(s,z,b,h,bars=1,split=True):
        assert b>.35 and h>.55
        light=room_window("48606b",*wall.pt(s,z))
        if fine:
            wall.panel(s,z,b,h,iron,.048)
            wall.panel(s,z+.11,b-.2,h-.22,light,.095)
            for i in range(1,bars+1):
                wall.panel(s+b*(i/(bars+1)-.5),z+.06,.085,h-.12,iron,.15)
            if split:
                wall.panel(s,z+h*.55,b-.1,.09,iron,.19)
        else:
            wall.panel(s,z,b,h,light,.06)
        return light

    def arch(s,z,b,rise,light):
        # Elliptical head and raised archivolt.
        n=10 if fine else 6
        def arc(i,d,out):
            a=pi*i/n
            return wall.pt(s+(b/2+d)*cos(a),z+(rise+d)*sin(a),out)
        for i in range(n):
            m.tri(wall.pt(s,z,.085),arc(i,0,.085),arc(i+1,0,.085),light)
            if fine:
                m.quad(arc(i,0,.16),arc(i,.25,.16),arc(i+1,.25,.16),arc(i+1,0,.16),sill)
        if fine:
            wall.box(s,z+rise-.12,.44,.5,.55,ivory,.13)
            wall.panel(s,z,.1,rise,iron,.2)

    def balcony(s,z):
        wall.box(s,z-.31,4.76,1.1,.32,sill,.48)
        for x in (-1.94,0,1.94):
            wall.box(s+x,z-.91,.35,.68,.6,buff,.27)
        for x in (-2.25,0,2.25):
            wall.box(s+x,z,.1,.1,.87,iron,.95)
        wall.box(s,z+.85,4.61,.12,.1,iron,.95)
        for sign in (-1,1):
            wall.box(s+sign*2.25,z+.85,.1,1,.1,iron,.46)
        if fine:
            for i in range(-8,9):
                if i:
                    wall.panel(s+i*.25,z,.056,.87,iron,.95)

    for front in (True,False):
        wall=m.wall(*plan[:2]) if front else m.wall(*plan[1:3])
        length=wall.length
        bays=([2.52,7.58,length/2,length-7.58,length-2.52] if front else
              [(i+.5)*length/8 for i in range(8)])
        for i,s in enumerate(bays):
            end=i in (0,len(bays)-1)
            portal=front and end
            width=2.09 if portal else (4.23 if front else 4.85)
            # Two classical end portals, broad shop lights and side loading entrance.
            service=not front and i==7
            pane(s,.36,width,4.78,3 if service or i==2 else 1,False)
            wall.panel(s,3.72,width,.23,iron,.235)
            if service:
                wall.panel(s,4,width,.95,metal("626465"),.21)
            if portal:
                wall.box(s,5.26,4.18,.77,.52,sill,.35)
                for sign in (-1,1):
                    x=s+sign*1.49
                    wall.box(x,0,.77,.84,1.05,buff,.34)
                    m.column(*wall.xy(x,.36),1.05,.33,4.21,lime,10 if fine else 6,upper=.28)
                    if fine:
                        wall.box(x,4.9,.73,.82,.36,ivory,.36)
                        m.beam(wall.pt(s+sign*2,5.8,.45),wall.pt(s+sign*.83,6.88,.45),.22,sill,6)
            else:
                wall.box(s,5.28,width+.24,.34,.3,buff,.1)
            light=pane(s,6.04,width,3.18,1 if portal else 2)
            arch(s,9.22,width,.56,light)
            pane(s,11.44,width,3.08,1 if portal else 2)
            wall.box(s,11.12,width+.27,.53,.32,sill,.19)
            if fine and not portal:
                for dx in (-.4,0,.4):
                    wall.box(s+dx*width,10.63,.36,.45,.49,buff,.19)

            # One narrow end opening, pairs on Fifth, triplets down 17th.
            offsets=([0] if portal else [-1.1,1.1] if front else [-1.78,0,1.78])
            for j in range(12):
                z=17.15+4.2*j
                for dx in offsets:
                    x=s+dx
                    b=1.69 if front else 1.42
                    pane(x,z,b,2.52 if j<11 else 2.14,0 if j>=10 else 1)
                    if fine:
                        wall.box(x,z-.15,b+.21,.28,.15,sill,.085)
                        wall.panel(x,z+2.52,b+.16,.2,buff,.064)
                if (j==3 and i in ([2] if front else [3,4])) or (
                        j==8 and i in ([1,3] if front else [1,6])):
                    balcony(s,z-.16)
            if fine:
                for dx in offsets:
                    wall.box(s+dx,65.54,.52,.67,.51,buff,.27)
                    wall.panel(s+dx,66.18,.35,.42,buff,.83)
                for j in range(3):
                    wall.panel(s+(j-1)*1.1,15.69,.43,.37,buff,.65)

            for j in range(3):
                z=67.54+4.12*j
                vaulted=j==2 and not end
                light=pane(s,z,width,1.23 if vaulted else 2.77,1 if portal else 2,False)
                if vaulted:
                    arch(s,z+1.23,width,1.69,light)
                if fine:
                    wall.box(s,z-.23,width+.29,.4,.23,sill,.14)
                    if j<2 and not end:
                        wall.panel(s,z+3.04,width-.2,.6,buff,.08)
                        m.column(*wall.xy(s,.11),z+3.03,.3,.63,ivory,8)
                    if end:
                        wall.box(s,z+2.8,width+.47,.61,.28,sill,.25)
                        if j==0:
                            for sign in (-1,1):
                                m.beam(wall.pt(s,71.35,.24),wall.pt(s+sign*width/2,70.58,.24),.15,buff)
            if not end and i>1:
                x=(bays[i-1]+s)/2
                m.column(*wall.xy(x),66.8,.43,12.51,sill,10 if fine else 6,upper=.36)
                if fine:
                    wall.box(x,78.73,1.08,.94,.58,ivory,.09)

    # Rear returns, court and exposed upper part of the party wall.
    for edge,count in [(2,9),(3,8),(4,1),(5,2),(6,2),(7,10)]:
        wall=m.wall(plan[edge],plan[(edge+1)%8])
        for j in range(1 if edge!=7 else 13,18):
            for i in range(count):
                s=(i+.5)*wall.length/count
                z=17.15+(j-3)*4.2
                light=room_window("53636a",*wall.pt(s,z))
                wall.panel(s,z,1.32,2.36,light,.05)
                if fine:
                    wall.panel(s,z+1.34,1.33,.11,iron,.11)
                    wall.panel(s,z-.16,1.55,.16,buff,.09)

    # Registered service houses, then smaller equipment inferred by eye.
    for x,y,w,d,h in [(9.42,-10.77,9.34,7.47,7.1),(-4.11,2.72,10.16,8.62,4),
                      (-23.98,-5.88,7.2,10.17,5.2),(-25.86,2.66,3.44,6.9,3)]:
        m.box(x,y,80.2,w,d,h,brick("a59887"),top="807e78",bottom=False)
        if fine:
            m.box(x,y,80.2+h-.13,w-.45,d-.45,.2,"a29f95")
    for x,y,z in [(-4.1,2.65,84.2),(-14,-8.19,80.2)]:
        n=14 if fine else 9
        m.box(x,y,z,4.76,4.76,.63,iron,bottom=False)
        m.column(x,y,z+.63,2.23,4.11,"96715a",n,cap=False)
        if fine:
            for dz in (1,2.36,4.31):
                m.column(x,y,z+dz,2.27,.11,iron,n)
        m.column(x,y,z+4.74,2.36,1.02,"806655",n,upper=.17)
    for x in (-16,-11.8,-7.6):
        m.box(x,-3.13,80.2,4,4.55,4.9,metal("777976"),top="424951",bottom=False)
        if fine:
            for dy in range(-3,4):
                m.box(x,-3.13+dy*.6,85.1,3.82,.09,.11,"adaea4",bottom=False)
    for x in (6,9.2):
        for y in (-2,1.3,4.6):
            m.column(x,y,80.2,1,.72,"aaa99e",8,cap="666967")
    for y in (-3,6):
        m.box(20,y,80.2,4.73,2.22,1.33,"908d82",bottom=False)
        if fine:
            for x in (18.7,20,21.3):
                m.column(x,y,81.53,.57,.14,iron,8)
