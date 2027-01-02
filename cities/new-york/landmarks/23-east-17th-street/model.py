"""Birkmire loft. Local X follows the lintels toward Broadway."""
from art import brick, metal, glass, room_window

F = -11.02730
PLAN = [(-3.58205, F), (3.58457, F), (3.54871, -3.81201),
        (3.51079, 3.81367), (3.50323, 5.33331), (3.47110, 11.79645),
        (-2.41021, 10.45913), (-4.14880, 10.06380), (-3.58263, 7.83317)]
PLACE = dict(name="23 East 17th Street", group="building",
             at=[-73.99072749, 40.73750294], angle=-28.901597,
             view=[0, -10, 13, 20.64, 34, 5], frame=320,
             replace=[[0, 0, 2, 2]])

IRON = metal("302e31")
BUFF = brick("c2a586")
STONE = "dcc6a6"
EDGE = "efddbb"
SHADE = "94785f"


def build(m):
    m.prism(PLAN, -.35, 24, brick("79564a"), cap="d5d0bf")
    # The narrow piers and glazing sit in front of the structural wall.
    def face(x, z, w, h, out, paint, inset=.02):
        m.box(x, F+(inset-out)/2, z, w, out+inset, h, paint)

    face(0, 4.74, 7.16, 20.32, .085, BUFF)
    for x in (-3.27, 3.27):
        face(x, 0, .60, 4.74, .17, BUFF)
        face(x, 0, .62, .81, .205, SHADE)
    face(0, 0, 5.94, 4.74, .10, IRON)
    face(-1.07, .56, 3.59, 2.15, .14, glass("567078"))
    face(-1.07, 2.83, 3.58, .87, .16, "eee2c7")
    face(-.01, 3.81, 1.45, .81, .143, glass("415159"))
    for x in (1.23, 2.32):
        face(x, 2.84, .96, 1.77, .15, glass("697a7e"))
        face(x, .22, .92, 2.48, .15, glass("354554"))
        if m.detail:
            face(x-.32, .95, .06, .58, .223, metal("b1a588"))
            face(x, 3.66, 1, .075, .18, IRON)
    if m.detail:
        for j in range(9):
            face(-1.84, 3.81+j*.09, 1.96, .04, .155, metal("545051"))
        for j in range(4):
            x = -2.65 + .48*j
            m.beam((x,F-.075,.38), (x,F-.44,.38), .089, IRON, 8)
    for z,h,out,paint in [(4.74,.19,.28,IRON),(4.93,.52,.2,STONE),
                          (5.45,.15,.31,EDGE),(9.48,.22,.25,STONE),
                          (20.01,.19,.29,EDGE),(23.34,.18,.26,STONE),
                          (24.93,.17,.24,EDGE)]:
        face(0,z,7.16,h,out,paint)
    if m.detail:
        for i in range(10):
            face(0,5.69+i*.37,7.13,.29,.112,"cfb696")
    floors = [(5.93,2.94),(10.07,2.52),(13.51,2.5),(16.94,2.48),(20.32,2.62)]
    for i,(z,h) in enumerate(floors):
        for j,x in enumerate((-2.16,0,2.16)):
            w = 1.49 if i else 1.58
            face(x,z,w,h,.165,IRON)
            pane = room_window(("516473","52616a","495c68")[j],x,F,z)
            face(x,z+.09,w-.18,h-.18,.19,pane)
            if m.detail:
                if j == 0:
                    face(x,z+.06,.068,h-.12,.224,IRON)
                face(x,z+h*(.67 if j==0 else .52),w-.1,.083,.218,IRON)
                for side in (-1,1):
                    face(x+side*(w/2+.047),z,.095,h,.18,STONE)
            face(x,z-.125,w+.26,.125,.265,EDGE)
            head = z+h
            if i < 4:
                face(x,head,w+.19,.25,.212,STONE)
                face(x,head+.25,w+.34,.084,.273,EDGE)
                if m.detail:
                    face(x,head-.084,.22,.4,.302,"cfb693")
                    face(x,head+.14,.31,.104,.334,EDGE)
                    if i==3:
                        for dx in (-.86,.86):
                            face(x+dx,head-.32,.10,.53,.24,EDGE)
        if i==4:
            for x in (-3.2,-1.08,1.08,3.2):
                face(x,20.2,.39,2.75,.171,BUFF)
                face(x,22.95,.55,.3,.232,STONE)
                face(x,23.25,.68,.09,.28,EDGE)
    escape(m, [z-.36 for z,h in floors])
    roof(m)


def escape(m, landings):
    def bar(a,b,r=.027):
        m.wire(a,b,r,IRON)

    for i,z in enumerate(landings):
        y = F-1.19
        m.box(-1.32,F-.61,z-.102,3.61,1.26,.102,IRON)
        for x in (-3.07,-1.35,.43):
            bar((x,F-.02,z-.74),(x,y,z-.05),.044)
            bar((x,y,z),(x,y,z+.94),.042)
        for h in (.39,.94):
            bar((-3.07,y,z+h),(.43,y,z+h),.038)
            for x in (-3.07,.43):
                bar((x,y,z+h),(x,F,z+h))
        if m.detail:
            for j in range(1,18):
                x = -3.07+j*3.5/18
                bar((x,y,z),(x,y,z+.94),.016)
        if i:
            low = landings[i-1]
            a,b = (-2.86,.14) if i%2 else (.14,-2.86)
            for t in (F-.32,F-1.01):
                bar((a,t,low),(b,t,z),.058)
                bar((a,t,low+.86),(b,t,z+.86),.032)
                for u in (0,.5,1):
                    x,k = a+(b-a)*u,low+(z-low)*u
                    bar((x,t,k),(x,t,k+.86))
            for j in range(1,16):
                x = a+(b-a)*j/16
                bar((x,F-.32,low+(z-low)*j/16),(x,F-1.01,low+(z-low)*j/16),.041)


def roof(m):
    # Return parapet, including the kink behind the western party wall.
    inner = [(x*.951,y*.982) for x,y in PLAN]
    m.sides(PLAN,24,PLAN,25.1,brick("79564a"))
    m.sides(inner[::-1],24,inner[::-1],25.1,"a19886")
    m.sides(PLAN,25.1,inner,25.1,"cfbfa9")
    m.box(2.02,-5.22,24,2.67,9.56,1.08,"aaa18e",top="dedbcb")
    m.box(2.02,-5.22,25.08,2.67,4.55,2.22,brick("947564"),top="e3dfd3")
    for x,y in [(-1.95,-2.1),(-1.95,4.87),(1.74,4.87),(-1.95,8.35),(1.74,8.35)]:
        m.box(x,y,24,1.93,1.5,.29,metal("746e64"))
        m.box(x,y,24.29,1.76,1.33,.13,glass("999790"))
        if m.detail:
            for dx in (-.47,0,.47):
                m.box(x+dx,y,24.4,.05,1.36,.055,"d5cdb8")
    for x,y,z in [(-1.12,-8,24),(-1.51,-6.3,24),(1.23,-2,25.08),(2.54,-1.6,25.08)]:
        m.column(x,y,z,.17,.68,metal("878478"),8)
        m.column(x,y,z+.68,.226,.095,"c4bfb0",8)
