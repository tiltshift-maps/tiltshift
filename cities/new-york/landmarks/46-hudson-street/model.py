"""The Sarle factory and its glass-brick crown."""
from art import brick, brass, glass, metal, room_window, silvered

PLACE = dict(name="50 Hudson Street", group="building",
             at=[-74.00874201, 40.7173605], angle=0,
             replace=[[0, 0, 2, 2]], frame=320, view=[-3, 2, 13, 19.62, 39, 140])

# From the park corner along Hudson, then east beside No. 44
# Retain the short dogleg behind its rear wall.
base = [(-11.101, 13.703), (-13.687, -4.650), (10.988, -8.129),
        (10.892, -8.817), (15.887, -9.521), (18.991, -4.340)]
upper = [(-10.727, 12.919), (-13.212, -4.717), *base[2:5], (18.745, -4.751)]
loft = [(-4.78, 6.45), (-6.15, -3.98), (13.8, -6.79), (14.38, -5.04)]
clay = brick("935746")
cream = "e1d5ba"
sash = "e5e3d7"
nickel = metal("c1ceca")
bronze = brass("bb894e")


def factory(w, hudson, detail):
    length = w.length
    # Framed triplets flanking the bronze entrance. Thomas runs east to west.
    centers = ([2.15, 3.96, 5.77, length/2, length-5.77, length-3.96, length-2.15]
               if hudson else [1.8, 4.2, 7, 9.5, 12.4, 15.1, 18.4, 21.1, 24.1, 27.3, 30, 32.7])
    for z, depth, h, paint in [(3.94,.19,.12,"724032"), (7.78,.18,.14,clay),
                               (7.97,.37,.16,cream), (11.46,.24,.16,"673c34"),
                               (11.62,.42,.16,cream), (12.32,.25,.09,cream)]:
        w.box(length/2,z,length,depth,h,paint)
    for c in ([1.05, length/2-1.8, length/2+1.8, length-1.05] if hudson
              else [1, 11, 23, length-1]):
        w.box(c,12.39,1.06,.24,.25,clay)
        w.box(c,12.64,1.12,.3,.09,cream)
        w.box(c,12.19,.22,.38,.69,cream)
        if detail:
            for sign in (-1,1):
                w.box(c+.48*sign,12.32,.12,.32,.36,cream)
    if detail:
        groups = [(3.96,6.02),(length/2,2.67),(length-3.96,6.02)] if hudson else [
            ((a+b)/2,b-a+2.17) for a,b in zip(centers[::3],centers[2::3])]
        for x, span in groups:
            for z in (7.34,11.04):
                w.box(x,z,span,.16,.15,clay)
            for sign in (-1,1):
                w.box(x+sign*span/2,.1,.18,.15,11.29,clay)
    for i,x in enumerate(centers):
        wide = hudson and i==3
        for floor,(z,h) in enumerate(((.88,2.49),(4.48,2.46),(8.18,2.34))):
            if floor==0 and ((hudson and i in (3,6)) or (not hudson and i<2)):
                continue
            width = 1.83 if wide else 1.31 if hudson else 1.43
            w.panel(x,z-.1,width+.24,h+.25,"522f29",.035)
            w.panel(x,z,width,h,sash,.068)
            pane = room_window("455f6c",*w.pt(x,z))
            w.panel(x,z+.085,width-.16,h-.17,pane,.095)
            w.panel(x,z+h*.5,width,.081,sash,.125)
            if detail:
                w.box(x,z-.095,width+.21,.29,.105,cream,.05)
                for j in range(1,4):
                    w.panel(x+width*(j/4-.5),z,.034,h,sash,.143)
                for j in (.25,.75):
                    w.panel(x,z+h*j,width,.031,sash,.13)
                w.panel(x,z+h+.04,width+.17,.17,brick("814535"),.056)
    doors = [(length/2,2.03,bronze,2),(centers[-1],1.14,sash,1)] if hudson else [(3,4.1,"80523b",5)]
    for x,width,frame,n in doors:
        w.panel(x,0,width+.29,3.6,"422f28")
        w.panel(x,.04,width,3.38,frame,.075)
        for j in range(n):
            c = x+width*((j+.5)/n-.5)
            sill = .36 if hudson else 1.65
            w.panel(c,sill,width/n-.16,2.84-sill,glass("354956"),.107)
            w.panel(c,3,width/n-.12,.32,glass("354956"),.11)
            if detail:
                w.panel(c,sill,width/n-.1,.055,frame,.144)
                w.panel(c,sill+(2.84-sill)/2,width/n-.09,.05,frame,.141)
                w.panel(c,sill,.047,2.84-sill,frame,.141)
                if not hudson:
                    w.panel(c,.17,width/n-.16,1.25,"613d31",.121)
        if hudson and n==2:
            for sign in (-1,1):
                w.box(x+sign*1.54,1.97,.52,.08,.33,bronze,.108)
                w.box(x+sign*.13,1.07,.045,.09,.72,bronze,.18)


def addition(w, hudson, detail):
    L = w.length
    bays = [1.92,3.64,5.36,L/2,L-5.36,L-3.64,L-1.92] if hudson else [
        L*f/35 for f in (1.8,4.2,7,9.5,12.4,15.1,18.4,21.1,24.1,27.3,30,32.7)]
    for x in (.18,L-.18):
        w.box(x,12.2,.29,.16,8.92,silvered("afcdd0"))
    for x in bays:
        width = 1.83 if hudson and x==L/2 else 1.37 if hudson else 1.53
        for z in (12.16,16.21):
            w.panel(x,z,width,3.55,nickel,.036)
            w.panel(x,z+.07,width-.13,3.41,room_window("5c8191",*w.pt(x,z)),.074)
            if detail:
                w.box(x,z+3.43,width,.18,.12,metal("41494c"),.058)
                w.box(x,z,width,.21,.065,nickel,.067)
                for sign in (-1,1):
                    w.box(x+sign*width/2,z,.052,.155,3.51,nickel,.055)
    w.box(L/2,21.12,L,.22,.085,nickel)
    if detail:
        for i in range(1,round(L/2)):
            w.panel(i*L/round(L/2),20.13,.045,.96,nickel,.051)
        for x in ([6.91,L-6.91] if hudson else [5.5,11,16.8,22.6,25.6]):
            w.panel(x,12.17,.21,7.57,silvered("c5d4d3"),.051)


def build(m):
    m.prism(base,0,11.7,clay,"756e65")
    m.prism(upper,11.7,20.18,brick("88999a"),"b3a999")
    for ring in (base, upper):
        for a,b,front in [(ring[0],ring[1],True),(ring[-1],ring[0],False)]:
            wall = m.wall(a,b)
            if ring is base:
                wall.box(wall.length/2,11.7,wall.length,.23,.62,clay,-.115)
                factory(wall,front,m.detail)
            else:
                wall.box(wall.length/2,20.18,wall.length,.18,.94,brick("9daaaa"),-.09)
                addition(wall,front,m.detail)
    # Copper fascia, sloping glass on the terrace, and a service spine.
    cap = [(-3.95,5.18),(-5.17,-3.77),(13.8,-6.45),(14,-5.58)]
    m.prism(loft,20.18,23.29,glass("607a7e"),False,roof=cap)
    m.prism(cap,23.29,23.62,metal("bd7754"),"595958")
    for i,j,count in [(0,1,5),(3,0,10)]:
        low,high = m.wall(loft[i],loft[j]),m.wall(cap[i],cap[j])
        for k in range(count+1):
            a,b = low.length*k/count,high.length*k/count
            m.quad(low.pt(a-.045,20.18,.045),low.pt(a+.045,20.18,.045),
                   high.pt(b+.045,23.29,.045),high.pt(b-.045,23.29,.045),nickel)
    for x,y,w,d,h in [(.1,-1.64,3.4,3.45,2.09),(6.53,-3.86,5.55,2.17,1.36)]:
        m.box(x,y,23.62,w,d,h,metal("696464"),-.14,top="918e86")
        if m.detail:
            for level in range(1,7):
                m.box(x,y,23.62+level*h/7,w+.09,d+.1,.055,metal("48494a"),-.14)
    for x,y in [(10.55,-5.14),(11.75,-5.31)]:
        m.box(x,y,23.62,1,1,.64,"aca99f",-.14)
        m.column(x,y,24.26,.38,.09,"444746",10)
    for a,b in [(cap[0],cap[1]),(cap[-1],cap[0])]:
        edge=m.wall(a,b)
        edge.box(edge.length/2,23.62,edge.length,.13,.16,metal("99624b"),-.065)
