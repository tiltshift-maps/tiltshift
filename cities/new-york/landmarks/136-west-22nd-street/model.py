from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="136 West 22nd Street", group="building",
             at=[-73.99489551, 40.74268288], angle=-29.1153,
             replace=[[0, 0, 2, 2]], view=[0, 7, 18, 19.22, 33, -145])

X, F = 6.607, 13.339
iron = metal("34383b")
zinc = metal("888987")
stone = ashlar("9f998e")
cream = brick("dfcca9")
lip = "eee0c5"
roof = "797876"


def build(m):
    # West returns clear two projecting strips of the adjoining custom facade.
    def footprint(back, front):
        ring = [(-X, back), (X, back), (X, front), (-X, front)]
        for a, b in [(12.02, 10.59), (9.94, 8.52)]:
            if front > b:
                if front > a:
                    ring.append((-X, a))
                else:
                    ring.pop()
                ring.extend([(-6.42, min(front, a)), (-6.42, b), (-X, b)])
        return ring

    m.prism(footprint(-F, F), 0, 7.76, stone, cap=False)
    m.prism(footprint(-F, F), 7.76, 24.8, cream, cap="a69580")
    m.prism(footprint(-7.21, F), 24.8, 25.4, cream, cap="a79786")
    m.prism(footprint(-7.21, 9.21), 25.4, 28.1, brick("897566"), cap=roof)
    m.box(0, -.385, 28.1, 2*X, 13.65, 7.26, brick("887569"), top=roof, bottom=False)
    w = m.wall((X, F), (-X, F))
    mid = X
    bays = [1.62, 4.12, 5.78, 7.434, 9.094, 11.594]

    def sash(face, s, z, width, h, index, out=.04):
        assert width > .28 and h > .32
        tint = room_window(("4a626e", "57707c", "425765", "607887")[index % 4],
                           *face.pt(s, z))
        face.panel(s, z, width, h, iron, out)
        face.panel(s, z+.095, width-.19, h-.19, tint, out+.026)
        if m.detail:
            face.box(s, z+h*.53, width-.16, .065, .077, iron, out+.075)
            face.box(s, z-.08, width+.105, .24, .105, stone, .086)

    # Rusticated two-storey base, outer service shutter and vestibule.
    for s, width in [(.46,.92), (2.78,.86), (10.434,.86), (12.754,.92)]:
        w.box(s, 0, width, .135, .55, "736f69", .04)
        for j in range(11):
            w.box(s, .56+j*.635, width, .14, .604, "b2ab9e", .012)
    for s, z, width, h, paint in [
            (1.63,0,1.42,3.18,iron), (11.584,0,1.42,3.18,"5b5148"),
            (mid,0,6.76,4.05,iron), (mid,4.1,6.76,3.33,iron)]:
        w.panel(s,z,width,h,paint,.064)
    for i in range(4):
        s = bays[i+1]
        w.panel(s,.3,1.505,2.55,glass("344953"),.093)
        w.panel(s,2.97,1.505,.74,glass("50626a"),.092)
        if m.detail:
            w.box(s-.79,0,.086,.19,3.75,zinc,.08)
    for s in (1.62,11.594):
        w.box(s,3.24,1.45,.18,.88,"d3cebd",.05)
        w.panel(s,3.41,.86,.52,zinc,.165)
    for i in range(2):
        w.panel(11.27+i*.63,.14,.55,2.21,glass("544840"),.103)
    w.panel(11.584,2.51,1.19,.52,glass("796351"),.113)
    if m.detail:
        for j in range(17):
            w.panel(1.63,.19+j*.165,1.34,.044,zinc,.098)
        for s in (11.51,11.66):
            w.box(s,.85,.04,.19,.49,"d0b688",.11)
    for s, width, z, reach in [(mid,6.85,3.96,1.18),(11.584,1.53,3.16,.81)]:
        w.box(s,z-.18,width,reach,.185,metal("334848"),reach/2-.025)
        w.box(s,z-.29,width-.04,.085,.14,iron,reach-.07)

    # Five buff brick loft floors over the stone base. Deep central lintels,
    # vent grilles at outer bays and a shorter top row under the brackets.
    for floor, z in enumerate([4.24,8.3,11.71,15.12,18.53,22.07]):
        h = 3.08 if not floor else (1.73 if floor==5 else 2.36)
        if floor:
            w.box(mid,z+h,6.77,.18,.146,iron,.035)
        for i,s in enumerate(bays):
            outer = i in (0,5)
            width = 1.39 if outer else 1.628
            sash(w,s,z,width,h,i+floor*3,.092 if not floor else .04)
            if outer and floor:
                w.panel(s,z-.61,1.04,.42,"736b5d",.061)
                if m.detail:
                    for j in range(7):
                        w.panel(s-.42+j*.14,z-.59,.035,.38,"b9ad97",.094)
            if m.detail and floor in (0,2):
                for k in range(3):
                    w.panel(s,z+.12+k*.132,width-.22,.037,"d1d0c4",.203)
                for side in (-1,1):
                    w.box(s+side*(width/2-.14),z,.04,.215,.44,zinc,.099)
    for s in (2.78,10.434):
        w.box(s,8.02,.79,.18,13.43,cream,.023)
    for z,d,h,c in [(7.48,.23,.235,stone),(7.715,.45,.27,"d3c8b3"),
                    (21.45,.21,.15,lip),(23.99,.23,.23,iron),
                    (24.22,.32,.63,metal("474541")),(24.85,.77,.26,iron),
                    (25.11,.9,.29,metal("535351"))]:
        w.box(mid,z,13.18,d,h,c,d/2-.035)
    for j in range(17):
        s = .38+j*.778
        w.box(s,24.29,.265,.42,.56,iron,.371)
        if m.detail:
            w.box(s,24.69,.36,.53,.14,zinc,.397)

    # Three recessed floors and rear terrace doors. Side and rear lot lines
    # below the terrace are enclosed by taller buildings.
    for y,z,front in [(9.21,25.59,True),(6.44,28.46,True),(6.44,32,True),
                      (-7.21,25.36,False),(-7.21,28.46,False),(-7.21,32,False)]:
        side = 1 if front else -1
        face = m.wall((side*X,y),(-side*X,y))
        for i in range(6):
            s = 1.55+i*2.02
            sash(face,s,z,1.76,2.24 if z<26 else 2.71,i+int(z))
            if m.detail:
                face.panel(s,z,.072,2.22 if z<26 else 2.69,iron,.127)
    for y,z in [(13.11,25.4),(9.02,28.1),(-13.09,24.8)]:
        m.box(0,y,z,12.94,.17,.29,"958776")
        for i in range(11):
            m.box(-6.35+i*1.27,y,z+.27,.063,.068,.76,iron)
        m.box(0,y,z+1,12.81,.09,.074,iron)
        if m.detail:
            for j in range(3):
                m.box(0,y,z+.43+j*.18,12.75,.046,.037,zinc)
    for y in (-7.08,6.31):
        m.box(0,y,35.36,13.2,.24,.84,"a69480")
    for x in (-6.48,6.48):
        m.box(x,-.385,35.36,.23,13.15,.84,"a69480")
    # Low service boxes and ducts on the shadowed central roof.
    m.box(-3.74,-3.86,35.36,3.14,4.56,.76,"aaa49a",top="c5bfb2")
    m.box(.1,-3.9,35.36,4.63,.54,.32,zinc)
    for x in (1.97,3.72):
        for y in (-4.87,-3.13):
            m.box(x,y,35.36,1.21,1.29,.68,zinc,top="c9c7b7")
            m.column(x,y,36.04,.44,.092,iron,10)
            if m.detail:
                m.column(x,y,36.132,.14,.044,zinc,8)
