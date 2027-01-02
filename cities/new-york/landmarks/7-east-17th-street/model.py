from math import sin, cos, pi
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="7 East 17th Street / 10 East 18th Street",
             at=[-73.99128846, 40.73788413], angle=-28.899895, group="building",
             replace=[[0, 0, 1, 1]],
             view=[-.85, -24, 22.35, 19.91, 60, 18])

plan = [(-6.324,-25.186), (4.619,-25.186), (4.619,.290), (5.277,.290),
        (5.277,30.671), (-1.822,30.671), (-1.822,7.663), (-6.324,7.663)]
stone = ashlar("d6c4ac")
cream, shade, trim = "efdcb9", "a58a70", "c4ae8d"
iron, steel = metal("b59a74"), metal("514940")
sills = [5.42, 9.87, 13.99, 17.91, 21.83, 25.84, 29.48]


def build(m):
    m.prism(plan, 0, 33.42, brick("976952"), cap="948678")
    for side in (0, 4):
        w = m.wall(plan[side], plan[side+1])
        north = side == 4
        width = w.length
        mid = width/2
        # Stone street faces set between the darker common walls.
        w.box(mid, 0, width-.01, .16, 33.41, stone, .02)
        w.box(mid, .01, width-.04, .20, 9.42, ashlar("d3b992"), .045)
        shop(m, w, mid, north)
        for z, h, d in [(4.66,.58,.27),(8.31,.21,.33),(9.40,.21,.31),
                        (13.56,.28,.40),(25.39,.28,.45),(29,.31,.52),
                        (32.34,.19,.36),(33.05,.37,.68)]:
            w.box(mid,z,width-.06,d+.04,h,trim,d/2)
            if m.detail:
                w.box(mid,z+h-.08,width-.08,d+.16,.09,cream,d/2)
        for i in range(8 if north else 12):
            w.box((i+.5)*width/(8 if north else 12),32.53,.37,.55,.52,cream,.23)
        piers = [.46,width-.46] if north else [.46,mid,width-.46]
        for x in piers:
            for bottom, top in [(0 if x != mid else 5.24,8.31),(9.61,13.56),(13.84,24.22)]:
                count = round((top-bottom)/.66) if m.detail else 1
                step = (top-bottom)/count
                for k in range(count):
                    w.box(x,bottom+k*step,.86,.23,step-.032,
                          stone if bottom>9 else "dcc5a2",.135)
            for z in (7.72,24.22):
                w.box(x,z,.91,.32,.53,cream,.17)
                if m.detail:
                    # Lozenge bosses, side scroll blocks and hanging drops.
                    for dx in (-.34,.34):
                        w.box(x+dx,z+.12,.16,.48,.29,trim,.17)
                    for dz,r in [(.23,.29),(-.23,.17),(-.56,.105)]:
                        m.quad(*(w.pt(x+dx,z+dz+dy,.355) for dx,dy in
                                 [(-r,0),(0,-r),(r,0),(0,r)]),shade)
                        w.box(x,z+dz-r*.52,r,.35,r*1.04,cream,.22)
                    w.box(x,z+.53,.9,.43,.05,shade,.18)
        bays = [mid] if north else [mid-2.55,mid+2.55]
        for x in bays:
            for floor,z in enumerate(sills):
                if floor < 2:
                    span = 5.14 if north else 4
                    pane = room_window("80959a",*w.pt(x,z))
                    opening(m,w,x,z,span,2.68 if floor==0 else 2.24,
                            .51 if floor else 0,pane)
                    w.box(x,z,.23,.29,2.78,trim,.17)
                    if m.detail and floor:
                        for k in (-2,-1,0,1,2):
                            dx = k*span*.18
                            w.box(x+dx,z+2.8-.073*k*k,.14,.31,.44,cream,.19)
                else:
                    count = 4 if north else 3
                    pitch = 1.36
                    for i in range(count):
                        a = x+(i-(count-1)/2)*pitch
                        tint = ("50646c","485962","667b82")[(i+floor)%3]
                        opening(m,w,a,z,1.04 if floor>=5 else 1.16,
                                2.01 if floor==6 else 2.62,
                                .57 if floor==6 else 0,room_window(tint,*w.pt(a,z)))
                        if floor == 5 and i:
                            w.box(a-pitch/2,z,.22,.28,2.6,stone,.13)
                            w.box(a-pitch/2,z+2.41,.31,.34,.19,cream,.16)
                        if m.detail and floor==6:
                            w.box(a,32.08,.21,.31,.26,cream,.175)
                    if m.detail and floor<5:
                        w.box(x,z+2.64,.42,.25,.39,cream,.125)
                        w.box(x,z-.12,4.16 if not north else 5.48,.32,.12,trim,.14)
        escape(m,w,bays[-1],5.72 if north else 4.91)
    for edge,centers in [(5,[3,6,10.6,14,19.6]),(6,[1.16,3.22])]:
        w = m.wall(plan[edge],plan[edge+1])
        for z in sills[3:]:
            for x in centers:
                w.panel(x,z,1.14,2.22,room_window("46555a",*w.pt(x,z)))
                if m.detail:
                    w.box(x,z-.13,1.35,.25,.13,trim)
                    w.panel(x,z+1.05,1.16,.1,steel,.065)
    roof(m)


def opening(m,w,x,z,width,h,rise,pane):
    w.panel(x,z,width+.14,h+.07,shade,.155)
    w.panel(x,z+.035,width,h-.035,pane,.18)
    if m.detail:
        w.box(x,z+1.27,width,.11,.075,steel,.165)
        for s in (-1,1):
            w.box(x+s*width/2,z,.065,.16,h,cream,.145)
    if rise:
        def point(i, extra, depth):
            a = i*pi/n
            return w.pt(x+(width/2+extra)*cos(a),z+h+(rise+extra)*sin(a),depth)
        n = 10 if m.detail else 6
        for i in range(n):
            m.tri(w.pt(x,z+h,.18),point(i,0,.18),point(i+1,0,.18),pane)
            m.quad(point(i,0,.21),point(i,.15,.21),
                   point(i+1,.15,.21),point(i+1,0,.21),cream)


def shop(m,w,x,north):
    radius = 1.08 if north else 2.11
    for s in (-1,1):
        a = x+s*(1.86 if north else 3.22)
        scale = .84 if north else 1
        w.box(a,.02,1.65*scale,.19,4.32,trim,.115)
        for dx in (-.38*scale,.38*scale):
            w.panel(a+dx,.32,.65*scale,2.41,glass("403f39"),.24)
            if m.detail:
                w.box(a+dx*.32,1.24,.05,.13,.5,cream,.24)
        w.panel(a,2.99,1.42*scale,1.19,steel if north else glass("746355"),.24)
    w.box(x,0,2*radius,.49,4.32,trim,.21)
    w.box(x,4.32,2*radius+.13,.57,.19,cream,.24)
    for s in (-1,1):
        w.panel(x+s*radius/2,.66,radius-.14,2.07,glass("435960"),.475)
        w.panel(x+s*radius/2,2.9,radius-.14,1.24,glass("5a6260"),.475)
        m.column(*w.xy(x+s*(radius-.02),.408),0,.115,4.32,cream,8)
    if m.detail:
        for i in range(7 if north else 11):
            w.box(x+i-(3 if north else 5),4.79,.29,.21,.29,cream,.24)


def escape(m,w,x,span):
    # Open guard panels and parallel diagonal flights in front of each landing.
    a,b = x-span/2,x+span/2
    def strip(u,z,v,t,d,h):
        m.quad(w.pt(u,z,d),w.pt(v,t,d),w.pt(v,t+h,d),w.pt(u,z+h,d),iron)
    for i,sill in enumerate(sills):
        z = sill-.13
        w.box(x,z-.115,span,1.26,.115,steel,.76)
        w.box(x,z+.94,span,.065,.075,iron,1.35)
        count = 18 if m.detail else 6
        for k in range(count+1):
            u = a+.04+(span-.08)*k/count
            strip(u-.025,z,u+.025,z,1.35,.96)
        for u in (a+.04,b-.04):
            w.box(u,z+.94,.06,1.24,.075,iron,.73)
            if m.detail:
                for d in (.36,.67,.98):
                    strip(u-.021,z,u+.021,z,d,.96)
        if i==6:
            continue
        t = sills[i+1]-.13
        for d in (.54,1.15):
            strip(a+.42,z-.08,b-.42,t-.08,d,.2)
            strip(a+.42,z+.88,b-.42,t+.88,d,.08)
            for j in range(5):
                u = a+.42+(span-.84)*j/4
                v = z+(t-z)*j/4
                strip(u-.025,v,u+.025,v,d,.93)
        steps = 15 if m.detail else 5
        for j in range(steps):
            u = a+.42+(span-.84)*(j+.5)/steps
            v = z+(t-z)*(j+.5)/steps
            m.quad(*(w.pt(u+dx,v,d) for dx,d in
                     [(-.15,.53),(.15,.53),(.15,1.16),(-.15,1.16)]),steel)


def roof(m):
    for i,p in enumerate(plan):
        w = m.wall(p,plan[(i+1)%8])
        w.box(w.length/2,33.42,w.length,.17,.38,trim,-.085)
    m.box(2.9,20,33.42,3.55,15,1.34,"ab9884",top="ded4c2")
    m.box(.45,5.4,33.42,3.8,5.6,2.41,brick("876453"),top="c2b39e")
    for x,y in [(-3.2,-6),(1,-10),(-3.2,.3)]:
        m.box(x,y,33.42,3.2,4.6,.54,steel,top=glass("627980"))
        if m.detail:
            for dx in (-.8,0,.8):
                m.box(x+dx,y,33.96,.07,4.6,.06,trim)
            for dy in (-1,0,1):
                m.box(x,y+dy,33.96,3.2,.08,.06,trim)
    for i in range(4):
        m.box(3.33,-16+3*i,33.42,1.56,2.1,.95,"776e62",top="b6afa0")
        if m.detail:
            m.column(3.33,-16+3*i,34.37,.54,.1,steel,10)
    x,y = -2.23,-17.4
    for dx in (-1,1):
        for dy in (-1,1):
            m.box(x+dx,y+dy,33.42,.21,.21,2.27,steel)
    m.box(x,y,35.69,3.55,3.55,.28,steel)
    n = 16 if m.detail else 10
    # Continuous stave and hoop profile, including the overhanging lid soffit.
    z = 35.97
    for dz in (.11,1.2,2.32,3.39):
        band = 35.97+dz
        m.column(x,y,z,1.73,band-z,"997455",n,cap=False)
        m.lathe(x,y,[(1.73,band),(1.77,band),(1.77,band+.085),
                     (1.73,band+.085)],steel,n)
        z = band+.085
    m.column(x,y,z,1.73,39.55-z,"997455",n,cap=False)
    m.lathe(x,y,[(1.73,39.55),(1.85,39.55)],steel,n)
    m.column(x,y,39.55,1.85,.68,"b39169",n,upper=.12)
