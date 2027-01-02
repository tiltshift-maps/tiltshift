"""Charles Street at McCarthy Square."""
from art import brick, glass, metal, room_window

PLACE = dict(name="30–32 Charles Street", at=[-74.00172477, 40.73499387],
             group="building", replace=[[0, 0, 1, 1]],
             view=[0, 1, 10.7, 20.14, 49, 146])

# Counterclockwise from Waverly, around the south court and back.
PLAN = [(10.25,-4.41), (7.79,7.64), (-6.65,4.84), (-11.66,-8.77),
        (-4.39,-7.36), (-5.09,-3.78), (-4,-3.15), (2.76,-1.84),
        (3.28,-4.51), (2.42,-4.67), (2.65,-5.89)]
IRON = metal("34413e")
PATINA = metal("506158")
LIME = "dec49b"
SHADE = "967453"
SASH = "354342"


def escape(m, w, x):
    def rod(a, b, r=.032):
        m.wire(w.pt(*a), w.pt(*b), r, "2b3331")

    for i in range(5):
        z = 4.48 + i*3.17
        w.box(x, z, 4.72, 1.17, .115, IRON, .56)
        for side in (-1, 1):
            end = x + side*2.31
            rod((end,z+1.04,0), (end,z+1.04,1.11), .045)
            rod((end,z-.6,0), (end,z,1.08), .043)
            for d in (.15,.63,1.11):
                rod((end,z+.09,d), (end,z+1.04,d))
        for h in (.5,1.04):
            rod((x-2.31,z+h,1.11), (x+2.31,z+h,1.11), .04)
        count = 24 if m.detail else 8
        for j in range(1,count):
            s = x-2.31+4.62*j/count
            rod((s,z+.09,1.11), (s,z+1.04,1.11), .021)
        if i < 4:
            for d in (.33,.93):
                rod((x-1,z+.09,d), (x+1,z+3.2,d), .065)
                rod((x-1,z+.98,d), (x+1,z+4.1,d), .035)
                for j in (-1,0,1):
                    rod((x+j,z+1.65+1.55*j,d), (x+j,z+2.55+1.55*j,d))
            for j in range(1,12):
                rod((x-1+j/6,z+.1+j*.258,.33), (x-1+j/6,z+.1+j*.258,.93), .046)


def windows(m, w, bays, court=False):
    for i in range(5):
        z = 4.94 + i*3.17
        h = (2.08,2,1.95,1.93,1.8)[i]
        for j,(s,n) in enumerate(bays):
            width = 1.09 if n == 1 else 1.74
            paint = room_window(("556971","425964","60737a")[(i+j)%3], *w.pt(s,z))
            w.panel(s,z,width,h,SASH,.037)
            for k in range(n):
                a = s + (k-(n-1)/2)*width/n
                w.panel(a,z+.09,width/n-.125,h-.18,paint,.064)
            if m.detail:
                w.panel(s,z+h*.52,width,.061,SASH,.092)
                w.box(s,z-.095,width+.19,.205,.12,"bc9f79",.087)
                if (i*3+j)%13 == 3:
                    w.box(s-.13,z+.04,.58,.42,.32,"aaa99b",.2)
                    w.panel(s-.13,z+.09,.48,.21,"646b68",.425)
            if court or i == 4:
                continue
            w.panel(s,z+h,width+.22,.19,SHADE,.04)
            if m.detail:
                for side in (-1,1):
                    w.box(s+side*width*.43,z+h,.26,.16,.27,LIME,.065)
                m.quad(w.pt(s-.11,z+h-.07,.19),w.pt(s+.11,z+h-.07,.19),
                       w.pt(s+.21,z+h+.38,.19),w.pt(s-.21,z+h+.38,.19),LIME)
                w.box(s,z+h,.27,.19,.31,"c19970",.09)


def shop(m, w, start, end, color, door=False):
    x, width = (start+end)/2, end-start
    w.panel(x,.04,width,3.76,color,.04)
    n = 2 if door else max(2, round(width/1.34))
    for j in range(n):
        a = start+(j+.5)*width/n
        z = .23 if door or j == n-1 else .67
        w.panel(a,z,width/n-.14,2.94-z,glass("435557"),.078)
        w.panel(a,3.04,width/n-.14,.54,glass("798482"),.078)
        if m.detail:
            w.box(a,z-.1,width/n-.09,.21,.105,color,.09)
            w.panel(a,2.45,width/n-.12,.055,color,.105)
            if z < .5:
                w.box(a+.27,1,.045,.13,.46,"b29367",.12)
    if m.detail:
        for s in (start+.055,end-.055):
            w.box(s,0,.11,.22,3.75,color,.09)


def build(m):
    east, front, west = [m.wall(PLAN[i],PLAN[i+1]) for i in range(3)]
    # Diagonal glazed entry under the square corner at Waverly.
    a,b = east.xy(east.length-1.42),front.xy(1.47)
    m.prism([PLAN[0],a,b]+PLAN[2:],0,3.8,brick("866044"),cap=False)
    m.prism(PLAN,3.8,20.18,brick("c29c70"),cap="89847c",bottom=True)
    m.column(*front.xy(.18,-.17),0,.135,3.81,PATINA,8)
    shop(m,m.wall(a,b),0,2.02,"57685d",True)
    shop(m,east,0,5.08,"454e49")
    shop(m,east,5.1,east.length-1.42,"637568")
    shop(m,front,1.47,5.77,"69786b")
    shop(m,front,8.91,front.length,"dedac9")
    shop(m,west,0,6.2,"dfddcc")
    shop(m,west,6.22,west.length,"4c564b")
    x = front.length/2
    front.panel(x,0,3.12,3.8,"795c46")
    front.panel(x,.28,2.2,3.04,"302f29",.065)
    for sign in (-1,1):
        front.box(x+sign*1.22,.18,.4,.41,3.45,"ae8662",.17)
        front.box(x+sign*1.22,3.27,.55,.5,.23,LIME,.21)
        front.panel(x+sign*.43,.69,.71,1.98,glass("394545"),.09)
    front.box(x,3.51,3.12,.51,.25,"c4a37f",.2)
    for i in range(3):
        front.box(x,0,2.78,.28,.115*(i+1),"9d8975",.75-i*.28)

    windows(m,front,[(1.56,1),(4.5,2),(7.35,1),(10.2,2),(13.14,1)])
    windows(m,west,[(1.9,1),(4.45,1),(6.6,1),(8.52,1),(10.61,1),(12.98,1)])
    windows(m,east,[(1.4,1),(3.83,1),(6,1),(8.27,1),(10.72,1)])
    windows(m,m.wall(PLAN[6],PLAN[7]),[(1,1),(5.57,1)],True)
    escape(m,west,3.36)
    escape(m,east,8.85)

    # Continuous folded metal profiles with mitred returns at the two corners.
    def band(z,h,d,tint):
        def line(out):
            pts = [east.xy(0,out)]
            for u,v in ((east,front),(front,west)):
                k = out/(1+u.cs*v.cs+u.sn*v.sn)
                pts.append((u.b[0]+k*(u.sn+v.sn),u.b[1]-k*(u.cs+v.cs)))
            return pts+[west.xy(west.length,out)]
        m.prism(line(d)+line(-.025)[::-1],z,z+h,tint,bottom=True)

    band(3.76,.39,.22,IRON)
    band(4.15,.14,.37,PATINA)
    band(17.01,.16,.16,"d0b692")
    band(19.75,.49,.21,PATINA)
    band(20.24,.68,.35,IRON)
    band(20.92,.31,.66,PATINA)
    band(21.23,.17,.78,IRON)
    for wall in (east,front,west):
        if m.detail:
            for j in range(14):
                wall.box((j+.5)*wall.length/14,20.05,.23,.53,.86,PATINA,.35)
            for j in range(24):
                s = .27 if j%2 else .19
                wall.panel(s,4.32+j*.52,s*2,.47,"cfae85",.029)

    # Inboard coping follows the court. Raised stair roof with a dark rooflight.
    for wall in m.walls(PLAN):
        wall.box(wall.length/2,20.15,wall.length,.18,1.45,"9c8268",-.095,top="c4b39c")
    head = [(-2.21,-2.8),(.36,-2.3),(-.33,1.2),(-2.89,.7)]
    m.prism(head,20.14,24.26,brick("927056"),cap="c4b9a7")
    m.box(-1.26,-.8,24.24,1.41,2.05,.06,glass("494d4c"),.192)
    m.box(-6.46,-1.85,20.16,2.52,2.85,.32,"d3ccc0",-.34)
    for i in range(3):
        m.box(4+i*1.04,5+i*.2,20.15,.65,.84,.71,"ada89b",.192)
        if m.detail:
            m.column(4+i*1.04,5+i*.2,20.86,.26,.08,IRON,8)
