"""Christopher Street, looking south from the paired iron escapes."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

E, W = (4.3563, 12.2739), (-12.0597, 8.9508)
turn = (6.2761, 7.9182)
shell = [E, W, (-2.0756, -13.7021), (6.1526, -10.075), (6.6356, -11.1709),
         (11.3735, -9.0823), (7.3089, .1398), (8.1379, 1.0925),
         (7.385, 2.8007), (6.5579, 3.392), (5.3032, 6.2387), turn]
courts = [[(-1.5686,-3.1981), (2.8652,-1.2436), (3.7584,-3.2703), (-.6754,-5.2248)],
          [(-2.5373,3.7978), (-2.153,5.1322), (-1.0308,4.4619), (.3264,1.3822), (-1.18,.7182)]]
PLACE = dict(name="106–110 Christopher Street", at=[-74.00504062,40.73311395],
             angle=0, group="building", view=[-3.8,10.55,12.2,20.14,46,126], frame=420, detail=52,
             replace=[[0,0,2,1.2]],
             buildingCut=[[E, (4.28,11.22), (6.08152,7.5823), turn]])

lime, shadow, key = "e8ceae", "a77966", "ffdfbd"
iron, sash = metal("29282c"), "35272a"
floors = (4.98, 8.55, 12.12, 15.69)


def window(w, x, z, top=False, front=True):
    fine = w.model.detail
    pane = room_window("53616a" if front else "485663", *w.pt(x,z))
    h = 2.32 if front else 1.84
    draw = w.arch if top else w.panel
    if top:
        draw(x,z,1.53,h+.34,lime,.04)
    draw(x,z,1.08,h,sash,.07)
    draw(x,z+.08,.91,h-.16,pane,.1)
    w.panel(x,z+h*.49,1,.065,sash,.135)
    if not fine:
        return
    w.box(x,z-.1,1.26,.24,.11,lime if front else shadow,.05)
    if not front:
        return
    for d in (-.155,.155):
        w.panel(x+d,z+.07,.028,h-(.46 if top else .14),sash,.138)
    for dz in (.6,1.69):
        w.panel(x,z+dz,.92,.032,sash,.142)
    if not top:
        w.model.quad(*(w.pt(x+u,z+h+v,.07) for u,v in
                       [(-.54,0),(.54,0),(.72,.33),(-.72,.33)]),lime)
        w.box(x,z+h+.31,1.47,.18,.065,shadow,.05)
    w.box(x,z+h-.02,.235,.18,.45,key,.1)


def escapes(m, w, x, sense):
    for level,z in enumerate(floors):
        base = z-.49
        w.box(x,base,3.14,.99,.105,iron,.53)
        w.box(x,base+1.03,3.14,.06,.065,iron,1)
        for end in (-1.53,1.53):
            w.box(x+end,base+1.03,.06,1,.065,iron,.52)
            w.box(x+end,base,.065,.065,1.06,iron,1)
        if m.detail:
            for i in range(1,16):
                w.panel(x-1.53+i*.19125,base+.1,.039,.94,iron,1)
            for end in (-1.53,1.53):
                for j in range(1,5):
                    w.box(x+end,base,.036,.038,1.04,iron,.2*j)
        if level == 3:
            for side in (-.31,.31):
                w.box(x+sense+side,base,.055,.06,4.93,iron,.76)
            if m.detail:
                for j in range(14):
                    w.box(x+sense,base+.26+j*.35,.64,.05,.045,iron,.76)
            continue
        for out in (.29,.92):
            m.beam(w.pt(x-sense,base,out),w.pt(x+sense,base+3.57,out),.073,iron,4)
        if m.detail:
            for j in range(12):
                w.box(x+sense*(j/6-1),base+j*.2975,.24,.65,.052,iron,.61)


def street(m, w):
    mid = w.length/2
    w.panel(mid,0,w.length,4.42,"ba917e",.024)
    if m.detail:
        for j in range(9):
            w.panel(mid,.42+j*.46,w.length,.035,"89665a",.05)
    # Paired lights, single entry toward the east, iron area fences.
    for x in (1.77,6.44,10.42,14.86):
        w.panel(x,1.1,1.92,2.47,sash,.08)
        for d in (-.44,.44):
            w.panel(x+d,1.2,.78,2.27,room_window("536269",*w.pt(x,1.2)),.108)
            if m.detail:
                w.panel(x+d,1.2,.045,2.3,iron,.14)
        for z in (2.26,2.91):
            w.panel(x,z,1.85,.07,iron,.15)
        w.box(x,1,2,.25,.12,shadow,.06)
    x = 4.1
    w.box(x,0,1.87,.19,3.76,lime,.065)
    w.panel(x,0,1.58,3.53,"452729",.18)
    w.arch(x,.62,.86,1.69,glass("41505b"),.218)
    w.panel(x,2.55,1.39,.86,glass("74818a"),.22)
    w.box(x,3.61,2.1,.41,.15,key,.18)
    for a,b in ((.12,3.07),(5.14,mid-.16),(mid+.16,w.length-.1)):
        w.box((a+b)/2,.03,b-a,.89,.07,"544442",.48)
        for z in (.2,.93):
            w.box((a+b)/2,z,b-a,.055,.055,iron,.91)
        count = round((b-a)/(.18 if m.detail else .76))
        for j in range(count+1):
            w.box(a+j*(b-a)/count,0,.043,.043,1.06,iron,.91)
    for z in (4.37,7.94,11.51,15.08,18.58):
        w.box(mid,z,w.length,.24,.16,lime,.07)
        if m.detail:
            w.box(mid,z-.09,w.length,.15,.09,shadow,.04)
    for x in (.26,mid-.3,mid+.3,w.length-.26):
        w.panel(x,4.53,.39,14.05,lime,.05)
        if m.detail:
            for j in range(20):
                w.panel(x,4.6+j*.7,.52,.34,lime,.067)
    for half in (0,mid):
        for j,x in enumerate((1.43,3.27,5.11,6.95)):
            for k,z in enumerate(floors):
                window(w,x+half,z,k==3)
        escapes(m,w,half+4.19,1 if half else -1)
    for z,d,h,c in ((18.74,.41,.22,shadow),(18.96,.54,.61,"56413a"),
                    (19.57,.76,.17,"957668"),(19.74,.94,.36,"604e47")):
        w.box(mid,z,w.length,d,h,c,d*.43)
    if m.detail:
        for j in range(32):
            w.box(.26+j*.523,18.93,.15,.62,.58,"b6977e",.32)


def build(m):
    body = brick("975243")
    m.sides(shell,0,shell,19.33,body)
    for hole in courts:
        m.sides(hole,0,hole,19.33,"70524a")
    m.cap(shell,19.33,"ccc6b6",courts)
    walls = m.walls(shell)
    street(m,walls[0])
    for i,w in enumerate(walls[1:],1):
        w.box(w.length/2,19.33,w.length,.18,.77,"997565",-.1,top="e4dac7")
        if i in (2,4,5,9):
            n = {2:4,4:2,5:4,9:1}[i]
            for j in range(n):
                for z in (1.42,*floors):
                    window(w,w.length*(j+.5)/n,z,front=False)
    for hole in courts:
        for w in m.walls(hole):
            w.box(w.length/2,19.33,w.length,.14,.48,"dccfb9",-.08)
    # Roof house spans the masonry between the two open courts.
    roof = m.wall(courts[0][0],courts[0][1])
    roof.box(1.8,19.33,5.97,3.37,3.23,"967060",-1.685)
    roof.box(1.8,22.56,6.05,3.44,.1,"e2d8c6",-1.685)
    for x,width in ((.41,1.84),(3.28,2.08)):
        roof.box(x,22.66,width,1.64,.04,metal("817e76"),-1.68)
    for x,y in ((-7.8,5.3),(-1.98,-9.85)):
        m.box(x,y,19.33,2.51,3.1,.16,"79746d",.415)
        if m.detail:
            for j in range(5):
                m.box(x-.4*(j-2)*.54,y+.915*(j-2)*.54,19.49,2.42,.06,.05,"aba497",.415)
    if m.detail:
        for x,y in ((-4,8),(-6,6.94),(2,9.8),(5,-7),(8.6,-6.4)):
            m.column(x,y,19.33,.14,.71,iron,6)
            m.column(x,y,20.04,.22,.1,"a3a197",6)
