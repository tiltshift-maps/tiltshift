from art import warm, brick, glass, metal, rectangle, room_window, shingle

PLACE = dict(name="The Hotel Chelsea", at=[-73.99688449, 40.74432421],
             angle=-28.979186, group="building", replace=[[0, 0, 4, 4]],
             view=[0, 5, 24, 18.89, 57, -137])

# Horizontal axis runs toward Seventh Avenue. Separate the low rear wing.
outline = [(27.224,13.99),(27.222,-12.336),(19.274,-12.336),
           (19.274,-11.373),(-1.943,-11.373),(-18.697,-11.373),
           (-18.697,-12.253),(-26.243,-12.253),(-26.242,11.227),
           (-25.394,11.227),(-25.394,13.99),(-19.175,13.99),
           (-19.175,12.513),(-3.331,12.513),(-3.331,13.99),
           (4.412,13.99),(4.411,12.493),(20.031,12.493),(20.031,13.99)]
red = brick("ad5040")
side = brick("985344")
iron = metal("323338")
stone = "f1d8b7"
slate = shingle("505563")
zinc = metal("68717a")
deck = "ad816b"


def build(m):
    box = m.box
    fine = m.detail
    m.prism(outline[::-1], 0, 42.1, red, "96857d")
    m.prism([(-18.697,-15.604),(-1.944,-15.604),(-1.943,-11.373),
             (-18.697,-11.373)], 0, 7.1, side, "948e84")
    rear = [(-26.243,-12.253),(-18.697,-12.253),(-18.697,-11.373),
            (19.274,-11.373),(19.274,-12.336),(27.222,-12.336),
            (27.223,-1.4),(23,-1.4),(23,-2.35),(4.4,-2.35),
            (4.4,5),(-3.7,5),(-3.7,-.15),(-11.3,-.15),(-11.3,-1.6),
            (-17,-1.6),(-17,6.5),(-22.9,6.5),(-22.9,1.6),
            (-24.1,1.6),(-24.1,-3),(-26.242,-3)]
    m.prism(rear, 42.1, 44.8, side, deck)

    def front(y):
        return m.wall((0,y),(-1,y))

    def pane(wall, s, z, width=1.04, h=2.39, arch=False):
        tint = room_window("45515b", *wall.pt(s,z))
        if fine:
            if arch:
                wall.arch(s,z-.1,width+.48,h+.37,stone,.06,7)
            else:
                wall.panel(s,z-.11,width+.26,h+.28,"663e32",.06)
                wall.panel(s,z-.14,width+.32,.13,stone,.11)
        if arch:
            wall.arch(s,z,width,h,tint,.13,6)
        else:
            wall.panel(s,z,width,h,tint,.12)
        if fine:
            wall.panel(s,z+h*.59,width,.09,"b49372",.18)

    def balcony(x,y,w,z):
        box(x,y+.69,z-.21,w,1.45,.21,iron)
        rail = front(y+1.38)
        rail.panel(-x,z+.88,w,.13,iron,.05)
        count = round(w/(.74 if fine else 1.57))
        for j in range(count+1):
            u = x-w/2+j*w/count
            rail.panel(-u,z,.08,.93,iron,.04)
            if fine and j<count:
                # Crossed bars between uprights
                for a,b in ((.08,.78),(.78,.08)):
                    v = u+w/count
                    m.quad((v,y+1.42,b),(u,y+1.42,a),
                           (u,y+1.42,a+.11),(v,y+1.42,b+.11),iron)
                if j%3 == 0:
                    m.tri((u,y,z-.9),(u,y+1.32,z-.21),(u,y,z-.21),iron)
        if fine:
            for u in (x-w/2,x+w/2):
                box(u,y+.7,z+.9,.09,1.4,.1,iron)
                for d in (.4,.8,1.2):
                    box(u,y+d,z,.07,.07,.94,iron)

    def peak(x,y,z,w,h,paint):
        m.tri((x+w/2,y,z),(x,y,z+h),(x-w/2,y,z),paint)
        for sign in (-1,1):
            u = x+sign*w/2
            m.quad((x,y+.07,z+h),(u,y+.07,z),
                   (u,y+.07,z+.23),(x,y+.07,z+h+.23),stone)

    # Two long galleries between the raised pavilions
    for x,y,w in [(-11.253,12.513,15.844),(12.221,12.493,15.62)]:
        wall = front(y)
        box(x,y+.13,36.6,w,.56,5.5,zinc)
        m.prism(rectangle(x,y-2.85,w,6.6),42.1,45.7,slate,
                roof=rectangle(x,y-3.7,w,4.45))
        for k in range(7):
            z = 5.4+k*3.96
            balcony(x,y,w-.08,z)
            for j in range(7):
                pane(wall,-x+(j-3)*2.08,z+.23)
        for j in range(7):
            u = x+(j-3)*2.08
            pane(wall,-u,33.72,1.22,2.55,True)
            pane(front(y+.42),-u,37.52,1.11,2.53)
            if fine:
                box(u,y+.4,36.45,.29,.56,.47,stone)
        for offset in (-3.94,3.94):
            u=x+offset
            box(u,y-.66,42.1,3.97,2,2.28,zinc)
            peak(u,y+.36,44.38,4.15,1.14,zinc)
            if fine:
                for sign in (-1,1):
                    v=u+sign*2.08
                    m.quad((v,y+.37,44.45),(v,y-1.75,44.45),
                           (u,y-1.75,45.6),(u,y+.37,45.6),iron)
            for dx in (-.7,.7):
                pane(front(y+.35),-u+dx,42.29,1.13,1.94)
        for z in (32.78,36.94,41.68):
            box(x,y+.34,z,w,.94,.4,zinc)
            box(x,y+.4,z+.4,w,1.07,.16,iron)
        if fine:
            for j in range(20):
                box(x+(j-9.5)*.78,y+.33,32.38,.21,.67,.44,iron)

    wall = front(13.99)
    for x,w in [(-22.284,6.219),(23.627,7.19)]:
        for k in range(8):
            z=5.4+k*3.96
            if k!=5:
                balcony(x,13.99,4.62 if k in (3,4) else w-.06,z)
            for j in (-1,0,1):
                pane(wall,-x+j*1.59,z+.26,.94)
        for z in (23.84,28.73,32.68,36.65):
            box(x,14.1,z,w,.35,.22,stone)
        peak(x,14.16,24.05,5,.79,stone)
        box(x,10.86,42.1,w,6.26,1.62,red)
        peak(x,14,43.72,w,3.18,red)
        peak(x,7.72,43.72,w,3.18,side)
        for sign in (-1,1):
            u=x+sign*w/2
            m.quad((u,14,43.72),(u,7.72,43.72),(x,7.72,46.9),(x,14,46.9),slate)
        pane(wall,-x,38.12,2.72,6.24,True)
        box(x,14.18,37.33,w,.65,.43,zinc)
        wall.panel(-x,38.1,.19,5.86,stone,.22)
        wall.panel(-x,40.92,2.8,.21,stone,.22)

    # Central bay with banded masonry, triple arcade and slate spire
    x=.54
    for k in range(9):
        z=5.4+k*3.96
        if k in (0,1,6):
            balcony(x,13.99,7.69,z)
        else:
            box(x,14.06,z-.24,7.75,.24,.28,stone)
        for dx in (-2.45,-.97,.97,2.45):
            pane(wall,-x+dx,z+.27,.93,2.43,k==0)
        if fine:
            wall.panel(-x,z+.2,.69,2.65,"753b2a")
    box(x,10.76,42.1,6.62,6.46,3.15,red)
    peak(x,14,45.25,6.66,2.37,red)
    for sign in (-1,1):
        m.tri((x+sign*3.33,14,45.25),(x,14,47.62),(x,11,47.62),red)
    for j in (-1,0,1):
        pane(wall,-x+j*1.74,41.97,1.29,3.12,True)
    for z in (37.01,41.22):
        box(x,14.15,z,7.73,.65,.44,zinc)
    m.prism(rectangle(x,10.68,6.65,6.68),45.25,53.8,slate,
            roof=rectangle(x,10.68,.32,.32))
    for u in (-18.67,-3,4.08,19.62):
        height=49.25 if abs(u)<6 else 46.75
        box(u,12.63,36.76,1.06,2.88,height-36.76,red)
        box(u,12.63,height-.62,1.37,3.12,.62,side)
        if fine:
            for dx in (-.38,.38):
                box(u+dx,14.09,37,.13,.19,height-37.6,side)
            box(u,12.63,height, .83,2.51,.07,iron)

    # Shopfronts, canopy and unlettered projecting blade
    for a,b,y,n in [(-25.39,-19.18,14,1),(-19.17,-3.33,12.52,3),
                    (-3.33,4.41,14,2),(4.42,20,12.5,3),(20.04,27.21,14,1)]:
        span=(b-a)/n
        for i in range(n):
            u=a+span*(i+.5)
            front(y).arch(-u,.15,span-.36,4.85,glass("303939"),.1,8 if fine else 4)
            if fine:
                for dx in (-.32,0,.32):
                    box(u+span*dx,y+.2,0,.11,.16,4.17,iron)
                box(u,y+.26,3.6,span,.21,.21,iron)
                box(u-span/2,y+.19,0,.42,.51,5.17,iron)
                box(u-span/2,y+.2,4.43,.73,.62,.51,zinc)
        box((a+b)/2,y+.24,4.84,b-a,.66,.35,iron)
    if fine:
        for u in (-2.33,-.54):
            wall.panel(-u,.23,1.49,3.02,"79563b",.32)
            wall.panel(-u,.53,1.21,2.58,glass("5c5146"),.37)
            box(u,14.43,1.08,.085,.08,.69,stone)
        for u in (-3.21,.39,4.23):
            box(u,14.55,2.48,.28,.28,.56,warm("ffbd76"))
        for u in (6.8,12.2,17.5,23.6,-6,-11.3):
            y=14.03 if u>20 else 12.54
            for dx in (-1,0,1):
                box(u+dx,y+.36,3.98,.18,.12,.12,warm("ffbf73"))
    for u,w,y,d,z,color in [(-1.44,3.9,14,4.75,3.61,"c53338"),
                            (-16.9,7.6,12.56,2.69,3.28,"d99931")]:
        n=13 if w<5 else 1
        for j in range(n):
            v=u-w/2+(j+.5)*w/n
            tint=color if j%2==0 else "fff1da"
            box(v,y+d/2,z,w/n,d,.32,tint)
            box(v,y+d/2,z+.32,w/n,d*.87,.26,tint)
        for dx in (-w/2,w/2):
            box(u+dx,y+d-.1,0,.08,.08,z,iron)
    box(.54,16.22,12.7,.4,1.95,13.61,iron)
    box(.54,16.22,11.13,.46,3.32,1.61,zinc)
    for z in (13,19,25.5):
        box(.54,14.78,z,.18,1.59,.16,iron)

    # Rear rooms, exposed west wall and roof plant
    for a,b,y,n in [(-26.24,-18.7,-12.253,3),(-18.7,19.27,-11.373,15),
                    (19.27,27.22,-12.336,3)]:
        back=m.wall((a,y),(b,y))
        for j in range(n):
            for k in range(11):
                z=5.74+3.54*k
                if k or a!=-18.7:
                    pane(back,(b-a)*(j+.5)/n,z,1.1,2.06)
        box((a+b)/2,y,44.47,b-a,.36,.38,stone)
    west=m.wall((-26.243,11),(-26.243,-12))
    for s in (3.4,5.6,15.8,18):
        for k in range(7):
            pane(west,s,20+3.45*k,1,1.94)
    for u in (13.23,17.39):
        box(u,-9.6,44.8,2.36,2.35,1.75,iron)
        m.column(u,-9.6,46.55,1.78,3.28,"946e50",12)
        m.column(u,-9.6,49.83,1.87,.82,"795944",12,upper=.13)
        if fine:
            for z in (46.88,48.21,49.45):
                m.column(u,-9.6,z,1.82,.09,iron)
    m.prism(rectangle(.48,.72,6.74,5.68),44.8,46.36,glass("789093"),
            roof=rectangle(.48,.72,4.67,.48))
    for u,v,w,d,h in [(22,-8,4.33,5.58,2.49),(15,-5.33,3.26,3.91,3.62),
                      (10,-5,2.65,4.14,2.82),(-14,-6,4.52,3,1.68)]:
        box(u,v,44.8,w,d,h,zinc,top="cec7b9")
        if fine:
            m.column(u,v,44.8+h,1.08,.16,iron)
            m.column(u,v,44.96+h,.66,.1,zinc)
    if fine:
        for j in range(-4,5):
            for sign in (-1,1):
                m.beam((.48+j*.84,.72+sign*2.84,44.85),
                       (.48+j*.58,.72+sign*.24,46.42),.06,zinc,4)
        for u,v in [(-21,3),(-8,-7),(-5,-9),(5,-8),(25,-4)]:
            box(u,v,44.8,.89,1.21,1.21,red)
            box(u,v,46.01,1.08,1.43,.18,stone)
            box(u,v,46.19,.65,1,.07,iron)
        for u in (-15,-11,-7,8,13,17):
            box(u,3.3,42.1,2.5,1.37,.62,"71645c")
            box(u,3.3,42.72,2.38,1.26,.56,"59643d")
