"""The Carteret. Local north is across 23rd Street."""
from math import cos, sin, tau
from art import brick, glass, metal, brass, room_window, ashlar, leaf

PLACE = dict(name="The Carteret", at=[-73.99646472, 40.74411203], angle=-28.98,
             group="building", view=[0, 6, 29, 18.91, 55, -125],
             replace=[[0, 0, 3, 3]])

W, E = -15.21, 14.99
F, P = 16.583, 17.424
L, R = -11.219, 11.06
buff = brick("ba9273")
court = brick("a78168")
limestone = ashlar("e2cdb3")
ivory, shadow, clay = "f4dfc1", "725448", "986950"
roof, zinc, iron = "aea59c", metal("807e79"), metal("423c3c")
gold = brass("d7a051")


def build(m):
    # The three low roofs fill the two light courts and service yard.
    front = [(E,P),(R,P),(R,F),(L,F),(L,P),(W,P)]
    back = [(W,-16.496),(9.513,-16.496),(9.513,-18.146),(E,-18.146)]
    m.prism(back + front, 0, 6.4, limestone, roof)
    m.prism([(W,-16.496),(9.513,-16.496),(9.513,-18.146),(E,-18.146),
             (E,-12.08),(W,-12.08)], 6.4, 7.7, court, roof)
    m.prism([(W,-1.19),(-9.48,-1.19),(-9.48,6.68),(W,6.68)],6.4,7,court,roof)
    plan = [(W,-12.08),(E,-12.08),(E,-1.73),(8.85,-1.73),
            (8.85,6.68),(E,6.68)] + front + [(W,6.68),(-9.48,6.68),
            (-9.48,-1.19),(W,-1.19)]
    m.prism(plan,6.4,46.6,buff,roof)
    m.prism([(W,6.68),(E,6.68)] + front,46.6,49.85,buff,"d6cfc0")
    m.box(-1.26,3.14,46.6,5.72,7.08,9.4,court,top="719184",bottom=False)
    m.box(-1.26,-1.71,46.6,5.72,2.62,3.6,court,top=zinc,bottom=False)
    m.box(0,11.6315,49.85,6.64,9.903,10.35,buff,top="e4ddd1",bottom=False)

    def rim(x,y,z,w,d,h):
        for sign in (-1,1):
            m.box(x,y+sign*(d-.2)/2,z,w,.2,h,buff,bottom=False,top=ivory)
            m.box(x+sign*(w-.2)/2,y,z,.2,d-.4,h,buff,bottom=False,top=ivory)

    rim(0,11.6315,60.2,6.64,9.903,.5)
    for x in (-7.25,7.18):
        rim(x,11.63,49.85,7.8,9.9,.45)
    for x in (-13.215,13.025):
        rim(x,12.05,49.85,3.9,10.74,1.15)
    rim(-.11,-7.63,46.6,30.2,8.9,.65)

    # On a north-facing wall the first bay as seen from the street is east.
    main = m.wall((0,F),(-1,F))
    ends = m.wall((0,P),(-1,P))
    def pane(w,s,z,width=1.68,h=1.9,divided=False):
        tint = room_window("465867", *w.pt(s,z))
        if m.detail or divided:
            w.panel(s,z-.09,width+.21,h+.18,shadow,.046)
        w.panel(s,z,width,h,tint,.102)
        if m.detail and divided:
            for delta in (-.1667,.1667):
                w.panel(s+width*delta,z,.068,h,limestone,.157)
            w.panel(s,z+h*.64,width,.072,limestone,.168)
            w.box(s,z-.15,width+.32,.24,.12,ivory,.08)
        return tint

    def disc(w,s,z,r,color,out,n=12):
        def pt(i):
            return w.pt(s+r*cos(i*tau/n),z+r*sin(i*tau/n),out)
        for i in range(n):
            m.tri(w.pt(s,z,out),pt(i),pt(i+1),color)

    bays = [-8.55,-4.23,.08,4.39,8.71]
    for floor in range(2,17):
        z = 4.47+(floor-2)*3.01
        for s in [-13.02,13.22]:
            pane(ends,s,z,1.78,1.87,True)
        for s in (-10.52,10.68):
            if floor < 15:
                pane(main,s,z+.33,.46,1.27)
        for j,s in enumerate(bays):
            if floor in (4,16):
                main.panel(s,z-.32,2.4,2.87,limestone,.058)
                tint = room_window("475767",*main.pt(s,z))
                for offset in (-.48,.48):
                    main.arch(s+offset,z,.81,2.15,tint,.147,7)
                if m.detail:
                    main.box(s,z-.05,.18,.32,1.89,ivory,.17)
                    main.box(s,z+1.67,.36,.41,.22,ivory,.23)
            else:
                pane(main,s,z,1.84,1.93,True)
                if m.detail and (floor*7+j*3)%5 < 2:
                    main.box(s+.58,z+.02,.57,.48,.37,zinc,.24)
                    main.panel(s+.58,z+.1,.45,.2,iron,.514)
        if floor in (5,15):
            for s in bays:
                # Projecting corbel tables below the two ornamental registers.
                main.box(s,z+2.13,2.47,.5,.62,limestone,.19)
                for t in (-.87,-.29,.29,.87):
                    if m.detail:
                        main.box(s+t,z+1.92,.24,.66,.47,ivory,.28)
        if floor in (5,16):
            for s in bays:
                main.box(s,z-.28,2.23,.67,.19,limestone,.29)
                for t in range(-3,4,1 if m.detail else 3):
                    main.box(s+t*.33,z-.09,.115,.14,.58,ivory,.53)
                main.box(s,z+.49,2.17,.24,.15,limestone,.53)

    for w,s,width in [(main,.08,22.279),(ends,-13.025,3.93),(ends,13.2145,3.99)]:
        for z,d,h in [(6.62,.35,.19),(9.92,.26,.16),(48.84,.64,.32)]:
            w.box(s,z,width,d,h,limestone,d*.42)
        if m.detail:
            for i in range(round(width/.55)):
                w.box(s-width/2+.28+i*.55,48.48,.22,.39,.36,ivory,.18)

    for s in (-6.39,-2.08,2.23,6.55):
        disc(main,s,11.54,.94,ivory,.09)
        disc(main,s,11.54,.78,clay,.15)
        if m.detail:
            disc(main,s,11.54,.63,limestone,.21,8)
            disc(main,s,11.54,.35,shadow,.27,4)
        main.panel(s,41.4,1.76,6.88,clay,.06)
        for z in (42.3,47.22):
            disc(main,s,z,.84,limestone,.13,4)
            if m.detail:
                disc(main,s,z,.61,buff,.19,4)
        if m.detail:
            for k in range(3):
                main.arch(s+(k-1)*.56,40.89,.41,.49,shadow,.15,5)

    # Pierced central crown, paired lancets, rose and battlements.
    for s in (-.78,.78):
        main.arch(s,49.82,1.45,6.16,ivory,.1,8)
        main.arch(s,50.04,1.08,5.56,glass("364351"),.17,8)
        for z in (51.95,54):
            main.panel(s,z,1.15,.24,limestone,.225)
    for r,c,d in [(1.13,ivory,.11),(.95,iron,.18),(.47,limestone,.23)]:
        disc(main,0,57.46,r,c,d,16)
    if m.detail:
        for i in range(8):
            disc(main,.71*cos(i*tau/8),57.46+.71*sin(i*tau/8),.16,ivory,.29,6)
    for sign in (-1,1):
        main.box(sign*2.87,49.84,.72,.54,9.94,limestone,.22)
        main.box(sign*2.87,58.51,.85,.76,.43,ivory,.33)
    for x in range(-3,4):
        main.panel(x,59.85,.23,.84,shadow,.55 if abs(x)==3 else .1)

    # Brass-edged suspended entrance canopy and three storefronts.
    ends.panel(-13.02,.1,2.78,3.3,shadow,.065)
    ends.panel(-13.02,.13,2.38,3.06,gold,.13)
    ends.panel(-13.02,.22,2.15,2.83,glass("443d39"),.19)
    ends.panel(-13.02,.22,.065,2.83,gold,.25)
    m.box(13.02,19.344,3.29,3.87,3.88,.53,iron)
    m.box(13.02,19.344,3.82,3.91,3.91,.1,gold)
    for w in [m.wall((14.955,21.284),(11.085,21.284)),
              m.wall((14.955,P),(14.955,21.284)),m.wall((11.085,21.284),(11.085,P))]:
        for k in range(9):
            w.arch(.215+.43*k,3.32,.37,.43,limestone,.05,4)
    for x in (11.7,14.34):
        m.beam((x,P,5.52),(x,20.91,3.88),.047,iron,5)
    for w,s,width,n,c in [(main,-6.58,8.55,6,shadow),(main,4.38,12.71,8,ivory),
                          (ends,13.24,3.52,3,iron)]:
        w.box(s,2.92,width,.36,.83,c,.14)
        for j in range(n):
            u=s+width*((j+.5)/n-.5)
            pane(w,u,.22,width/n-.19,2.61)
            if m.detail:
                w.panel(u,2.15,width/n-.18,.09,gold,.16)

    # Side returns and light wells. The exposed east shoulder is largely blind.
    for sign,x in [(1,E)]:
        side=m.wall((x,0),(x,sign))
        for i in range(11):
            pane(side,sign*14.31,17.48+i*3.01,1.48,1.86)
        for z in (21,33,44.8):
            side.panel(sign*12.02,z,10.55,.17,limestone,.06)
        if m.detail:
            for y in (7.2,8.94,10.68,12.42):
                side.panel(sign*y,18,.13,27,clay,.062)

    def rows(a,b,count,start=3,end=15):
        w=m.wall(a,b)
        for i in range(start,end+1):
            for j in range(count):
                pane(w,(j+.5)*w.length/count,4.47+(i-2)*3.01,1.27,1.78)
    rear = m.wall((W,-12.08),(E,-12.08))
    for floor in range(4,16):
        z = 4.47+(floor-2)*3.01
        for j in range(12):
            s = (j+.5)*rear.length/12
            pane(rear,s,z,1.27,1.78)
            if m.detail:
                rear.panel(s,z+.89,1.27,.074,limestone,.16)
                rear.box(s,z-.14,1.6,.22,.13,limestone,.08)
                if (floor+3*j)%7==1:
                    rear.box(s,z,.68,.51,.34,zinc,.18)
    for z in (10.05,40.1,46.26):
        rear.box(15.1,z,30.2,.28,.18,limestone,.12)
    if m.detail:
        for s in (5.03,10.06,20.14,25.17):
            rear.panel(s,10.23,.17,35.98,clay,.05)
    rows((8.85,-1.73),(8.85,6.68),3)
    rows((-9.48,6.68),(-9.48,-1.19),3)
    for a,b in [(8.85,E),(W,-9.48)]:
        rows((a,6.68),(b,6.68),2,3,16)
        y=-1.73 if a>0 else -1.19
        rows((b,y),(a,y),2)
    for x,sign in [(E,1),(W,-1)]:
        w=m.wall((x,0),(x,sign))
        for i in range(4,16):
            pane(w,-10.65*sign,4.47+(i-2)*3.01,1.32,1.78)

    # Rear deck furniture, planters, and roof access.
    for x in (-11,-5,4,10):
        m.box(x,-9.95,46.6,1.36,1.24,.78,iron,bottom=False)
        m.box(x,-9.95,47.38,1.03,.96,1.1,leaf("657648"),bottom=False)
        if m.detail:
            for dx in (-1,1):
                m.box(x+dx,-7.68,46.6,.7,1.92,.27,"e1d5be",bottom=False)
    m.box(-1.3,-1.6,50.2,3.1,1.43,.72,zinc,bottom=False)
    # Small housings on the enclosure and an access door facing the deck.
    m.box(-.93,9.12,60.2,2.13,1.43,.39,zinc,bottom=False)
    for x in (1.18,2.05):
        m.column(x,13.6,60.2,.32,.45,iron,8)
    access = m.wall((-4.12,-3.02),(1.6,-3.02))
    access.panel(2.86,46.61,1.38,2.46,iron,.06)
    access.panel(2.86,46.66,1.19,2.31,zinc,.13)
    for x in (-7.7,7.6):
        m.box(x,11,49.85,2.2,3.2,.89,zinc,bottom=False)
        if m.detail:
            for y in (10.3,11.7):
                m.column(x,y,50.74,.61,.12,iron,10)
