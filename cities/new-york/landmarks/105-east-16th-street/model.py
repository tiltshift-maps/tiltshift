"""105–107 East 16th. Local x follows the street toward Irving Place."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="105 East 16th Street", at=[-73.98859041, 40.73586826],
             angle=-29.05969, group="building", view=[0, -7, 21, 19.28, 46, 23], frame=370,
             detail=58, replace=[[0, 0, 2, 2]])

W, E, F, R = -7.395, 7.806, -14.603, 16.089
stone, ledge = ashlar("c6ae8c"), "e1caab"
buff, side = brick("ab815b"), brick("af9278")
bronze, patina = metal("443936"), metal("609687")


def build(m):
    plan = [(W,F), (E,F), (E,12.946), (.207,12.946), (.207,R), (W,R)]
    # Leave a rebate only at the projection of the western coping.
    for a,b,x in [(0,22.09,W), (22.09,22.20,-7.355), (22.20,37.6,W)]:
        ring = plan if x == W else plan+[(W,-1.905),(x,-1.905),(x,-12.52),(W,-12.52)]
        m.prism(ring, a, b, side, cap="696363" if b == 37.6 else False)
    face = m.wall(plan[0],plan[1])
    face.panel(7.6,0,15.2,9.7,stone)
    face.panel(7.6,9.7,15.2,27.9,buff)
    # Rusticated infill between two low pointed arches.
    face.panel(7.6,0,8.4,5.64,ashlar("a1876a"),.08)
    for s in (5.18,10.02):
        face.panel(s,0,1.87,2.88,bronze,.14)
        face.panel(s,.24,1.54,2.35,glass("344346"),.17)
    face.panel(7.6,3.86,3.05,.57,glass("394344"),.14)
    if m.detail:
        for i in range(12):
            face.panel(7.6,.43+i*.45,8.38,.042,"756049",.11)
    for s in (1.76,13.44):
        for sign in (-1,1):
            face.box(s+sign*1.48,0,.33,.34,5.45,stone,.18)
            face.box(s+sign*1.48,0,.42,.46,.85,"968571",.22)
            a,b=s+sign*1.34,s+sign*.52
            for u,v,h,j in [(a,b,3.54,4.06),(b,s,4.06,4.25)]:
                if u>v:
                    u,v,h,j=v,u,j,h
                face.panel((u+v)/2,0,v-u,3.53,bronze,.12)
                for low,high,tint in [(3.53,None,bronze),(None,.18,ledge)]:
                    m.quad(face.pt(u,low or h,.13),face.pt(v,low or j,.13),
                           face.pt(v,j+(high or 0),.13),face.pt(u,h+(high or 0),.13),tint)
            face.panel(s+sign*.53,.22,.95,2.66,glass("334750"),.19)
            if m.detail:
                face.box(s+sign*.91,5.13,.31,.43,.56,stone,.3)
                face.box(s+sign*.91,5.6,.4,.57,.18,ledge,.36)
                face.box(s+sign*.13,1.02,.052,.09,.7,"d8ae66",.26)
        face.box(s,4.18,.32,.34,.53,ledge,.23)
        face.box(s,5.72,2.62,.64,.22,ledge,.29)
        face.panel(s,3,2.37,.42,glass("526467"),.2)
    for z,d,h,col in [(9.31,.46,.32,stone),(9.63,.69,.19,ledge),
                       (36.75,.42,.24,stone),(37,.87,.28,ledge),(37.31,.96,.14,bronze)]:
        face.box(7.6,z,15.19,d,h,col,d*.45)
    for s in (.29,3.13,12.07,14.91):
        face.box(s,9.8,.55,.29,27,buff,.16)
        face.box(s,35.87,.68,.48,.93,stone,.24)
        face.box(s,37.45,.65,.55,1.22,stone,.17)
        face.box(s,38.67,.76,.63,.16,ledge,.17)
        if m.detail:
            for dx in (-.14,.14):
                face.panel(s+dx,10,.07,25.83,"c69f77",.33)
                face.box(s+dx,36.13,.14,.13,.57,ledge,.52)
    for s in (1.71,7.6,13.49):
        w = 7.93 if s==7.6 else 2.12
        face.box(s,37.46,w,.42,.94,patina,.1)
        face.box(s,38.4,w,.54,.12,metal("89b5a1"),.12)
        if m.detail:
            n=6 if w>3 else 2
            for i in range(n):
                u=s+w*((i+.5)/n-.5)
                face.panel(u,37.6,w/n-.16,.53,"426961",.34)
                face.box(u,36.48,.21,.63,.52,stone,.39)
                m.quad(face.pt(u-.32,37.86,.38),face.pt(u,37.63,.38),
                       face.pt(u+.32,37.86,.38),face.pt(u,38.09,.38),patina)
    for row in range(8):
        z = 6.02 if not row else 10.31+(row-1)*3.84
        for i,s in enumerate((1.71,4.32,5.96,7.6,9.24,10.88,13.49)):
            outer=i in (0,6)
            h=2.84 if not row else 2.39 if outer else 2.63
            w=1.56 if outer else 1.64
            face.panel(s,z-.09,w,h+.18,bronze,.09)
            face.panel(s,z,w-.16,h,room_window("57717b",*face.pt(s,z)),.12)
            if m.detail:
                face.panel(s,z+h*.655,w-.13,.085,bronze,.155)
                face.panel(s,z+h-.05,w-.13,.05,"302924",.16)
                if outer:
                    face.box(s,z-.2,1.82,.32,.15,ledge,.18)
                    face.box(s,z+h+.1,1.8,.18,.15,"886343",.14)
        face.box(7.6,z-.23,8.32,.32,.14,stone,.18)
        if m.detail and 0<row<7:
            for i in range(5):
                s=4.32+i*1.64
                face.panel(s,z+2.89,1.46,.54,"876445",.09)
                face.panel(s,z+2.96,1.31,.4,buff,.13)

    # Rear return, the two different back walls and exposed west masonry.
    for a,b,n in [(2,3,3),(3,4,1),(4,5,3),(5,0,5)]:
        wall=m.wall(plan[a],plan[b])
        for row in range(8):
            z=6.39+row*3.84
            bays=[(i+.5)*wall.length/n for i in range(n)]
            if a==5:
                bays=[2.6,5.05,9.7,12.18,15.37]
                if row>=5:
                    bays += [19.75,22.14]
            for s in bays:
                wall.panel(s,z,1.28,2.32,bronze,.045)
                wall.panel(s,z+.08,1.1,2.14,room_window("536972",*wall.pt(s,z)),.075)
                if m.detail:
                    wall.panel(s,z+1.44,1.14,.08,bronze,.11)
                    wall.box(s,z-.12,1.45,.19,.12,stone,.09)
    for a,b in zip(plan[1:],plan[2:]+plan[:1]):
        wall=m.wall(a,b)
        wall.box(wall.length/2,37.6,wall.length,.2,.52,side,-.1)
    roof(m)


def roof(m):
    # Garden deck facing 16th, with the long penthouse along the west.
    m.box(.2,-10.8,37.6,14.4,6.5,.11,"947765")
    m.box(-4.65,1,37.6,4.87,17.6,3.1,brick("896350"),top="8a7970")
    m.box(-4.65,1,40.7,5,17.8,.16,"b5957c")
    front=m.wall((-7.085,-7.8),(-2.215,-7.8))
    for s in (.89,1.92,2.95,3.98):
        front.panel(s,38.08,1.03,2.18,bronze)
        front.panel(s,38.16,.91,2,room_window("50727a",*front.pt(s,38.16)),.08)
        if m.detail:
            front.panel(s,39.65,.93,.08,bronze,.12)
    for y in (-6,-4,-2,0,2,4,6,8):
        m.wall((-2.215,-7.8),(-2.215,9.8)).panel(y+7.8,38.12,1.56,2.08,
                                                room_window("46626a",-2.2,y,38))
    for y in (-5.5,3.1,8):
        m.box(-4.7,y,40.86,2.06,1.82,.23,metal("4d5451"),top=glass("748d94"))
    m.box(-4.37,12.58,37.6,4.4,4.4,2.53,"bdad95")
    for s in (-1,1):
        x=-4.37+s*2.34
        m.quad((x,12.58-s*2.38,40.1),(x,12.58+s*2.38,40.1),
               (-4.37,12.58+s*2.38,41.21),(-4.37,12.58-s*2.38,41.21),"665d56")
    for s in (-1,1):
        y=12.58+s*2.2
        m.tri((-4.37+s*2.2,y,40.13),(-4.37-s*2.2,y,40.13),(-4.37,y,41.21),"bdad95")
        m.wall((-4.37+s*2.2,y),(-4.37-s*2.2,y)).panel(2.2,38.2,2.7,1.5,glass("445c62"))
    m.box(1.06,1.86,37.6,5.15,13,3.55,brick("8b6553"),top="9a8e80")
    for y,r,h in [(-.8,1.67,3.33),(4.18,2.15,4.33)]:
        for dx in (-1,1):
            for dy in (-1,1):
                m.box(1+dx*r*.61,y+dy*r*.61,41.15,.2,.2,1.17,bronze)
        m.column(1,y,42.26,r+.1,.16,bronze,16)
        m.column(1,y,42.42,r,h,"997152",16,cap=False)
        if m.detail:
            for i in range(5):
                m.column(1,y,42.6+i*(h-.34)/4,r+.035,.065,bronze,16,cap=False)
        m.column(1,y,42.42+h,r+.12,r*.49,"b48c6c",16,upper=.075)
    m.box(5.34,7.51,37.6,2.5,4.5,2.3,"736960",top="978d83")
    for x,y in [(4.62,-3),(5.81,3.21),(-6.3,-9.45)]:
        m.box(x,y,37.6,.87,.88,2.13,brick("995d42"))
        m.box(x,y,39.73,1,1,.14,"ceb99b")
        m.column(x,y,39.87,.23,.56,bronze,8)
    for x,y in [(-5,-13),(-2,-13),(2,-13),(5,-13),(6,-9),(6,-6),(-1,-6)]:
        m.box(x,y,37.6,1.51,.83,.59,"705248")
        m.ellipsoid(x,y,38.46,1,.61,.67,"536744",7,3)
        if m.detail:
            m.ellipsoid(x+.38,y,38.77,.51,.41,.75,"758046",7,3)
