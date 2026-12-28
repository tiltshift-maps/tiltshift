from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="25 East 21st Street", at=[-73.98873651, 40.73975711],
             group="building", angle=-29.43, replace=[[0, 0, 5, 6]],
             view=[0, -4, 25, 19.14, 43, 31])

# Local x runs along 21st. Follow the registered party lines to both courts.
plan = [(-6.15,-14.58),(6.92,-14.60),(6.96,-13.15),(6.94,-4.33),
        (6.90,3.61),(6.97,12.41),(2.38,12.40),(2.39,13.27),
        (1.72,13.32),(1.74,15.06),(-1.28,15.07),(-1.23,12.44),
        (-6.16,12.39),(-6.15,1.56),(-3.63,1.55),(-3.63,-2.90),
        (-6.15,-2.92)]
pent = [(-6.15,-11.70),(-4.11,-11.71),(-4.07,-9.25),(-3.23,-9.20),
        (-3.19,-8.39),(3.28,-8.40),(4.50,-7),(4.51,-3.33),
        (6.93,-3.32),(6.9,2.1),(-3.65,2.11),(-3.63,-2.90),(-6.15,-2.92)]


def build(m):
    stone, cream, shadow = ashlar("d1b798"), "ead6b8", "947963"
    iron, edge, recess = metal("36353a"), metal("625b56"), "242631"
    wall, roof = brick("aa7962"), "e1ddd2"
    box = m.box
    m.prism(plan, 0, 41.4, wall, roof)
    m.prism(pent, 41.4, 44.4, "c9b297", roof)
    m.prism([(-6.16,6.85),(5.60,6.82),(5.61,10.99),(-6.16,11.02)],
            41.4, 45.2, "b59c88", roof)

    def strip(x,z,w,h,out,color,depth=.10):
        box(.39+x,-14.60-out+depth/2,z,w,depth,h,color)

    def panel(x,z,w,h,out,color):
        a,b,y = .39+x-w/2,.39+x+w/2,-14.60-out
        m.quad((a,y,z),(b,y,z),(b,y,z+h),(a,y,z+h),color)

    def sash(x,z,w,h,out,large=False):
        paint = room_window("587080" if large else "486170",.39+x,-14.6,z)
        panel(x,z,w,h,out,recess)
        panel(x,z+.10,w-.19,h-.20,out+.045,paint)
        panel(x,z+h*.72,w,.115,out+.09,iron)
        if large:
            for sign in (-1,1):
                strip(x+sign*w*.285,z,.115,h,out+.14,iron)
                if m.detail:
                    a = .39+x+sign*(w/2-.08)
                    y = -14.60-out-.10
                    m.tri((a,y,z+h-.07),(a-sign*.31,y,z+h-.07),
                          (a,y,z+h-.4),iron)
        elif m.detail:
            strip(x,z-.09,w+.21,.12,out+.18,cream,.23)

    # Dark metal storefront between two carved stone portals.
    strip(0,0,13.04,37.7,.12,stone,.18)
    strip(0,0,7.55,35.1,.17,iron)
    for sign in (-1,1):
        x = sign*5.11
        panel(x,0,1.7,3.84,.20,recess)
        panel(x,.21,1.35,2.46,.25,glass("3a4448"))
        panel(x,2.94,1.35,.74,.25,glass("566367"))
        strip(x,2.72,1.68,.18,.33,cream,.22)
        strip(x,3.84,2.32,.36,.32,cream,.21)
        for side in (-1,1):
            strip(x+side,0,.32,3.84,.32,cream,.21)
            if m.detail:
                for i in range(7):
                    strip(x+side,.42+i*.51,.17,.17,.39,shadow)
        for i in range(2):
            u = sign*(.93+1.84*i)
            panel(u,.18,1.68,3.31,.23,glass("32424b" if i else "222933"))
            panel(u,3.63,1.7,.78,.23,glass("748083"))
            if m.detail:
                for j in range(-3,4):
                    panel(u+j*.22,3.63,.03,.78,.28,iron)
        strip(sign*1.84,0,.15,4.48,.40,iron,.25)
    strip(0,4.46,7.62,.67,.38,iron,.22)

    # Two lower lofts, five tiers of paired Chicago windows and an attic.
    for i,z in enumerate([5.13,9.48,14.5,18.1,21.7,25.3,28.9,32.95]):
        h = 3.91 if i < 2 else (2.28 if i == 7 else 3.04)
        for sign in (-1,1):
            sash(sign*1.87,z,3.55,h,.23,True)
            sash(sign*5.13,z+.16,1.53,h*.72,.18)
            if i<2:
                panel(sign*5.13,z+3.14,1.48,.61,.23,recess)
                if m.detail:
                    for j in range(3):
                        panel(sign*5.13,z+3.21+j*.16,1.48,.04,.28,edge)
            if m.detail:
                for j in range(7):
                    panel(sign*5.14,z+j*(h+.48)/7,2.7,.041,.15,shadow)
                for j in (-1,1):
                    u = sign*1.87+j*1.17
                    panel(u,z+h+.08,.87,.30,.24,edge)
                    panel(u,z+h+.13,.76,.20,.27,iron)
        strip(0,z,.24,h,.43,edge,.23)
        strip(0,z+h,7.56,.10,.42,iron,.23)
        if m.detail:
            strip(0,z,.09,h,.47,iron)
            for sign in (-1,1):
                strip(sign*3.78,z,.16,h+.4,.36,cream,.25)
    for z,w,h,out,c in [(13.42,13,.43,.44,shadow),(13.85,13,.4,.58,stone),
                        (14.25,13,.25,.73,cream),(32.13,13,.31,.41,shadow),
                        (32.44,13,.43,.52,cream),(35.28,13,.44,.46,stone),
                        (36.38,13,.34,1.13,cream),(36.72,13,.63,.65,stone),
                        (37.35,13,.35,.93,cream)]:
        strip(0,z,w,h,out,c,out-.10)
    for x in (-5.99,-4.21,4.21,5.99):
        strip(x,34.39,.54,1.95,.79,stone,.69)
        strip(x,35.81,.72,.53,1.04,cream,.94)
    if m.detail:
        for i in range(23):
            strip((i-11)*.55,35.72,.22,.66,.92,cream,.8)
        for i in range(49):
            strip((i-24)*.26,14.08,.12,.15,.62,cream)
            strip((i-24)*.26,37.16,.14,.19,.78,cream,.16)

    # Upper sash row behind crown, return windows and service court.
    for i in range(6):
        sash((i-2.5)*2,38.04,1.45,2.39,.06)
    for i,z in enumerate([1,5.4,9.7,14.6,18.2,21.8,25.4,29,33,38]):
        for x in (-5.1,-3.15,3.46,5.65):
            box(x,12.46,z,1.21,.10,2.24,room_window("475663",x,12,z))
            if m.detail:
                box(x,12.50,z+1.43,1.25,.12,.095,iron)
                box(x,12.53,z-.12,1.43,.22,.13,cream)
        for y in (-1.82,.42):
            box(-3.67,y,z,.10,1.1,2.18,room_window("465363",-3.6,y,z))
        if i>=5:
            for y in (-10,-6,4,8,10):
                box(-6.20,y,z,.11,1.06,2.15,room_window("53606b",-6.2,y,z))
        if i>=8:
            for y in (-2.94,-.94,1.06,6,9):
                box(6.96,y,z,.13,1.13,2.22,room_window("495767",6.9,y,z))
    for x in (-2.32,-.54,1.24,2.55):
        box(x,-8.43,41.81,1.04,.14,2,room_window("647786",x,-8,42))
    box(.39,-14.46,41.4,13,.22,.55,cream)
    for x in (-6.04,6.8):
        for y,d in [(-8.85,11.0),(6.96,10.7)]:
            box(x,y,41.4,.16,d,.39,shadow)
    box(.39,-12.52,41.4,7.51,2.04,.61,"b5a38c")
    box(.39,-12.52,42.01,7.67,2.18,.15,roof)
    for x,y in [(-4.98,-8.18),(-5.27,-4.5),(4.45,4.58),(-3.67,8.95)]:
        z = 45.2 if y>7 else (44.4 if x<0 else 41.4)
        box(x,y,z,1.17,1.62,.8,edge)
        box(x,y,z+.8,1.24,1.69,.1,"aba99f")
        m.column(x,y,z+.9,.43,.1,iron,10)
    # Rear tank above the high transverse bulkhead.
    m.column(1.94,8.9,45.2,1.45,.84,iron,16)
    m.column(1.94,8.9,46.04,1.79,3.36,"926e52",20)
    if m.detail:
        for i in range(5):
            m.column(1.94,8.9,46.18+i*.74,1.84,.07,iron,20)
    m.column(1.94,8.9,49.4,1.96,.72,"b39578",20,upper=.14)
