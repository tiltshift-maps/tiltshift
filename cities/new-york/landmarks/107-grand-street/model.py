"""Grand and Mercer, with the local positive x axis following Grand."""
from art import brick, metal, room_window, glass

PLACE = dict(name="107 Grand Street", group="building",
             at=[-74.00138093, 40.72099963], angle=-32.925774,
             replace=[[0, 0, 2, 2]], view=[-3, 3, 16, 19.32, 53, 166], frame=405)

PLAN = [(13.596,13.528), (-13.055,13.528), (-13.047,-15.58),
        (-6.022,-15.58), (-6.023,-12.714), (13.603,-12.713)]
CREAM = "eedabc"
IRON = metal("763934")
SASH = "382e30"
LEVELS = [5.9, 10.6, 15.3, 19.65, 24.35, 28.65]


def street(m, w, mercer):
    length = w.length
    mid = length/2
    span = length - (2.35 if mercer else 0)
    counts = [2,4,4,2] if mercer else [4,4,3]
    pitch = (span-.8-.86*len(counts))/sum(counts)
    w.box(mid, 0, length, .20, 5.24, IRON)
    # Iron shopfront, transoms and paneled posts
    n = 14 if mercer else 12
    step = (length-.54)/n
    for i in range(n):
        s = .27+step*(i+.5)
        door = i in ((5,12,13) if mercer else (2,9))
        z = .14 if door else .76
        width = step-.39
        assert width > .3
        w.panel(s,z,width,3.58-z,room_window("536369", *w.pt(s,z)),.13)
        w.panel(s,3.79,width,.89,glass("827e73"),.14)
        if door:
            w.box(s,.04,.12,.22,3.54,IRON,.15)
            w.panel(s,2.9,width,.16,IRON,.19)
        if m.detail:
            w.box(s,4.68,step-.18,.27,.14,"99544a",.15)
            w.box(s,z-.12,width+.1,.26,.12,"9c594b",.14)
    for i in range(n+1):
        s = .27+step*i
        w.box(s,.01,.28,.29,4.99,IRON,.12)
        if m.detail:
            for z,h in [(.13,.69),(3.57,.19),(4.58,.37)]:
                w.box(s,z,.39,.36,h,"8c443d",.14)
    # Stone courses, two friezes and the projecting bracketed crown
    for z,h,d,c in [(5.24,.51,.49,CREAM),(10.28,.32,.21,CREAM),
                    (14.38,.8,.36,CREAM),(19.24,.29,.2,CREAM),
                    (23.25,.9,.32,"a86249"),(24.15,.2,.43,CREAM),
                    (28.31,.31,.27,CREAM),(32.12,1.34,.44,IRON),
                    (33.46,.78,1.05,IRON)]:
        finish = "eadfcf" if z==33.46 else None
        w.box(mid,z,length,d+.04,h,c,d/2-.02,top=finish)
        if mercer:
            x,y=PLAN[1]
            m.box(x-d/2,y+d/2,z,d,d,h,c,top=finish)
    if m.detail:
        for z in [5.36,14.97,23.21,32.26,33.85]:
            w.box(mid,z,length,.15,.1,"c99b72" if z<30 else "9b5440",
                  (.51 if z<6 else .37) if z<30 else (1.06 if z>33 else .48))
        for i in range(32):
            s = (i+.5)*length/32
            w.box(s,32.31,.23,.61,1.15,IRON,.69)
            w.box(s,33.16,.32,.76,.26,"904434",.62)
            w.panel(s,14.51,.39,.34,"a36550",.385)
            w.box(s,23.38,.26,.21,.68,"864632",.36)
    for j,z in enumerate(LEVELS):
        h = [3.5,3.16,3.18,3,3.11,3.22][j]
        for dz in ([1.18,1.52] if j in (0,1,3) else [1.31]):
            w.panel(mid,z+dz,length,.18 if j in (0,1,3) else .32,CREAM,.027)
        start = .4
        for count in counts:
            width = count*pitch
            center = start+.43+width/2
            if j!=5:
                w.box(center,z+h,width+.25,.34,.32,CREAM,.12)
                if m.detail:
                    w.box(center,z+h+.32,width+.46,.44,.13,"d1b392",.17)
            for i in range(count):
                s = start+.43+pitch*(i+.5)
                b = pitch-.48
                assert b>.18 and h>.16
                w.panel(s,z,b,h,SASH,.067)
                w.panel(s,z+.08,b-.16,h-.16,room_window("526370",*w.pt(s,z)),.104)
                if m.detail:
                    w.panel(s,z+h*.52,b,.095,SASH,.146)
                    w.panel(s,z+.08,.061,h-.16,SASH,.17)
                    for edge in [-1,1]:
                        w.box(s+edge*b/2,z,.10,.20,h,"673d35",.07)
                    w.box(s,z-.11,b+.16,.28,.11,CREAM,.10)
                    if i:
                        t=s-pitch/2
                        w.box(t,z,.31,.3,h,brick("a05442"),.07)
                        for dz in ([1.18,1.52] if j in (0,1,3) else [1.31]):
                            w.panel(t,z+dz,.32,.18 if j in (0,1,3) else .32,CREAM,.24)
            start += width+.86
        if mercer:
            w.panel(length-.93,z,.64,h-.1,glass("43383a"),.075)


def escape(m,w):
    x=13.6
    dark=metal("613733")
    for j,z in enumerate(LEVELS):
        w.box(x,z-.29,4.85,1.53,.14,dark,.75)
        for out in (1.5,.05):
            w.box(x,z+.81,4.86,.07,.075,dark,out)
        for side in (-2.38,2.38):
            w.box(x+side,z+.79,.075,1.48,.07,dark,.78)
            m.wire(w.pt(x+side,z-.24,1.46),w.pt(x+side,z-1.15),.049,dark)
            for out in (.05,.78,1.5):
                w.box(x+side,z-.17,.065,.065,1.03,dark,out)
        for i in range(1,24 if m.detail else 8):
            s=x-2.38+4.76*i/(24 if m.detail else 8)
            w.box(s,z-.16,.052,.052,1,dark,1.5)
        low = LEVELS[j-1]-.2 if j else 3
        for side in (-.29,.29):
            m.wire(w.pt(x-.95+side,low,1.28),w.pt(x+.95+side,z-.19,1.28),.061,dark)
        if m.detail:
            for i in range(13):
                w.box(x-.95+1.9*i/13,low+(z-.19-low)*i/13,.69,.25,.07,dark,1.28)


def roof(m):
    for a,b in zip(PLAN[2:],PLAN[3:]+PLAN[:1]):
        w=m.wall(a,b)
        w.box(w.length/2,33.7,w.length,.29,.54,brick("a25544"),-.145,top="cfb9a5")
    m.box(-12.53,1.27,33.7,1.01,20.75,.17,"e6dbc6")
    m.box(-.85,12.96,33.7,24.35,1.1,.19,"e6dbc6")
    for x,y,dx,dy,h in [(-10.69,-13.35,4.58,4.2,36.5),(11.95,11,3.18,4.9,37.1)]:
        m.box(x,y,33.7,dx,dy,h-33.7,brick("875044"),top="cec6b3")
    m.prism([(1.18,-9.02),(6,-9.02),(6,1.46),(3,1.46),(3,2.48),(1.18,2.48)],
            33.7,36.9,"a69884",cap="ebdfc9")
    m.box(3.7,6.3,33.7,6.4,7.2,.54,"dfd5be")
    for x,y,z,r,h in [(3.63,-5,36.9,2.02,3.82),(4.8,5.1,34.24,1.29,2.95)]:
        n=16 if m.detail else 10
        m.box(x,y,z,2*r,2*r,.56,"65564a")
        m.column(x,y,z+.56,r,h,"ac7951",n,cap=False)
        if m.detail:
            for f in (.1,.34,.69,.93):
                m.column(x,y,z+.56+h*f,r+.05,.09,"604c3b",n)
        m.column(x,y,z+.56+h,r+.11,.85,"776357",n,upper=.12)
    for x,y,z in [(8,-6,33.7),(8,-3.6,33.7),(2,8,34.24),(5,8,34.24),(8.8,1,33.7)]:
        m.box(x,y,z,1.7,2.1,1.38,"a39e90",top="ded9c9")
        m.column(x,y,z+1.38,.58,.12,"645f55",10)
        if m.detail:
            for i in range(5):
                m.box(x,y-.42+i*.21,z+1.5,.85,.05,.04,"b4ae9d")


def build(m):
    m.prism(PLAN,0,33.7,brick("a25544"),cap="aaa199")
    grand,mercer = m.wall(*PLAN[:2]),m.wall(*PLAN[1:3])
    street(m,grand,False)
    street(m,mercer,True)
    escape(m,mercer)
    rear=m.wall(*PLAN[4:6])
    for z in LEVELS:
        for i in range(8):
            s=1.4+i*2.4
            rear.panel(s,z,1.47,2.76,room_window("485664",*rear.pt(s,z)),.06)
            if m.detail:
                rear.box(s,z-.15,1.73,.22,.15,"bb9882",.09)
                rear.panel(s,z+1.35,1.47,.1,SASH,.12)
    roof(m)
