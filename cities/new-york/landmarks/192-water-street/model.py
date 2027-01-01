"""Water Street tea warehouse and rooftop loft."""
from art import brick, metal, glass, room_window

PLACE = dict(name="192 Water Street", at=[-73.98606105, 40.70291136],
             angle=-2.69, group="building", view=[0, 5, 12, 19.85, 38, -156],
             detail=58, replace=[[0, 0, 3, 3]],
             buildingCut=[[(-8.729,-13.66),(-8.48,-13.66),
                           (-8.48,12.8),(-8.727,12.8)]])

X, Y = 8.729, 13.669
clay = brick("ad5741")
rust = brick("93432f")
iron = metal("28292d")
zinc = metal("494950")
stone = "decdb6"


def loft(m, wall, s, z, front, index):
    # Recess both halves of the sash into a continuous shadow lining.
    pane = room_window(("516371", "475663", "596875")[index % 3], *wall.pt(s,z+1.24))
    wall.panel(s,z,1.26,2.53,"352628",.026)
    wall.panel(s,z+.08,1.09,2.37,pane,.055)
    if not m.detail:
        wall.panel(s,z-.09,1.37,.13,stone)
        return
    wall.box(s,z-.11,1.4,.32,.14,stone,.09)
    wall.panel(s,z+.06,.041,2.42,iron,.09)
    for h in (.65,1.24,1.85):
        wall.panel(s,z+h,1.12,.078 if h==1.24 else .037,iron,.091)
    if not front:
        return
    for side in (-1,1):
        wall.box(s+.63*side,z,.085,.18,2.48,rust,.082)
    # Segmental header with projecting brick teeth.
    def vertex(t, height, depth):
        return wall.pt(s+.71*t,z+2.48+.108*(1-t*t)+height,depth)
    for j in range(8):
        a,b = j/4-1,(j+1)/4-1
        m.quad(vertex(a,0,.15),vertex(b,0,.15),vertex(b,.22,.15),
               vertex(a,.22,.15),rust if j%2 else "b55d41")
        m.quad(vertex(a,0,.02),vertex(b,0,.02),vertex(b,0,.15),vertex(a,0,.15),"60352b")
        wall.box(s+.71*(a+.125),z+2.64+.108*(1-(a+.125)**2),
                 .095,.12,.105,"ca7959",.145)


def build(m):
    front = m.wall((X,Y),(-X,Y))
    rear = m.wall((-X,-Y),(X,-Y))
    # Ground level wraps back into the entrance on the west of the black screen.
    m.prism([(-X,-Y),(X,-Y),(X,Y),(-3.48,Y),(-3.48,Y-1.75),
             (-5.47,Y-1.75),(-5.47,Y),(-X,Y)],0,3.75,clay,cap=False)
    m.box(0,0,3.75,2*X,2*Y,14.43,clay,top="968579")
    front.panel(X-1,0,8.96,3.75,iron)
    front.panel(X-4.53,.12,1.6,3.47,glass("53616a"),.075)
    front.panel(X-4.5,.12,.09,3.47,iron,.11)
    front.panel(X+4.475,0,1.99,3.75,iron,-1.7)
    front.panel(X+4.475,.1,1.55,2.95,glass("465866"),-1.65)
    for s in (X-7.39,X+7.39):
        front.panel(s,0,1.16,3.55,iron)
        front.panel(s,.12,.96,3.34,glass("61737a"),.086)
        front.panel(s,2.7,1,.09,iron,.12)
        front.box(s,3.55,1.49,.19,.26,stone)
    if m.detail:
        front.box(X,3.7,11.04,.26,.105,iron)
        front.box(X+4.48,3.55,1.9,1.7,.15,zinc,-.87)
        front.box(X+3.57,0,.15,1.75,3.6,iron,-.87)
        front.box(X+4.48,3.49,.08,1.25,.06,stone,-.88)
        for i in range(11):
            front.panel(X-3.25+.61*i,0,.025,3.65,zinc,.09)
    for i in range(7):
        s = X+(i-3)*2.405
        for k in range(3):
            loft(m,front,s,5+3.95*k,True,i+2*k)
        for k in range(4):
            loft(m,rear,s,.87+3.96*k,False,i+k)
    # Recessed frieze panels between corbels and a narrow pale coping.
    front.box(X,16.66,2*X,.2,.14,rust)
    front.box(X,17.84,2*X,.3,.34,clay)
    if m.detail:
        for j in range(8):
            s = (j+.5)*X/4
            front.panel(s,17.03,1.58,.54,rust)
            front.panel(s,17.09,1.44,.42,clay,.082)
            for d in (-.88,.88):
                front.box(s+d,17.02,.16,.19,.67,"c16b50",.06)
    for side in (-1,1):
        m.box(0,side*(Y-.07),18.18,2*X,.32,.14 if side<0 else .22,stone)
        m.box(side*(X-.11),0,18.18,.22,26.86,.19,rust)
        m.box(0,side*(Y-.26),19.24,17,.06,.055,iron)
        for i in range(-4,5):
            m.box(i*2.11,side*(Y-.26),18.31,.045,.045,.97,iron)
    # Setback zinc storey, with a glazed opening onto each terrace.
    m.box(0,.71,18.18,2*X,16.66,4.18,zinc,top="d6cfc2",bottom=False)
    for sign in (-1,1):
        w = m.wall((sign*X,.71+sign*8.33),(-sign*X,.71+sign*8.33))
        w.panel(X+.26,18.24,14.65,2.91,iron)
        for i in range(9):
            s=X+.26+(i-4)*1.6
            w.panel(s,18.33,1.53,2.67,room_window("74868e",*w.pt(s,19.2)),.08)
        if m.detail:
            for j in range(-26,27):
                w.panel(X+.325*j,21.18,.026,1.15,"686771",.045)
        m.box(0,.71+sign*8.25,22.36,2*X,.16,.14,zinc)
        m.box(sign*(X-.08),.71,22.36,.16,16.32,.14,zinc)
    m.box(-1.1,.86,22.36,4.63,8.73,2.79,"b9aea2",bottom=False)
    m.box(-1.1,.86,25.15,4.78,8.88,.15,zinc,top="dfd8c9")
    m.box(3.2,1.4,22.36,3.3,7.4,.24,iron)
    for i in range(6):
        for x in (2.32,4.05):
            y=-1.5+i*1.16
            m.box(x,y,22.6,1.27,.91,.91,"b2aea2",bottom=False)
            if m.detail:
                m.column(x,y,23.51,.34,.05,iron,8)
    m.box(-8,0,22.36,.97,2.55,.32,zinc,top=glass("697984"))
    m.box(4,-10.75,18.18,7.55,4.48,.23,"786559")
    m.box(-4.8,-10.75,18.18,6.95,4.5,.14,"5c704e")
    if m.detail:
        for x in (1,7):
            m.box(x,-10.7,18.41,.55,3,.48,"b4a494")
        m.column(-2.85,-10.2,18.32,.91,.42,stone,12)
