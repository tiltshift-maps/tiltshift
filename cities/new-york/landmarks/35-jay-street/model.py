"""29 Jay, at Plymouth. Local X runs along the five-bay elevation."""
from art import glass, metal, room_window

PLACE = dict(name="29 Jay Street", at=[-73.9862052, 40.70397806],
             group="building", angle=-2.70, replace=[[0, 0, 5, 5]],
             view=[-2, -4, 24, 18.65, 56, 39])

PLAN = [(-23.60,-18.80), (22.07,-18.80), (22.07,17.98),
        (6.85,17.98), (6.85,24.08), (-8.94,24.08),
        (-8.94,11.85), (-23.86,11.85)]
FRAME = metal("26333a")
STONE = "e5ded2"
DECK = 45.11
PITCH = 3.94


def opening(m, w, s, z, width, height, count, key):
    tint = ("365465", "425e69", "344e5d", "496373")[key % 4]
    w.panel(s, z, width, height, FRAME, .035)
    w.panel(s, z+.09, width-.18, height-.18,
            room_window(tint, *w.pt(s,z)), .075)
    if m.detail:
        for j in range(1,count):
            w.box(s+width*(j/count-.5), z, .105, .14, height, FRAME, .088)
        w.panel(s,z+height-.22,width,.12,FRAME,.112)


def folded(m, w, n, jay=False):
    # One diagonal fold per panel. Low and high corners shared across
    # spandrels and piers give the alternating triangular shadow pockets.
    pier = 1.73
    step = (w.length-pier)/n
    spans = []
    for j in range(n+1):
        spans.append((j*step, j*step+pier))
        if j<n:
            spans.append((j*step+pier,(j+1)*step))
    rows = [(0,4.58),(4.58,6.06)]
    for k in range(10):
        z = 6.06+k*PITCH
        rows.extend([(z,z+2.61),(z+2.61,min(z+PITCH,DECK))])

    def corner(i,j):
        s = spans[i][0] if i<len(spans) else w.length
        z = rows[j][0] if j<len(rows) else DECK
        depth = .165 if i%2 == j%2 else .59
        if j==0:
            depth = .22
        return w.pt(s,z,depth)

    for i,(a,b) in enumerate(spans):
        for j,(lo,hi) in enumerate(rows):
            A,B,C,D = corner(i,j),corner(i+1,j),corner(i+1,j+1),corner(i,j+1)
            if i%2 and not j%2:
                # Window returns reach the recessed black frame.
                if m.detail:
                    back = [w.pt(x,z,.035) for x,z in ((a,lo),(b,lo),(b,hi),(a,hi))]
                    front = [A,B,C,D]
                    for u in range(4):
                        m.quad(front[u-1],front[u],back[u],back[u-1],"a9a79f")
                mid = (a+b)/2
                if j:
                    opening(m,w,mid,lo,b-a,hi-lo,4,i+j//2)
                else:
                    base(m,w,mid,b-a,i//2,jay)
            else:
                m.tri(A,B,C,STONE)
                m.tri(A,C,D,"d6d1c9")
            if j==len(rows)-1:
                m.quad(D,C,w.pt(b,hi),w.pt(a,hi),"c4c0b8")
            if i==0 or i==len(spans)-1:
                x = a if not i else b
                p,q = (D,A) if not i else (B,C)
                m.quad(p,q,(*w.xy(x),q[2]),(*w.xy(x),p[2]),STONE)


def base(m,w,s,width,index,jay):
    w.panel(s,0,width,4.58,FRAME,.035)
    if not jay and index>=3:
        w.panel(s,.18,width-.24,3.55,metal("18242b"),.09)
        if m.detail:
            for k in range(23):
                w.panel(s+(k-11)*.28,.18,.055,3.55,FRAME,.14)
            for k in range(5):
                w.panel(s,3.86+k*.14,width-.25,.06,"566066",.11)
        return
    lobby = not jay and index==2
    for k in range(6):
        x = s+(k-2.5)*width/6
        door = k in (2,3) and (jay or lobby)
        z = .08 if door else .52
        w.panel(x,z,width/6-.09,3.18-z,glass("354b51"),.09)
        w.panel(x,3.27,width/6-.09,1.22,glass("284047"),.09)
        if m.detail:
            w.panel(x,1.66,width/6-.09,.065,"778085",.13)
            if door:
                w.box(x+(.38 if k==2 else -.38),.88,.055,.12,.6,"c8bdaa",.16)
    if jay or lobby:
        w.box(s,3.61,width*(.94 if lobby else .68),2.1,.52 if lobby else .13,
              FRAME if lobby else metal("79898c"),1.01)


def rooftop(m):
    # Stepped membrane edge and terrace.
    for w in m.walls(PLAN):
        w.box(w.length/2,DECK,w.length,.22,.65,"c7c4bc",-.13)
    m.box(-6,-2,DECK,5,11,.18,"b0a596")
    m.box(-6,-2,DECK+.18,4.25,10,.61,metal("849496"),top="63767c")
    m.box(8.7,-1,DECK,18.6,21,3.38,metal("bcc5c9"),top="e8e6de")
    m.box(4,-1,DECK+3.38,9.2,20.9,2.05,"d2d7d7",top="795c4b")
    for y in (-5.6,1):
        m.box(13.3,y,DECK+3.38,5.4,5.7,1.54,metal("819198"),top="43535d")
        if m.detail:
            for dy in (-1.35,1.35):
                m.column(13.3,y+dy,DECK+4.92,1.22,.18,FRAME,12)
    if m.detail:
        for y in (-11.5,9.5):
            for i in range(46):
                m.box(-.36+i*.4,y,DECK,.065,.17,3.36,"87969d")
        for i in range(8):
            m.box(-6,-6.2+i*1.2,DECK+.79,4.22,.065,.05,FRAME)
    # Low terrace guard and roof walk.
    m.box(-11.8,-8,DECK,5.7,12,.09,"a38b73")
    for x,y,length in [(-11.8,-14,5.7),(-11.8,-2,5.7)]:
        m.box(x,y,DECK+1.1,length,.09,.09,FRAME)
        for j in range(5):
            m.box(x+(j-2)*1.39,y,DECK,.08,.08,1.1,FRAME)


def build(m):
    m.prism(PLAN,0,DECK,"d1cfc7",cap="868786")
    walls = m.walls(PLAN)
    folded(m,walls[0],5)
    folded(m,walls[7],3,True)
    # Narrow lights mark the side core. Leave lower party walls blind.
    for side,lights in {
        1: [(5.6,8.4,4),(17,3.1,2),(30.9,8.1,4)],
        2: [(5.6,8.2,4),(12.6,3,2)],
        3: [(3,3.2,2)],
        4: [(4,6,3),(11.8,6,3)],
        5: [(5,6.8,3)],
        6: [(3,3.1,2),(10,7.2,4)]
    }.items():
        w = walls[side]
        for k in range(10):
            z = 6.06+k*PITCH
            for j,(s,width,count) in enumerate(lights):
                if side in (4,5,6) and z<22 or side==1 and z<(8 if j==1 else 27):
                    continue
                opening(m,w,s,z,width,2.61,count,k+side+j)
    rooftop(m)
