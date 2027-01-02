"""Broadway at Berry. Local x follows Broadway east."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="84 Broadway (Former Manufacturers Trust Company)",
             at=[-73.96578074, 40.71019279], angle=-8.53707,
             group="building", view=[2, 7, 13, 19.55, 58, -125],
             replace=[[0, 0, 3, 3]])

BUFF = brick("d5a679")
STONE = "e9dfcd"
TRIM = "fff2db"
SHADE = "bda994"
IRON = metal("31343a")
ROOF = "a49e95"
# Street path counterclockwise, including the survey's noncircular corner.
FRONT = [(9.826,-6.411),(9.833,16.115),(9.782,16.248),(9.605,16.706),
         (9.33,17.288),(9.01,17.853),(8.649,18.397),(8.25,18.914),
         (7.817,19.399),(7.355,19.846),(6.867,20.253),(-5.303,20.259)]
WEST = [(-5.068,19.365),(-5.039,14.124),(-5.035,2.306),
        (-5.081,-3.705),(-5.311,-3.705),(-5.312,-6.404)]
ANNEX = [(-18.347,-16.839),(9.813,-16.636),(9.763,-9.861),(.005,-9.932),
         (.007,-6.406),WEST[-1],(-5.313,-9.97),(-18.397,-10.065)]


def build(m):
    body = FRONT + WEST
    m.prism(ANNEX, 0, 6.6, STONE, ROOF)
    m.prism(body, 0, 6.6, STONE, False)
    m.prism(body, 6.6, 23.7, BUFF, ROOF)
    # Profiles sweep around the bend. Ends stop on the lot, beside Gretsch.
    def path(d):
        pts = []
        for i, (x,y) in enumerate(FRONT):
            a = 0 if i < 2 else pi/2 if i >= 10 else (i-1)*pi/18
            pts.append((x+d*cos(a), y+d*sin(a)))
        return pts

    def course(z,h,d,tint,inner=-.07):
        m.prism(path(d)+path(inner)[::-1],z,z+h,tint,bottom=True)

    course(5.81,.22,.18,SHADE)
    course(6.03,.55,.25,STONE)
    course(6.58,.15,.39,TRIM)
    course(18.66,.84,.2,STONE)
    course(19.50,.21,.36,TRIM)
    course(22.45,.34,.22,STONE)
    course(22.79,.51,.32,SHADE)
    course(23.30,.40,.74,STONE,-.01)
    if m.detail:
        course(23.52,.09,.81,TRIM,.69)
        course(18.98,.09,.25,TRIM,.12)
        course(22.85,.08,.41,TRIM,.22)

    # The central portal has a pair of polished pink shafts.
    def arcade(w,s,width,portal=False,extra=0):
        r = width/2
        spring = 3.52
        w.arch(s,.12,width,spring+r-.12,IRON,.05+extra,12 if m.detail else 6)
        w.arch(s,.23,width-.26,spring+r-.36,glass("41505a"),.095+extra,12 if m.detail else 6)
        w.panel(s,3.05,width,.16,IRON,.14+extra)
        w.panel(s,.18,.115,spring+r-.25,IRON,.145+extra)
        if m.detail:
            for side in (-1,1):
                w.panel(s+side*width*.315,.22,.08,2.82,IRON,.15+extra)
            w.panel(s,4.04,width-.44,.085,IRON,.16+extra)
            w.box(s,spring+r-.07,.35,.23,5.8-spring-r,TRIM,.09+extra)
            for j in range(12):
                def point(k,rad):
                    a = k*pi/12
                    return w.pt(s+rad*cos(a),spring+rad*sin(a),.125+extra)
                m.quad(point(j,r),point(j,r+.14),point(j+1,r+.14),point(j+1,r),SHADE)
        if portal:
            for dx in [-1.82,1.82]:
                xy = w.xy(s+dx,.35)
                m.column(*xy,0,.43,.55,SHADE)
                m.column(*xy,.55,.325,4.68,"a97464")
                m.column(*xy,5.23,.36,.25,TRIM,upper=.46)
                w.box(s+dx,5.48,.92,.85,.49,STONE,.35)
            w.box(s,5.97,4.62,1.03,.48,TRIM,.46)
            w.box(s,5.29,2.67,.28,.5,"865e52",.29)
            w.box(s,2.63,2.72,.42,.5,IRON,.26)

    def bay(w,s,spacing,slit=False,extra=0):
        offsets = [-spacing/2,spacing/2]
        widths = [.99,.99]
        if slit:
            offsets = [-1.15,0,1.15]
            widths = [.52,1.16,.52]
        span = offsets[-1]*2+widths[0]+.16
        for floor,(z,h) in enumerate([(6.85,2.98),(11.06,2.73),(15.20,2.82),(19.84,2.39)]):
            tint = room_window("536477",*w.pt(s,z))
            for dx,width in zip(offsets,widths):
                u = s+dx
                w.panel(u,z,width,h,IRON,.05+extra)
                w.panel(u,z+.1,width-.16,h-.2,tint,.095+extra)
                if m.detail:
                    w.panel(u,z+h*.51,width,.095,IRON,.14+extra)
                    if floor<3:
                        for j in range(3):
                            w.panel(u,z+.22+j*.20,width,.042,IRON,.17+extra)
                        for side in [-1,1]:
                            w.panel(u+side*(width/2-.09),z,.045,.7,IRON,.18+extra)
            if floor<3:
                if m.detail:
                    w.box(s,z+h,span,.22+extra,.31,STONE,.06+extra/2)
                    w.box(s,z-.145,span+.06,.32+extra,.145,TRIM,.09+extra/2)
                    if floor:
                        w.panel(s,z-.42,span-.18,.13,"b48060",.07+extra)
                else:
                    w.panel(s,z+h,span,.31,STONE,.08+extra)
                    w.panel(s,z-.145,span,.145,TRIM,.08+extra)

    east = m.wall(*FRONT[:2])
    north = m.wall(*FRONT[-2:])
    for w,centers,piers in [(east,[2.22,6.57,10.75,14.93,19.18],[.49,4.44,17.03,21.05]),
                            (north,[5.02,9.58],[3.13,7.30,11.58])]:
        for i,s in enumerate(centers):
            arcade(w,s,2.72)
            bay(w,s,1.36,w is east and 0<i<4)
        for s in piers:
            if not m.detail:
                w.panel(s,6.73,.8,11.91,"c99872",.09)
                w.panel(s,19.71,.8,2.73,"c99872",.09)
                continue
            w.box(s,6.73,.8,.17,11.91,BUFF,.03)
            w.box(s,19.71,.8,.17,2.73,BUFF,.03)
            if m.detail:
                for j in range(27):
                    z=6.89+j*.43
                    w.panel(s,z,.78,.044,"91654d",.145)
                for j in range(7):
                    w.panel(s,.54+j*.46,.8,.038,SHADE,.035)
    # Paired bays flank the portal, one on each tangent of the return.
    flank=m.wall((9.84,15.78),(9.72,16.88))
    corner=m.wall(FRONT[3],FRONT[9])
    # Back the tangent bays into the curved masonry between belt courses.
    for w,s,depth in [(flank,.31,.06),(corner,corner.length/2,.24)]:
        for lo,hi,tint in [(0,6.58,STONE),(6.58,18.66,BUFF),(19.5,22.51,BUFF)]:
            w.box(s,lo,2.73,.44+depth,hi-lo,tint,(depth-.44)/2)
    bay(flank,.31,1.26,extra=.06)
    arcade(flank,.31,2.25,extra=.06)
    bay(north,1.33,1.29)
    arcade(north,1.33,2.31)
    bay(corner,corner.length/2,1.38,extra=.24)
    arcade(corner,corner.length/2,2.52,True,.24)

    # Roof fence, projecting modillions and the tighter lower dentil course.
    rail = path(.12)
    for a,b in zip(rail,rail[1:]):
        w=m.wall(a,b)
        n=max(1,round(w.length/1.6))
        w.box(w.length/2,24.72,w.length+.04,.09,.09,IRON)
        for j in range(n):
            w.box(j*w.length/n,23.69,.085,.085,1.07,IRON)
        if m.detail:
            for j in range(n*6):
                if j%6:
                    w.panel(j*w.length/(n*6),23.7,.042,1.04,IRON)
            count=max(1,round(w.length/.59))
            for j in range(count):
                s=(j+.5)*w.length/count
                w.box(s,22.98,.24,.42,.32,STONE,.344)
                w.box(s,22.64,.13,.21,.21,TRIM,.16)
    w.box(w.length,23.69,.085,.085,1.07,IRON)

    rear=m.wall(WEST[-1],FRONT[0])
    for i in range(7):
        for z in [7.03,11.24,15.38,19.96]:
            s=1.31+2.07*i
            rear.panel(s,z,1.08,2.14,room_window("596772",*rear.pt(s,z)))
            if m.detail:
                rear.panel(s,z+1,.99,.09,IRON,.09)
                rear.box(s,z-.12,1.29,.24,.12,STONE,.05)
    wing=m.wall(ANNEX[1],ANNEX[2])
    for s in (1.65,5.02):
        arcade(wing,s,2.24)
    wing.box(3.39,5.92,6.73,.39,.42,TRIM,.08)
    for a,b in [(ANNEX[2],ANNEX[3]),(ANNEX[6],ANNEX[7])]:
        w=m.wall(a,b)
        for j in range(4):
            w.panel(w.length*(j+.5)/4,1.48,1.39,2.72,glass("485860"))
    # Surveyed upper service volumes. Bank of condensers along their south end.
    plant=brick("97735e")
    for y0,y1,top in [(1.99,8.44,31),(8.44,12.43,26.9)]:
        m.box(-2.44,(y0+y1)/2,23.7,5.08,y1-y0,top-23.7,plant,top="878b86")
        w=m.wall((.10,y0),(.10,y1))
        w.box(w.length/2,top-.24,w.length,.26,.18,STONE)
        w.panel(1.04,23.74,1.17,2.16,IRON)
        if m.detail:
            for j in range(7):
                w.panel(w.length-.99,top-1.8+j*.14,1.3,.08,IRON)
    for i in range(4):
        for j in range(5):
            x,y=-4.36+i*1.12,-5.49+j*1.41
            m.box(x,y,23.7,.94,1.12,.81,"989c99",top="c7c9c1")
            if m.detail:
                m.column(x,y,24.51,.354,.055,IRON,8)
