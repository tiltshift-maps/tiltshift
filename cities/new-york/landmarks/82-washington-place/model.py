"""Washington Place, street along the positive Y edge."""
from math import sin, pi
from art import brick, metal, glass, room_window, lit

PLACE = dict(name="82 Washington Place", group="building",
             at=[-74.00015476, 40.73191358], angle=-32.8191575,
             replace=[[0, 0, 1.6, 1.6]], view=[0, 10.8, 9.3, 20.18, 40, -164],
             frame=390)

# Survey in the street frame, clockwise from the east end of the facade.
PLAN = [(10.091,12.429),(10.092,4.898),(3.816,4.898),(3.816,1.666),
        (4.81,1.666),(5.403,.734),(5.404,-1.824),(4.811,-2.714),
        (3.607,-2.714),(3.607,-5.039),(6.106,-5.038),(6.106,-4.466),
        (10.093,-4.466),(10.093,-12.367),(-10.076,-12.367),(-10.076,-4.404),
        (-6.186,-4.404),(-6.186,-5.043),(-3.696,-5.043),(-3.696,-2.714),
        (-4.662,-2.714),(-5.389,-1.586),(-5.389,.668),(-3.977,1.96),
        (-3.977,4.898),(-10.077,4.898),(-10.078,12.429)]
STONE, LIGHT, SHADE = "c4ac8c", "e0cbac", "927963"
IRON, TIN = metal("302e32"), metal("575456")
WINE = brick("815451")
SILLS = [1.43, 4.65, 7.91, 11.05, 14.22, 17.64]
F = 12.429


def crown(m, x):
    # Solid tympanum with a swept projecting lip and radial run of blocks.
    n = 14 if m.detail else 8
    for i in range(n):
        def edge(j, y, dz=0):
            return x+4.6*(j/n-.5), y, 20.17+1.16*sin(pi*j/n)+dz
        for y, d, yy, dd, paint in [
            (12.25,0,13.41,0,TIN), (13.41,0,13.41,.21,IRON),
            (13.41,.21,12.25,.21,TIN), (12.25,.21,12.25,0,TIN)]:
            m.quad(edge(i,y,d),edge(i,yy,dd),edge(i+1,yy,dd),edge(i+1,y,d),paint)
        a,b = edge(i,13.04),edge(i+1,13.04)
        m.quad((b[0],13.04,19.94),(a[0],13.04,19.94),a,b,TIN)
        m.quad((a[0],12.34,19.94),(b[0],12.34,19.94),edge(i+1,12.34),edge(i,12.34),TIN)
        if m.detail and i%2:
            m.box(*edge(i,13.17,-.24),.21,.43,.29,IRON)
    for j in (0,n):
        a = edge(j,12.25)
        m.box(a[0],12.84,19.92,.26,1.19,.51,TIN)


def build(m):
    box = m.box
    ring = PLAN[::-1]
    m.prism(ring,0,20.42,brick("987360"),cap="e1dcd0")
    front = m.wall(PLAN[0],PLAN[-1])
    def face(x,z,w,h,c,out):
        assert w > 0 and h > 0
        front.panel(10.091-x,z,w,h,c,out)

    face(0,0,20.14,7.43,STONE,.027)
    face(0,7.43,20.14,12.39,WINE,.027)
    for z,w,d,h,c in [(1.16,20.13,.39,.16,LIGHT),(4.26,20.12,.48,.15,LIGHT),
                      (6.85,20.11,.42,.63,STONE),(7.48,20.14,.77,.22,SHADE),
                      (16.36,20.1,.4,.66,STONE),(17.02,20.14,.56,.15,LIGHT),
                      (19.46,20.11,.55,.29,TIN),(19.91,20.14,1.13,.37,IRON),
                      (20.28,20.15,1.3,.2,TIN)]:
        box(0,F+.14,z,w,d,h,c)

    for sign in (-1,1):
        x = sign*4.69
        # Shallow chamfered oriels with separate stringcourses.
        def bay(z,top,w,out,paint):
            poly = [(x-w,12.38),(x+w,12.38),(x+w,12.56),
                    (x+w-.32,F+out),(x-w+.32,F+out),(x-w,12.56)]
            m.prism(poly,z,top,paint,bottom=True)
        bay(.12,7.53,2.42,.52,STONE)
        bay(7.53,19.95,2.41,.52,WINE)
        for z,h,d,c in [(1.17,.15,.63,LIGHT),(4.24,.19,.68,LIGHT),
                        (6.86,.57,.61,STONE),(7.43,.25,.83,SHADE),
                        (10.09,.1,.6,LIGHT),(13.22,.11,.6,LIGHT),
                        (16.31,.48,.66,STONE),(16.79,.43,1.02,SHADE),
                        (17.22,.15,1.09,LIGHT),(19.37,.28,.71,TIN),
                        (19.65,.4,.86,IRON)]:
            if m.detail or h>.16:
                bay(z,z+h,2.51,d,c)
        for side in (-1,1):
            face(x+side*1.99,7.68,.19,11.68,STONE,.55)
        face(sign*9.8,7.72,.38,11.7,STONE,.085)
        crown(m,x)
        if m.detail:
            for j in range(14):
                face(sign*9.54,7.81+.81*j,.18,.39,STONE,.08)
            for j in range(4):
                u=x+(j-1.5)*1.28
                box(u,13.21,15.99,.23,.58,.68,STONE)
                box(u,13.26,16.57,.34,.56,.2,LIGHT)
            for j in range(8):
                box(x+(j-3.5)*.54,13.05,7.25,.25,.26,.21,LIGHT)
            for j in range(8):
                face(sign*8.52,1.44+j*.34,2.73,.035,SHADE,.06)
                face(x,1.44+j*.34,4.13,.035,SHADE,.56)
    if m.detail:
        for j in range(32):
            box((j-15.5)*.616,12.88,19.58,.25,.47,.4,TIN)

    # Single, narrow-wide-narrow, pair, narrow-wide-narrow, single.
    for floor,z in enumerate(SILLS):
        h = [2.02,1.98,1.98,1.97,1.87,1.51][floor]
        for s in (-1,1):
            for u,w in [(8.54,1.02),(6.13,.67),(4.69,1.02),(3.25,.67),(1,1)]:
                if floor==0 and u==1:
                    continue
                x = s*u
                out = .61 if 3<u<7 else .13
                pane = room_window("466073",x,F+out,z)
                face(x,z,w,h,IRON,out)
                face(x,z+.08,w-.14,h-.16,pane,out+.035)
                if m.detail:
                    face(x,z+h*.52,w,.075,IRON,out+.07)
                    box(x,F+out-.06,z-.105,w+.16,.32,.105,LIGHT)
                    box(x,F+out-.08,z+h,w+.09,.26,.085,SHADE)
                    if floor==0 or (u in (1,8.54) and floor in (2,3)):
                        for k in (-1,0,1):
                            face(x+k*.34,z+h+.09,.32,.44 if k==0 else .27,LIGHT,out+.025)
                if floor==0:
                    face(x,.24,w*.8,.61,IRON,out)
                    if m.detail:
                        face(x,.3,w*.8-.09,.48,glass("344046"),out+.04)

    # Recessed-looking vestibule, stoop, lamps and stone balcony.
    for j in range(5):
        box(0,13.95-j*.32,0,3.16,.32,(j+1)*.153,SHADE)
    face(0,.76,1.93,2.72,IRON,.16)
    for s in (-1,1):
        face(.44*s,.91,.77,2.3,glass("403d36"),.2)
        box(1.57*s,12.72,.64,.38,.68,3.82,STONE)
        box(1.57*s,13.04,3.66,.32,.72,.79,SHADE)
        box(1.57*s,13.78,0,.3,.71,1.15,STONE)
        m.column(1.57*s,13.77,1.15,.055,.93,IRON,6)
        box(1.57*s,13.77,2.08,.19,.19,.29,lit("ffdf98"))
        box(1.57*s,13.77,2.37,.24,.24,.09,IRON)
        box(s*5.83,13.55,1.02,8.23,.08,.08,IRON)
        for j in range(37 if m.detail else 11):
            box(s*(1.75+j*8.15/(36 if m.detail else 10)),13.55,0,.045,.045,1.04,IRON)
    face(0,3.47,2,.21,IRON,.17)
    box(0,13.03,4.39,4.12,1.45,.24,SHADE)
    box(0,13.56,5.39,3.59,.28,.16,STONE)
    for j in range(11):
        box((j-5)*.33,13.56,4.63,.25 if j%5==0 else .112,.19,.76,LIGHT)

    for i,z in enumerate([4.63,7.72,10.88,14.05,17.46]):
        if i:
            box(0,13.08,z-.105,3.76,1.46,.105,IRON)
            box(0,13.75,z+.87,3.76,.07,.075,IRON)
            count = 18 if m.detail else 6
            for j in range(count+1):
                box(-1.84+j*3.68/count,13.75,z,.046,.05,.87,IRON)
            for s in (-1,1):
                box(s*1.84,13.06,z+.865,.06,1.35,.07,IRON)
        if i<4:
            rise = [3.09,3.16,3.17,3.41][i]
            for y in (13.04,13.61):
                m.beam((.84,y,z),(-.92,y,z+rise),.083,IRON,4)
            for j in range(1,12 if m.detail else 6):
                f=j/(12 if m.detail else 6)
                box(.84-1.76*f,13.325,z+rise*f,.21,.59,.067,IRON)

    # Fenestration facing the yard and the two open courts.
    for idx,count in [(1,3),(2,2),(5,2),(8,1),(9,1),(11,2),(13,10),
                      (15,2),(17,1),(18,1),(21,2),(23,2),(24,3)]:
        wall=m.wall(PLAN[idx+1],PLAN[idx])
        pitch=wall.length/count
        w=min(.99,pitch*.64)
        assert w>.12
        for j in range(count):
            a=(j+.5)*pitch
            for z in SILLS:
                paint=room_window("475764",*wall.pt(a,z))
                wall.panel(a,z,w,1.69,paint,.065)
                if m.detail:
                    wall.panel(a,z-.07,w+.12,1.84,IRON,.032)
                    wall.panel(a,z+.82,w,.065,IRON,.1)
                    wall.box(a,z-.13,w+.17,.23,.105,STONE,.03)

    # Pale roofing, coping and a small rear skylight group.
    for p,q in zip(ring,ring[1:]+ring[:1]):
        wall=m.wall(p,q)
        wall.box(wall.length/2,20.42,wall.length,.16,.35,"b9ac9a",-.08)
    box(-.2,-4.12,20.42,6.98,2.03,.7,"aaa49a")
    for j in range(3):
        x=-2.48+2.28*j
        box(x,-4.12,21.12,2.09,1.9,.11,TIN if j!=1 else "dfdaca")
        if m.detail and j!=1:
            for k in range(3):
                box(x+(k-1)*.61,-4.12,21.23,.54,1.68,.055,glass("56646a"))
    for x,y in [(-6,-10.84),(-1.6,-6.54),(1.37,-6.54),(3.3,5.49),(-3.31,5.49)]:
        box(x,y,20.42,.68,.89,.87,brick("927569"))
        box(x,y,21.29,.8,1,.14,"c9c1ae")
