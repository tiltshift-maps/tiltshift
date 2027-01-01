"""Greene Street at the twin lofts. Local right runs toward Spring Street."""
from art import brick, glass, metal, room_window, window

PLACE = dict(name="71–73 Greene Street", at=[-74.00095578, 40.72345267],
             angle=57.2444, group="building", view=[0, -12.7, 11, 20.48, 38, -49],
             frame=335, replace=[[0, 0, 3, 5]],
             buildingCut=[[(4.92,-12.665),(5.688,-12.665),(5.688,12.12),(4.92,12.12)]])

cream, pearl, shade = "ebdfca", "fff5df", "b6a68f"
iron = metal("343339")
bays = (-4, -2, 0, 2, 4)


def build(m):
    box = m.box
    ring = [(-5.688,-12.673),(5.688,-12.667),(5.688,12.673),(-5.688,12.667)]
    m.prism(ring, 0, 24.07, brick("997364"), cap="dfdbcd")
    box(0,-12.7,0,11.35,.12,24.38,cream)
    for side in (-1,1):
        box(side*5.6,0,24.07,.17,25.33,.39,"b9aa99")
        box(side*5.36,-12.85,0,.62,.31,24.4,shade)
        if m.detail:
            for j in range(48):
                box(side*5.36,-13,.5*j+.04,.56,.17,.442,cream)
    for z in (5.68,10.32,14.79,19.03):
        box(0,-12.91,z,10.98,.49,.23,shade)
        box(0,-12.99,z+.2,11.2,.65,.13,pearl)
        if m.detail:
            box(0,-13,z+.09,11.08,.45,.075,cream)
    for z,w,d,h,col in [(23.05,11,.44,.17,shade),(23.22,11.33,.53,.81,cream),
                        (24.03,11.36,.72,.17,shade),(24.2,11.37,.93,.21,pearl)]:
        box(0,-12.68-d/2,z,w,d,h,col)
    if m.detail:
        for z in (5.48,23.82):
            for i in range(23):
                box((i-11)*.456,-13.1,z,.14,.34,.21,pearl)
    shop(m)
    levels = (6.36,10.68,15.15,19.39)
    for i,z in enumerate(levels):
        h = (3.94,4.09,3.86,3.65)[i]
        for x in bays:
            pane = room_window(("56717b","445968","6b8288")[(x+i)%3],x,-12.8,z)
            opening(m,x,z,h,pane)
        shafts(m,z,h-.41)
    escape(m, levels)
    for z in (1,)+levels:
        for x in bays:
            p = room_window("50636a",x,12.67,z)
            box(x,12.707,z,1.32,.09,2.75,p)
            if m.detail:
                box(x,12.8,z-.12,1.56,.28,.14,shade)
                box(x,12.77,z+1.38,1.34,.07,.08,"62534b")
    roof(m)


def opening(m,x,z,h,pane):
    # Deep reveal with a flat head and radiused shoulders.
    m.box(x,-12.81,z,1.79,.13,h-.22,shade)
    m.box(x,-12.89,z+.1,1.47,.08,h-.57,pane)
    m.box(x,-12.97,z+h*.46,1.52,.09,.085,cream)
    if not m.detail:
        return
    m.box(x,-12.96,z+.08,.049,.06,h-.55,cream)
    for s in (-1,1):
        m.box(x+s*.76,-12.93,z,.072,.11,h-.47,pearl)
    path = [(-.9,-.43),(-.86,-.26),(-.74,-.15),(-.57,-.11),
            (.57,-.11),(.74,-.15),(.86,-.26),(.9,-.43)]
    for (a,b),(c,d) in zip(path,path[1:]):
        l,r = x+a,x+c
        u,v = z+h+b,z+h+d
        m.quad((l,-13.09,u),(r,-13.09,v),(r,-13.09,z+h),(l,-13.09,z+h),cream)
        m.quad((l,-12.78,u),(r,-12.78,v),(r,-13.09,v),(l,-13.09,u),shade)
        m.beam((l,-13.1,u),(r,-13.1,v),.03,pearl,4)


def shafts(m,z,h):
    for x in (-3,-1,1,3):
        if not m.detail:
            m.box(x,-13,z,.32,.32,h,cream)
            continue
        m.lathe(x,-13,[(.213,z),(.213,z+.11),(.166,z+.17),(.142,z+h-.3),
                       (.18,z+h-.26),(.157,z+h-.22),(.228,z+h-.07)],pearl,10)
        m.box(x,-13,z+h-.08,.46,.43,.1,cream)
        if z==.42:
            m.column(x,-13,z+.12,.19,1.2,cream,12)
            m.column(x,-13,z+1.32,.215,.12,pearl,12)


def shop(m):
    box = m.box
    shafts(m,.42,4.52)
    for x in bays:
        if abs(x)==2:
            box(x,-12.84,1.17,1.55,.14,3.57,window("91765a"))
            box(x,-12.91,.52,1.48,.12,.46,shade)
            box(x,-13,1.06,1.63,.22,.11,pearl)
        else:
            top = 3.55 if not x else 2.8
            box(x,-12.84,top,1.48,.13,4.72-top,glass("544d45"))
            for s in (-1,1):
                box(x+s*.38,-12.86,1.26,.61,.16,top-1.41,glass("725f4c"))
                if m.detail:
                    box(x+s*.38,-12.9,.55,.58,.13,.56,shade)
                    box(x+s*.11,-12.99,1.27,.045,.08,.35,iron)
            if x and m.detail:
                for i in range(10 if x<0 else 5):
                    box(x,-12.96,4.64-i*.18,1.53,.1,.13,shade)
    box(-4,-13.33,0,1.92,1.1,.21,iron)
    box(-4,-13.17,.21,1.92,.78,.21,iron)
    box(0,-13.75,0,1.9,1.85,.42,iron)
    for y in (-13.32,-14.57):
        m.beam((.94,y,1.31),(3.42,y,.93),.045,iron,4)
        for i in range(4):
            m.column(.94+i*.82,y,.4-i*.12,.034,.92,iron,5)
    m.quad((.94,-14.61,.42),(3.44,-14.61,.04),(3.44,-13.28,.04),(.94,-13.28,.42),iron)
    m.quad((.94,-14.61,0),(3.44,-14.61,0),(3.44,-14.61,.04),(.94,-14.61,.42),iron)


def escape(m, levels):
    def bar(a,b,r=.035):
        m.beam(a,b,r,iron,4)
    for i,z in enumerate(levels):
        m.box(0,-13.56,z,6.42,1.09,.102,iron)
        bar((-3.18,-14.08,z+.96),(3.18,-14.08,z+.96))
        for s in (-1,1):
            bar((s*3.18,-14.08,z+.96),(s*3.18,-13.05,z+.96))
            bar((s*2.95,-14.06,z),(s*2.95,-12.94,z-.87))
        count = 32 if m.detail else 8
        for j in range(count+1):
            x = -3.18+6.36*j/count
            bar((x,-14.08,z+.08),(x,-14.08,z+.96),.021)
        a,b = 2.12,-2.12
        top = levels[i+1] if i<3 else 24.55
        for y in (-14.01,-13.33):
            bar((a,y,z+.1),(b,y,top),.081)
            bar((a,y,z+1),(b,y,top+.9))
        if m.detail:
            for j in range(1,17):
                x = a+(b-a)*j/17
                t = z+.1+(top-z-.1)*j/17
                m.box(x,-13.67,t,.23,.7,.046,iron)
                if j%2==0:
                    bar((x,-14.01,t),(x,-14.01,t+.9),.021)
    m.box(-2.12,-13.39,24.5,1.07,1.6,.09,iron)
    for x in (2.35,2.85):
        bar((x,-14.22,5.48),(x,-14.22,11.7),.049)
    for j in range(18):
        m.box(2.6,-14.22,5.5+j*.34,.55,.07,.044,iron)


def roof(m):
    box = m.box
    box(0,12.57,24.07,11.1,.2,.34,shade)
    box(3.26,-9.1,24.07,3.55,4.28,.07,"baa895")
    box(3.58,-9.69,24.14,2.82,3.04,2.76,"afa699")
    box(3.58,-9.69,26.9,3.05,3.25,.16,"ede9da")
    box(3.58,-11.24,24.44,1.84,.1,1.52,metal("696c68"))
    box(-4.18,8.55,24.07,2.11,3.4,1.58,"b8ab97")
    box(-4.18,8.55,25.65,2.25,3.53,.15,"e5ddcb")
    for y in (-4,-2.8,-1.6,1.1,2.3,3.5,4.7):
        box(-4.95,y,24.07,.81,.86,.58,"b8b5aa")
        if m.detail:
            m.column(-4.95,y,24.65,.3,.07,"51595b",8)
    box(.8,4.45,24.07,.93,1,.33,shade)
    box(.8,4.45,24.4,.78,.85,.07,glass("738587"))
    if m.detail:
        for x in range(-4,5):
            box(x,0,24.07,.038,24.87,.035,"c9c4b6")
