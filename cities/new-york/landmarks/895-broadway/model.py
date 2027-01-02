"""895–899 Broadway and the surviving iron pavilion at 10 East 20th."""
from math import sin, cos, pi
from art import brick, glass, metal, room_window, warm

# Block coordinates. Broadway runs obliquely across the east end.
plan = [(26.175,-12.329),(18.879,11.118),(-12.723,11.113),
        (-12.729,19.111),(-20.562,19.116),(-20.568,-12.321)]
PLACE = dict(name="Equinox Building · 895–899 Broadway", group="building",
             at=[-73.99018918,40.73906957], angle=-28.82,
             replace=[[0,0,3,3]], view=[19,-1,14,19.93,36,-32], frame=420)
stone, trim, shade = "b09a83","d9c5a9","796556"
iron, dark, cream = metal("393635"),"302e2d","e6d7bf"


def ring(w, x, z, radius, depth, paint):
    def point(i):
        a = pi*i/6
        return w.pt(x+radius*cos(a), z+radius*sin(a), depth)
    for i in range(12):
        w.model.tri(w.pt(x,z,depth),point(i),point(i+1),paint)


def sash(w,x,z,width,height,arched=False,pale=False):
    m = w.model
    pane = room_window("53646a" if pale else "45515a",*w.pt(x,z))
    opening = w.arch if arched else w.panel
    opening(x,z-.09,width+.22,height+.22,dark,.055)
    opening(x,z,width,height,pane,.09)
    if m.detail:
        w.panel(x,z+height*.49,width,.09,iron,.13)
        w.box(x,z-.15,width+.32,.29,.13,cream if pale else trim,.12)
        if arched:
            r = width/2+.13
            def pt(j,rad):
                a = pi*j/10
                return w.pt(x+rad*cos(a),z+height-width/2+rad*sin(a),.16)
            for j in range(10):
                m.quad(pt(j,r),pt(j,r+.15),pt(j+1,r+.15),pt(j+1,r),
                       cream if pale else shade)
            w.box(x,z+height-.07,.32,.37,.46,trim,.18)


def broadway(w):
    m,L = w.model,w.length
    mid = L/2
    w.panel(mid,0,L,29.4,stone,.02)
    for z,d,h,c in [(5.63,.36,.17,shade),(5.8,.29,.81,trim),(6.61,.7,.22,shade),
                    (6.83,.85,.16,trim),(22.04,.48,.24,trim),(27.32,.38,.17,trim),
                    (28.58,.84,.32,dark),(28.9,1.36,.25,iron),(29.15,1.51,.15,shade)]:
        w.box(mid,z,L,d,h,c)
    # The two outside portals take up part of the outer display bays.
    for x in (1.06,L-1.06):
        w.box(x,.08,2.03,.25,5.52,trim,.04)
        w.panel(x,.25,1.72,5.14,"827f72",.19)
        w.panel(x,.25,1.28,3.05,dark,.23)
        w.panel(x,3.71,1.24,1.27,iron,.23)
        if m.detail:
            w.panel(x,.45,1.06,2.6,glass("354247"),.27)
            w.panel(x,.44,.075,2.62,iron,.30)
    for i,x in enumerate((4.96,mid,L-4.96)):
        width = 6.98 if i==1 else 5.6
        w.panel(x,0,width,5.64,dark,.07)
        for k in range(3):
            u = x+(k-1)*width/3
            w.panel(u,.72,width/3-.13,3.31,room_window("4a5a60",*w.pt(u,.72)),.11)
        for k in range(4):
            w.panel(x+(k-1.5)*width/4,4.29,width/4-.11,1.24,glass("384347"),.11)
        w.box(x,4.03,width,.39,.26,iron,.17)
        plaque=mid+(i-1)*7.78
        w.panel(plaque,5.91,7.06,.56,"876e62",.18)
        if m.detail:
            for s in (-1,1):
                ring(w,plaque+s*3.28,6.18,.18,.22,iron)
    w.box(mid,.04,3.07,.33,3.93,"674638",.15)
    for s in (-1,1):
        w.panel(mid+s*.58,.67,.96,2.24,glass("293436"),.34)
        w.panel(mid+s*.58,.11,.97,.44,"482f28",.34)
        w.panel(mid+s*.11,1,.055,.78,metal("d2af77"),.4)
        x = mid+s*3.9
        w.box(x,0,.89,.51,5.7,trim,.09)
        w.panel(x,.38,.68,4.98,"696b61",.38)
        if m.detail:
            w.box(x,2.97,.22,.65,.22,dark,.5)
            w.box(x,3.18,.35,.36,.54,warm("ffcf85"),.75)
            w.box(x,3.72,.46,.48,.14,iron,.75)
            w.box(x,.06,1,.65,.26,cream,.08)
    w.panel(mid,3.26,2.61,.57,glass("384044"),.36)

    for x in (.6,mid-3.9,mid+3.9,L-.6):
        w.box(x,7,1.16,.36,20.32,shade)
        if m.detail:
            for k in range(36):
                w.box(x,7+k*.564,1.14,.23,.519,stone,.14)
            ring(w,x,28,.39,.2,shade)
            ring(w,x,28,.26,.23,trim)
        else:
            w.panel(x,7,1.13,20.32,stone,.2)
    for bay in (-1,0,1):
        centre = mid+bay*7.78
        for floor,z in enumerate((7.18,12.32,17.46,22.72)):
            top = floor==3
            h = 3.86 if top else 4.0
            w.box(centre,z-.23,6.64,.33,.18,trim)
            for j in (-1,0,1):
                sash(w,centre+j*2.23,z,1.53 if top else 1.62,h,top)
            if m.detail and not top:
                for s in (-1,1):
                    x = centre+s*1.115
                    w.box(x,z,.42,.26,h,stone,.06)
                    w.box(x,z+h-.51,.51,.31,.5,shade,.11)
                    for k in (-1,0,1):
                        w.panel(x+k*.14,z+h-.43,.07,.38,trim,.29)
    if m.detail:
        for i in range(39):
            w.box((i+.5)*L/39,28.25,.235,.69,.42,iron,.28)
        for x in (mid-3.9,mid+3.9):
            m.beam(w.pt(x,12.95,.2),w.pt(x,13.64,3.38),.047,iron)
            for j in range(4):
                def flag(k,h):
                    return w.pt(x+.12*sin(2*k),12.94+.17*k+h,.48+k*.69)
                m.quad(flag(j,-1.72),flag(j+1,-1.72),flag(j+1,0),flag(j,0),metal("212431"))


def pavilion(w):
    m,L=w.model,w.length
    c=L/2
    w.panel(c,0,L,29.4,"c8baa2",.02)
    for z in (5.95,11.42,16.64,21.79,28.52):
        w.box(c,z,L,.87,.31,cream)
        w.box(c,z-.19,L,.58,.19,"a7947d")
        if m.detail and z in (5.95,21.79):
            for i in range(16):
                w.box(L*(i+.5)/16,z-.54,.21,.59,.36,cream,.17)
    for i in (-1,0,1):
        x=c+i*2.22
        w.panel(x,.1,1.87,5.56,iron,.08)
        w.panel(x,.41,1.57,4.76,glass("435256"),.12)
        w.panel(x,3.48,1.85,.19,dark,.16)
        for j,z in enumerate((6.86,12.09,17.28,22.95)):
            sash(w,x,z,1.47,3.93,j<3,True)
            if m.detail:
                w.panel(x,z,.062,3.82,cream,.14)
        if m.detail:
            w.panel(x,27.44,1.81,.7,"a7957e",.09)
    for x in (.32,L-.32,c-1.11,c+1.11):
        for z,h in ((0,5.53),(6.27,4.96),(11.75,4.68),(16.97,4.61)):
            if m.detail:
                m.column(*w.xy(x,.24),z,.203,h,cream,8)
                for dz in (.21,h*.5,h-.34):
                    m.column(*w.xy(x,.24),z+dz,.25,.13,trim,8)
            else:
                w.box(x,z,.38,.49,h,cream,.13)
            w.box(x,z+h-.23,.55,.65,.25,cream,.16)
    w.box(c,11.34,2.61,1.04,.25,cream,.37)
    w.box(c,12.33,2.61,.14,.13,cream,.85)
    for j in range(11):
        w.box(c+(j-5)*.236,11.59,.085,.1,.74,trim,.85)


def roof(m):
    for a,b in zip(plan,plan[1:]+plan[:1]):
        w=m.wall(a,b)
        w.box(w.length/2,29.34,w.length-.15,.24,.46,"a49787",-.13)
    # Registered CityGML high faces, including the elbow on the west wall.
    m.prism([(-20.55,9.33),(-18.89,9.31),(-18.86,11.33),(-17.29,11.33),
             (-17.31,16.03),(-20.53,16.05)],29.33,32,"999387","cecabf")
    m.box(1.83,-10.84,29.33,9.62,2.93,1.47,"686667",top="817b75")
    for x,y,n in [(-16.45,5.8,3),(-10,-3,3),(-2,-3,3),(-1,6,6),
                  (8,6,3),(7,-2,3),(7,-7,3),(0,-8,3)]:
        l=n*1.1
        m.box(x,y,29.33,l+.28,2.65,.42,"c8bfb1")
        for s in (-1,1):
            a,b=(x-l*s/2,y,30.23),(x+l*s/2,y,30.23)
            m.quad((a[0],y-s*1.2,29.78),(b[0],y-s*1.2,29.78),b,a,glass("83989c"))
            m.tri((b[0],y-s*1.2,29.78),(b[0],y+s*1.2,29.78),b,"ada597")
            if m.detail:
                for j in range(n+1):
                    u=x-l/2+1.1*j
                    m.beam((u,y,30.26),(u,y+s*1.2,29.79),.052,cream,4)
    for x,y in [(-12,7),(-9,7),(-6,7),(4,5),(4,1)]:
        m.box(x,y,29.34,2.58,3.16,1.72,"a9a99f",top="d3d2c8")
        if m.detail:
            for k in (-.7,.7):
                m.column(x,y+k,31.06,.56,.1,iron,10)
                m.column(x,y+k,31.16,.2,.05,"87847b",8)
    m.box(10,1,29.34,10,.98,.98,"d8d5cb")
    m.box(-5,3.8,29.34,13,.68,.68,"b5b5ad")
    if m.detail:
        for i in range(7):
            m.box(7+i*1.19,1,30.35,.08,1,.06,"918f85")


def build(m):
    m.prism(plan,0,29.35,brick("9f7962"),"706d6b")
    broadway(m.wall(plan[0],plan[1]))
    pavilion(m.wall(plan[3],plan[4]))
    west=m.wall(plan[4],plan[5])
    for x in (7,13,19,25):
        west.box(x,0,.58,.41,28.45,brick("a9846b"))
    roof(m)
