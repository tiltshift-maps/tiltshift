from art import brick, metal, room_window, glass

PLACE = dict(name="544 West 27th Street", at=[-74.00436942, 40.75083972],
             angle=-28.68, group="building", replace=[[0, 0, 4, 4]],
             frame=420, view=[-1.6, 9, 10, 19.74, 42, 190])

red = brick("a65d47")
dark = brick("864535")
stone = "e0c9ac"
iron = metal("303137")
copper = metal("487169")
edge = metal("81a094")


def build(m):
    # The upper factory stops short of the low strip along the back.
    main = [(-6.72,-14.71),(7.90,-14.71),(7.90,14.97),(-8.18,14.97),
            (-8.18,13.85),(-6.72,13.85)]
    lift = [(-11.93,8.98),(-6.72,8.98),(-6.72,13.85),
            (-8.18,13.85),(-8.18,14.43),(-11.93,14.43)]
    m.prism(main,0,22.5,red,"99948c")
    m.prism(lift,0,22.5,red,"87837c")
    m.box(.59,-15.585,0,14.62,1.75,4.6,dark,top="777571")
    front = m.wall((7.90,14.97),(-8.18,14.97))
    tower = m.wall((-8.18,14.43),(-11.93,14.43))

    def sash(w,s,z,width,h,n=1,round_top=False,blind=False):
        pane = room_window("496170",*w.pt(s,z))
        assert width/n > .35 and h > width/2 if round_top else h > .4 and width/n > .35
        if round_top:
            w.arch(s,z,width,h,dark if blind else iron,.055,8)
            if blind:
                w.arch(s,z+.03,width-.19,h-.15,brick("99513e"),.09,7)
                return
            w.arch(s,z+.1,width-.2,h-.21,pane,.10,7)
        else:
            w.panel(s,z,width,h,iron,.05)
            for j in range(n):
                w.panel(s+width*((j+.5)/n-.5),z+.1,width/n-.16,h-.2,pane,.095)
        if m.detail:
            w.panel(s,z+h*.53,width-.12,.083,iron,.14)
            w.box(s,z-.09,width+.16,.26,.115,"bca891",.068)

    def crown(w,s,z,width,count):
        # Alternating limestone and brick wedges over a segmental opening.
        def p(i,outer):
            t = 2*i/count-1
            return w.pt(s+t*(width/2+.20*outer),z+.24*(1-t*t)+outer*.43,.17)
        for i in range(count):
            m.quad(p(i,0),p(i+1,0),p(i+1,1),p(i,1),stone if i%2==0 else dark)
        if m.detail:
            for i in range(count):
                a,b=p(i,0),p(i+1,0)
                m.quad(a,b,w.pt(s+(2*(i+1)/count-1)*width/2,z-.02,.045),
                       w.pt(s+(2*i/count-1)*width/2,z-.02,.045),iron)

    for w in (front,tower):
        L=w.length
        for z,h,d,t in [(8.22,.27,.31,stone),(18.94,.13,.22,stone),
                        (22.18,.2,.39,copper),(22.38,.46,.74,"344c47"),
                        (22.84,.25,1.03,copper),(23.09,.11,1.19,edge)]:
            w.box(L/2,z,L,d,h,t,.04)
        if m.detail:
            for j in range(round(L/1.06)):
                for gap in [-.11,.11]:
                    s=L*(j+.5)/round(L/1.06)+gap
                    w.box(s,22.28,.125,.48,.54,copper,.28)
                    w.box(s,22.71,.17,.38,.12,edge,.41)

    for s,n in [(2.24,2),(7.32,3),(12.4,2)]:
        width=1.36*n
        for z in [4.86,9.18,12.49,15.8]:
            sash(front,s,z,width,2.12,n)
        crown(front,s,6.98,width,4*n+1)
        crown(front,s,17.92,width,4*n+1)
        for j in range(n):
            sash(front,s+(j-(n-1)/2)*1.39,19.39,.93,2.1,round_top=True)
    for s in (4.44,10.2,14.69):
        sash(front,s,19.39,.88,2.1,round_top=True,blind=True)
    for s in (.37,4.44,10.2,14.58):
        for z,h in [(0,8.2),(8.5,10.4)]:
            front.box(s,z,.59,.20,h,red,.064)
    for s in (.94,2.81):
        for z in (4.86,9.18,12.49,15.8,19.39):
            sash(tower,s,z,1.01,2.11,round_top=z>5)
    crown(tower,1.875,6.98,3.03,11)

    # Filled east opening, broad dark entrance and pale divided lobby doors.
    front.panel(2.24,.32,2.68,2.35,dark,.06)
    front.box(2.24,.25,2.73,.22,.10,iron,.07)
    for w,s,width,trim in [(front,7.32,4.12,iron),(front,12.4,2.67,"c7ccc3"),
                           (tower,2.57,1.85,iron)]:
        w.panel(s,.02,width,3.57,trim,.07)
        w.panel(s,.15,width-.32,3.2,glass("29404a"),.12)
        w.panel(s,2.64,width-.21,.12,trim,.17)
        w.panel(s,.14,.115,2.49,trim,.18)
        if m.detail and s==12.4:
            for dx in (-.84,-.42,.42,.84):
                w.panel(s+dx,.15,.06,2.46,trim,.19)
            for i in range(1,5):
                w.panel(s,.15+i*.49,width-.28,.07,trim,.215)
        w.box(s,3.61,width+.54,1.3,.45,iron,.59,top="535654")
        if m.detail:
            w.box(s,3.63,width+.58,.1,.37,"25252a",1.255)

    west=m.wall((-6.72,8.98),(-6.72,-14.71))
    east=m.wall((7.90,-14.71),(7.90,1.1))
    back=m.wall((-6.72,-14.71),(7.90,-14.71))
    for z in (5.12,8.8,12.23,15.66,19.09):
        for i in range(9):
            if z>6 or i in (0,5,8):
                sash(west,1.27+i*2.64,z,1.08,2.04)
        for i in range(5):
            sash(east,1.8+i*2.85,z,1.09,2.04)
        for s,n in ((2.03,2),(6.51,3),(11.63,3)):
            sash(back,s,z,n*1.24,2.04,n)

    # Stair and guard rails over the parking lot.
    for i,z in enumerate((4.89,8.57,12,15.43,18.86,22.5)):
        s=21.4
        if i<5:
            west.box(s,z,3.86,1.16,.13,iron,.54)
            west.box(s,z+1.04,3.86,.07,.08,iron,1.08)
            for j in range(5):
                west.box(s-1.89+.945*j,z+.13,.065,.07,.91,iron,1.08)
        if i:
            low=(4.89,8.57,12,15.43,18.86)[i-1]
            for out in (.22,.92):
                m.beam(west.pt(s+1.62,low+.07,out),west.pt(s-1.62,z+.07,out),.088,iron,4)
            if m.detail:
                for j in range(1,12):
                    west.box(s+1.62-.27*j,low+.04+(z-low)*j/12,.26,.83,.067,iron,.57)
    west.box(19.77,22.45,.96,1.12,.18,iron,.49)
    m.box(-6.31,-14.2,22.5,.69,.85,1.34,dark)
    m.box(-6.31,-14.2,23.84,.82,.98,.15,stone)
    m.box(-9.19,11.46,22.5,4.14,4.62,2.81,red)
    m.box(-9.19,11.46,25.31,4.29,4.81,.09,"b0aaa0")
    for x in (-6.57,7.75):
        m.box(x,-.44,22.5,.26,28.54,.47,dark,top="ad9987")
    m.box(.59,-14.55,22.5,14.1,.26,.47,dark,top="ad9987")
    # Parallel service runs, patches and exhaust cluster.
    for i in range(5):
        m.box(-5.3+i*.91,-6.35,22.5,.23,10.8-i*.65,.14,metal("555655"))
    for y in (-10,-6,-3):
        m.box(-3.48,y,22.64,4,.17,.11,iron)
    for x,y in ((-4,11),(-2,11.7),(5,-12),(6.45,-11),(6.2,-12.7),(.4,3)):
        m.box(x,y,22.5,.91,.86,.32,"747371")
        m.column(x,y,22.82,.32,.46,metal("bbbbaf"),8)
        m.column(x,y,23.28,.4,.11,iron,8)
