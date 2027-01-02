"""15 Madison Square North, with the park at local -Y."""
from art import ashlar, brick, glass, metal, room_window, rectangle

PLACE = dict(name="15 Madison Square North", group="building",
             at=[-73.98699867, 40.743355], angle=-29.08,
             view=[0, -6, 41, 18.55, 61, 10], detail=52,
             replace=[[0, 0, 3, 3]])

W, E, S, N = -12.865, 12.56, -29.215, 28.92
stone = ashlar("e4d4ba")
buff = brick("cfaf84")
red = brick("a36951")
trim = "efdeb9"
shadow = "987757"
iron = metal("384142")
copper = metal("63958a")
deck = "c7bdab"


def build(m):
    # Two returns on the east rise only as far as the 15th floor.
    def outline(a, b):
        return [(W,S),(E,S),(E,a),(7.825,a),(7.825,b),(E,b),(E,N),
                (W,N),(W,7.525),(-8.535,7.525),(-8.535,-12.985),(W,-12.985)]

    m.prism(outline(-7.175,7.83), 0, 62.8, red, cap=False)
    m.prism(outline(-12.67,13.21), 62.8, 83, red, deck)
    for y,d in [(-9.9225,5.495),(10.52,5.38)]:
        m.cap(rectangle(10.1925,y,4.735,d),62.8,"99948b")
        m.box(12.41,y,62.8,.3,d,.55,stone)

    def arc(w,x,z,width,rise,paint,out):
        # Shallow segmental heads with radial joints.
        def point(i,extra):
            t = i/4-1
            return w.pt(x+t*width/2,z+rise*(1-t*t)+extra,out)
        for i in range(8):
            m.quad(point(i,0),point(i+1,0),point(i+1,.25),point(i,.25),paint)

    for front in (True, False):
        wall = m.wall((W,S),(E,S)) if front else m.wall((E,N),(W,N))
        c = wall.length/2
        p, b = wall.panel, wall.box
        def ledge(z,h,d,tint):
            b(c,z,wall.length,d,h,tint,d*.46)

        p(c,0,wall.length,15.15,stone,.025)
        p(c,15.15,wall.length,67.85,buff,.025)
        for z,h,d,t in [(6,.3,.36,stone),(14.8,.48,.64,stone),
                        (18.75,.23,.32,trim),(70.35,.48,.73,stone),
                        (82.2,.8,.6,copper),(83,.45,1.14,copper)]:
            ledge(z,h,d,t)
        if m.detail:
            for z in (14.62,70.16,82):
                ledge(z,.17,.44,shadow)
            for i in range(34):
                b((i+.5)*wall.length/34,82.56,.23,.54,.43,trim,.51)

        for x in (-12.24,-8.65,-2.88,2.88,8.65,12.24):
            u=c+x
            b(u,6.3,.77,.29,8.5,stone,.17)
            b(u,15.28,.83,.34,55.07,buff,.18)
            b(u,70.83,.88,.43,11.37,stone,.21)
            if m.detail:
                for z in (13.98,69.37,81.42):
                    b(u,z,1.14,.46,.57,trim,.23)
                    b(u,z+.57,1.37,.58,.18,stone,.29)
                for sign in (-1,1):
                    p(u+sign*.33,19,.085,49.9,trim,.37)
                b(u,67.7,.5,.48,1.67,stone,.25)
                b(u,15.8,.61,.48,1.04,trim,.25)

        for offset in (-10.38,-5.76,0,5.76,10.38):
            x=c+offset
            end=abs(offset)>9
            lobby=front and offset==0
            width=1.95 if end else 4.18
            p(x,0 if end or lobby else .65,width,4.37 if end else 4.94,iron,.075)
            p(x,.19 if lobby or end else .87,width-.31,3.83 if end else 4.49,
              glass("365252"),.115)
            if m.detail:
                for side in (-1,1):
                    b(x+side*(width/2+.13),0,.25,.32,4.36 if end else 5.54,stone,.15)
                    if not end:
                        p(x+side*.94,.82,.095,4.64,iron,.18)
                p(x,2.73 if end else 3.93,width,.14,iron,.17)
                if lobby or end:
                    p(x,0,.11,2.84,iron,.18)
                if end:
                    arc(wall,x,4.27,2.52,.46,trim,.36)
                    b(x,5.32,2.56,.44,.18,trim,.22)

            for f in range(1,20):
                z=6.99+4*f-4
                special=f in (1,2) or f>=17
                count=1 if end else 3 if special else 2
                span=1.57 if end else 4.1
                h=2.9 if special else 2.52
                if f==19:
                    h=2.36 if end else 1.73
                if m.detail:
                    p(x,z-.16,span+.35,h+.34,shadow,.063)
                    p(x,z-.1,span+.2,h+.2,trim,.088)
                    b(x,z-.21,span+.36,.25,.16,stone,.15)
                    if not end and 3<=f<16:
                        for dz in (.38,.66):
                            p(x,z+h+dz,3.82,.12,trim,.09)
                for i in range(count):
                    center=x+span*((i+.5)/count-.5)
                    size=span/count-(.12 if special else .23)
                    pane=room_window("526974",*wall.pt(center,z))
                    p(center,z,size,h,pane,.13)
                    if f==19 and not end:
                        # Continue each light through the curved head.
                        def head(t, upper):
                            dx=center-x+t*size
                            return wall.pt(x+dx,z+h+upper*(1.17-.25*dx*dx),.13)
                        for t in (-.5,0):
                            m.quad(head(t,0),head(t+.5,0),head(t+.5,1),head(t,1),pane)
                    if m.detail:
                        p(center,z+h*.67,size,.092,iron if special else trim,.16)
                if not end and f in (2,16,19):
                    if f==19:
                        arc(wall,x,z+h,4.38,1.19,trim,.35)
                        if m.detail:
                            arc(wall,x,z+h+.27,4.63,1.19,shadow,.32)
                            b(x,z+h+1.18,.42,.5,.52,stone,.31)
                    else:
                        arc(wall,x,z+h+.05,4.72,.49,trim,.22)
            if not end:
                for sign in (-1,1):
                    for z,h in [(6.3,7.48),(70.85,9.73)]:
                        b(x+sign*.69,z,.14,.22,h,stone,.21)
                if m.detail:
                    for z in (10.15,74.13,78.13):
                        b(x,z,4.42,.27,.54,stone,.13)
                        for j in range(-4,5):
                            p(x+j*.46,z+.14,.25,.24,shadow,.3)
        if front:
            for i in range(-2,3):
                z=5.56-.075*i*i
                b(c+i*1.39,z,1.39,2.93,.18,glass("719591"),1.46)
                b(c+i*1.39,z-.06,1.39,.13,.27,iron,2.94)
            if m.detail:
                for sign in (-1,1):
                    b(c+sign*2.86,2.25,.31,.46,1.28,metal("bac9b1"),.29)

    # Exposed common brick and much lighter walls deep in the two courts.
    def side(a,b,count,start,stop,light=False):
        wall=m.wall(a,b)
        if light:
            wall.panel(wall.length/2,start*4+2.8,wall.length,(stop-start)*4,
                       brick("d5c8ae"),.028)
        for f in range(start,stop):
            z=2.99+4*f
            for i in range(count):
                u=wall.length*(i+.5)/count
                pane=room_window("495960",*wall.pt(u,z))
                wall.panel(u,z,1.39,2.42,pane,.07)
                if m.detail:
                    wall.panel(u,z+1.54,1.4,.11,"a6a394",.11)
                    wall.panel(u,z-.18,1.65,.17,trim,.09)

    side((E,S),(E,-12.67),5,5,20)
    side((E,13.21),(E,N),5,6,20)
    side((E,-12.67),(E,-7.175),2,7,15)
    side((E,7.83),(E,13.21),2,7,15)
    side((7.825,-7.175),(7.825,7.83),5,1,20,True)
    side((-8.535,7.525),(-8.535,-12.985),7,1,20,True)
    for a,b in [(-12.67,-7.175),(7.83,13.21)]:
        side((7.825,a),(7.825,b),2,15,20,True)
        side((E,a) if a<0 else (7.825,b),(7.825,a) if a<0 else (E,b),1,15,20)
    for a,b in [((W,-12.985),(-8.535,-12.985)),((-8.535,7.525),(W,7.525)),
                ((E,-7.175),(7.825,-7.175)),((7.825,7.83),(E,7.83))]:
        side(b,a,1,2,15 if a[0]>0 else 20)

    # Terrace, access houses and north service yard.
    m.prism([(-7.13,-2.73),(-2.06,-2.73),(-2.06,-4.9),(5.88,-4.9),
             (5.88,5.63),(-7.13,5.63)],83,87.4,brick("97806d"),"575659")
    m.prism([(W,-24.25),(-8,-24.25),(-8,-15.81),(-9.14,-15.81),
             (-9.14,-13),(W,-13)],83,86,buff,"737271")
    m.prism([(6.66,13.22),(E,13.22),(E,23.1),(8.38,23.1),
             (8.38,18),(6.66,18)],83,85.9,buff,"85837b")
    for a,b in zip(outline(-12.67,13.21),outline(-12.67,13.21)[1:]+[(W,S)]):
        wall=m.wall(a,b)
        wall.box(wall.length/2,83,wall.length,.23,1.1,stone,-.18)
    for x,y,w,d in [(-6,20,4.6,8),(1,21,4.2,5),(-2,12,4,3),(4,10,2.6,4)]:
        m.box(x,y,83,w,d,2.25,metal("85807b"),top="b7b7ad")
        if m.detail:
            m.column(x,y,85.25,w*.37,.19,iron,12)
            m.column(x,y,85.44,.32,.15,"aaa9a1",8)
    for x,y,w,d in [(0,-8,12,1),(6,-16,1.2,9),(-5,-18,1,8)]:
        m.box(x,y,83,w,d,.94,"877562",top="536447")
    if m.detail:
        for j in range(6):
            m.box(-10.6,-23.6+j*1.37,86,3.9,.18,.12,metal("aaa9a1"))
            m.box(10.4,18.4+j*.8,85.9,3.4,.14,.1,metal("c0b8aa"))
        for j in range(5):
            m.box(-4+j*2.1,-2,87.4,.58,.62,.36,metal("bdbbb3"))
        for j in range(4):
            m.box(-10.5+j*2.5,26,83,1.7,2.2,1.3,stone,top="a4a09c")
