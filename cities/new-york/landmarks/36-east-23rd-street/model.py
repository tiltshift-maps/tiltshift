"""East 23rd Street loft with a bowed show window and shell frieze."""
from math import sin, cos, pi
from art import brick, metal, glass, room_window, ashlar, brass

W, E, S, N = -3.708, 4.009, -13.775, 13.463
C = .15
plan = [(W,S),(E,S),(E,-4.503),(.751,-4.503),(.751,-.409),
        (E,-.409),(E,N),(W,N)]
PLACE = dict(name="36 East 23rd Street", at=[-73.98751882,40.74038419],
             group="building", angle=-28.93, frame=320, view=[0,7,22,19.76,32,232],
             replace=[[0,0,2,2]])

ivory = "eee4cc"
stone = ashlar("dbd3bf")
shadow = "978b7a"
iron = metal("493c39")
gold = brass("bb8948")
zinc = metal("626866")


def build(m):
    fine = m.detail
    m.prism(plan,0,35.5,brick("997766"),cap="696865")
    f = m.wall((E,N),(W,N))
    mid = f.length/2

    def ledge(z,w,d,h,color):
        f.box(mid,z,w,d,h,color,d/2)

    def pane(wall,x,z,width,height,shade,offset=.085):
        tint = room_window(shade,*wall.pt(x,z))
        wall.panel(x,z,width,height,tint,offset)
        if fine:
            wall.panel(x,z+height*.57,width,.084,iron,offset+.04)
        return tint

    # Recessed shopfront, single office door and narrow canopy at street left.
    f.panel(mid,0,7.7,8.55,iron,.03)
    for x,w in [(1.39,1.54),(3.27,1.78),(5.27,1.94),(6.8,.89)]:
        pane(f,x,.22,w,2.85,"446070")
        if fine:
            f.panel(x,2.6,w,.12,iron,.17)
            f.panel(x,.24,w,.16,zinc,.18)
    for side in (.34,f.length-.34):
        f.box(side,0,.57,.25,8.26,metal("624b42"),.145)
        if fine:
            f.box(side,0,.66,.35,.63,shadow,.18)
            f.box(side,7.73,.68,.36,.41,gold,.19)
            for dx in (-.14,.14):
                f.panel(side+dx,.72,.048,6.88,iron,.3)
    ledge(3.25,6.38,.23,.79,metal("644e45"))
    f.box(1.72,2.96,2.44,1.26,.3,metal("283443"),.64)
    ledge(4.09,6.44,.55,.26,shadow)
    bow = [(mid-3.12,.11),(mid-1.64,.51),(mid+1.64,.51),(mid+3.12,.11)]
    for (a,d),(b,e) in zip(bow,bow[1:]):
        wall = m.wall(f.xy(a,d),f.xy(b,e))
        wall.panel(wall.length/2,4.35,wall.length,3.27,iron,0)
        count = 2 if b-a>2 else 1
        for j in range(count):
            pane(wall,(j+.5)*wall.length/count,4.53,wall.length/count-.14,2.87,"68818a",.04)
    ledge(7.62,6.47,.55,.21,iron)
    ledge(8.17,7.69,.42,.28,iron)
    ledge(8.45,7.68,.48,.1,shadow)

    # Continuous pale face with six loft rows in a single tall recess.
    f.panel(mid,8.55,7.71,26.95,brick("dfd9c9"),.025)
    for i in range(6):
        z = 8.66+3.265*i
        f.panel(mid,z,5.28,2.36,iron,.079)
        for j in range(4):
            x = mid+(j-1.5)*1.31
            tint = pane(f,x,z+.11,1.15,2.12,
                        ("536671","6a818b","465966")[(j+i*i)%3],.118)
            if i==5:
                def rise(t):
                    return .41*(1-((t-mid)/2.65)**2)
                for width,off,paint,base in [(1.31,.079,iron,2.36),(1.15,.118,tint,2.23)]:
                    l,r = x-width/2,x+width/2
                    m.quad(f.pt(l,z+base,off),f.pt(r,z+base,off),
                           f.pt(r,z+base+rise(r),off),f.pt(l,z+base+rise(l),off),paint)
            if fine:
                f.panel(x,z+1.94,1.15,.063,iron,.19)
                if (i,j) in ((1,1),(2,2),(3,1)):
                    f.box(x,z+1.76,.67,.48,.41,"928e82",.25)
                    f.panel(x,z+1.81,.54,.29,zinc,.52)
        ledge(z-.095,5.41,.235,.095,shadow)
        if fine and i<5:
            ledge(z+2.37,5.33,.17,.108,ivory)
            ledge(z+2.99,5.32,.15,.083,shadow)
    for side in (.41,f.length-.41):
        f.box(side,8.57,.68,.136,19.19,stone,.105)
        if fine:
            f.box(side,26.85,.43,.34,.91,ivory,.2)
            for z in (27.36,27.59):
                f.box(side,z,.55,.43,.12,shadow,.23)
    ledge(27.82,7.69,.49,.24,stone)
    ledge(28.06,7.7,.54,.11,iron)
    if fine:
        for k in range(26):
            f.box(.235+k*.29,27.53,.145,.33,.29,ivory,.2)

    # Faceted bosses below two projecting string courses.
    for z,paint in [(8.05,gold),(27.86,stone)]:
        for j in range(10):
            def point(k):
                a = k*pi/5
                return f.pt(mid+.57*cos(a),z+.45*sin(a),.56)
            m.tri(point(j),point(j+1),f.pt(mid,z,.8),paint)

    for j in range(4):
        x = mid+(j-1.5)*1.79
        for z,h in ((28.31,1.96),(31.92,1.06)):
            f.panel(x,z,1.23,h,iron,.08)
            pane(f,x,z+.09,1.04,h-.19,"536a79",.13)
            f.box(x,z-.12,1.35,.29,.115,stone,.16)
        f.arch(x,30.39,1.23,.72,shadow,.09)
        for k in range(9 if fine else 5):
            step = pi/(9 if fine else 5)
            def ray(a):
                return f.pt(x+.624*cos(a),30.49+.67*sin(a),.17)
            m.tri(f.pt(x,30.49,.24),ray(k*step),ray((k+.85)*step),ivory)
        f.box(x,31.26,.28,.29,.49,stone,.17)
        if fine:
            f.box(x,31.64,.46,.38,.12,ivory,.2)
            f.box(x,30.34,1.28,.25,.1,ivory,.15)
    for i in range(5):
        x = mid+(i-2)*1.79
        f.box(x,28.2,.46,.21,4.84,stone,.14)
        f.box(x,32.73,.54,.39,.31,ivory,.22)
    ledge(33.04,7.71,.55,.62,stone)
    ledge(33.66,7.7,.58,.11,ivory)
    f.panel(mid,33.83,6.94,1.28,iron,.091)
    for i in range(16):
        f.panel(mid+(i-7.5)*.427,33.94,.35,1.04,glass("78919e"),.14)
    ledge(35.16,7.7,.35,.28,zinc)
    if fine:
        for i in range(18):
            f.box(mid+(i-8.5)*.41,35.03,.15,.32,.26,stone,.22)

    # Rear and the three walls of the east light court.
    for a,b,n in [(0,1,4),(2,3,2),(3,4,2),(4,5,2)]:
        wall = m.wall(plan[a],plan[b])
        for i in range(9):
            z = 4.85+i*3.31
            for j in range(n):
                x = wall.length*(j+.5)/n
                wall.panel(x,z,1.13,2.02,iron,.038)
                pane(wall,x,z+.1,.94,1.8,"455664")
                if fine:
                    wall.box(x,z-.1,1.24,.21,.1,shadow,.12)

    # West service head, wood tank on its own curb and a rear roof lantern.
    m.box(-2.54,1.8,35.5,2.29,5.22,2.32,brick("938071"))
    m.box(-2.54,1.8,37.82,2.33,5.32,.18,zinc)
    m.box(-1.48,-2.83,35.5,3.58,3.6,.66,iron)
    m.column(-1.48,-2.83,36.16,1.75,3.06,"947053",16)
    m.column(-1.48,-2.83,39.22,1.8,.73,metal("89634a"),16,upper=.06)
    if fine:
        for z in (36.19,36.65,37.29,38.04,38.83,39.14):
            m.column(-1.48,-2.83,z,1.78,.067,iron,16)
    m.box(C,-9.43,35.5,5.49,6.63,.33,zinc)
    m.prism([(-2.56,-12.7),(2.86,-12.7),(2.86,-6.16),(-2.56,-6.16)],
            35.83,36.79,metal("908985"),roof=[(-.18,-10.4),(.48,-10.4),(.48,-8.46),(-.18,-8.46)])
    m.box(1.15,10.51,35.5,4.65,3.4,.39,zinc)
    m.box(1.15,10.51,35.89,4.39,3.18,.09,glass("536772"))
    if fine:
        for j in range(7):
            m.box(1.15+(j-3)*.59,10.51,35.98,.065,3.17,.068,iron)
        for j in range(3):
            m.box(-2.5,.22+j*1.53,38,1.63,1.09,.07,"777470")
