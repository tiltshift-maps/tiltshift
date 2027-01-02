"""Former Le Comte factory. Local +Y faces John Street."""
from art import brick, metal, glass, room_window

PLACE = dict(name="25 Jay Street", group="building", at=[-73.98623834,40.70423779],
             angle=-2.695, replace=[[0,0,3,3]], view=[-2,1,10,19.05,46,157])

PLAN = [(-19.714,-16.83),(-4.785,-16.83),(-4.785,-4.60),(26.224,-4.60),
        (26.224,10.314),(-19.30,10.314),(-19.30,9.89),(-19.714,9.89)]
IRON = metal("373537")
STONE = "bcac91"
MILK = brick("eee7d9")


def opening(w, s, z, width, h, arch, paint, depth, fine):
    rise = min(.52,width*.14) if arch else 0
    w.panel(s,z,width,h-rise,paint,depth)
    if rise:
        n = 6 if fine else 2
        def pt(t):
            return w.pt(s+t*width/2,z+h-rise*t*t,depth)
        for i in range(1,n):
            w.model.tri(pt(-1),pt(2*i/n-1),pt(2*(i+1)/n-1),paint)


def window(w, s, z, width, height, arch, count, fill=False):
    fine = w.model.detail
    tint = brick("dacfbf") if fill else room_window("435360",*w.pt(s,z))
    if fine:
        opening(w,s,z-.06,width+.22,height+.22,arch,STONE,.045,True)
        opening(w,s,z,width+.10,height+.07,arch,IRON,.09,True)
        w.box(s,z-.14,width+.31,.36,.14,STONE,.10)
    opening(w,s,z+.04,width,height-.04,arch,tint,.135 if fine else .055,fine)
    if fill:
        return
    for i in range(1,count):
        w.panel(s+width*(i/count-.5),z+.03,.105,height-(.14 if arch else .04),IRON,.18)
    if fine:
        for f in (.36,.72):
            w.panel(s,z+height*f,width,.085,IRON,.21)


def escape(w, s, span, stairs=False):
    m = w.model
    def rod(x,z,y,b,t,d,r=.032):
        m.wire(w.pt(s+x,z,y),w.pt(s+b,t,d),r,"302e30")
    a = span/2
    for j in range(4):
        z = 5.5+j*4
        w.box(s,z-.16,span,1.19,.16,IRON,.57)
        for side in (-a,a):
            rod(side,z+.91,0,side,z+.91,1.13)
            if m.detail:
                rod(side*.84,z-.96,0,side*.84,z-.14,1,.046)
        rod(-a,z+.91,1.13,a,z+.91,1.13,.045)
        n = int(span/(.23 if m.detail else 1))
        for k in range(n+1):
            x = -a+span*k/n
            rod(x,z,1.13,x,z+.91,1.13,.021)
        if j == 3 and not stairs:
            break
        start,end = (a-.25,-.68) if stairs else (.36,.89)
        rise = 4 if j<3 else 4.55
        if stairs:
            for y in (.31,1.08):
                rod(start,z-.04,y,end,z+rise,y,.105)
                rod(start,z+.9,y,end,z+rise+.9,y,.04)
                for k in range(6):
                    x,t = start+(end-start)*k/5,z+rise*k/5
                    rod(x,t,y,x,t+.9,y)
            if m.detail:
                for k in range(1,17):
                    w.box(s+start+(end-start)*k/17,z+rise*k/17-.045,.25,.83,.07,IRON,.69)
            if j==3:
                w.box(s+end,22,1.12,1.2,.12,IRON,.55)
        else:
            for x in (start,end):
                rod(x,z,1.13,x,z+4,1.13,.055)
            for k in range(1,12):
                rod(start,z+k/3,1.13,end,z+k/3,1.13,.029)


def street(w, jay):
    m = w.model
    L = w.length
    w.box(L/2,5.03,L,.43,.32,STONE,.09)
    w.box(L/2,21.19,L,.26,.69,STONE,.045)
    if m.detail:
        w.box(L/2,.34,L,.28,.15,STONE,.07)
        w.box(L/2,5.33,L,.5,.10,"95826b",.12)
        w.box(L/2,21.85,L,.38,.14,"d4c4a9",.09)
    widths = [2.31,2.31]+[4.92]*4+[2.31] if jay else [2.4]*2+[5.13]*7+[2.4]*2
    x = (L-sum(widths))/2
    for i,pitch in enumerate(widths):
        s = x+pitch/2
        wide = pitch>3
        if m.detail and i and (wide or widths[i-1]>3):
            w.box(x,5.41,.53,.29,15.79,MILK,.065)
        x += pitch
        for j in range(4):
            blind = jay and i==3
            window(w,s,5.93+4*j,pitch-1.21,2.71,j%2==1,3 if wide else 1,blind)
            if jay and i==2:
                w.panel(s+.63,5.97+4*j,1.23,2.56,IRON,.25)
            if m.detail and wide and (i*7+j*3)%11==2 and not blind:
                w.box(s+.98,5.97+4*j,.76,.63,.45,"928e83",.29)
                w.panel(s+.98,6.04+4*j,.61,.26,IRON,.63)
        if jay and i in (2,3,4,5):
            closed = i in (3,4)
            window(w,s,.57,4.03,3.93,True,4,closed)
            if i in (2,4):
                b = s if i==2 else s+1.18
                w.box(b,0,2.31 if i==2 else 1.16,.42,2.75,IRON,.14)
                for offset in ((-.49,.49) if i==2 else (0,)):
                    w.panel(b+offset,.48,.83,2.06,glass("354451"),.39)
                if i==2:
                    for k in range(3):
                        w.box(b,k*.14,2.78-k*.08,1.19-k*.28,.14,"a59787",.49-k*.14)
        else:
            window(w,s,1.04,pitch-1.13,3.39,True,3 if wide else 1)
    if jay:
        escape(w,9.58,8.7,True)
        escape(w,23.35,4.38)
    else:
        escape(w,12.51,5.9)
        escape(w,33.01,5.9)


def build(m):
    m.prism(PLAN,0,21.88,MILK,"77746e")
    street(m.wall(PLAN[7],PLAN[0]),True)
    street(m.wall(PLAN[4],PLAN[5]),False)
    rear = m.wall(PLAN[2],PLAN[3])
    for i in range(5):
        for j in range(4):
            window(rear,17.3+i*2.77,5.93+4*j,1.68,2.59,j%2==1,1)
    # Inside parapet, weathered service walk and two banks of condensers.
    for w in m.walls(PLAN):
        if w.length>1:
            w.box(w.length/2,21.85,w.length-.15,.24,.36,"cdc2b1",-.15)
    m.box(-1,.23,21.87,21,6.45,.12,"a59e91")
    m.box(-14,-3,21.86,5.5,8.4,2.54,brick("af9985"),top="76726f")
    m.box(-16,7.31,21.86,5.25,4.24,1.6,"afa899",top="998e81")
    for x,y,n in [(-7,2.28,8),(-18.22,-6,4)]:
        for i in range(n):
            a,b = (x+3*i,y) if n==8 else (x,y-2.19*i)
            m.box(a,b,21.87,1.81,1.42,.94,"aba99d",top="c1bfb5")
            if m.detail:
                for dx in (-.42,.42):
                    m.column(a+dx,b,22.79,.33,.09,IRON,8)
                for k in range(3):
                    m.wall((a-.9,b-.71),(a+.9,b-.71)).panel(.9,22.15+.14*k,1.54,.065,IRON)
    if m.detail:
        m.box(-14,-3,24.36,5.72,8.63,.14,"c6bbab")
    else:
        m.box(-14,-3,24.36,5.5,8.4,.14,"c6bbab")
