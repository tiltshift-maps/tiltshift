"""150 Fifth Avenue, former Methodist Book Concern. Local X runs down West 20th toward Fifth."""
from math import pi
from art import ashlar, brick, clear_glass, metal, room_window

PLACE = dict(name="150 Fifth Avenue", at=[-73.99153054, 40.7396889], angle=-29.263,
             group="building", view=[9, 1, 24, 18.98, 54, -85], detail=65,
             replace=[[0, 3, 4, 8]])

cream, buff, trim = "efdec5", "c7ad95", "a48672"
bronze, copper = metal("39363a"), metal("486260")
red, shadow = brick("a45342"), "71382f"
roof = "cdc7b9"
E, N, W = 28.15, 13.732, -31.424
SE = (28.19,-17.149)
SW = (2.084,-17.139)
# Preserve the street corner, then follow command 79 around its NE
# corner and along the east wall. Split the same edge at both roof steps.
party = [(W,12.9714), (-30.8583,12.9638), (-30.8833,8.1497),
         (-30.9125,2.8318), (-30.9075,-1.51), (-30.9017,-6.61),
         (-30.8966,-11.052)]
plan = [SW, SE, (E,N), (W,N), *party, (-2.233,-11.052),
        (-2.236,.042), (2.084,.044)]


def build(m):
    fine = m.detail
    box = m.box
    # Two rear steps on the service bay and a lower court towards 146.
    m.prism(plan, 0, 20, red, roof)
    upper = [SW,(11.14,-17.142),(11.14,-11.45),(18.4,-11.45),
             (18.4,-17.145)] + plan[1:]
    m.prism(upper,20,23,red,roof)
    step = upper.index(party[-1])
    upper[step:step+1] = [(-24.55,-6.61),(-24.55,-11.052)]
    m.prism(upper,23,27.3,red,roof)
    upper[step-1:step+1] = [(-24.55,-1.51)]
    m.prism(upper,27.3,36.6,red,roof)
    west = [(-24.55,-11.052),(-2.233,-11.052),(-2.236,N),(-24.55,N)]
    m.prism(west,36.6,47,brick("985849"),"e4dfd4")
    east = upper[:7]+[(-2.236,N),(-2.236,.042),(2.084,.044)]
    m.prism(east,36.6,41,metal("805849"),roof)

    def pane(w,s,z):
        return room_window("435565", *w.pt(s,z))

    def facade(w, count, fifth):
        p, q, L = w.panel, w.box, w.length
        pitch = L/count
        # The three masonry registers, with deeper projecting copper cornice.
        p(L/2,0,L,10.3,ashlar("cfbfae"),.05)
        p(L/2,27.2,L,9.4,ashlar("dac8b4"),.05)
        for z,h,d,c in [(10.15,.37,.36,cream),(27,.31,.29,cream),
                        (31.05,.56,.53,buff),(31.61,.23,.64,copper),
                        (36.12,.48,.39,cream)]:
            q(L/2,z,L,d,h,c,d/2)
        if fine:
            for i in range(count*7):
                q((i+.5)*pitch/7,30.77,.32,.38,.28,cream,.22)
            for i in range(1,12):
                p(L/2,i*.82,L,.045,trim,.09)
        for j in range(count):
            s = (j+.5)*pitch
            outer = j in (0,4) if fifth else j in (0,7,8)
            portal = j == (2 if fifth else 3)
            def arch(u,z,r,h,c,d):
                w.arch(u,z,r,h,c,d,10 if fine else 5)
            # Rusticated base, Fifth arch and 20th Street portico.
            if portal and fifth:
                arch(s,.08,3.8,4.78,bronze,.19)
                arch(s,.12,3.24,4.44,pane(w,s,.12),.24)
            else:
                p(s,.15,4.62,4.48,bronze,.15)
                p(s,.33,4.25,3.46,pane(w,s,.33),.2)
            if fine:
                for dx in (-.88,.88) if not portal else (-1,0,1):
                    p(s+dx,.25,.1,3.54,bronze,.29)
                p(s,3.51,3.27 if portal else 4.34,.14,bronze,.33)
            if portal:
                for dx in (-2.53,-1.97,1.97,2.53):
                    m.column(*w.xy(s+dx,.48),5.54 if fifth else 0,.23,
                             4.38 if fifth else 5.1,cream,8 if fine else 4)
                q(s,4.98,5.84,1.18,.56,buff,.56)
                q(s,5.41,6,1.35,.19,cream,.62)
            service = not fifth and j == count-1
            if service:
                for dx in (-1.36,0,1.36):
                    p(s+dx,5.94,1.13,3.19,pane(w,s,5.94),.16)
            else:
                arch(s,5.94,4.34,3.59,pane(w,s,5.94),.16)
            p(s,5.73,4.62,.21,cream,.21)
            for dx in (() if service else (-.92,.92)):
                p(s+dx,5.94,.2,3.3,buff,.24)

            if service:
                for z in (10.95,15.05,19.15,23.25):
                    for dx in (-1.32,0,1.32):
                        p(s+dx,z,1.14,3.04,pane(w,s,z),.12)
                    if fine:
                        p(s,z+1.31,3.82,.09,bronze,.18)
                        q(s,z-.23,4.14,.24,.16,cream,.12)
            elif outer:
                for z in (10.95,15.05,19.15):
                    p(s,z-.19,3.82,3.55,buff,.06)
                    for dx in (-.87,.87):
                        p(s+dx,z,1.52,3.04,pane(w,s,z),.12)
                    if fine:
                        p(s,z+1.31,3.42,.09,bronze,.18)
                        q(s,z-.23,3.99,.24,.16,cream,.12)
                for dx in (-1.34,1.34):
                    p(s+dx,23.42,.94,1.82,pane(w,s,23.42),.11)
                arch(s,23.26,1.92,3.06,cream,.15)
                arch(s,23.42,1.5,2.72,pane(w,s,23.42),.2)
            else:
                # Faceted oriels and concentric brick archivolts.
                arch(s,10.54,5.33,16.21,"bb6951",.06)
                arch(s,10.54,4.89,15.99,shadow,.12)
                arch(s,22.97,4.36,3.29,pane(w,s,22.97),.18)
                for dx in (-.86,.86):
                    p(s+dx,23,.18,3,buff,.24)
                p(s,26.32,.4,.68,cream,.29)
                corners = [w.xy(s+i,d) for i,d in
                           [(-2.14,.16),(-.88,.71),(.88,.71),(2.14,.16)]]
                for a,b in zip(corners,corners[1:]):
                    face = m.wall(a,b)
                    t = face.length/2
                    face.panel(t,10.56,2*t,12.4,"994e3b",0)
                    for z in (10.93,15.03,19.13):
                        face.panel(t,z-.17,2*t,3.55,buff,.05)
                        face.panel(t,z,2*t-.18,3.14,pane(w,s,z),.11)
                        if fine:
                            face.panel(t,z+1.35,2*t-.18,.09,bronze,.16)
                            face.panel(t,z+3.26,2*t,.17,cream,.2)
                if fine:
                    q(s,22.68,4.42,.81,.28,buff,.41)

            # Colonnade and miniature round-headed arcade above it.
            for dx in (-1.32,0,1.32):
                p(s+dx,27.81,1.14,2.56,pane(w,s,27.81),.14)
                if fine:
                    p(s+dx,29,1.14,.08,bronze,.2)
            if not outer:
                p(s,32.01,4.97,3.89,red,.11)
            for dx in (-1.46,0,1.46):
                if fine:
                    arch(s+dx,32.31,1.46,3.3,cream,.18)
                arch(s+dx,32.5,1.13,2.9,pane(w,s,32.5),.24)
            q(s-2.62,31.84,.54,.29,4.28,cream,.16)
            if fine:
                p(s,35.82,4.77,.23,buff,.26)
                q(s-2.62,36.6,.55,.55,.74,buff,.06)
                m.column(*w.xy(s-2.62,.06),37.34,.29,.64,cream,6,.06)

    avenue = m.wall(SE,(E,N))
    cross = m.wall((E,N),(W,N))
    facade(avenue,5,True)
    facade(cross,9,False)

    # Copper attic with a monumental central dormer.
    for wall,L in [(avenue,avenue.length),(cross,30.386)]:
        for i in range(15):
            x=(i+.5)*L/15
            if wall is avenue and 6<=i<=8:
                continue
            wall.panel(x,37.28,1.7,2.62,pane(wall,x,37.28),.07)
        wall.box(L/2,40.27,L,.43,.64,buff,.22)
        wall.box(L/2,40.91,L,.55,.18,bronze,.28)
        wall.panel(L/2,36.64,L,.61,cream,.14)
        if fine:
            for i in range(60):
                wall.panel((i+.5)*L/60,36.76,.27,.33,trim,.21)
            wall.box(L/2,37.19,L,.43,.1,buff,.22)
    s=avenue.length/2
    avenue.box(s,36.61,5.51,1.05,5.11,buff,.45)
    avenue.arch(s,39,5.12,4.55,cream,1.03,10)
    avenue.panel(s,37.32,2.04,3.47,pane(avenue,s,37.32),1.09)
    avenue.panel(s,37.32,.14,3.47,cream,1.15)
    for dx in (-2.85,2.85):
        x,y=avenue.xy(s+dx,.39)
        m.column(x,y,36.59,.88,6.98,buff,8)
        m.column(x,y,43.57,1,.56,cream,8)
    for j in range(3):
        x=-5.95-j*7.43
        box(x,N+.1,36.61,6.33,.36,9.64,copper)
        for k in range(3):
            for dx in (-1.87,0,1.87):
                cross.panel(E-x+dx,37.12+3*k,1.55,2.34,
                            pane(cross,E-x,37.12+3*k),.35)
    for j in range(4):
        m.column(-2.84-j*7.03,N,36.6,.6,9.75,buff,8 if fine else 4)
    box(-13.39,N,46.35,22.4,1.5,.74,copper)

    # Service and court elevations. Leave the shared masonry blind.
    for a,b,n,start,end in [((-24.55,-11.052),(-2.233,-11.052),8,1,11),
                             ((-24.55,13.5),(-24.55,-10.9),7,9,11),
                             ((2.084,.04),(2.084,-17),5,2,9),
                             ((-2.233,-11),(-2.236,0),3,2,10),
                             (SW,(11.14,-17.142),2,6,9),
                             ((18.4,-17.145),SE,2,6,9),
                             ((11.14,-11.45),(18.4,-11.45),2,5,9)]:
        w=m.wall(a,b)
        for k in range(start,end):
            z=2.5+4.04*k
            for i in range(n):
                t=(i+.5)*w.length/n
                w.panel(t,z,1.39,2.37,pane(w,t,z),.07)
                if fine:
                    w.panel(t,z-.16,1.73,.16,buff,.13)
                    w.panel(t,z+1.1,1.39,.1,bronze,.15)

    # New recessed glazed floors, roof garden and service core.
    for k,(x1,x2,y1,y2) in enumerate([(-2.2,24,-10.94,10),(-2.2,21,-9,7.4)]):
        z=41+k*3.8
        ring=[(2.09,y1),(x2,y1),(x2,y2),(x1,y2),(x1,.1),(2.09,.1)]
        m.prism(ring,z,z+3.8,bronze,roof)
        for a,b in zip(ring,ring[1:]+ring[:1]):
            w=m.wall(a,b)
            n=max(1,round(w.length/3.5))
            for i in range(n):
                t=(i+.5)*w.length/n
                w.panel(t,z+.18,w.length/n-.26,3.2,pane(w,t,z),.07)
                if fine:
                    w.panel(t,z+.18,.09,3.2,bronze,.13)
                    w.panel(t-w.length/n/2+.11,z,.22,3.55,"b86850",.12)
            if w.length>10:
                w.panel(w.length/2,z+3.8,w.length,1.03,clear_glass("81989a"),0)
    for x in (4,8,12,16,20):
        box(x,9.09,44.8,3.1,.72,.52,"72894a")
    for y in (-6,-2,2,6):
        box(22.82,y,44.8,.78,3,.52,"758745")
    for x in (-24.38,-2.4):
        box(x,-4.3,47,.29,13.5,.45,cream)
    box(-13.39,-10.89,47,21.68,.32,.45,cream)
    box(7,-2,48.6,8,7,3.8,metal("a6afb0"))
    box(10,2.5,48.6,5,2,2.4,"e4ded3")
    for x in (15,18):
        box(x,-2,48.6,2.2,2.2,1.55,"eee8de")
    for x in (5,10,15,19):
        box(x,-8.2,48.6,3,.84,.54,"6c8048")
    box(-5,-3,47,5.5,8,3.6,"dbd7c9")
    box(-11.3,-2,47,6.6,12,5.4,metal("727e80"))
    for y in (-4.92,.92):
        m.column(-11.3,y,52.4,2.54,.42,"414647",12)
        m.column(-11.3,y,52.82,2.19,.13,"889393",12)
        if fine:
            for j in range(5):
                a=j*pi/5
                box(-11.3,y,52.95+j*.025,4.21,.18,.03,bronze,a)
    box(-21,-2,47,6.2,6.2,2.1,buff)
    m.column(-21,-2,49.1,2.19,4.28,"967055",12)
    if fine:
        for z in (49.35,50.75,52.15,53.15):
            m.column(-21,-2,z,2.24,.1,bronze,12)
    m.column(-21,-2,53.38,2.43,1.02,"725744",12,0)
