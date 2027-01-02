"""James Condie House. X follows West 22nd toward Eighth Avenue."""
from art import brick, glass, metal, room_window, window

L, R = -3.327, 3.493
BACK, STEP = 8.565, 4.194
PLACE = dict(name="James Condie House · 363 West 22nd Street",
             at=[-74.00126706, 40.74579128], angle=-28.77, group="building",
             view=[0, -7.25, 7.65, 21.29, 31, 22], frame=320,
             replace=[[0, 0, 1.5, 1.5]])

stone = "bc8871"
trim = "d6a48a"
shadow = "805849"
iron = metal("302c30")
bronze = metal("66544a")


def front(d):
    # Miter the two changes of direction in all three fascia courses.
    return [(L,-9.45-d),(-.937+.457*d,-9.45-d),
            (.533+.457*d,-7.75-d),(R,-7.75-d)]


def sash(m, wall, z, h, width, barred=False):
    s = wall.length/2
    x, y = wall.xy(s)
    if y < 0:
        occupied = (x < -1 and z == 6.69) or (x > 1 and z == 10.13)
        pane = window("48535a") if occupied else glass("48535a")
    else:
        pane = room_window("48535a", x, y, z)
    wall.panel(s,z,width,h,"322728",.035)
    wall.panel(s,z+.09,width-.18,h-.18,pane,.07)
    wall.box(s,z-.12,width+.32,.26,.13,shadow,.09,trim)
    if not m.detail:
        return
    for u in (-1,1):
        wall.box(s+u*(width/2+.085),z-.01,.17,.16,h+.16,trim,.035)
    wall.box(s,z+h,width+.34,.15,.16,stone,.04)
    wall.box(s,z+h*.47,width,.06,.06,iron,.094)
    if barred:
        for i in range(-4,5):
            wall.box(s+i*.135,z-.08,.033,.04,h+.26,iron,.21)
        for v in (.07,.26,h-.13,h+.02):
            wall.box(s,z+v,width+.11,.06,.044,iron,.21)


def entry(m,w):
    c = w.length/2
    w.panel(c,2.31,1.66,3.25,"342126")
    for side in (-1,1):
        s = c+side*.38
        w.box(c+side*.86,2.3,.17,.2,3.24,trim,.06)
        w.panel(s,2.37,.72,3.12,"543732",.073)
        for z,h in [(2.53,.54),(3.24,.26),(3.66,1.04),(4.89,.5)]:
            w.panel(s,z,.56,h,"281f22",.1)
            if m.detail:
                w.panel(s,z+.066,.43,h-.13,glass("47484a") if z>3.5 else "684438",.13)
        if m.detail:
            w.box(c+side*.09,3.37,.05,.12,.25,metal("bd8956"),.15)
            for z,b,h in [(4.23,.15,.11),(4.34,.22,.32),(4.66,.28,.08),(4.74,.11,.1)]:
                w.box(c+side*1.14,z,b,.24,h,"f1d3a0" if z==4.34 else iron,.17)
            m.beam(w.pt(c,5.83,.16),w.pt(c+side*.96,5.54,.16),.095,shadow,4)
    w.box(c,5.55,1.98,.24,.33,stone,.08)
    w.box(c,5.43,.23,.36,.51,trim,.17)
    w.box(c,0,2.15,1.02,2.34,shadow,.51,trim)
    for j in range(11):
        w.box(c,0,2.13,.28,(11-j)*.195,shadow,1.16+j*.28,"c69479")
    for u in (c-1,c+1):
        m.beam(w.pt(u,3.21,.99),w.pt(u,1.01,4.03),.061,iron)
        w.box(u,3.17,.11,1,.1,iron,.5)
        for j in range(12):
            w.box(u,(11-j)*.195,.055,.055,1.04,iron,1.06+j*.27)
        for d,z in [(1,2.34),(4,.19)]:
            w.box(u,z,.15,.15,1.06,iron,d)
            w.box(u,z+.94,.23,.23,.09,bronze,d)
    fence = m.wall((L,-11.82),(.94,-11.82))
    for z in (.15,.95):
        fence.box(2.13,z,4.26,.064,.06,iron)
    for i in range(24):
        fence.box(.06+i*.18,0,.043,.045,1.16,iron)


def build(m):
    face = front(0)
    main = face+[(R,STEP),(L,STEP)]
    m.prism(main,0,2.27,"986c5c",False)
    m.prism(main,2.27,14.02,brick("957266"),"bfb9ab")
    for i in range(3):
        w = m.wall(face[i],face[i+1])
        s = w.length/2
        w.panel(s,2.27,w.length,11.67,stone,.016)
        w.box(s,2.21,w.length,.14,.115,trim)
        if m.detail:
            for j in range(1,26):
                z = j*.51
                w.panel(s,z,w.length,.018,"905f50" if j<5 else "ac7966",.026)
        if i==2:
            entry(m,w)
        else:
            sash(m,w,.22,1.46,1.16,True)
            sash(m,w,2.89,2.8,1.32,True)
        sash(m,w,6.69,2.3,1.24)
        sash(m,w,10.13,1.98,1.22)
        for j in range(3 if i!=2 else 4):
            x = .18+j*(w.length-.36)/(2 if i!=2 else 3)
            w.box(x,13.19,.18,.31,1.21,bronze,.18)
            w.box(x,14.03,.29,.43,.28,iron,.23)
            if m.detail:
                w.box(x,13.23,.06,.06,.73,iron,.35)
                w.box(x,13.16,.25,.36,.13,iron,.18)
                w.box(x,14.21,.34,.5,.12,bronze,.25)
    for z,h,d,col in [(13.16,.12,.22,bronze),(13.28,1.04,.13,iron),
                      (14.32,.16,.44,bronze),(14.48,.14,.54,iron),(14.62,.08,.56,"9a8670")]:
        m.prism(front(d)+front(0)[::-1],z,z+h,col)
    # West flank exposed above the shop roof. Eastern wall is blind.
    side = m.wall((L,STEP),(L,-9.45))
    for z in (7.42,10.84):
        side.panel(11.72,z,.96,1.83,"513f37")
        side.panel(11.72,z+.11,.78,1.63,room_window("596267",*side.pt(11.72,z)),.07)
        side.box(11.72,z-.08,1.16,.19,.1,trim)
    m.box(.083,(STEP+BACK)/2,0,R-L,BACK-STEP,5.7,brick("917566"),top="847f76",bottom=False)
    for x in (-2.02,.09,2.2):
        wall = m.wall((x+.93,STEP),(x-.93,STEP))
        for z in (6.62,10.05):
            sash(m,wall,z,2.03,1.13)
    # Pale membrane behind a darker terrace, a small curb and service cluster.
    for x in (L+.09,R-.09):
        y = -9.45 if x<0 else -7.75
        m.box(x,(STEP+y)/2,14.02,.18,STEP-y,.33,"a18d7c",top="d9cbbb")
    m.box(.08,STEP-.09,14.02,6.45,.18,.33,"a18d7c")
    m.prism(front(-.1)+[(R,-4.11),(L,-4.11)],14.02,14.09,"675e55")
    for x,y in [(-1.47,-6.78),(1.96,-5.48),(-2.01,2.92)]:
        m.box(x,y,14.09 if y<0 else 14.02,1.14,.86,.32 if y<0 else .39,bronze,top=glass("748589"))
        if m.detail:
            m.box(x,y,14.41,.06,.87,.05,iron)
    for x in (-2.67,-2.13,2.62):
        m.column(x,-.88,14.02,.155,.54,metal("857f77"),8)
        m.column(x,-.88,14.56,.21,.11,metal("aca99f"),8)
    m.box(1.87,2.76,14.02,1.61,.98,.52,metal("988f83"),top="d5cec0")
    for x in (1.54,2.21):
        m.column(x,2.76,14.54,.27,.06,iron,10)
    m.box(.87,6.51,5.7,2.17,1.38,.21,bronze,top=glass("58656a"))
