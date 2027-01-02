"""Two loft fronts and the lower gallery between them. Local +Y faces 14th."""
from art import brick, metal, glass, room_window, ashlar, leaf

PLACE = dict(name="Union Square Lofts and Flats", group="building",
             at=[-73.99320955, 40.73538799], angle=-28.88,
             view=[-.22, 26, 12, 20.5, 41, -147], frame=320, detail=52,
             replace=[[0, 0, 1, 1]])

cream, ivory, sand = "ebd7ae", "fff0cf", "b99a74"
sash, steel = metal("65382e"), metal("a1a9ac")
front, rear = 28.516, -34.985
mid = -.226


def build(m):
    box = m.box
    near = m.detail
    brickwork = brick("947063")
    # The survey splits the connector across two changes of width.
    m.prism([(-5.22,-4.065),(-3.099,-4.065),(-3.1,-13.28),
             (3.294,-13.281),(4.764,-13.281),(4.765,3.289),(-5.22,3.29)],
            0,7.3,brickwork,"686364")
    m.prism([(-3.101,rear),(3.292,rear),(3.294,-13.281),(-3.1,-13.28)],
            0,18.7,brickwork,"59565a")
    m.prism([(-5.22,3.29),(4.765,3.289),(4.767,front),(-5.218,front)],
            0,19.15,brickwork,"ad9581")

    def band(x,z,w,h,t,depth=.12,out=.04):
        box(x,front+out,z,w,depth,h,t)

    # Four round-shouldered openings, each with a returned reveal.
    def opening(x,z,h):
        w = .896
        def outline(r,y,b,t):
            return [(x+u,y,v) for u,v in
                    [(-r,b),(-r,t-.39),(-r+.04,t-.21),(-r+.15,t-.07),
                     (-r+.32,t),(r-.32,t),(r-.15,t-.07),(r-.04,t-.21),
                     (r,t-.39),(r,b)]]
        def join(a,b,t):
            for i in range(len(a)-1):
                m.quad(a[i],a[i+1],b[i+1],b[i],t)
        def fill(a,t):
            for i in range(1,len(a)-1):
                m.tri(a[0],a[i],a[i+1],t)
        outer = outline(w,front+.235,z,z+h)
        inner = outline(w-.075,front+.104,z,z+h-.08)
        pane = outline(w-.15,front+.125,z+.07,z+h-.17)
        fill(inner,sash)
        fill(pane,room_window("486071",x,front+.125,z))
        join(outer,inner,sand)
        if near:
            join(outer,outline(w+.055,front+.265,z,z+h+.06),ivory)
            band(x,z+.07,.044,h-.26,sash,.045,.15)
            band(x,z+h*.53,1.5,.084,sash,.052,.155)

    band(mid,0,9.97,6.11,"d7c6aa")
    # Store entrance to viewer's left, independent residential door on right.
    for x,w in [(mid+4.71,.51),(mid-2.32,.39),(mid-4.62,.69)]:
        band(x,0,w,3.75,ashlar("c5ae91"),.25,.13)
    for i,(x,w) in enumerate([(-3.56,1.33),(-1.38,1.15),(-.21,1.15),
                               (.96,1.15),(2.13,1.15),(3.57,1.67)]):
        band(x,.12,w,3.47,room_window("344854",x,front,.12),.07,.15)
        for dx in (-w/2,w/2):
            band(x+dx,.08,.06,3.56,steel,.095,.21)
        band(x,2.6,w,.09,steel,.09,.21)
        if i in (0,5):
            band(x,.1,.065,2.5,steel,.1,.21)
            if near:
                for dx in (-.1,.1):
                    band(x+dx,.91,.035,.51,steel,.06,.29)
        else:
            band(x,.01,w,.31,"534c48",.13,.21)
    band(1.1,3.77,6.71,.96,metal("223969"),.26,.24)
    band(-3.55,2.94,1.73,.1,steel,1.05,.58)
    band(-3.55,4.02,.8,.51,"575755",.1,.14)
    if near:
        for i in range(6):
            band(-3.55,4.05+i*.085,.8,.027,steel,.07,.21)
    for j,(z,h) in enumerate([(6.12,4.01),(10.61,3.56),(14.66,3.01)]):
        band(mid,z,9.96,h+.02,cream,.16,.022)
        for i in range(4):
            opening(mid+(i-1.5)*2.184,z,h-.21)
        for i in range(-2,3):
            x = mid+2.184*i
            if abs(i)==2:
                x += .296*(1 if i>0 else -1)
                band(x,z,.61,h,cream,.24,.143)
                if near:
                    for dx in (-.2,.2):
                        band(x+dx,z+.21,.036,h-.5,sand,.05,.28)
            else:
                m.column(x,front+.19,z,.142,h-.53,ivory,10 if near else 6)
            for offset,w,t in [(0,.39,cream),(h-.63,.34,sand),(h-.53,.405,ivory)]:
                if not near and t != ivory:
                    continue
                band(x,z+offset,w,.13,t,.29,.2)
            if near:
                for dx in (-.097,.097):
                    m.column(x+dx,front+.33,z+h-.55,.058,.136,cream,6,.089)
        band(mid,z+h,9.97,.48,cream,.28,.12)
        band(mid,z+h+.27,9.98,.105,sand,.35,.16)
        band(mid,z+h+.375,9.98,.105,ivory,.44,.19)
        if near:
            for i in range(-22,23):
                band(mid+i*.208,z+h+.07,.118,.16,ivory,.09,.29)
    for z,d,h,t in [(18.15,.33,.44,cream),(18.59,.5,.12,sand),
                    (18.71,.64,.2,ivory),(18.91,.87,.19,cream),(19.1,.92,.09,steel)]:
        band(mid,z,9.98,h,t,d,d*.47)
    for x in (mid-4.68,mid+4.68):
        band(x,17.22,.58,1.94,cream,.65,.37)
        band(x,18.79,.59,.46,ivory,.97,.47)
        if near:
            for i in (-1,0,1):
                band(x+i*.12,17.68,.052,.84,sand,.08,.71)
    if near:
        for i in range(-16,17):
            band(mid+i*.26,18.27,.15,.21,ivory,.2,.35)

    # 13th Street. Five timber spandrels in a pale rectangular frame.
    def south(x,z,w,h,t,d=.14,out=.056):
        box(x,rear-out,z,w,d,h,t)
    south(.096,0,6.38,3.67,ashlar("938c84"))
    south(-1.79,.46,1.28,2.63,glass("26323a"),.09,.18)
    south(1.05,.69,3.28,2.36,glass("435360"),.11,.185)
    south(-1.8,3.07,1.95,.13,steel,.83,.45)
    for i in range(3):
        south(-1.8,i*.15,1.82,.15,"aea9a1",.94-.22*i,.46-.11*i)
    for x in (-2.38,-1.19):
        south(x,.47,.085,2.54,steel,.11,.27)
    for x in (-2.64,2.83):
        south(x,3.67,.905,15.03,"d7d3c9",.25,.13)
    for j in range(5):
        z=3.67+2.86*j
        south(.095,z+2.07,4.55,.79,"754d3f")
        for i in range(3):
            x=.095+(i-1)*1.52
            south(x,z,1.48,2.07,room_window("52616d",x,rear,z))
            south(x-.745,z,.063,2.07,steel,.1,.16)
            if near:
                south(x,z+1.49,1.49,.052,steel,.1,.16)
                south(x+.17,z,.042,1.5,steel,.1,.16)
        if near:
            for k in range(4):
                south(.095,z+2.17+.172*k,4.53,.037,"523a32",.06,.14)
    south(.095,17.97,4.56,.73,"dad7ce")

    # Setback top floor and roof garden with an L-shaped glass conservatory.
    box(mid,14.3,19.15,9.69,21.94,4.45,brick("958177"),top="ab8971")
    for y,sign,z,w,x in [(25.27,1,19.61,9.2,mid),(3.33,-1,19.6,8.7,mid)]:
        for i in range(5):
            u=x+(i-2)*w/5
            box(u,y+sign*.04,z,w/5-.12,.1,3.16,room_window("40545e",u,y,z))
    for y,sign,x,w,dz in [(3.29,-1,mid,9.8,4.05),(-13.28,1,.095,6.2,2.84)]:
        for j in range(3):
            z=8.1+j*dz
            n=4 if sign<0 else 3
            for i in range(n):
                u=x+(i-(n-1)/2)*w/n
                box(u,y+sign*.048,z,w/n-.48,.105,dz-.95,room_window("435663",u,y,z))
                if near:
                    box(u,y+sign*.119,z-.1,w/n-.32,.17,.11,sand)
    for x in (-4.93,4.48):
        box(x,14.32,23.6,.21,21.95,.44,"756459")
    for y in (3.46,25.1):
        box(mid,y,23.6,9.22,.18,.48,"756459")
    for x,y,w,d in [(-.33,19.4,6.56,5),(1.48,13.8,2.94,6.2)]:
        box(x,y,23.6,w,d,2.96,glass("789697"),top=glass("abc2bb"))
        for side in (-1,1):
            box(x+side*(w-.09)/2,y,23.6,.11,d,3.08,steel)
        for i in range(6):
            box(x,y+(i-2.5)*d/5,26.56,w,.077,.094,steel)
            if near:
                box(x+(i-2.5)*w/5,y,26.56,.066,d,.066,steel)
                for sign in (-1,1):
                    box(x+(i-2.5)*w/5,y+sign*d/2,23.6,.088,.09,2.96,steel)
    for x,y in [(-3.95,10),(-3.8,14),(-2.2,8),(3.94,13),(3.9,21),(-4,23)]:
        box(x,y,23.6,1.01,1.62,.49,"775442")
        m.column(x,y,24.09,.56,.64,leaf("687444"),7,.41)
    box(2.02,5.32,23.6,3.55,3.55,2.56,"716564",top="88827c")
    box(.76,-6.92,7.3,5.65,11.23,.18,"ccc8ba")
    box(-.41,-32.88,18.7,4.89,2.87,1.35,glass("788d8b"),top="9ea9a3")
    for i in range(6):
        box(-2.8+i*.96,-32.88,20.05,.073,2.87,.08,steel)
    for x in (-2.98,3.17):
        box(x,-24.1,18.7,.18,21.66,.36,"75675e")
    for x,y,z in [(-3.9,18,23.6),(-3.8,5,23.6),(-1.64,-24,18.7),
                  (-1.64,-26,18.7),(1.73,-17,18.7),(-.8,-3,7.48)]:
        box(x,y,z,1.23,1.63,.84,steel)
        m.column(x,y,z+.84,.47,.11,"424449",10)
        if near:
            m.column(x,y,z+.95,.18,.055,steel,8)
