"""119 Christopher Street. X follows the shopfront toward Bleecker."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="119 Christopher Street", at=[-74.00561297, 40.73337587],
             angle=12.114713, group="building", replace=[[0, 0, 2, 3]],
             view=[0, -12, 11.8, 20.65, 51, -4])

# NYC photogrammetric corners in the facade frame. Keep both splayed courts.
PLAN = [(-3.5977,-12.4751),(3.6723,-12.4751),(3.6725,-5.6568),
        (2.8357,-4.2085),(2.836,4.1839),(3.6731,5.5146),
        (3.6734,12.4827),(-3.5967,12.4828),(-3.5971,5.3445),
        (-2.9785,4.789),(-2.9788,-4.2482),(-3.5975,-5.1371)]
IRON = metal("353438")
TRIM = "655147"
CREAM = "ece0c9"
SAND = "c19876"
BAYS = (1.16, 2.84, 4.43, 6.11)
SILLS = (4.52, 7.83, 11.04, 14.25, 17.65)


def facade(m, w):
    box = w.box
    panel = w.panel
    # Brownstone courses below the first continuous belt.
    for z, depth, h in [(3.94,.32,.14),(7.35,.24,.16),(7.57,.36,.12),
                        (15.94,.17,.15),(17.19,.22,.18),(17.44,.31,.09),
                        (19.67,.19,.11),(20.84,.24,.12)]:
        box(3.635,z,7.27,depth,h,TRIM,.06)
    if m.detail:
        for i in range(7):
            panel(3.635,4.26+i*.46,7.26,.043,"896955",.024)
        for z in (7.32,17.16):
            for i in range(40):
                box(.125+i*.18,z,.093,.115,.105,SAND,.11)
    for floor,z in enumerate(SILLS):
        for x in BAYS:
            pane = room_window("53616a", *w.pt(x,z))
            arch = floor == 3
            opening = w.arch if arch else panel
            h = (2.1,1.94,1.94,2.34,1.75)[floor]
            opening(x,z-.035,1.03,h+.15,TRIM,.088)
            opening(x,z+.05,.86,h-.05,pane,.112)
            box(x,z-.1,1.13,.21,.115,"957761",.09)
            if arch:
                for i in range(12):
                    def at(j,r):
                        a = j*pi/12
                        return w.pt(x+r*cos(a),z+h-.43+r*sin(a),.165)
                    m.quad(at(i,.5),at(i,.77),at(i+1,.77),at(i+1,.5),
                           "795846" if i%2 else "936e54")
            if not m.detail:
                continue
            panel(x,z+.89,.92,.07,"302d2c",.145)
            for dx in (-.48,.48):
                box(x+dx,z,.068,.12,h-(.43 if arch else 0),IRON,.092)
            if floor == 0:
                for j in range(-2,3):
                    u=x+j*.235
                    box(u,z+h+.09,.216,.17,.34-.034*abs(j),SAND,.11)
            elif floor in (1,2):
                box(x,z+h+.13,1.06,.18,.18,TRIM,.11)
                panel(x,z+h+.33,1.02,.73,"866953",.081)
                panel(x,z+h+.4,.88,.59,"b08b6e",.102)
                if floor == 2:
                    for j in range(5):
                        for k in range(3):
                            panel(x+(j-2)*.17,z+h+.425+k*.18,.15,.16,
                                  TRIM if (j+k)%2 else SAND,.12)
            elif floor == 4:
                for dx in (-.62,.62):
                    for i in range(6):
                        box(x+dx,z+.29*i,.135,.11,.15,"977458",.084)


def shops(m,w):
    box = w.box
    panel = w.panel
    box(3.635,0,7.27,.17,3.94,CREAM,.05)
    box(3.635,3.32,7.27,.31,.54,"ddd0ba",.13)
    box(3.635,3.84,7.27,.52,.12,CREAM,.2)
    for x in (.1,1.92,2.77,4.50,5.35,7.17):
        box(x,.04,.16,.36,3.37,CREAM,.19)
        box(x,3.14,.23,.42,.23,"cbbba4",.22)
        box(x,.04,.22,.41,.4,"c2b29c",.205)
    for x in (1.01,6.26):
        panel(x,.51,1.67,2.8,glass("414f54"),.22)
        box(x,.44,1.78,.45,.1,CREAM,.22)
        box(x,2.78,1.76,.16,.075,CREAM,.25)
        if m.detail:
            for j in (-1,1):
                panel(x+.4*j,.1,.73,.26,"cdbca2",.164)
            box(x,1.06,1.6,.12,.06,"ae9076",.28)
    for x in (2.345,4.925):
        panel(x,.15,.72,3.12,glass("344249"),.17)
        box(x,2.65,.74,.1,.08,CREAM,.2)
        box(x,.03,.9,.54,.12,"968978",.26)
    panel(3.635,.11,1.36,2.46,"6d594e",.17)
    panel(3.635,.18,1.16,2.33,"dbcbb1",.2)
    w.arch(3.635,2.57,1.28,.72,glass("3f3933"),.2)
    if m.detail:
        for j in (-1,0,1):
            m.beam(w.pt(3.635,2.62,.24),w.pt(3.635+.5*j,3.26-.26*abs(j),.24),.026,CREAM)
        for j in range(4):
            a=pi*j/2
            b=pi*(j+1)/2
            m.tri(w.pt(3.635,1.94,.24),w.pt(3.635+.17*cos(a),1.94+.17*sin(a),.24),
                  w.pt(3.635+.17*cos(b),1.94+.17*sin(b),.24),IRON)
        box(2.98,1.13,.15,.12,.4,IRON,.23)
        box(.33,3.51,.075,.94,.075,IRON,.63)
        m.column(*w.xy(.33,.86),3.08,.23,.39,"ce8049",10)


def escape(m,w):
    for i,z in enumerate(SILLS):
        deck=z-.55
        w.box(3.62,deck,3.34,1.12,.1,IRON,.64)
        w.box(3.62,deck+.96,3.36,.064,.064,IRON,1.18)
        for j in range(17 if m.detail else 5):
            x=1.97+j*(3.3/(16 if m.detail else 4))
            w.box(x,deck+.1,.038,.044,.88,IRON,1.18)
        for x in (1.97,5.27):
            w.box(x,deck+.96,.068,1.11,.064,IRON,.64)
            if m.detail:
                m.beam(w.pt(x,deck-.7,.12),w.pt(x,deck,1.1),.045,IRON,4)
        if i:
            low=SILLS[i-1]-.45
            for out in (.43,.99):
                m.beam(w.pt(2.58,low,out),w.pt(4.67,deck,out),.084,IRON,4)
            if m.detail:
                for j in range(1,15):
                    w.box(2.58+2.09*j/15,low+(deck-low)*j/15,.185,.58,.042,IRON,.71)
    for x in (4.53,5.04):
        w.box(x,2.99,.052,.058,2.69,IRON,1.24)
    for j in range(9):
        w.box(4.78,3.07+.31*j,.51,.07,.041,IRON,1.24)


def build(m):
    m.prism(PLAN,0,20.9,brick("976552"),cap="bdbbb0")
    walls=list(m.walls(PLAN))
    front=walls[0]
    front.panel(3.635,3.9,7.27,17,brick("b3967d"),.012)
    walls[11].panel(3.6,10,7.18,10.89,brick("aaa199"),.012)
    facade(m,front)
    shops(m,front)
    escape(m,front)
    for index in (3,6,9):
        w=walls[index]
        for z in SILLS:
            for x in (BAYS if index==6 else (1.24,3.18,w.length-3.18,w.length-1.24)):
                w.panel(x,z,.92,1.84,room_window("465761",*w.pt(x,z)))
                if m.detail:
                    w.panel(x,z+.91,.94,.065,"b29f87",.07)
                    w.box(x,z-.1,1.06,.14,.1,"bb9c80",.035)
    # Two contrasting roof finishes, a curb light and a small access housing.
    m.prism(PLAN[3:11],20.9,20.94,"425b50")
    for w in walls:
        w.box(w.length/2,20.9,w.length,.135,.18,"978675",-.072)
    m.box(-1.68,-.63,20.94,2.14,2.48,.29,"d1cab9")
    m.box(-1.68,-.63,21.23,1.77,2.1,.2,glass("67767a"))
    m.box(.88,.44,20.94,2.52,3.14,1.98,brick("795346"))
    m.box(.88,.44,22.92,2.68,3.28,.15,"353939")
    m.box(1.43,-1.15,21,.94,.1,1.78,"b4b0a5")
    for x,y in ((-.2,-10),(-.2,-7.3),(1.19,9.92)):
        m.column(x,y,20.9,.14,.68,"676663",8)
        m.column(x,y,21.58,.23,.11,"c6c3bc",8)
