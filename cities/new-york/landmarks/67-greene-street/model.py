from art import brick, metal, glass, room_window

# Local X follows the odd-numbered frontage towards 69.
PLACE = dict(name="67 Greene Street", group="building",
             at=[-74.00112171, 40.72330868], angle=57.253886,
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(3.18, -15.805), (3.923, -15.805),
                           (3.929, 8.95), (3.18, 8.95)]],
             view=[0, -16, 13.6, 20.85, 41, -65], frame=355)

ivory = metal("eedcba")
edge = metal("fff1d5")
shade = "ae9375"
rail = metal("cdb890")
slate = metal("474444")
roof = "d6d2c9"
F = -15.806


def build(m):
    b = m.box
    fine = m.detail
    masonry = brick("986754")
    m.prism([(-3.931,F),(3.923,F),(3.929,9.528),(-3.925,9.528)],
            0,22.83,masonry,roof)
    m.prism([(-3.925,9.528),(3.929,9.528),(3.93,15.806),(-3.924,15.806)],
            0,7.1,masonry,"86837c")

    def front(x,z,w,h,color,out,depth):
        b(x,F-out,z,w,depth,h,color)

    def pane(x,y,z,w,h,tint,back=False):
        a = w/2 * (-1 if back else 1)
        m.quad((x-a,y,z),(x+a,y,z),(x+a,y,z+h),(x-a,y,z+h),tint)

    # Cast-iron skin and three openings between four orders.
    front(0,0,7.84,22.82,ivory,.041,.084)
    levels = (5.64,10.04,14.17,18.12,21.91)
    bays = (-2.63,-.29,2.05)
    front(0,0,7.84,.39,slate,.52,1.04)
    front(0,0,7.84,.2,"373433",1.18,.29)
    for i,x in enumerate(bays):
        base = .94 if i == 0 else .4
        pane(x,F-.104,base,1.98,4.47-base,glass("334349"))
        front(x,3.43,2,.13,ivory,.15,.1)
        if i:
            front(x,base,.11,3.03,edge,.15,.1)
        if fine:
            for dx in (-.97,.97):
                front(x+dx,base,.1,4.5-base,edge,.17,.13)
            if i:
                for dx in (-.49,.49):
                    front(x+dx,.42,.88,.57,ivory,.15,.1)
                    front(x+dx,.51,.67,.36,shade,.21,.04)
                    front(x+dx,.55,.59,.28,ivory,.24,.04)
                for dx in (-.13,.13):
                    front(x+dx,1.39,.045,.52,slate,.26,.08)
            else:
                front(x,.47,1.94,.41,slate,.17,.13)
                for k in range(12):
                    front(x-.88+.16*k,.49,.036,.38,rail,.25,.04)
    if fine:
        b(-1.22,F-.77,4.21,.055,1.19,.064,slate)
        b(-1.22,F-.87,3.44,.079,.93,.66,slate)

    for floor,(lo,hi) in enumerate(zip((.39,)+levels,levels)):
        head = hi-(.96 if floor==0 else .48)
        if floor:
            for k,x in enumerate(bays):
                z = lo+.18
                tint = room_window(("395263","4a6471","344959")[(k+floor)%3],x,F,z)
                pane(x,F-.107,z,1.97,head-z,shade)
                pane(x,F-.134,z+.07,1.77,head-z-.17,tint)
                front(x,z+(head-z)*.47,1.84,.088,ivory,.16,.07)
                if fine:
                    front(x,z,.052,head-z,rail,.16,.055)
                    for dx in (-.91,.91):
                        front(x+dx,z,.063,head-z,edge,.151,.07)
                        # Chamfered shoulders beneath the lintel.
                        d = .28 if dx<0 else -.28
                        m.tri((x+dx,F-.21,head-.24),(x+dx+d,F-.21,head),
                              (x+dx,F-.21,head),ivory)
                    front(x,head,2.04,.11,edge,.2,.23)
        for x in (-3.77,-1.46,.88,3.22):
            r = .155 if floor else .205
            m.column(x,F-.219,lo,r,head-lo,ivory,10 if fine else 6,
                     upper=r*.85,cap=False)
            front(x,head-.11,r*2.8,.16,edge,.213,.45)
            if fine:
                for z,rad,h in ((lo,r+.05,.13),(lo+.13,r+.024,.07),
                                (head-.39,r+.017,.07),(head-.32,r+.035,.21)):
                    m.column(x,F-.219,z,rad,h,edge,10)
        front(3.61,lo,.56,hi-lo,ivory,.21,.33)
        if fine:
            for j in range(9):
                front(3.61,lo+j*(hi-lo)/9,.59,(hi-lo)/9-.054,edge,.39,.09)
            front(3.59,hi-.74,.61,.57,shade,.42,.36)
            front(3.59,hi-.61,.52,.45,ivory,.53,.29)
        front(0,hi-.29,7.83,.18,shade,.265,.48)
        front(0,hi-.14,7.84,.19,edge,.32,.65)
        if fine:
            front(0,hi-.43,7.8,.115,ivory,.215,.34)
    for z,d,h,col in ((22.04,.57,.41,ivory),(22.45,.94,.17,shade),
                      (22.62,1.03,.21,edge),(22.83,.95,.09,slate)):
        front(0,z,7.84,h,col,d/2,d)
    for i in range(12):
        x = -3.57+i*.647
        front(x,22.09,.24,.39,edge,.61,.49)
        if fine:
            front(x,22.25,.32,.19,ivory,.7,.39)
            for j in (0,.31):
                front(x+j,5.05,.126,.15,edge,.36,.23)

    # The escape hugs the seam of the pair and climbs left towards the roof.
    for lo,hi in zip(levels,levels[1:]+(23.1,)):
        front(-1.38,lo,4.84,.115,rail,1.055,1.28)
        for z in (lo+.18,lo+1.07):
            front(-1.38,z,4.84,.063,edge,1.67,.066)
        for j in range(25 if fine else 7):
            front(-3.78+j*(.2 if fine else .8),lo+.1,.038,.98,rail,1.67,.045)
        for x in (-3.78,1.02):
            front(x,lo+1.07,.055,.057,rail,1.05,1.26)
            if fine:
                for j in range(6):
                    front(x,lo+.1,.046,.98,rail,.52+j*.19,.046)
        for out in (.69,1.44):
            for t in (0,.5,1):
                front(.45-2.84*t,lo+.11+t*(hi-lo),.048,.86,rail,out,.048)
            for rise in (0,.86):
                m.beam((.45,F-out,lo+.11+rise),(-2.39,F-out,hi+.11+rise),
                       .055 if not rise else .032,edge,4)
        count = 17 if fine else 8
        for j in range(count):
            t = (j+.5)/count
            front(.45-2.84*t,lo+.09+(hi-lo)*t,2.92/count,.061,rail,1.06,.81)
    for x in (-2.72,-2.05):
        front(x,23.07,.059,1.43,rail,.65,.07)
    for j in range(5):
        front(-2.385,23.11+.31*j,.68,.045,edge,.65,.055)

    # Yard-facing loft windows above the low tail.
    for i,z in enumerate((7.49,10.8,14.87,18.82)):
        for x in (-2.34,0,2.34):
            h = 1.76 if not i else 2.52
            pane(x,9.56,z,1.36,h,room_window("405565",x,9.53,z),True)
            b(x,9.62,z-.13,1.62,.24,.13,"c7ae92")
            if fine:
                b(x,9.6,z+h*.5,1.4,.09,.083,slate)
                b(x,9.6,z,.076,.09,h,slate)
                b(x,9.6,z+h,1.54,.18,.19,"b79878")
    for x in (-3.81,3.81):
        b(x,-3.14,22.83,.2,25.32,.32,"c6bdb0")
        b(x,12.66,7.1,.2,6.24,.26,"867368")
    b(0,9.4,22.83,7.38,.21,.31,"c6bdb0")
    b(0,15.68,7.1,7.4,.21,.26,"867368")
    # Small grouped mechanicals at the yard end, clear central membrane.
    for x in (-2.66,-1.26,.14):
        b(x,8.07,22.83,1.22,1.87,.18,slate)
        b(x,8.07,23.01,1.03,1.59,.71,metal("aaa99f"))
        m.column(x,8.07,23.72,.39,.05,slate,8)
        if fine:
            for j in range(6):
                b(x,8.07+(j-2.5)*.104,23.77,.58,.041,.03,rail)
    for y in (-11.3,-3,4.9):
        m.column(3.38,y,22.83,.118,.46,slate,8)
