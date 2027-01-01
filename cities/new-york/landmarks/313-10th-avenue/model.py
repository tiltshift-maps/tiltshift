"""Corner tenement at West 28th and Tenth. Long axis runs toward Tenth."""
from art import brick, metal, glass, room_window, window

PLACE = dict(name="313 Tenth Avenue (501 West 28th Street)",
             at=[-74.00212313, 40.75106778], angle=-29.22249,
             group="building", replace=[[0, 0, 3, 3]],
             view=[0, 0, 8.5, 20.12, 54, -24])

X, Y = 14.443, 3.744
red = brick("b85e46")
trim = brick("a14c38")
stone = "d4bda3"
iron = metal("344943")
green = metal("506558")
ink = "28292b"


def upper(m, w, bays, ornate):
    length = w.length
    for j in range(4):
        z = 4.65 + 3.27*j
        if ornate:
            w.box(length/2, z-.16, length, .24, .15, stone, .035)
            w.panel(length/2, z+1.98, length, .15, stone, .045)
            if m.detail and j:
                w.box(length/2, z-.33, length, .18, .16, trim)
                for k in range(int(length/.32)):
                    w.box(.16+.32*k, z-.36, .15, .14, .13, red, .07)
        for i, s in enumerate(bays):
            pane = room_window(("526373", "445362", "697580")[(i+2*j)%3], *w.pt(s, z))
            w.panel(s, z, 1.19, 2.16, ink, .07)
            w.panel(s, z+.06, 1.01, 2.02, pane, .093)
            if ornate:
                w.box(s, z+2.15, 1.49, .21, .29, stone, .035)
            if m.detail:
                w.panel(s, z+1.09, 1.06, .073, ink, .12)
                if ornate and j == 1:
                    w.box(s, z+2.15, .32, .25, .42, "c3ac91", .06)
                if (7*i+j*3) % 13 == 3:
                    w.box(s, z+.02, .74, .45, .43, "c2bdb1", .25)
                    w.panel(s, z+.09, .6, .27, "666669", .49)
    if ornate:
        for z, d, h, color in [(17.36,.27,.22,trim), (17.58,.38,.7,iron),
                               (18.28,.89,.19,green), (18.47,.76,.16,iron),
                               (18.63,1.02,.18,green)]:
            w.box(length/2, z, length, d, h, color)
            if length > 20:
                m.box(X+d/4, -Y-d/4, z, d/2, d/2, h, color)
        if m.detail:
            w.box(length/2, 17.67, length, .49, .085, green)
            for i in range(int(length/.52)):
                s = .26+i*.52
                w.box(s, 17.92, .19, .39, .36, green, .18)
                w.box(s, 18.13, .23, .47, .15, "69775c", .21)


def escape(m, w):
    s = 21.45
    for j in range(4):
        z = 4.49+3.27*j
        w.box(s, z, 4.42, 1.19, .13, iron, .68)
        for dz in (.21, 1.12):
            w.box(s, z+dz, 4.42, .07, .074, iron, 1.24)
        for i in range(21 if m.detail else 5):
            w.box(s-2.18+i*(.218 if m.detail else 1.09), z+.13, .052, .06, 1, iron, 1.24)
        for side in (-1, 1):
            a = s+side*2.17
            w.box(a, z+1.12, .07, 1.18, .07, iron, .68)
            m.beam(w.pt(a, z-.68, .05), w.pt(a, z, 1.19), .062, iron, 4)
        if j == 3:
            continue
        for d in (.38,.98):
            m.beam(w.pt(s-.93,z+.13,d), w.pt(s+1,z+3.28,d), .079, iron, 4)
        if m.detail:
            for k in range(1,15):
                w.box(s-.93+1.93*k/15, z+.13+3.15*k/15, .18, .63, .05, iron, .68)
            m.beam(w.pt(s-.93,z+1,.98), w.pt(s+1,z+4.15,.98), .032, iron, 4)


def canopy(m, w, s, width):
    m.quad(w.pt(s-width/2,3.31,.86), w.pt(s+width/2,3.31,.86),
           w.pt(s+width/2,3.89,.04), w.pt(s-width/2,3.89,.04), ink)
    w.box(s,3.12,width,.08,.2,ink,.86)
    if m.detail:
        w.panel(s,3.12,width,.04,"e1d5bc",.914)


def shops(m, w, ave):
    for s, width, fascia in [(2.95,5.05,"e3dccb"), (7.99,4.96,"b84538")]:
        w.box(s, .23, width, .22, 3.54, iron)
        w.box(s, 3.18, width-.03, .54, .75, fascia, .25)
        for i in (-1,0,1):
            x = s+i*1.58
            door = i == (0 if s < 5 else -1)
            z = .28 if door else .73
            w.panel(x,z,1.41,3.1-z,glass("49606a") if i else window("937962"),.14)
            if m.detail:
                w.panel(x,2.68,1.42,.08,ink,.18)
                if door:
                    w.box(x,.02,1.56,.45,.25,stone,.23)
    # Cast entrance surround, transom and stoop between the shops and dining room.
    s = 11.97
    w.panel(s,.5,1.91,3.13,ink,.06)
    w.panel(s,.67,1.26,2.29,glass("50616a"),.1)
    for i in (-1,1):
        w.box(s+i, .45, .29, .36, 3.12, green, .14)
        w.box(s+i, 3.17, .42, .55, .39, iron, .24)
    w.box(s,3.56,2.55,.66,.31,green,.22)
    for i in range(3):
        w.box(s,.19*i,2.04,1.02-.31*i,.19,stone,.51-.155*i)
    for i,x in enumerate((15.6,19.9,23)):
        z = 1.82 if i==1 else .26
        w.panel(x,z,1.47,3.25-z,ink,.065)
        w.panel(x,z+.09,1.19,3.1-z,glass("38454d"),.09)
        canopy(m,w,x,1.9)
        if m.detail:
            w.panel(x,z,.066,3.16-z,ink,.13)
            for k in range(1,7):
                if z+.42*k<3.16:
                    w.panel(x,z+.42*k,1.26,.06,ink,.13)
    w.panel(27.41,.59,2.34,2.7,glass("51606a"),.07)
    canopy(m,w,27.38,2.95)
    if m.detail:
        w.arch(25.18,.04,1.82,1.19,iron,.1)
        w.arch(25.18,.05,1.49,1.02,ink,.15)
    for i,x in enumerate((1.36,3.64,5.95)):
        z = .21 if i==1 else .69
        ave.panel(x,z,1.88,3.45-z,ink,.06)
        ave.panel(x,z+.1,1.69,3.27-z,glass("584e48") if i else window("976844"),.1)
        if i!=1:
            ave.box(x,.53,1.94,.34,.2,iron,.16)
    canopy(m,ave,3.74,7.47)
    ave.box(3.64,.01,2.28,.81,.2,stone,.41)
    if m.detail:
        for x in (2.54,4.74):
            ave.box(x,.2,.06,.06,.84,iron,.75)
            ave.box(x,1,.06,.73,.065,iron,.4)


def build(m):
    m.box(0,0,0,2*X,2*Y,18.56,red,top="d1ccc1")
    south = m.wall((-X,-Y),(X,-Y))
    east = m.wall((X,-Y),(X,Y))
    upper(m,south,(1.51,4.1,6.78,9.04,11.69,15.6,19.9,23,26.23),True)
    upper(m,east,(1.39,3.64,6.06),True)
    upper(m,m.wall((-X,Y),(-X,-Y)),(1.48,3.75,6.02),False)
    upper(m,m.wall((X,Y),(-X,Y)),(18.4,21.1,24.8,27.4),False)
    for a,b in ((0,.55),(2.41,3.42),(12.87,14.14),(27.39,28.88)):
        south.box((a+b)/2,4.38,b-a,.21,12.98,red,.049)
        south.box((a+b)/2,4.23,b-a+.14,.34,.19,stone,.09)
        south.box((a+b)/2,17.58,.33,.64,.72,green,.14)
    shops(m,south,east)
    escape(m,south)
    for side in (-1,1):
        m.box(0,side*(Y-.12),18.56,2*X,.24,.44,"ab9384",top="ddd4bf")
        m.box(side*(X-.12),0,18.56,.24,2*Y-.48,.44,"ab9384",top="ddd4bf")
    for x in (-10.6,-3.8,2.02,8.12):
        m.box(x,-3.15,18.56,1.32,.68,1.41,trim)
        m.box(x,-3.15,19.97,1.48,.81,.17,"958679")
    m.box(-4.74,2.06,18.56,4.23,2.53,1.66,trim)
    m.box(-4.74,2.06,20.22,4.41,2.69,.17,"afa99d")
    for x in (-5.53,-3.99):
        m.box(x,2.05,20.39,1.27,1.64,.12,iron,top=glass("68818b"))
    for i in range(3):
        m.box(-12.69+i*1.22,1.69,18.56,.95,1.32,.88,"999790",top="676763")
    if m.detail:
        for y in (-1.52,-.7):
            m.box(-10.5,y,18.56,6.88,.28,.26,metal("b4b3ab"))
        for x in (-11,-8.3,1.8,10.6):
            m.column(x,2.86,18.56,.16,.85,iron,8)
