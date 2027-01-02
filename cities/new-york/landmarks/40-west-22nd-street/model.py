"""Korn & Zipkes loft, looking toward West 22nd along local +Y."""
from art import circle, ashlar, brick, glass, metal, room_window

PLACE = dict(name="40 West 22nd Street", group="building",
             at=[-73.99230449, 40.74159337], angle=-28.851148,
             replace=[[0, 0, 4, 6]], view=[0, 9, 23, 19.10, 29, -129], frame=350)

F = 13.754
W = 6.819
stone = ashlar("d3bd99")
lime = "eddab6"
iron = metal("393e40")
copper = metal("46756b")
slate = "49474a"


def build(m):
    b = m.box
    fine = m.detail

    # Front is built separately from the exposed common brick elevations.
    b(0, 0, 0, 2*W, 2*F, 45.65, brick("92705d"), top="676363")
    for sign, shade in ((1, "c4b59e"), (-1, "cabca7")):
        b(sign*(W-.04), 0, 36, .12, 27.48, 9.63, brick(shade))
    b(0, F, 0, 13.62, .08, 16.6, stone)
    b(0, F, 16.6, 13.62, .08, 29.03, brick("ceb284"))

    def front(x, z, w, h, out, paint):
        assert min(w, h, out) > 0
        b(x, F+out/2, z, w, out, h, paint)

    def panel(x, z, w, h, depth, paint):
        assert min(w, h) > 0
        y = F+depth
        m.quad((x+w/2,y,z), (x-w/2,y,z), (x-w/2,y,z+h), (x+w/2,y,z+h), paint)

    # Shop, double doors, and the separate east lobby with a shallow canopy.
    for x, w, door in [(5.05,1.86,True),(3.05,1.82,False),(.96,2.14,True),
                       (-1.23,2.04,False),(-3.31,2,False),(-5.23,1.68,False)]:
        sill = .06 if door else .39
        front(x,0,w+.04,4.45,.09,iron)
        panel(x,sill,w-.13,4.36-sill,.115,glass("45616b" if not door else "263f49"))
        front(x,2.88,w,.105,.15,iron)
        if door:
            front(x,.05,.08,2.83,.16,iron)
            if fine:
                for dx in (-.13,.13):
                    front(x+dx,.91,.045,.68,.21,"bba683")
        else:
            front(x,0,w,.34,.16,"aca195")
    front(5.03,2.96,2.32,.19,1.95,"293938")

    # Giant rusticated surround with panelled metal spandrels and transoms.
    for s in (-1,1):
        front(6.44*s,0,.72,12.65,.29,stone)
        if fine:
            for i in range(20):
                front(6.44*s,.08+i*.62,.7,.57,.34,"dec9a9")
    for z in (4.44,8.47):
        front(0,z,12.14,.7,.19,iron)
        if fine:
            for j in range(6):
                x = (j-2.5)*2
                panel(x,z+.11,1.78,.47,.21,"565654")
                m.beam((x,F+.20,z+.34),(x,F+.26,z+.34),.18,iron,10)
    for floor,z in enumerate((5.14,9.17)):
        centers = [-5,-3,-1,1,3,5] if floor else [-5,-3.27,-1.36,1.36,3.27,5]
        for j,x in enumerate(centers):
            w = 2 if floor or abs(x)==5 else (1.46 if abs(x)>2 else 2.72)
            front(x,z,w,3.33,.106,iron)
            panel(x,z+.1,w-.18,3.11,.13,room_window("4c6064",x,F,z))
            front(x,z+2.36,w,.105,.18,iron)
            if fine:
                front(x-w/2+.055,z,.11,3.33,.23,iron)
                front(x,z+2.53,w-.21,.045,.16,"929084")
    front(0,12.5,13.63,.73,.32,stone)
    front(0,12.4,.68,.95,.43,lime)
    front(0,13.22,13.63,.16,.52,lime)

    # The fourth floor ties projecting end piers to the narrower central lights.
    for s in (-1,1):
        front(s*5.23,13.38,3.12,32.23,.18,brick("d6bb90"))
        front(s*5.23,13.38,3.1,3.24,.21,stone)
        if fine:
            for x in (4.12,6.32):
                m.beam((s*x,F+.20,14.98),(s*x,F+.29,14.98),.29,lime,12)
                m.beam((s*x,F+.28,14.98),(s*x,F+.31,14.98),.16,"ae9471",10)
    front(0,16.49,13.63,.24,.44,lime)
    front(0,16.73,13.63,.15,.56,stone)
    for i in range(9):
        z = 13.92 if not i else 17.37+(i-1)*3.54
        for j,x in enumerate((-5.22,-2.72,-.91,.91,2.72,5.22)):
            edge = j in (0,5)
            d = .265 if edge else .105
            w = 1.47 if edge else 1.27
            h = 2.19 if not i else 2.31
            front(x,z,w,h,d,iron)
            paint = room_window(("40545d","536472","364956")[(i+j*2)%3],x,F,z)
            panel(x,z+.09,w-.16,h-.18,d+.025,paint)
            front(x,z-.15,w+.3,.15,d+.15,lime)
            if fine:
                front(x,z+h*.49,w,.08,d+.06,iron)
                front(x,z+h,w+.32,.2,d+.05,"dfc79e")
                front(x,z+h-.04,.28,.36,d+.10,lime)

    # Deep verdigris cap with paired end brackets.
    for z,w,h,d,p in [(44.95,13.61,.18,.42,copper),(45.13,13.62,.56,.34,"335450"),
                      (45.69,13.63,.25,1.02,copper),(45.94,13.63,.12,1.14,"7ca394")]:
        front(0,z,w,h,d,p)
    for x in (-6.38,-4.05,4.05,6.38):
        front(x,44.66,.39,1.03,.77,copper)
    if fine:
        for j in range(-12,13):
            if abs(j)!=8:
                front(j*.5,45.4,.21,.29,.88,"628f80")

    # Openings clear the adjoining surveyed roofs. The back is a service facade.
    def utility(x,y,z,w,h,side):
        glass_paint = room_window("42515a",x,y,z)
        def sheet(width,base,height,out,paint):
            assert min(width,height) > 0
            a,c = width/2,base+height
            def point(t,v):
                return (x+side*out,y+side*t,v) if side else (x+t,y-out,v)
            m.quad(point(-a,base),point(a,base),point(a,c),point(-a,c),paint)
        sheet(w,z,h,.055,"493932")
        sheet(w-.17,z+.12,h-.24,.085,glass_paint)
        if fine:
            sheet(w,z+h*.52,.08,.11,iron)
            if side:
                b(x,y,z-.12,.29,w+.17,.12,"b69e85")
            else:
                b(x,y,z-.12,w+.17,.29,.12,"b69e85")
    for i in range(11):
        z = (5.6,9.62,13.92)[i] if i<3 else 17.37+(i-3)*3.54
        for x in (-5.45,-3.32,-1.22,1.22,3.32,5.45):
            utility(x,-F,z,1.23,2.12,0)
        for s in (-1,1):
            for y in (10.7,2.5,-1.2,-8.8,-11.2):
                if z > (26.7 if s==1 else 21.2):
                    utility(s*W,y,z,1.14,2.14,s)

    # CityGML tiers translated back to the footprint. Narrow roof curb and seams.
    for s in (-1,1):
        b(s*6.715,0,45.65,.208,27.51,1.45,brick("a48873"),top="ccbdaa")
        b(0,s*13.65,45.65,13.22,.208,1.45,"b69d85",top="dccdbd")
    b(-1.17,-7.59,45.65,10.88,3.5,4.95,brick("8c6756"),top=slate)
    b(5.18,4.79,45.65,2.84,8.54,3.85,"8d8279",top="58565a")
    if fine:
        for j in range(10):
            b(0,1+j*1.32,45.65,7.3,.045,.028,"565456")
        for x in (-4,-2.6,1.7):
            b(x,-5.82,47,1,.14,1.5,iron)
            for k in range(6):
                b(x,-5.74,47.1+k*.23,.94,.06,.07,"857f78")

    # Two timber cisterns. Short steel frame on the rear penthouse, tall one east.
    for x,y,r,base,deck in [(-.85,-7.55,1.87,50.6,51.46),(4.35,-3.01,1.58,45.65,50.4)]:
        for sx in (-1,1):
            for sy in (-1,1):
                b(x+sx*.55*r,y+sy*.55*r,base,.21,.21,deck-base,iron)
            if fine:
                for sy in (-1,1):
                    m.beam((x+sx*.55*r,y+sy*.55*r,base),
                           (x+sx*.55*r,y-sy*.55*r,deck),.067,iron,4)
        n = 16 if fine else 10
        m.column(x,y,deck,r+.09,.25,iron,n)
        m.cap(circle(x,y,r+.09,n,0)[::-1],deck,iron)
        m.column(x,y,deck+.25,r,3.86,"987053",n)
        if fine:
            for i in range(6):
                m.column(x,y,deck+.48+i*.65,r+.034,.065,"51483e",n,cap=False)
        m.column(x,y,deck+4.11,r+.12,.89,"c3976c",n,upper=.11)
