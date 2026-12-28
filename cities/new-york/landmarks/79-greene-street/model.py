"""79 Greene. Local x runs up Greene toward Prince, y into the block."""
from art import brick, glass, metal, room_window, warm

F = -12.668
R = 12.667
W = 3.952
STEP = -.78
PLACE = dict(name="79 Greene Street", at=[-74.00079734, 40.72364005],
             angle=57.24, group="building", frame=320, view=[0, -12.6, 12.6, 21.51, 32, -59],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(3.22,-12.666),(3.951,-12.666),(3.951,12.11),(3.22,12.11)],
                          [(-3.951,-12.66),(-3.92,-12.66),(-3.944,12.66),(-3.951,12.66)]])

iron = metal("282630")
edge = metal("48444a")
patina = metal("445950")
lip = metal("849184")
red = metal("ad4036")
rust = metal("792d29")
clay = brick("a0463b")


def build(m):
    box = m.box
    # Separate decks with a common vertical plane at the drop.
    for a, b, h, roof in [(F, STEP, 18.28, "c7c3ba"), (STEP, R, 12.29, "686467")]:
        box(0,(a+b)/2,0,2*W,b-a,h,clay,top=roof,bottom=False)
        for x in (-W+.09,W-.09):
            box(x,(a+b)/2,h,.18,b-a,.31,"83564a",top="b09b87")
        box(0,b-.1,h,2*W-.36,.2,.31,"885747",top="ab9683")
    # Small service cluster by the step. Leave the shadowed back deck open.
    for x in [-1.95,-.48]:
        box(x,-2.17,18.28,1.26,1.64,.32,metal("8a8982"),top="a7a9a2")
        if m.detail:
            m.column(x,-2.17,18.6,.45,.045,iron,12)
            m.column(x,-2.17,18.645,.15,.035,lip,8)
    box(2.45,-3.1,18.28,.61,2.75,.14,"a39988")
    box(2.45,-4.24,18.42,.57,.47,.26,lip)
    box(-2.5,2,12.29,1.1,1.45,.31,"938779",top="b4ada3")

    def bar(x,z,w,h,d,t,y=0):
        box(x,F-y-d/2,z,w,d,h,t)

    def pane(x,y,z,w,h,t,back=False):
        dx = (-1 if back else 1)*w/2
        m.quad((x-dx,y,z),(x+dx,y,z),(x+dx,y,z+h),(x-dx,y,z+h),t)

    # Panelled shopfront, central paired doors and two deep display cases.
    bar(0,0,7.9,5.51,.065,iron)
    for x in (-3.7,-1.24,1.24,3.7):
        bar(x,0,.38,5.12,.27,iron)
        for z,h,w in [(0,.49,.5),(.49,.1,.46),(4.77,.13,.44),(4.9,.18,.5)]:
            bar(x,z,w,h,.34,edge)
        if m.detail:
            bar(x,.59,.19,4.18,.04,edge,.27)
    for x in (-2.47,0,2.47):
        tint = warm("bc9768") if x < 0 else glass("917d68" if x else "635659")
        pane(x,F-.09,1.04,2.04,3.8,tint)
        bar(x,3.41,2.09,.105,.16,iron)
        bar(x,.22,2.07,.82,.16,iron)
        if not x:
            for s in (-1,1):
                bar(s*.077,.31,.15,3.1,.21,iron)
                if m.detail:
                    bar(s*.19,1.13,.046,.65,.07,metal("c19963"),.21)
        if m.detail:
            for dx in ([-.54,.54] if not x else [0]):
                w = .74 if not x else 1.77
                bar(x+dx,.38,w,.51,.04,edge,.16)
                bar(x+dx,.44,w-.12,.39,.04,iron,.2)
            bar(x,4.82,.26,.1,.41,edge)
    for i in range(2):
        bar(0,i*.15,2.18,.15,.85-i*.28,"706761")
    for z,h,d,t in [(5.08,.38,.32,iron),(5.46,.12,.43,edge),(5.58,.09,.49,iron)]:
        bar(0,z,7.9,h,d,t)

    # Three progressively shorter sash courses. Green metal hoods and sill ears.
    bays = (-2.48,0,2.48)
    for i,(z,h) in enumerate([(6.07,3.12),(10.12,2.8),(13.93,2.56)]):
        for x in bays:
            tint = room_window(("66818a","506774","768990")[i],x,F,z)
            pane(x,F-.025,z,1.51,h,"402f2b")
            pane(x,F-.065,z+.06,1.32,h-.12,tint)
            bar(x,z-.13,1.78,.14,.24,lip)
            bar(x,z+h,1.81,.21,.23,patina)
            bar(x,z+h*.49,1.4,.085,.135,patina)
            if m.detail:
                for s in (-1,1):
                    bar(x+s*.69,z,.08,h,.12,patina)
                    bar(x+s*.69,z-.28,.15,.15,.18,patina)
                    bar(x+s*.76,z+h-.12,.15,.21,.26,patina)
                bar(x,z,.047,h,.11,patina)
                bar(x,z+h+.21,1.99,.08,.34,lip)
    for z,h,d,t in [(17.05,.12,.25,lip),(17.17,.49,.19,patina),
                    (17.66,.16,.38,lip),(17.82,.44,.29,patina),
                    (18.26,.19,.69,patina),(18.45,.15,.78,lip)]:
        bar(0,z,7.9,h,d,t)
    for j in range(15):
        x = (j-7)*.524
        bar(x,17.83,.17,.43,.59,lip)
        if m.detail:
            bar(x,17.29,.33,.23,.05,metal("35433f"),.19)
            bar(x,18.14,.24,.12,.65,patina)

    # Landings wrap the left pair of windows. Two parallel flights descend right.
    for i,z in enumerate((5.95,10,13.81)):
        bar(-.91,z-.12,5.72,.12,1.24,rust,.09)
        bar(-.91,z+.93,5.78,.065,.08,red,1.26)
        for j in range(27 if m.detail else 6):
            x = -3.74+5.66*j/(26 if m.detail else 5)
            bar(x,z,.04 if j%5 else .07,.94,.06,red,1.27)
        for x in (-3.74,1.92):
            bar(x,z+.92,.07,.07,1.2,red,.1)
        if m.detail:
            for x in (-3.62,-2.5,-1.35,-.2,.95,1.83):
                m.beam((x,F,z-.77),(x,F-1.24,z-.12),.047,rust,4)
        if not i:
            continue
        drop = 4.05 if i==1 else 3.81
        for y in (.39,1.1):
            for rise in (0,.84):
                m.beam((-3.15,F-y,z+rise),(1.52,F-y,z-drop+rise),
                       .081 if not rise else .045,red,4)
        if m.detail:
            for k in range(1,19):
                x = -3.15+4.67*k/19
                base = z-drop*k/19
                bar(x,base,.265,.06,.74,rust,.38)
                if k%2==0:
                    bar(x,base,.045,.85,.05,red,1.08)
    for x in (1.58,1.97):
        bar(x,4.9,.07,6.18,.08,red,1.37)
    if m.detail:
        for j in range(18):
            bar(1.78,5+j*.33,.39,.04,.06,rust,1.38)

    for z in (1.24,5.23,9.12):
        for x in bays:
            pane(x,R+.04,z,1.32,2.24,room_window("536873",x,R,z),True)
            if m.detail:
                box(x,R+.083,z-.1,1.54,.2,.13,"ad8e77")
                box(x,R+.07,z+1.1,1.35,.09,.08,iron)
