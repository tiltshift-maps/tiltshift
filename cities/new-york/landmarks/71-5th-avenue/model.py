"""Van Beuren Building. Local +x runs along East 15th Street."""
from art import brick, glass, metal, room_window

PLACE = dict(name="Van Beuren Building (71 Fifth Avenue)", group="building",
             at=[-73.99284425, 40.7363698], angle=-29.015378,
             view=[-4, 3, 27, 18.78, 42, 146], frame=420, replace=[[0, 0, 4, 4]],
             buildingCut=[[9.3, -11.918, 12.1, .20]])

W, E, N, S = -24.338, 23.130, 12.921, -12.019
ring = [(W,S), (15.437,S), (15.437,-16.834), (E,-16.834), (E,N), (W,N)]
cream, sill, shade = "eadbc2", "dbc39e", "a18464"
iron, rim, shadow = metal("37383a"), metal("62605b"), "392f2a"
buff = brick("d3a875")


def build(m):
    # Shared walls stay flush through the parapet.
    for i, wall in enumerate(m.walls(ring)):
        if i < 4:
            wall.panel(wall.length/2, 0, wall.length, 45.57, brick("ae775a"), 0)
        else:
            wall.panel(wall.length/2, 0, wall.length, 10, cream, 0)
            wall.panel(wall.length/2, 10, wall.length, 35.57, buff, 0)
    m.cap(ring, 45.57, "c8c4b9")

    # A single return around the corner for each moulding.
    def course(z, h, d, paint):
        path = [(W-d,S), (W+.06,S), (W+.06,N-.06), (E,N-.06),
                (E,N+d), (W-d,N+d)]
        m.prism(path, z, z+h, paint, bottom=True)

    if m.detail:
        course(9.05,.24,.31,sill)
    course(9.29,.61,.24,cream)
    course(9.90,.27,.55,shade)
    course(10.17,.16,.63,cream)
    for level in range(8):
        z = 10.48 + level*3.95
        course(z-.15,.15,.14,sill)
        if level < 7:
            course(z+2.97,.19,.065,"876448")
    course(40.98,1.0,.14,sill)
    course(41.98,.24,.32,cream)
    if m.detail:
        course(45.02,.25,.35,shade)
    course(45.27,.32,.53,rim)
    course(45.59,.43,.23,"736959")
    course(46.02,.36,1.14,rim)
    if m.detail:
        course(46.38,.27,1.27,"bcb29f")
    course(46.65 if m.detail else 46.38,.67 if m.detail else .94,.96,"897f6f")
    course(47.32,.28,1.13,"eee4d1")
    for avenue, wall in [(True,m.wall((W,N),(W,S))), (False,m.wall((E,N),(W,N)))]:
        facade(m, wall, avenue)
    roof(m)


def facade(m, w, avenue):
    count = 3 if avenue else 8
    step = w.length/count
    base_step = (w.length-(4.1 if avenue else .55)-.55)/count
    for j in range(count):
        c = (j+.5)*step
        shop(m,w,(j+.5)*base_step+.55,base_step-1.34,
             not avenue and j==0, not avenue and j==2)
        for level in range(9):
            crown = level == 8
            z = 42.28 if crown else 10.48+level*3.95
            h = 2.56 if crown else 2.88
            pitch = (step-1.18)/3
            width = pitch-.32
            for k in (-1,0,1):
                x = c+k*pitch
                paint = room_window(("526372","64737c","465666")[(level+j+k)%3],
                                    *w.pt(x,z))
                w.panel(x,z,width,h,shadow,.048)
                w.panel(x,z+.13,width-.20,h-.27,paint,.091)
                if m.detail:
                    w.panel(x,z+h*.49,width-.14,.095,iron,.128)
                    w.panel(x,z+h-.29,width-.17,.15,"302824",.116)
                    if crown:
                        for sign in (-1,1):
                            w.box(x+sign*(width/2+.06),z+.56,.12,.23,1.96,sill,.065)
            if level==7:
                w.box(c,40.89,step-1.03,.38,.44,cream,.09)
                if m.detail:
                    w.box(c,40.66,.53,.47,.85,shade,.13)
                    w.box(c,41.12,.74,.54,.24,cream,.16)
        if m.detail:
            for k in range(6):
                x = c+(k-2.5)*step/7
                w.box(x,45.57,.35,.92,.45,"a69b85",.43)
                w.box(x,44.97,.18,.56,.26,sill,.19)

    for j in range(count+1):
        x = min(w.length-.49,max(.49,j*step))
        w.box(x,43.68,.55,.54,1.63,shade,.17)
        w.box(x,45.24,.73,1.01,.78,"b1a28a",.46)
        if m.detail:
            # Tapered pendant, shield and stepped consoles.
            w.box(x,38.15,.22,.3,1.5,shade,.087)
            w.box(x,39.16,.49,.39,1.54,sill,.11)
            w.box(x,39.92,.78,.52,.87,cream,.16)
            w.box(x,40.05,.48,.62,.58,shade,.19)
            w.box(x,40.79,.87,.45,.26,sill,.17)
            w.box(x,44.55,.63,.77,.66,sill,.32)
            w.box(x,45.72,.87,1.13,.22,cream,.54)
            if j<count or not avenue:
                p = min(w.length-.57,max(.57,.55+j*base_step))
                for i in range(14):
                    w.box(p,.12+.616*i,1.12,.25,.54,"e5d4b8",.086)
                w.box(p,8.71,1.42,.42,.34,sill,.16)

    if avenue:
        p = w.length-2.1
        w.box(p,.02,3.28,.43,6.45,sill,.16)
        w.panel(p,.05,2.82,6.06,iron,.405)
        w.panel(p,.09,2.44,3.26,glass("59616a"),.46)
        w.box(p,3.32,3.13,2.62,.26,iron,1.49)
        w.panel(p,7.04,1.77,1.74,shadow,.06)
        w.panel(p,7.16,1.50,1.5,glass("526273"),.09)
        if m.detail:
            w.panel(p,.09,.1,3.22,iron,.49)
            w.box(p,6.46,3.55,.57,.22,cream,.21)


def shop(m,w,c,b,freight,lobby):
    w.panel(c,.04,b,8.99,iron,.056)
    for k in (-1,0,1):
        x = c+k*(b-.14)/3
        w.panel(x,5.62,(b-.14)/3-.1,3.13,
                room_window("46545c",*w.pt(x,5.62)),.104)
        if not freight:
            w.panel(x,.12 if lobby else .43,(b-.14)/3-.11,
                    3.15 if lobby else 2.84,glass("374755"),.098)
        if m.detail:
            w.panel(x,3.52,(b-.14)/3-.12,.71,rim if freight else glass("475052"),.10)
    if m.detail:
        for z in (4.31,5.39,8.02):
            w.box(c,z,b+.06,.32,.12,iron,.127)
        for side in (-1,1):
            w.panel(c+side*b*.29,4.57,b*.32,.66,rim,.13)
            w.panel(c+side*b*.29,4.66,b*.32-.19,.48,iron,.18)
        w.box(c,4.56,.69,.42,.68,rim,.16)
        if freight:
            for i in range(9):
                w.panel(c,.34+i*.34,b-.3,.062,rim,.115)
    if lobby:
        w.box(c,3.32,b,1.84,.21,iron,.89)


def roof(m):
    z = 45.57
    # Low edge walls and the two taller survey planes on the east.
    m.box(-4.45,-11.86,z,39.77,.30,.68,"b5a697")
    m.box(22.96,-2.19,z,.31,10.17,.73,"b5a697")
    m.box(21.27,6,z,3.72,6.30,3.83,brick("b7987b"),top="dfd6c6")
    m.box(19.284,-12.07,z,7.69,9.52,4.43,brick("987258"),top="827971")
    # Recessed L-shaped cover facing the skylights.
    path = [(-22,-.4),(-18.6,-.4),(-18.6,4.8),(18.8,4.8),
            (18.8,10.8),(-22,10.8)]
    m.prism(path,z,48.23,metal("716e67"),"d8cbb5")
    if m.detail:
        for i in range(20):
            m.box(-17.58+1.81*i,4.78,z+.18,1.56,.12,2.18,glass("716e64"))
        for x in (-15,-1,2,4):
            m.box(x,7.6,48.23,1.08,1.68,.67,rim,top="c4beb0")
    for x in (-10.7,-4.35,2,8.35):
        m.box(x,.06,z,2.82,5.44,.34,"ece4d5")
        m.box(x,.06,z+.34,2.36,5.05,.28,glass("424751"))
        if m.detail:
            m.box(x,.06,z+.62,.13,5.04,.10,"cac1b6")
            for y in (-1.37,1.49):
                m.box(x,y,z+.62,2.35,.09,.08,rim)
    m.box(-16.9,-4,z,1.98,1.98,.56,rim,top="beb7a8")
    for x,y,r,base,h in [(20.36,-13.97,2.37,50,4.32),
                         (16.87,-14.42,1.03,50,2.18),
                         (21.19,-6,1.26,z,4.24)]:
        n = 14 if m.detail else 8
        foot = .38 if m.detail else 0
        if foot:
            m.column(x,y,base,r,foot,iron,n)
        m.column(x,y,base+foot,r,h+.38-foot,"92694d",n)
        if m.detail:
            for f in (.12,.48,.87):
                m.column(x,y,base+.38+h*f,r+.05,.104,iron,n)
        m.column(x,y,base+.38+h,r+.09,r*.31,metal("b09779"),n,upper=.06)
