"""19 Vestry. Local north faces the street, east is the garage side."""
from art import brick, metal, glass, room_window

PLACE = dict(name="19 Vestry Street", at=[-74.00754853, 40.72239428],
             angle=-7.31, group="building", view=[0, 7.8, 12, 20.62, 33, -145], frame=320,
             detail=52, replace=[[0, 0, 2, 2]],
             buildingCut=[[(-3.141,-10.845),(-2.85,-10.845),
                           (-2.85,10.0),(-3.140,10.0)]])

iron = metal("443735")
edge = metal("72574a")
red = brick("a45946")
stone = "c49a7f"
shadow = "493833"


def build(m):
    plan = [(-3.141,-10.845),(3.140,-10.846),(3.142,10.845),(-3.140,10.846)]
    front = m.wall(plan[2], plan[3])
    back = m.wall(*plan[:2])
    east = m.wall(*plan[1:3])
    m.prism(plan, 0, 20.53, red, "756866")
    east.panel(10.85, 0, 21.59, 20.51, "b19c8d", .017)
    # The wide clear span of the former stable, with one narrow entry.
    f = front.box
    p = front.panel
    p(3.14, 0, 5.42, 3.98, shadow)
    f(3.14, 3.72, 5.76, .23, .29, iron, .12)
    f(3.14, 4.01, 6.21, .28, .12, edge, .14)
    for s, w in [(1.0,.81),(2.46,1.78),(4.68,2.34)]:
        p(s, .11, w, 2.28, glass("344043") if s<3 else "63514d", .068)
        p(s, 2.55, w, 1.02, glass("555656"), .068)
        if m.detail:
            for j in range(1,4):
                p(s+w*(j/4-.5), 2.55, .036, 1.02, iron, .102)
    for s in (.48,1.48,3.43,5.81):
        f(s, .05, .135, .15, 3.65, iron, .123)
        f(s, .04, .20, .21, .36, edge, .135)
        f(s, 3.44, .21, .2, .25, edge, .14)
    f(3.14, 2.39, 5.42, .18, .16, iron, .13)
    if m.detail:
        for i in range(11):
            f(1.66+.16*i,.12,.035,.06,2.24,iron,.15)
        for z in (.25,1.04,2.18):
            f(2.46,z,1.79,.07,.066,edge,.17)
        f(1.27,.89,.046,.06,.39,stone,.13)
        for z in (.28,2.16):
            f(4.68,z,2.25,.06,.083,iron,.117)
        for i in range(6):
            for s in (.215,6.067):
                f(s,.31+i*.59,.405,.08,.087,stone,.05)

    # Four loft floors with steel lights and continuous lintels.
    for level in range(4):
        z = 4.99+3.71*level
        f(3.14,z+2.61,6.21,.19,.15,shadow,.10)
        f(3.14,z+2.76,6.25,.23,.092,stone,.12)
        for s in (1.39,3.14,4.89):
            p(s,z-.06,1.60,2.68,shadow)
            pane = room_window("63808a",*front.pt(s,z))
            p(s,z+.05,1.405,2.46,pane,.066)
            f(s,z-.09,1.64,.24,.10,stone,.114)
            p(s,z+1.14,1.46,.092,iron,.099)
            if m.detail:
                for t in (-.24,.24):
                    p(s+t,z+.05,.038,2.46,iron,.10)
                for t in (.58,1.68,2.12):
                    p(s,z+t,1.435,.035,iron,.108)
                for t in (-.751,.751):
                    f(s+t,z,.074,.115,2.60,edge,.098)
        escape(m, front, z-.22, level)
    # Corbelled brick head, with a darker shadow beneath the coping.
    for z,d,h,c in [(19.15,.14,.12,stone),(19.37,.16,.13,shadow),
                    (20.13,.27,.19,red),(20.32,.34,.12,edge),(20.44,.39,.09,iron)]:
        f(3.14,z,6.28,d,h,c,d/2)
    for i in range(14):
        f(.28+.44*i,19.55,.21,.22,.58,red,.113)
        if m.detail:
            f(.28+.44*i,19.94,.32,.28,.19,"914936",.14)
    # Courtyard elevation is an interpretation of the north/south loft plan.
    for floor in range(5):
        for s in (1.31,3.14,4.97):
            z = 1.19+floor*3.69
            back.panel(s,z,1.41,2.38,shadow)
            back.panel(s,z+.09,1.24,2.20,room_window("556f79",*back.pt(s,z)),.07)
            back.box(s,z-.09,1.55,.18,.12,stone,.09)
            if m.detail:
                back.panel(s,z+.1,.064,2.2,iron,.10)
                back.panel(s,z+1.2,1.26,.067,iron,.11)
    roof(m)


def escape(m, wall, z, level):
    b = wall.box
    b(2.20,z,3.73,1.04,.115,iron,.57)
    b(2.20,z+1.09,3.73,.06,.062,iron,1.06)
    for s in (.37,4.03):
        b(s,z+1.09,.065,1,.062,iron,.57)
        b(s,z+.1,.065,.065,1,iron,.18)
    count = 23 if m.detail else 6
    for i in range(count+1):
        b(.37+3.66*i/count,z+.1,.038,.042,1,iron,1.06)
    if level:
        for d in (.32,.92):
            for lift in (0,.85):
                m.beam(wall.pt(1.21,z+.11+lift,d),wall.pt(3.27,z-3.60+lift,d),
                       .054 if not lift else .031,edge,4)
        if m.detail:
            for i in range(1,17):
                b(1.21+2.06*i/17,z+.08-3.71*i/17,.185,.64,.051,iron,.62)
                if i%3==0:
                    b(1.21+2.06*i/17,z+.11-3.71*i/17,.04,.04,.85,iron,.92)
    elif m.detail:
        for s in (.27,.72):
            b(s,.52,.049,.052,z-.4,edge,1.08)
        for i in range(13):
            b(.495,.75+i*.31,.45,.04,.037,edge,1.08)


def roof(m):
    for x in (-3.04,3.04):
        m.box(x,0,20.53,.18,21.68,.27,red,top="ad9280")
    for y in (-10.74,10.74):
        m.box(0,y,20.53,5.9,.19,.27,red,top="ad9280")
    m.box(-1.42,10.68,20.8,3.03,.29,.61,red,top=edge)
    m.box(2.04,-3.51,20.53,1.54,7.28,.44,edge,top="4b4847")
    m.box(-1.59,5.16,20.53,2.55,3.18,.17,"a89e91")
    for x,y in ((1.87,8.43),(-1.97,-6.73),(.66,7.9)):
        m.box(x,y,20.53,.85,1.07,.57,metal("998f85"),top="c4bbae")
        if m.detail:
            m.column(x,y,21.10,.32,.07,iron,10)
            m.column(x,y,21.17,.10,.04,"aeaaa0",8)
    if m.detail:
        for i in range(7):
            m.box(2.04,-6.8+i*1.08,20.97,1.55,.056,.046,edge)
        for y in (-8.6,-3.3,2.37,9.4):
            m.column(2.76,y,20.53,.104,.76,iron,7)
            m.column(2.76,y,21.29,.15,.09,edge,7)
