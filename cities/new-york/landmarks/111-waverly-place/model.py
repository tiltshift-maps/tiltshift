"""Henry Dwight House. Local x runs along Waverly toward MacDougal."""
from art import brick, glass, metal, room_window

L, R, F, B = -3.815, 3.910, -9.265, 5.61
C = (L+R)/2
W = R-L
PLACE = dict(name="Henry Dwight House · 111 Waverly Place", group="building",
             at=[-73.99902206, 40.73262788], angle=-32.77905,
             view=[0, -6, 9.2, 20.32, 56, 21], replace=[[0, 0, 2, 2]])

ivory = "f2e7d6"
stone = "916053"
edge = "b5816c"
iron = metal("282733")
slate = "34313a"
roof = "b6b2a7"


def build(m):
    box = m.box
    # The three-storey garden wing ends in a splayed bay.
    main = [(L,F),(R,F),(R,B),(L,B)]
    back = [(L,B),(R,B),(R,8.645),(1.002,8.645),(.232,9.806),
            (-2.802,9.806),(L,8.884)]
    m.prism(main, 0, 2.86, stone, cap=False)
    m.prism(main, 2.86, 17.55, brick("b7583d"), cap=roof)
    m.prism(back, 0, 12, brick("a36b54"), cap="9e9687")
    front = m.wall(main[0], main[1])

    def band(x,z,w,h,d,paint):
        box(x,F-d/2,z,w,d,h,paint)

    def sash(w,s,z,width,h,attic=False):
        pane = room_window("566675", *w.pt(s,z))
        w.panel(s,z-.07,width+.16,h+.14,ivory,.035)
        w.panel(s,z,width,h,pane,.06)
        w.panel(s,z+h/2-.035,width,.07,ivory,.09)
        if m.detail:
            for j in (-1,1):
                w.panel(s+j*width/6,z,.029,h,"e2d9cd",.106)
                if not attic:
                    for k in (1,2):
                        w.panel(s,z+h*(.5+j*k/6),width,.028,"e2d9cd",.12)
            w.box(s,z-.14,width+.3,.25,.14,ivory,.1)

    for i,x in enumerate((-2.37,.07,2.51)):
        s = x-L
        if i < 2:
            sash(front,s,.52,1.12,1.72)
            if m.detail:
                for j in range(-4,5):
                    a = x+j*.12
                    m.wire((a,F-.18,.44),(a,F-.18,2.32),.016,iron)
                for z in (.6,1.9,2.28):
                    band(x,z,1.24,.043,.19,iron)
        for level,(z,h) in enumerate(((3.03,3.21),(8.01,2.35),(12.05,1.98),(15.53,.89))):
            if level == 0 and i == 2:
                continue
            sash(front,s,z,1.07,h,level==3)
            if level == 3:
                if not m.detail:
                    band(x,z-.13,1.34,.11,.16,ivory)
                continue
            band(x,z+h+.07,1.36,.23,.19,"dfccba")
            band(x,z+h+.3,1.57,.10,.31,ivory)
            if m.detail:
                band(x,z+h+.21,1.45,.075,.25,ivory)
            for sign in (-1,1):
                a = x+sign*.865
                band(a,z-.06,.46,h+.12,.115,slate)
                if m.detail:
                    for t in (-.207,.207):
                        box(a+t,F-.13,z-.06,.046,.05,h+.12,iron)
                    for j in range(1,int(h/.115)):
                        front.panel(a-L,z+j*.115,.368,.032,"514952",.14)
                    box(a,F-.145,z+h/2,.39,.055,.08,iron)
    for z,h,d,col in ((2.76,.10,.14,edge),(16.94,.13,.15,"dbcbb8"),
                      (17.22,.22,.41,ivory),(17.44,.11,.54,"fff4dc")):
        band(C,z,W,h,d,col)
    if m.detail:
        for j in range(42):
            band(L+.13+j*.182,17.07,.098,.15,.245,ivory)
        for z in (.76,1.52,2.28):
            band(C,z,W,.029,.024,"663e34")

    # Brownstone portal with a dark paired door beneath the transom.
    door = 2.48
    band(door,2.7,1.69,3.59,.07,"26212a")
    front.panel(door-L,5.59,1.53,.54,glass("38404b"),.1)
    for sign in (-1,1):
        x = door+sign*1.01
        band(x,2.68,.39,3.45,.36,stone)
        band(x,6.13,.49,.16,.44,edge)
        if m.detail:
            band(x,5.43,.11,.31,.51,iron)
            box(x,F-.525,5.48,.085,.05,.2,"ebc391")
            for z,h in ((2.93,.54),(3.62,1.77)):
                band(door+sign*.39,z,.68,h,.102,"352b2c")
            band(door+sign*.08,3.58,.04,.31,.17,"c69b64")
    for z,h,w,d,col in ((6.29,.21,2.45,.44,stone),(6.50,.32,2.36,.37,edge),
                        (6.82,.15,2.6,.55,stone),(6.97,.09,2.66,.6,edge)):
        band(door,z,w,h,d,col)

    band(door,0,2.42,2.7,1.04,stone)
    for j in range(13):
        y = F-1.04-(j+.5)*.272
        z = (13-j)*.2
        box(door,y,0,2.42,.272,z,stone)
        if m.detail:
            box(door,y-.13,z-.045,2.45,.072,.06,edge)
    for x in (door-1.16,door+1.16):
        a,b = (x,F-1.04,3.58),(x,F-4.576,.98)
        m.beam((x,F,3.58),a,.05,iron)
        m.beam(a,b,.05,iron)
        for j in range(14):
            y,z = F-1.04-j*.272, 2.7-j*.2
            m.wire((x,y,z-.17),(x,y,z+.88),.027,iron)
        box(x,b[1],0,.123,.123,1.04,iron)
    y = F-4.53
    box(-1.27,y,0,5.04,.23,.21,edge)
    for z in (.41,1.16,1.38):
        box(-1.27,y,z,5.04,.06,.055,iron)
    for j in range(31):
        x = -3.74+j*.164
        m.wire((x,y,.21),(x,y,1.42),.023,iron)
        if m.detail:
            box(x,y,.97,.067,.085,.135,iron)

    for a,b in zip(back[2:],back[3:]):
        wall = m.wall(a,b)
        count = 2 if wall.length>2 else 1
        for z in (.64,3.4,7.94):
            for j in range(count):
                sash(wall,wall.length*(j+.5)/count,z,.86,2 if z<1 else 2.53)
        wall.box(wall.length/2,11.65,wall.length,.23,.22,ivory)
    garden = m.wall(main[2],main[3])
    for z,h in ((12.45,1.86),(15.55,1.02)):
        for s in (1.38,3.83,6.29):
            sash(garden,s,z,1.04,h)

    # Pale roof, high rear service core and clustered mechanicals.
    for x in (L+.09,R-.09):
        box(x,(F+B)/2,17.55,.18,B-F,.25,"d9cfc1")
    box(C,F+.12,17.55,W-.36,.24,.25,ivory)
    box(-1.93,3.47,17.55,2.49,3.4,2.58,"99948d")
    box(-1.93,3.47,20.13,2.65,3.56,.17,roof)
    for x,y in ((2.75,4.61),(1.25,4.61),(2.75,3.13),(-2.81,.53)):
        box(x,y,17.55,1.18,1.18,.87,"817d76")
        box(x,y,18.42,1.22,1.22,.1,"d8d6ca")
        if m.detail:
            m.column(x,y,18.52,.412,.055,iron,12)
    box(2.05,.12,17.55,1.26,2.73,.29,"736963")
    box(2.05,.12,17.84,1.09,2.54,.09,glass("495668"))
    if m.detail:
        for y in (-.55,.12,.79):
            box(2.05,y,17.93,1.14,.062,.06,iron)
        for j in range(9):
            box(C,-8.6+j*.95,17.55,W-.36,.036,.03,"938f87")
        for x in (-.31,.38):
            box(x,1.36,17.55,.14,5.8,.18,"736c66")
