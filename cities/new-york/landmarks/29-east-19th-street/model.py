from art import brick, metal, room_window, glass

PLACE = dict(name="29–33 East 19th Street", group="building",
             at=[-73.98911716, 40.73837622], angle=-28.888266,
             view=[0, -14, 21, 19.92, 41, 73], frame=320,
             replace=[[0, 0, 3, 3]])

stone, rose, ivory, shadow = "d6bda4", "c99780", "f0dcc0", "967762"
iron, bronze = metal("55605a"), metal("353535")
membrane = "e6e3d8"
F = -13.472


def build(m):
    fine = m.detail
    # Small return against the projecting west jamb of 890 Broadway.
    ring = [(-9.17,F),(9.277,F),(9.277,13.471),(-9.277,13.471),
            (-9.277,-13.38),(-9.17,-13.38)]
    m.prism(ring,0,38.4,brick("976c5d"),cap=membrane)

    def relief(x,z,w,h,d,c,back=-.025):
        # Open back for attached mouldings.
        panel(x,z,w,h,d,c)
        a,b=x-w/2,x+w/2
        y,v=F-d,F-back
        m.quad((a,v,z),(a,y,z),(a,y,z+h),(a,v,z+h),c)
        m.quad((b,y,z),(b,v,z),(b,v,z+h),(b,y,z+h),c)
        m.quad((a,y,z+h),(b,y,z+h),(b,v,z+h),(a,v,z+h),c)
        m.quad((a,v,z),(b,v,z),(b,y,z),(a,y,z),c)

    def panel(x,z,w,h,d,c):
        y=F-d
        m.quad((x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h),c)

    # Projecting end bays and recessed pink central field.
    for x,w,d in [(-7.33,3.66,.24),(0,11,.085),(7.33,3.66,.24)]:
        for low,high,c in [(0,15,stone),(15,28.05,rose),(28.05,38.4,"dccab8")]:
            relief(x,low,w,high-low,d,c)
    for z,d,h in [(5.45,.4,.19),(10.03,.56,.34),(14.74,.49,.29),
                  (28.03,.58,.33),(32.62,.47,.26),(37.19,.52,.29)]:
        relief(.04,z,18.4,h,d,ivory)
        if fine:
            relief(.04,z-.16,18.38,.16,d-.09,shadow)
            relief(.04,z+h,18.4,.09,d+.1,stone)
    # Paired classical entrances with recessed tympana.
    for x in (-7.33,7.33):
        relief(x,0,1.91,3.73,.302,bronze)
        relief(x,.22,1.52,3.28,.34,glass("344148"),.29)
        relief(x,2.44,1.65,.15,.41,bronze)
        for s in (-1,1):
            relief(x+s*1.1,0,.3,3.95,.48,ivory)
            if fine:
                relief(x+s*1.36,3.47,.22,.8,.6,stone)
                relief(x+s*.66,.24,.09,2.16,.392,bronze)
        relief(x,3.71,2.52,.28,.5,ivory)
        relief(x,4.22,3.44,.18,.69,ivory)
        a,b,c=(x-1.72,F-.43,4.4),(x+1.72,F-.43,4.4),(x,F-.43,5.24)
        m.tri(a,b,c,shadow)
        for p in (a,b):
            m.beam(p,c,.125,ivory,6)
        if fine:
            for i in range(-3,4):
                m.beam((x+i*.31,F-.46,3.85),(x+i*.31,F-.55,3.85),.074,stone,8)

    # Iron storefront, narrow side doors and central display.
    relief(0,0,10.97,4.83,.16,bronze)
    for x,w in [(-4.63,1.3),(-2.76,2.19),(0,3.03),(2.76,2.19),(4.63,1.3)]:
        relief(x,.2,w,4.4,.19,glass("405052"),.15)
        if fine:
            relief(x,3.4,w,.13,.25,bronze)
            if abs(x)>4:
                relief(x,2.64,w,.11,.26,bronze)
    relief(0,4.8,11,.64,.39,iron)
    if fine:
        for x in (-3.99,-1.28,1.28,3.99):
            m.beam((x,F-.36,5.12),(x,F-.48,5.12),.21,"849083",8)
        for x in (-8.86,-5.83,5.83,8.86):
            for j in range(17):
                panel(x,.14+j*.566,.58,.506,.27,"dfc9b0")
        for x in (-7.34,-4.12,-1.37,1.37,4.12,7.34):
            for j in range(7):
                panel(x,10.51+.57*j,3.59 if abs(x)>5 else 2.71,.519,.27 if abs(x)>5 else .115,"ddc7b0")

    for i,x in enumerate((-7.33,-4.125,-1.375,1.375,4.125,7.33)):
        end = i in (0,5)
        for floor,(z,h) in enumerate([(5.82,3.72),(10.76,3.25),(15.58,3.16),
                                      (20.12,3.02),(24.51,2.96),(28.91,3.04),(33.42,3.23)],2):
            shop = floor==2 and not end
            w = 2.52 if shop else 1.8 if end else 1.69
            d = .35 if end else .21
            tint = room_window(("35444e","485963","3f505e")[(i+floor)%3],x,F,z)
            relief(x,z-.08,w+.17,h+.16,d,iron if shop else "59483e")
            panel(x,z,w,h,d+.026,tint)
            if fine:
                panel(x,z+h*(.79 if floor==2 else .49),w+.06,.092,d+.043,bronze)
                if floor!=2:
                    for s in (-1,1):
                        panel(x+s*(w/2+.111),z-.08,.086,h+.16,d+.018,stone)
                if end or floor>=7:
                    relief(x,z+h+.12,w+.53,.16,d+.18,ivory)
                if floor==7:
                    relief(x,z+h-.05,.33,.51,d+.24,stone)
            if not shop:
                relief(x,z-.23,w+.48,.16,d+.165,stone)
            if floor in (5,6) and not end:
                relief(x,z-1.03,1.99,.74,.18,shadow)
                relief(x,z-.94,1.81,.55,.26,stone)
                if fine:
                    panel(x,z-.84,1.34,.35,.285,"b78769")
    for x in (-2.75,0,2.75):
        relief(x,5.65,.26,4.26,.33,iron)
        if fine:
            relief(x,9.47,.47,.38,.405,iron)
            relief(x,5.67,.39,.33,.395,iron)
    for x in (-5.42,-2.75,0,2.75,5.42):
        relief(x,15.04,.62,12.62,.315,"d6a590")
        relief(x,27.53,.91,.34,.46,stone)
        relief(x,33,.56,4.05,.33,stone)
        if fine:
            panel(x,33.55,.29,2.98,.355,shadow)
            for s in (-1,1):
                m.beam((x+s*.29,F-.37,27.62),(x+s*.29,F-.53,27.62),.186,ivory,8)
            relief(x,15.08,.82,.29,.434,stone)
    # Two-window balcony with three projecting corbels.
    for x in (-2.75,0,2.75):
        relief(x,13.42,.33,1.51,.68,stone)
        relief(x,14.29,.46,.55,1.03,ivory)
    relief(0,14.88,6.14,.37,1.24,ivory)
    relief(0,15.25,6.01,.67,1.15,iron,.93)
    relief(0,15.92,6.22,.14,1.25,stone,.84)
    for x in (-2.93,2.93):
        relief(x,15.25,.23,.81,1.22,stone)
    if fine:
        for i in range(-9,10):
            relief(i*.294,15.29,.094,.59,1.19,"98866d",1.11)
    for i in range(20):
        relief(-8.55+i*.9,37.48,.34,.47,1.02,stone)
    relief(.04,37.95,18.39,.27,1.18,ivory)
    relief(.04,38.22,18.39,.3,1.29,"b3a592")
    if fine:
        for i in range(50):
            relief(-8.82+i*.36,36.99,.17,.2,.45,ivory)

    # East shutter openings and infilled stack, secondary yard sash.
    for j in range(6):
        z=11.07+j*4.44
        m.box(9.32,3,z,.12,3.35,2.76,room_window("455059",9.3,3,z))
        m.box(9.4,3.81,z,.12,1.69,2.76,iron)
        if fine:
            m.box(9.31,-4.5,z,.1,3.35,2.76,brick("896155"))
            for y in (-4.5,3):
                for h in (-.12,2.76):
                    m.box(9.36,y,z+h,.21,3.61,.12,shadow)
        for x in (-7,-4.2,-1.4,1.4,4.2,7):
            m.quad((x+.695,13.50,z),(x-.695,13.50,z),(x-.695,13.50,z+2.64),
                   (x+.695,13.50,z+2.64),room_window("495762",x,13.5,z))
            if fine:
                m.box(x,13.54,z-.15,1.66,.2,.15,stone)
                m.quad((x+.7,13.52,z+1.23),(x-.7,13.52,z+1.23),
                       (x-.7,13.52,z+1.33),(x+.7,13.52,z+1.33),bronze)

    # CityGML service rooms translated into the footprint frame.
    for path,h in [
        ([(5.73,-8.94),(9.27,-8.94),(9.27,-.44),(5.04,-.44),(5.04,-6.9),(5.73,-6.9)],41.3),
        ([(-9.26,-7.19),(-6.88,-7.19),(-6.88,-3.21),(-5.37,-3.21),(-5.37,1.89),(-9.26,1.89)],40.8)]:
        m.prism(path,38.4,h,"998579",cap=membrane)
    m.box(.47,8.35,38.4,10.75,3.52,3.4,"a79c8e",top=membrane)
    for x in (-9.13,9.13):
        m.box(x,0,38.4,.27,26.94,.49,"ae9583")
    m.box(0,13.33,38.4,17.99,.27,.49,"ae9583")
    for x,y,w,d in [(-2.6,-3.8,3.2,2.6),(1,1.7,2.32,1.85),(1.74,-4,4.81,2.56)]:
        m.box(x,y,38.4,w,d,.58,iron,top="829795")
        if fine:
            for s in (-.46,0,.46):
                m.box(x+s*w,y,38.98,.095,d,.08,"d5d4c8")
    for j in range(3):
        m.box(-6+j*1.28,-9.6,38.4,1.13,2.15,1.14,"aaa89d")
        m.column(-6+j*1.28,-9.6,39.54,.45,.14,iron,8)
    for x,y,r,z,h in [(.35,8.32,2.07,41.8,3.49),(-7.3,3.64,1.35,38.4,3.17)]:
        n=16 if fine else 10
        for s in (-1,1):
            for t in (-1,1):
                m.box(x+s*r*.55,y+t*r*.55,z,.23,.23,1.13,bronze)
        m.column(x,y,z+1.12,r+.05,.24,iron,n,cap=False)
        # Full underside to the support plate.
        from math import sin, cos, tau
        m.cap([(x+(r+.05)*cos(i*tau/n),y+(r+.05)*sin(i*tau/n)) for i in range(n)],z+1.12,iron)
        m.column(x,y,z+1.36,r,h,"a47752",n,cap=False)
        if fine:
            for u in (.13,.5,.87):
                m.column(x,y,z+1.36+h*u,r+.03,.086,iron,n,cap=False)
        m.column(x,y,z+1.36+h,r+.09,.81,"826b54",n,upper=.12)
