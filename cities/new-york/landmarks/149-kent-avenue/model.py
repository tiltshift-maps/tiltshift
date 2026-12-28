"""Fifth & Wythe. Local x runs down North Fifth from Kent to Wythe."""
from art import brick, metal, glass, room_window

PLACE = dict(name="Fifth & Wythe", at=[-73.96211162, 40.71896415],
             angle=-39.27452, group="building", view=[5, -4, 10, 18.59, 40, 2],
             replace=[[0, 0, 2, 2]],
             buildingCut=[
                 [(45.94, 17.70), (60.82, 17.70), (60.82, 18.91), (45.94, 18.91)]
             ])

# The rear slot stops short of the lobby. No deck across the lot behind it.
# Last edge of the Kent return meets the south face of 135 Kent.
outline = [(-60.866,-11.394), (60.976,-11.394), (60.824,18.917),
           (42.482,18.915), (42.479,5.917), (6.94,5.92), (6.946,-3.297),
           (-6.748,-3.296), (-6.748,5.914), (-42.394,5.921),
           (-42.399,18.885), (-60.875,18.970)]
iron = metal("39373a")
zinc = metal("515055")
trim = "28272b"
roof = "c9c6bc"
masonry = brick("a3624d")
sill = "dbbf9f"


def build(m):
    m.prism(outline, 0, 18.34, masonry, cap="ad9581")
    walls = list(m.walls(outline))

    def lights(w, x, h, width=2.08, height=1.84, depth=.105):
        shade = ("597587","78919e","465f72","637c8a")[int(7*x+5*h)%4]
        tint = room_window(shade, *w.pt(x,h))
        w.panel(x,h,width,height,tint,depth)
        if m.detail:
            w.panel(x,h-.09,width+.19,height+.18,trim,depth-.04)
            for off in (-.283,.283):
                w.panel(x+off*width,h,.063,height,trim,depth+.05)
            w.panel(x,h-.1,width+.22,.08,iron,depth+.06)

    def stacks(w, start, length, n, street):
        pitch = length/n
        for j in range(n):
            x = start+(j+.5)*pitch
            wid = min(2.13,pitch*.63)
            w.panel(x,4.48,wid+.23,13.53,zinc,.045)
            if m.detail:
                w.box(x,4.4,wid+.33,.24,.11,sill,.07)
                for side in (-1,1):
                    w.box(x+side*(wid/2+.19),4.46,.15,.17,13.66,masonry,.065)
            for floor in range(5):
                h = 4.94+floor*2.73
                lights(w,x,h,wid,1.67,.15)
                if m.detail and street:
                    w.panel(x,h-.32,wid+.19,.21,iron,.093)
                    w.panel(x,h-.3,wid,.035,"686260",.14)

    def shops(w, start, length, n, red=False):
        w.panel(start+length/2,0,length,3.91,iron,.06)
        step = length/n
        for j in range(n):
            x = start+step*(j+.5)
            w.panel(x,.29,step-.64,2.82,glass("405662"),.13)
            if m.detail:
                for k in (-1,0,1):
                    w.panel(x+k*(step-.64)/4,.28,.086,2.86,trim,.19)
                for k in range(4):
                    w.panel(x,3.24+.11*k,step-.64,.053,trim,.12)
                inset = .23 if w is walls[11] and j == 0 else .16
                w.box(x-step/2+inset,0,.41,.28,3.9,iron,.12)
            if j==n//2:
                w.box(x,2.95,step-.45,1.48,.32,"94343c" if red else trim,.71)
        w.box(start+length/2,3.82,length,.48,.19,trim,.15)

    front = walls[0]
    for start in (0,67.8):
        stacks(front,start,54.02,16,True)
    shops(front,0,21,4)
    shops(front,100.84,21,4,True)
    for idx in (1,11):
        w = walls[idx]
        stacks(w,0,w.length,9,True)
        shops(w,0,w.length,6,idx==1)
    for idx,n in [(3,4),(4,10),(8,10),(9,4)]:
        w = walls[idx]
        stacks(w,0,w.length,n,False)
    for idx in (5,7):
        w = walls[idx]
        for j in range(5):
            lights(w, w.length*.28, 4.94+j*2.73, .92, 1.67)
    for w in (walls[6],front):
        x = w.length/2
        w.panel(x,0,13.7,18.34,zinc,.07)
        w.panel(x,.05,13.45,5.23,glass("374956"),.14)
        for j in range(4):
            h=6.02+j*2.85
            w.panel(x,h-.56,13.58,.44,iron,.13)
            for off,width in [(-5,.97),(-2.86,1.98),(1.07,2.12),(4.84,1.94)]:
                lights(w,x+off,h,width,1.69,.21)
        if m.detail:
            for j in range(11):
                w.panel(x+(j-5)*1.32,0,.095,5.34,iron,.22)
            w.panel(x,2.79,13.55,.17,trim,.22)
    front.box(60.92,3.05,13.33,2.33,.66,metal("826e5f"),1.1)
    for s in (60.28,61.56):
        front.panel(s,.06,1.18,2.64,glass("536777"),.29)
        if m.detail:
            front.box(s,.91,.063,.11,.92,sill,.39)
    for j in range(10):
        x=22+(j+.5)*3.18
        if j > 1:
            lights(front,x,2.21,1.94,1.39)
        lights(front,121.84-x,2.21,1.94,1.39)
    front.panel(25,0,6.6,3.78,trim,.25)
    if m.detail:
        for j in range(14):
            front.panel(25,.15+j*.228,6.22,.18,zinc,.32)

    for i,w in enumerate(walls):
        if i in (2,10):
            continue
        w.box(w.length/2,18.28,w.length,.39,.24,iron,-.04)
        if m.detail:
            w.box(w.length/2,18.52,w.length,.29,.067,"85807b",-.03)

    # Top storey wraps around both ends, leaving deep street terraces.
    pent = [(-56.6,-5.8),(-32,-5.8),(-32,-11.29),(-6.7,-11.29),
            (-6.7,-9.6),(6.94,-9.6),(6.94,-11.29),(32,-11.29),
            (32,-5.8),(56.6,-5.8),(56.6,9.3),(60.75,9.3),
            (60.75,18.86),(42.56,18.86),(42.56,5.8),(7.06,5.8),
            (7.06,-3.42),(-6.87,-3.42),(-6.87,5.8),(-42.5,5.8),
            (-42.5,18.86),(-60.78,18.86),(-60.78,9.3),(-56.6,9.3)]
    m.prism(pent,18.34,21.34,iron,cap=roof)
    for i,w in enumerate(m.walls(pent)):
        if i in (12,20):
            continue
        n = int(w.length/3.39)
        for j in range(n):
            lights(w,(j+.5)*w.length/n,18.81,2.09,1.94)
        if m.detail:
            w.box(w.length/2,21.34,w.length,.16,.16,"908c85",-.1)
    for sign in (-1,1):
        for x,y,dx,dy in [(15,2.3,17,5.8),(49,10,5,9)]:
            m.box(sign*x,y,21.34,dx,dy,2.13,zinc,top="efede5",bottom=False)
            for j in range(3):
                m.box(sign*x+(j-1)*1.26,y,23.47,.98,1.63,.28,"928e87",top=iron)
        m.box(sign*19,-4.6,21.34,6,3.7,1.5,"86817c",top="e9e3d7",bottom=False)
        for j in range(4):
            x=sign*(34+j*4.2)
            m.box(x,-10.44,18.34,3.38,.83,.53,iron,top="687247")
            if m.detail:
                m.box(x,-8.05,18.34,3.48,3.9,.042,"cdb194")
                m.box(x,-9.6,18.38,2.27,.57,.45,"8c6352")
                m.box(x,3.67,21.34,1.27,1.51,.68,"aaa6a0",top="807f79")
                m.column(x,3.67,22.02,.46,.1,iron,8)
        if m.detail:
            for j in range(9):
                m.box(sign*(8+j*1.21),-7,21.34,.89,1.12,.59,"b8b4ab",top=zinc)
            for j in range(3):
                m.box(sign*58.55,-3+j*4,18.34,1.32,2.4,.7,iron,top="64794b")

    # Roof-deck shade between the two stepped street pavilions.
    m.box(.1,-6.55,21.34,12.8,5.58,.08,"b39b83",bottom=False)
    m.box(.1,-6.55,23.45,9.5,3.9,.18,"887668",top="aaa098")
    for x in (-4.36,.1,4.56):
        for y in (-8.3,-4.8):
            m.box(x,y,21.42,.14,.14,2.03,iron,bottom=False)
    if m.detail:
        for j in range(17):
            m.box(-4.38+.56*j,-6.55,23.63,.16,3.86,.08,"796956")
