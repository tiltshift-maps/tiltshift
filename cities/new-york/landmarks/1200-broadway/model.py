"""Gilsey House, Broadway and West 29th. Local east/north metres."""
from math import sin, cos, pi
from art import room_window, brick, shingle, metal, glass

# Start at the Broadway party wall. Omit two collinear survey splits.
P = [(-23.2816,17.7554), (-25.473,1.8651), (-23.9533,-3.0021),
     (-11.376,-9.9448), (-5.4677,-10.5879), (13.9876,-21.3274),
     (26.9207,2.0968), (2.698,15.4681), (-15.0592,13.2167)]
T = [(-21.405,16.72), (-23.431,2.035), (-22.284,-1.639),
     (-10.761,-8), (-4.852,-8.643), (14.954,-19.577)] + P[6:]
PLACE = dict(name="Gilsey House", at=[-73.98813875,40.74608652], group="building",
             frame=360, view=[-10,1,22,19.19,51,102], replace=[[0,0,3,3]])
ivory, edge, shade = "efe9da", "fff9ea", "b3a99c"
slate = shingle("474851")
red = brick("915e4c")


def build(m):
    for i, w in enumerate(m.walls(P)):
        t = m.wall(T[i], T[(i+1)%len(T)])
        w.panel(w.length/2,0,w.length,25.4,ivory if i<5 else red,0)
        m.quad(w.pt(0,25.4),w.pt(w.length,25.4),t.pt(t.length,33.7),
               t.pt(0,33.7),slate if i<5 else red)
        t.panel(t.length/2,33.7,t.length,2.4,slate if i<5 else red,0)
        if i<5:
            street(m,w,t,i,(3,1,3,1,3)[i])
        else:
            for k in range(7):
                z = (6.9,11.9,16.7,21.3,26.3,30.4,34)[k]
                if i>=7 and z<17: continue
                wall = t if k>=4 else w
                count = (7,8,5,2)[i-5]
                for j in range(count):
                    if i==5 and k<4 and j<5: continue
                    s = wall.length*(j+.5)/count
                    h = 1.6 if k==6 else 2.35
                    pane = room_window("465058",*wall.pt(s,z))
                    wall.panel(s,z,1.17,h,pane,.09)
                    if m.detail:
                        wall.panel(s,z-.14,1.46,.15,shade,.14)
                        wall.panel(s,z+h*.55,1.18,.09,"352f2d",.14)
    m.cap(T,36.1,"9a958c")
    terrace(m)


def street(m,w,t,i,n):
    span = w.length/n
    levels = [0,6.25,11.35,16.15,20.95,25.4]
    for k,z in enumerate(levels[1:]):
        d = .96 if k==4 else .68
        w.box(w.length/2,z-.42,w.length,d,.44,ivory,.17)
        if m.detail:
            w.box(w.length/2,z-.58,w.length,d-.12,.16,shade,.13)
            w.box(w.length/2,z-.14,w.length,d+.18,.14,edge,.2)
            if k in (0,4):
                for j in range(n*9):
                    w.box((j+.5)*span/9,z-.8,.22,.37,.26,ivory,.2)
    for j in range(n):
        s = (j+.5)*span
        accent = j==1 and i in (0,4)
        for k,z in enumerate(levels[:-1]):
            h = levels[k+1]-z
            sill = z+(.49 if k else .56)
            high = h-(1.73 if k else 1.83)
            width = span*.69
            pane = room_window(("48565d","60737a","53636e")[(k+j+i)%3],*w.pt(s,sill))
            arch = accent or (k==4 and n==1)
            door = k==0 and (n==1 or accent or i==4 or (i==2 and j==2))
            for a in (-1,0,1):
                x = s+a*width/3
                b = width/3-.13
                bottom = .09 if door and not a else sill
                hh = high+sill-bottom
                if arch:
                    b *= .79 if a else 1.13
                    hh += -.25 if a else .29
                    if m.detail:
                        w.arch(x,bottom-.09,b+.24,hh+.23,shade,.055,6)
                    w.arch(x,bottom,b,hh,pane,.11,6 if m.detail else 3)
                else:
                    w.panel(x,bottom,b,hh,pane,.095)
                if m.detail:
                    w.panel(x,bottom+hh*(.68 if not k else .49),b,.092,ivory,.16)
            if m.detail:
                if not door:
                    w.box(s,sill-.16,width+.18,.24,.16,edge,.13)
                if arch and k in (2,3):
                    pediment(m,w,s,sill+high+.36,1.97,.47,.26)
                elif not arch:
                    w.box(s,sill+high,width+.14,.23,.19,shade,.08)
                if door:
                    w.box(s,.01,width*.46,.64,.12,shade,.36)
                    w.panel(s,.14,.08,2.8,"988469",.19)
            if i==4 and j==0 and not k:
                for a in (-1,0,1):
                    x = s+a*width/3
                    r = width/6-.04
                    m.quad(w.pt(x-r,3.7,1),w.pt(x+r,3.7,1),w.pt(x+r,4.21,.16),
                           w.pt(x-r,4.21,.16),"415652")
                    w.panel(x,3.52,2*r,.18,"374c49",1)
        crown(m,t,i,j,n,accent)
    for j in range(n+1):
        x = min(w.length-.35,max(.35,j*span))
        if not m.detail:
            w.panel(x,0,.57,25.4,edge,.23)
            continue
        for z,top in zip(levels,levels[1:]):
            w.box(x,z,.66,.32,top-z-.57,"ddd6c8",.07)
            for dx in (-.18,.18):
                m.column(*w.xy(x+dx,.28),z+.27,.158,top-z-1.26,edge,7,upper=.13,cap=False)
            w.box(x,z,.74,.49,.28,ivory,.22)
            w.box(x,top-1,.78,.51,.31,ivory,.23)
            w.box(x,top-.78,.88,.54,.19,edge,.23)


def pediment(m,w,x,z,b,h,d):
    w.box(x,z,b,.44,.19,edge,d-.2)
    m.tri(w.pt(x-b/2,z+.18,d),w.pt(x+b/2,z+.18,d),w.pt(x,z+h,d),ivory)
    if m.detail:
        for a in (-1,1):
            m.beam(w.pt(x+a*b/2,z+.18,d),w.pt(x,z+h,d),.095,shade,4)


def crown(m,t,i,j,n,accent):
    b = t.length/n
    x = b*(j+.5)
    if n==1:
        # Projecting slate pavilion with a curved shoulder and clock or oculus.
        w = m.wall(P[i],P[i+1])
        x = w.length/2
        w.box(x,25.4,2*x,2.65,8.35,slate,-1.31)
        for a in (-1,1):
            m.beam(w.pt(x+a*(x-.12),25.45,.16),w.pt(x+a*(x-.43),34.6,.16),.2,ivory,6)
        w.box(x,33.72,2*x-.3,2.7,1.12,slate,-1.28)
        w.box(x,34.78,2*x,2.94,.37,ivory,-1.26)
        w.box(x,35.15,2*x-.29,2.66,.93,metal("4b4644"),-1.28)
        if m.detail:
            for k in range(11):
                w.panel(.23+(2*x-.46)*k/10,35.15,.075,1.14,"242727",.11)
        pane = room_window("4a545f",*w.pt(x,26))
        w.box(x,25.42,3.25,.48,4.32,ivory,.21)
        for a in (-.64,.64):
            w.arch(x+a,25.78,1,3.59,pane,.49,6)
        pediment(m,w,x,29.67,3.62,.92,.64)
        for r,c,d in [(1.26,ivory,.24),(.99,"544d47",.3),(.86,"f5e8ce",.36)]:
            for k in range(16):
                def pt(l):
                    return w.pt(x+r*cos(l*pi/8),32.53+r*sin(l*pi/8),d)
                m.tri(w.pt(x,32.53,d),pt(k),pt(k+1),c)
        if i==1:
            for a,h in [(-.44,.32),(.16,.71)]:
                m.beam(w.pt(x,32.53,.43),w.pt(x+a,32.53+h,.43),.064,"3c3939",4)
        return
    t.box(x,33.24,b,.77,.44,ivory,.25)
    t.box(x,33.68,b*.68,.82,2.13,"423e3d",.23)
    t.box(x,35.8,b*.74,1,.32,shade,.27)
    for k,z in enumerate([25.94,29.87,33.87]):
        out = (1.94,.99,.69)[k]
        pane = room_window("445463",*t.pt(x,z))
        if accent and k<2:
            if not k:
                t.box(x,25.42,b*.69,1.9,4.43,ivory,1.09)
                t.arch(x,25.65,1.38,3.62,pane,2.12,7)
                pediment(m,t,x,29.85,b*.83,1.03,2.23)
            continue
        height = 1.74 if k==2 else 2.64
        t.box(x,z-.1,b*.69,.95,height+.2,ivory if k<2 else "383941",out-.51)
        for a in (-1,0,1):
            t.panel(x+a*b*.21,z,b*.19,height,pane,out+.03)
    if j==1 or (i==0 and j==0):
        for a in ((-1,1) if j else (-1,)):
            u = x+a*(b/2-.19)
            m.beam(t.pt(u,25.45,2),t.pt(u,34.62,.12),.32,ivory,4)
            t.box(u,34.46,.72,.82,.32,edge,.12)


def terrace(m):
    # Roof components registered back to the exterior survey.
    for z,ring in [
        (39,[(-14.08,11.82),(-16.33,7.76),(-5.39,1.76),(-2.01,7.95),
             (2.17,5.63),(3.67,8.32),(-3.33,12.13),(-5.95,7.32)]),
        (40.6,[(-2.08,-1.05),(-5.14,.63),(-7.2,-3.12),(3.67,-9.12),
               (5.74,-5.37),(2.24,-3.43),(2.74,-2.49),(-1.51,-.12)]),
        (39.5,[(19.49,-3.18),(15.17,-.74),(10.17,-9.87),(14.49,-12.24)]),
        (39.1,[(27.05,1.2),(24.36,2.63),(21.8,-2.05),(24.42,-3.55)])]:
        r = [(x-.13,y+.90) for x,y in ring]
        m.prism(r,36.08,z,brick("796459"),"d4ccb9" if z==39 else "555455")
    m.box(-18,8,36.08,4,6,2.42,glass("869496"),.137)
    for k in range(5):
        m.box(-18-.18*(k-2),8+1.32*(k-2),38.5,4.12,.1,.1,ivory,.137)
    # Follow one continuous profile. Increasing radius at fixed height
    # winds the exposed soffits downward, including the cap overhang.
    m.lathe(5,3,[(1.58,36.08),(1.58,38.38),(2.07,38.38)],"393a39",14)
    start = 38.38
    if m.detail:
        for z in (38.66,39.76,40.86,42.18):
            m.column(5,3,start,2.07,z-start,"806047",14,cap=False)
            start = z+.09
            m.lathe(5,3,[(2.07,z),(2.12,z),(2.12,start),(2.07,start)],metal("433e3b"),14)
    m.lathe(5,3,[(2.07,start),(2.07,42.5),(2.24,42.5)],"806047",14)
    m.column(5,3,42.5,2.24,1.05,"bd8863",14,upper=.09)
    if m.detail:
        for j in range(4):
            m.box(9+j*.86,6-j*.48,36.09,.87,1.38,1.04,"bab5a8",-.504)
    for wall in m.walls(T)[5:]:
        wall.box(wall.length/2,36.1,wall.length,.25,.56,red,-.13)
        wall.box(wall.length/2,36.66,wall.length,.29,.1,shade,-.14)
    for x,y in [(-19,2),(-14,-1),(-11,-3),(-4,2),(1,5),(8,-8)]:
        m.box(x,y,36.1,2,.93,.46,"735846",-.504)
        for a in [-.52,.52]:
            m.ellipsoid(x+a,y-a*.55,36.84,.71,.61,.63,"607046",7 if m.detail else 4,4 if m.detail else 2)
