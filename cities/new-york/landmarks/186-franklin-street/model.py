"""Franklin Street loft. The south wall is the street elevation."""
from art import brick, glass, metal, room_window, standing_seam

W, D = 7.715, 11.718
PLACE = dict(name="186 Franklin Street", at=[-74.0096354, 40.71959371],
             angle=-6.91, group="building", view=[0, -7, 12.6, 20.14, 50, -6], frame=400,
             detail=52, replace=[[0, 0, 3, 3]],
             buildingCut=[[-7.328, 10.92, .77, 1.59]])

IRON = metal("333437")
TRIM = metal("425159")
CLAY = brick("bb694e")
SILL = "874336"
ROOF = "d5d0bc"


def build(m):
    box = m.box
    front = -D
    box(0, 0, 0, 2*W, 2*D, 23.1, brick("965844"), top="92897d", bottom=False)

    def plate(x, z, width, height, paint, out, rear=False):
        y = D+out if rear else front-out
        a, b = x-width/2, x+width/2
        if rear:
            a, b = b, a
        m.quad((a,y,z), (b,y,z), (b,y,z+height), (a,y,z+height), paint)

    # The shallow brick facing carries two double-height fields and a square attic.
    box(0, front-.025, 4.85, 15.4, .11, 19.45, CLAY)
    for z in (12.36, 19.53, 23.99):
        box(0, front-.12, z, 15.41, .26, .14, SILL)
        if m.detail:
            box(0, front-.11, z+.14, 15.4, .32, .065, "d28b68")
    for i in range(26):
        x = (i-12.5)*.586
        box(x, front-.13, 23.36, .27, .21, .63, "a4523c")
        if m.detail:
            box(x, front-.16, 23.64, .38, .25, .35, CLAY)
            box(x, front-.18, 23.82, .48, .30, .17, "c77854")
    box(0, front+.075, 23.1, 15.43, .21, 1.2, "955544")
    box(0, front-.07, 24.3, 15.43, .61, .21, IRON)

    # Six masonry openings. Two have twin sashes under a common arch.
    groups = [(-6.18,1.38), (-3.57,2.38), (-1.12,1.38),
              (1.12,1.38), (3.57,2.38), (6.18,1.38)]
    for floor, z in enumerate((5.05, 8.99, 12.87, 16.43, 19.98)):
        h = (3.12, 2.87, 2.62, 2.59, 2.46)[floor]
        for x, w in groups:
            pair = w > 2
            rise = (.29 if pair else .2) if floor in (1, 3) else 0
            plate(x,z,w,h,IRON,.104)
            box(x,front-.14,z-.11,w+.13,.23,.11,SILL)
            if rise:
                # Segmental heads, including the thin contrasting brick voussoirs.
                n = 8 if m.detail else 4
                for j in range(n):
                    u, v = 2*j/n-1, 2*(j+1)/n-1
                    a, b = x+w*u/2, x+w*v/2
                    l, r = z+h+rise*(1-u*u), z+h+rise*(1-v*v)
                    y = front-.104
                    m.quad((a,y,z+h),(b,y,z+h),(b,y,r),(a,y,l),IRON)
                    y -= .025
                    m.quad((a,y,l),(b,y,r),(b+.04*v,y,r+.21),
                           (a+.04*u,y,l+.21),"d0825d")
            elif m.detail:
                plate(x,z+h,w+.12,.18,"cd7756",.12)
            for dx in ((-w/4,w/4) if pair else (0,)):
                cx = x+dx
                width = (w/2 if pair else w)-.15
                paint = room_window("46606a",cx,front-.13,z+.09)
                plate(cx,z+.09,width,h-.16,paint,.13)
                if rise:
                    y = front-.13
                    base = z+h-.07
                    for j in range(4):
                        a = cx+width*(j/4-.5)
                        b = a+width/4
                        l = base+rise*(1-(2*(a-x)/w)**2)
                        r = base+rise*(1-(2*(b-x)/w)**2)
                        m.quad((a,y,base),(b,y,base),(b,y,r),(a,y,l),paint)
                plate(cx,z+h*.51,width,.067,IRON,.154)
                if m.detail:
                    plate(cx,z+h*.53,.038,h*.46,IRON,.155)
                    if floor in (0,2):
                        for k in range(3):
                            plate(cx,z+.27+.14*k,width,.031,"9a9083",.165)
                        plate(cx,z+.12,.035,.45,"aca294",.182)
        for j in range(7):
            x = (j-3)*2.07
            plate(x,z,1.45,h-.11,IRON,.024,True)
            plate(x,z+.1,1.28,h-.29,room_window("546970",x,D,z),.055,True)
            if m.detail:
                plate(x,z+h*.48,1.31,.08,IRON,.08,True)
                box(x,D+.05,z-.12,1.58,.21,.12,"bb957b")

    # Iron shopfront, glazed lobby, louver, double leaf and showroom.
    box(0,front-.045,0,15.42,.15,4.18,TRIM)
    box(0,front-.12,4.18,15.42,.38,.78,metal("4b5961"))
    box(0,front-.19,4.96,15.42,.41,.08,IRON)
    for i, (x,w) in enumerate(((-6.36,1.55),(-3.92,2.68),(-1.43,1.64),
                               (1.02,1.63),(3.47,2.88),(6.13,1.88))):
        if i == 2:
            for j in range(10 if m.detail else 3):
                plate(x,2.93+j*(.113 if m.detail else .36),w,.075,IRON,.16)
        else:
            plate(x,2.93,w,1.08,glass("62757b"),.15)
            n = 4 if i == 4 else 2
            for j in range(1,n):
                plate(x+w*(j/n-.5),2.93,.075,1.08,IRON,.18)
        if i == 3:
            for side in (-1,1):
                plate(x+side*.39,.22,.69,2.49,"29373c",.16)
                plate(x+side*.39,.3,.61,2.32,TRIM,.19)
        else:
            door = i in (1,5)
            z = .31 if door else .77
            plate(x,z,w,2.7-z,room_window("364e59",x,front,z),.16)
            if door:
                for dx in ((-.89,0,.89) if i==1 else (0,)):
                    plate(x+dx,z,.11,2.7-z,TRIM,.195)
                box(x,front-.26,0,w+.09,.54,.14,"ab9a88")
                if m.detail:
                    for dx in (-.12,.12):
                        box(x+dx,front-.21,1.03,.045,.11,.46,metal("ceb688"))
            elif m.detail:
                plate(x,.21,w,.43,"304049",.165)
                plate(x,.26,w-.12,.33,TRIM,.19)
    for x in (-7.36,-5.41,-2.41,0,1.97,5.04,7.35):
        box(x,front-.19,0,.28,.22,4.18,TRIM)
        if m.detail:
            for z,h,w in ((.04,.52,.39),(.56,.09,.43),(3.34,.1,.37),(4,.18,.4)):
                box(x,front-.23,z,w,.29,h,metal("52636b"))
            for dx in (-.08,0,.08):
                plate(x+dx,3.48,.032,.47,"839095",.32)

    # Projecting iron escape. Side rails return all the way to masonry.
    levels = (5.13,9.04,12.92,16.49,20.03)
    for i,z in enumerate(levels):
        box(0,front-.64,z-.12,5.03,1.32,.12,IRON)
        box(0,front-1.26,z+.95,5,.07,.07,IRON)
        n = 24 if m.detail else 6
        for j in range(n+1):
            box(4.9*(j/n-.5),front-1.26,z,.047,.05,.95,IRON)
        for side in (-1,1):
            box(side*2.45,front-.64,z+.95,.065,1.24,.07,IRON)
            if m.detail:
                for j in range(1,6):
                    box(side*2.45,front-.21*j,z,.048,.048,.95,IRON)
                m.beam((side*2,front,z-.85),(side*2,front-1.21,z-.1),.055,IRON,4)
        if i:
            low = levels[i-1]
            for y in (.33,1.02):
                m.beam((-1.4,front-y,low),(1.4,front-y,z),.078,IRON,4)
            if m.detail:
                for j in range(1,16):
                    box(-1.4+2.8*j/16,front-.675,low+(z-low)*j/16,.24,.76,.055,IRON)
                m.beam((-1.4,front-1.02,low+.91),(1.4,front-1.02,z+.91),.042,IRON,4)
                for j in range(5):
                    box(-1.4+.7*j,front-1.02,low+(z-low)*j/4,.05,.05,.94,IRON)
    for x,y,z,top in ((0,1.31,3.17,5.18),(-.54,.43,20,24.96)):
        for dx in (-.33,.33):
            box(x+dx,front-y,z,.058,.06,top-z,IRON)
        for j in range(int((top-z)/.33)):
            box(x,front-y,z+.16+.33*j,.66,.05,.042,IRON)

    # Registered roof tiers, paved terrace, west roof lights and rear plant.
    for side in (-1,1):
        box(side*7.6,0,23.1,.2,22.98,.49,"926152",top=ROOF)
    box(0,11.59,23.1,15.42,.24,.51,"936152",top=ROOF)
    box(-5.68,-9.92,23.1,3.89,3.36,3.1,brick("ab6050"),top="565454")
    box(1.08,-.34,23.1,9.04,5.86,3.21,"d3c9b5")
    box(1.08,-.34,26.31,9.31,6.12,.19,standing_seam(ROOF))
    for side in (-1,1):
        for j in range(6):
            x = 1.08+(j-2.5)*1.42
            y = -.34+side*2.93
            box(x,y,23.41,1.33,.09,2.6,room_window("51636a",x,y,23.41))
    box(1,-6.84,23.1,9.9,6.94,.1,"a38a72")
    box(5,7.14,23.1,4.52,8.48,.11,"907667")
    box(-5.77,2,23.1,1.66,5.01,.29,metal("aaa393"))
    for i in range(6):
        box(-5.77,.02+i*.79,23.39,1.46,.69,.09,glass("607378"))
    box(-2.47,8.42,23.1,9.49,5.55,.59,"bcb5a6")
    for x in (-5.86,-3.42,-.99,1.03):
        box(x,8.68,23.69,1.78,3.36,1.06,metal("878583"),top="c9c7bb")
        if m.detail:
            for y in (7.95,9.41):
                m.column(x,y,24.75,.59,.09,IRON,10)
                m.column(x,y,24.84,.24,.04,metal("a5a399"),8)
    if m.detail:
        for j in range(12):
            box(1,-10+j*.56,23.2,9.84,.029,.018,"746859")
        for j in range(13):
            box(5,3.15+j*.65,23.21,4.45,.035,.018,"63584d")
