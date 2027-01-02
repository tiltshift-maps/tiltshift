"""TriBeCa Lofts. Local X runs along Worth towards Broadway."""
from math import cos, sin, pi
from art import room_window, brick, metal, ashlar, glass

PLACE = dict(name="TriBeCa Lofts", group="building", at=[-74.00526203, 40.7170905],
             angle=-31.135, replace=[[0, 0, 2, 2]], anchor=[-2, 14, 27],
             view=[-2, 25, 8, 19.87, 32, -164], frame=390)

ivory = "efe2cd"
shadow = "99806a"
iron = metal("41474a")
copper = metal("687976")
roof = "ada69a"
common = brick("ac7963")


def build(m):
    fine = m.detail
    # Low court link, with the dogleg under the western Leonard bays.
    m.prism([(-3.71,-7.85),(10.81,-7.85),(10.8,.37),(-15.3,.37),
             (-15.29,-2.42),(-3.71,-2.43)], 0,4.3, common, cap=roof)
    m.box(3.55,-21.155,0,14.52,26.61,23.6,common,top=roof)
    m.box(-2.25,13.06,0,26.1,25.38,22.6,common,top=roof)
    m.box(-2.25,13.32,22.6,26.1,16.84,1.8,ashlar("c5b69e"),top="d0c5ac")
    m.box(-2.25,23.745,22.6,26.1,4.01,.6,common,top=roof)
    m.box(-1.87,15.34,24.4,5.5,2.8,2.6,metal("948b79"),top=ivory)
    m.box(-2.39,-25.48,23.6,2.64,6.5,2.6,common,top=ivory)
    m.prism([(5.1,-22.56),(10.81,-22.56),(10.81,-19.7),(8.44,-19.7),
             (8.44,-15.15),(5.1,-15.15)],23.6,25.8,ashlar("b6a58e"),cap=ivory)

    def pane(w,s,z,width,h,color,rise=0,split=True):
        # Solid reveal reaches the wall behind each pane.
        assert min(width,h-rise) > .24 and rise >= 0
        paint = room_window(color,*w.pt(s,z))
        spring = z+h-rise
        if fine:
            w.box(s,z,width+.14,.11,h-rise,iron,.045)
        else:
            a,b = s-width/2,s+width/2
            m.quad(w.pt(a,z,0),w.pt(b,z,0),w.pt(b,z+.06,.12),w.pt(a,z+.06,.12),iron)
        w.panel(s,z+.06,width,h-rise-.06,paint,.12)
        if rise:
            n = 10 if fine else 4
            def point(i,extra,out):
                u = pi*i/n
                return w.pt(s+(width/2+extra)*cos(u),spring+(rise+extra)*sin(u),out)
            for i in range(n):
                a,b = point(i,0,.12),point(i+1,0,.12)
                m.tri(w.pt(s,spring,.12),a,b,paint)
                m.quad(a,point(i,.13,.12),point(i+1,.13,.12),b,ivory)
                m.quad(point(i,.13,0),point(i+1,.13,0),
                       point(i+1,.13,.12),point(i,.13,.12),shadow)
            if fine:
                w.box(s,spring+rise-.03,.19,.26,.24,ivory,.12)
        if fine:
            w.box(s,spring-.07 if rise else z+h*.49,width+.04,.09,.075,iron,.14)
            if split:
                w.box(s,z+.03,.052,.08,h-.04,iron,.13)

    def band(w,z,d,h,c):
        w.box(w.length/2,z,w.length,d,h,c,d*.45)

    def front(w,number,stone,top):
        worth = number == 79
        arcade = number == 80
        step = (w.length-.64)/6
        band(w,0,.07,top-.45,ashlar(stone))
        band(w,5.54,.44,.23,shadow)
        band(w,5.77,.52,.18,ivory)
        for i in range(6):
            s = .32+step*(i+.5)
            if not worth:
                pane(w,s,.24,step-.42,4.94,"45616a")
                if fine:
                    w.box(s,3.39,step-.2,.18,.16,copper,.17)
                    w.box(s,.05,step-.26,.19,.41,copper,.14)
                    if i in (0,5):
                        for side in (-1,1):
                            w.box(s+side*.11,1.35,.045,.15,.64,"d3ac64",.22)
            elif i in (0,5):
                pane(w,s,.16,1.69,2.94,"34444d")
                pane(w,s,3.68,1.58,1.37,"4e6566")
                w.box(s,0,1.98,.58,.16,"b6aa99",.27)
                if fine:
                    for k in range(-3,4):
                        w.box(s+k*.2,3.68,.035,.11,1.38,copper,.14)
            elif i in (1,3):
                pane(w,s+step/2,.78,step*2-.44,4.41,"52737a",1.17)
                if fine:
                    for side in (-1,1):
                        w.box(s+step/2+side*.76,.81,.06,.11,4.15,copper,.15)
            for j,(z,h) in enumerate(((6.2,4.18),(10.99,3.69),(15.42,3.32),(19.51,2.74))):
                width = step*(.8 if arcade else .68 if not worth else .57)
                rise = width*.5 if arcade and j%2 else .14 if number==78 else 0
                pane(w,s,z,width,h,("567081","46616e","66818a")[(i+2*j)%3],rise,not worth)
                if arcade:
                    if j%2==0:
                        w.box(s,z+h+.06,width,.17,.41,"c6b5a1",.12)
                        if fine:
                            for sign in (-1,1):
                                w.panel(s+sign*.52,z+h+.13,.42,.26,shadow,.23)
                            m.beam(w.pt(s,z+h+.27,.18),w.pt(s,z+h+.27,.28),.17,ivory,10)
                elif worth and fine:
                    w.box(s,z+h+.02,width+.38,.35,.16,ivory,.15)
                    if fine:
                        w.box(s,z-.13,width+.28,.29,.13,"cfb695",.14)
                        for sign in (-1,1):
                            w.box(s+sign*(width/2+.16),z,.16,.22,h,"e7d2b1",.10)
        for i in range(7):
            s = .32+i*step
            if not worth:
                m.column(*w.pt(s,.18,.15),.21,5.29,copper,8 if fine else 4)
                w.box(s,0,.53,.51,.51,copper,.18)
                w.box(s,5.17,.54,.5,.34,"afbaa9",.19)
            if arcade or (fine and number==78):
                for z,h in ([(6,7.85),(15.12,6.23)] if arcade else
                            [(6,4.35),(10.83,3.91),(15.25,3.56)]):
                    if arcade:
                        m.column(*w.pt(s,z,.12),.17,h,ivory,8 if fine else 4)
                    else:
                        w.box(s,z,.39,.28,h,"d6c09f",.13)
                    if fine:
                        w.box(s,z+h-.18,.49,.43,.24,ivory,.19)
                        w.box(s,z,.46,.39,.19,ivory,.17)
            if fine and i in (0,6) and (arcade or worth):
                for k in range(31):
                    w.box(s,6.02+k*.53,.46,.33,.43,ivory,.16)
        for z in ([14.91] if arcade else [10.58,14.91,19.04]):
            band(w,z,.31,.14,shadow)
            band(w,z+.14,.37,.11,ivory)
        band(w,top-.91,.29,.26,shadow)
        band(w,top-.65,.45,.34,stone)
        band(w,top-.31,.79,.22,ivory)
        band(w,top-.09,.86,.09,"a79581")
        if fine:
            for i in range(24):
                w.box((i+.5)*w.length/24,top-.61,.2,.66,.3,ivory,.28)

    front(m.wall((-3.71,-34.46),(10.81,-34.46)),79,"dec6a5",23.6)
    front(m.wall((10.8,25.75),(-2.25,25.75)),80,"ded4c8",23.2)
    front(m.wall((-2.25,25.75),(-15.3,25.75)),78,"d1b998",23.2)

    for w,n in [(m.wall((10.81,-7.85),(-3.71,-7.85)),6),
                (m.wall((-15.3,.37),(10.8,.37)),12)]:
        for i in range(n):
            for z in (6.4,11,15.4,19.45):
                pane(w,(i+.5)*w.length/n,z,1.19,2.44,"536875",split=False)
    # Setback glazing, terrace coping, condensers and service curbs.
    for w,n,z in [(m.wall((10.8,21.74),(-15.3,21.74)),12,22.95),
                  (m.wall((8.44,-15.15),(5.1,-15.15)),2,23.82)]:
        for i in range(n):
            pane(w,(i+.5)*w.length/n,z,1.24,1.27,"59747c")
    for x,y,z,width in [(-2.25,25.61,23.2,26.1),(3.55,-34.32,23.6,14.52),
                        (3.55,-8,23.6,14.52),(-2.25,.52,22.6,26.1)]:
        m.box(x,y,z,width,.26,.29,"cebeab")
    for x in (-10,-8.7,-7.4,-6.1,-4.8,-3.5,-2.2,-.9,.4,1.7):
        m.box(x,18.4,24.4,1,1.13,.72,copper)
        if fine:
            m.column(x,18.4,25.12,.39,.09,iron,8)
    for x,y,z in [(2,-30,23.6),(2,-27,23.6),(-10,9,24.4),(6,11,24.4)]:
        m.box(x,y,z,2,2.3,.38,"968677")
        m.box(x,y,z+.38,1.74,2,.15,glass("849da4"))
        if fine:
            m.box(x,y,z+.53,.1,2,.07,ivory)
