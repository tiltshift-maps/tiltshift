"""112 Greene. Local X follows the storefront to the south."""
from art import glass, metal, room_window, circle

PLACE = dict(name="112 Greene Street", at=[-73.99942654,40.72458017],
             angle=-122.67788, group="building", view=[0,-11,13,20.22,35,114],
             detail=55, replace=[[0,0,3,3]])

cream, light, relief = "dedad0", "f5efe0", "bbb9ae"
steel = metal("788787")
rail = metal("adbab8")
dark = "495658"
F = -12.918


def build(m):
    b = m.box
    # Registered wall of command 310 from rear to street. Keep both
    # exposed returns and leave the taller neighbor's entire shell intact.
    north = [(-5.1366,12.7292),(-5.1508,6.0373),(-5.139,2.7778),
             (-5.148,1.2869),(-5.1681,-3.7751),(-5.1278,-12.2884)]
    plan = [(-5.853,F),(5.848,F),(5.853,12.918),(-5.848,12.918),
            (-5.848,12.7292),*north,(-5.853,-12.2919)]
    m.prism(plan,0,27.68,"916f5e",cap="898985")

    def front(x,z,w,h,out,tint,depth=.1):
        b(x,F-out+depth/2,z,w,depth,h,tint)

    def panel(x,z,w,h,out,tint):
        y = F-out
        m.quad((x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h),tint)

    # Recessed entry at left, paired shop doors between display lights,
    # paneled service doors and divided transom at right.
    front(0,0,11.69,27.64,.06,cream)
    panel(-4.34,.08,1.87,4.02,.085,"776857")
    front(-4.34,.08,1.48,2.77,.12,relief)
    panel(-4.34,.09,.045,2.74,.15,dark)
    front(4.34,.1,1.86,2.1,.13,relief)
    panel(4.34,2.22,1.86,1.85,.1,glass("30444b"))
    for i in range(4):
        x=3.65+.46*i
        front(x,.24,.37,1.78,.17,cream,.06)
        if m.detail:
            panel(x,.4,.25,1.15,.19,relief)
    front(4.34,2.2,.055,1.9,.19,steel,.15)
    for z in (2.82,3.45):
        panel(4.34,z,1.86,.05,.15,rail)
    for x in (-2.12,0,2.12):
        z = .84 if x else .36
        panel(x,z,1.93,4.12-z,.09,room_window("557780",x,F,z))
        if x:
            front(x,.73,1.96,.11,.28,light,.25)
    for x in (-.91,0,.91):
        front(x,.26,.075,2.67,.18,cream,.14)
    for z,h in ((.23,.54),(2.88,.12)):
        front(0,z,1.91,h,.21,cream,.17)
    for i in range(2):
        b(0,F-.24+i*.1,.15*i,2,.48-.2*i,.15,dark)
    for x in (-5.56,-3.19,-1.06,1.06,3.19,5.56):
        w=.2 if abs(x)<2 else .47
        front(x,0,w,4.22,.29,cream,.26)
        for z,h in ((0,.32),(1.69,.12),(4,.19)):
            front(x,z,w+.08,h,.36,light,.13)
        if m.detail:
            front(x,.48,w*.69,1.08,.33,relief,.05)
            for z in (2.15,2.83,3.51):
                front(x,z,w,.06,.34,light,.08)
    front(0,4.17,11.66,.7,.25,cream,.23)
    front(0,4.86,11.7,.17,.54,light,.52)

    bays = [-4.35,-2.1,0,2.1,4.35]
    levels = [5.03,9.53,13.98,18.29,22.4,26.16]
    for i,z in enumerate(levels[:-1]):
        h = levels[i+1]-z
        for j,x in enumerate(bays):
            sill = z+(.08 if i==j==0 else .38)
            ht = z+h-.69-sill
            w = 1.73 if j in (0,4) else 1.84
            panel(x,sill-.08,w+.15,ht+.21,.09,dark)
            pane = room_window(("506978","67808a","445e6c")[(j+2*i)%3],x,F,sill)
            panel(x,sill,w,ht,.12,pane)
            panel(x,sill+ht*.49,w,.085,.15,cream)
            if m.detail:
                panel(x,sill,.054,ht,.17,relief)
                front(x,sill-.12,w+.07,.11,.29,light,.26)
                front(x,sill+ht+.07,w+.08,.12,.27,relief,.24)
        for x in (-5.59,-3.19,-1.05,1.05,3.19,5.59):
            narrow = abs(x)<2
            w = .21 if narrow else .49
            front(x,z,w,h-.49,.32,cream,.28)
            if m.detail:
                front(x,z+.48,w*.72,h-1.52,.36,relief,.07)
                front(x,z+.58,w*.54,h-1.72,.39,cream,.05)
                for t in (.29,1.29,h-.86):
                    front(x,z+t,w+.08,.11,.41,light,.12)
                front(x,z+1.05,w*.52,.2,.43,light,.15)
        front(0,z+h-.52,11.69,.36,.35,cream,.32)
        front(0,z+h-.16,11.69,.16,.51,light,.48)
        if m.detail:
            front(0,z+h-.55,11.67,.09,.42,relief,.18)
            for j in range(42):
                front(-5.64+j*.275,z+h-.3,.13,.14,.46,light,.12)

    # Modillions under the wide crowning lip, paired at the major piers.
    front(0,26.16,11.68,1.3,.27,relief,.25)
    for x in (-5.53,-5.25,-4.29,-3.33,-3.05,-2.06,-1.05,0,1.05,2.06,3.05,3.33,4.29,5.25,5.53):
        front(x,26.2,.21,1.04,.63,cream,.39)
        if m.detail:
            front(x,26.89,.26,.26,.78,light,.22)
    front(0,27.22,11.7,.28,.85,light,.83)
    front(0,27.5,11.7,.24,.92,cream,.88)

    # Stacked parallel escape flights with open balustrades.
    for i,z in enumerate(levels[:-1]):
        top = levels[i+1] if i<4 else 27.76
        left = -5.66
        right = -2.88 if not i else .92
        b((left+right)/2,F-.83,z-.1,right-left,1.38,.13,steel)
        if not i:
            z = 5.36
        for y in (F-1.47, F-.53):
            a,bx = -5.33,.39
            m.beam((a,y,top),(bx,y,z),.106,steel,4)
            m.beam((a,y,top+1),(bx,y,z+1),.052,rail,4)
            count = 18 if m.detail else 5
            for k in range(count+1):
                t=k/count
                x=a+(bx-a)*t
                base=top+(z-top)*t
                b(x,y,base,.047,.047,1.02,rail)
                if m.detail and k<count and y<F-1:
                    b(x+.15,F-1,base-.14,.34,1,.075,steel)
        z = levels[i]
        b((left+right)/2,F-1.51,z+1,right-left,.084,.08,rail)
        count = (30 if m.detail else 9) if i else (12 if m.detail else 4)
        for k in range(count+1):
            b(left+(right-left)*k/count,F-1.51,z,.059,.06,1.04,rail,bottom=False)
        for x in (left,right):
            b(x,F-.83,z+1,.06,1.36,.08,rail)
            b(x,F-.18,z,.06,.06,1.04,rail)
    b(-5.13,F-.76,27.67,1.2,1.68,.13,steel)
    # Low landing extends to the central stair foot.
    b(-.96,F-.83,5.24,3.86,1.38,.12,steel)
    b(-2.85,F-.83,4.94,.16,1.38,.32,steel)
    b(.89,F-.83,4.95,.1,1.38,.39,steel)
    for x in (-2.72,-1.53,-.34,.85):
        b(x,F-1.48,5.33,.07,.07,.96,rail)
    b(-.935,F-1.48,6.27,3.63,.08,.08,rail)

    for i,z in enumerate(levels[:-1]):
        for j in range(5):
            x=(j-2)*2.16
            b(x,12.94,z+.45,1.36,.08,2.63,room_window("405562",x,13,z))
            if m.detail:
                b(x,13,z+.34,1.6,.22,.12,relief)
                b(x,13,z+1.74,1.39,.07,.08,cream)

    b(5.71,0,27.68,.23,25.8,.36,"afa398")
    # Return the coping into the headhouse on either side of the tank.
    for edge in ([(-5.1363,12.59),*north[1:3],(-5.1449,1.8)],
                 [(-5.1679,-3.8),north[-1],(-5.128,-12.59)]):
        m.prism(edge+[(x+.23,y) for x,y in reversed(edge)],
                27.68,28.04,"afa398")
    b(-5.71,-12.5975,27.68,.23,.605,.36,"afa398")
    b(0,-12.73,27.68,11.17,.28,.36,"afa398")
    b(.2275,12.73,27.68,10.715,.28,.36,"afa398")
    b(-5.4775,12.81,27.68,.695,.12,.36,"afa398")
    m.prism([(-5.1679,-3.8),(-1.58,-3.8),(-1.58,1.8),(-5.1449,1.8),north[3],north[4]],
            27.68,29.78,"847568",cap="b3aea1")
    b(1.9,6.7,27.68,4.6,3.4,.48,relief,top=glass("728c95"))
    for x in (-.32,.78,1.88,2.98,4.08):
        b(x,6.7,28.16,.1,3.4,.09,light)
    for x in (-4,-2,0):
        b(x,10.8,27.68,1.39,1.5,.82,relief,top=dark)
        if m.detail:
            m.column(x,10.8,28.5,.5,.09,steel,10)
    # Cistern on a solid headhouse, with an overhanging metal cap.
    n=16 if m.detail else 10
    x,y=-3.4,-1.54
    m.column(x,y,29.78,1.61,.23,steel,n)
    m.column(x,y,30.01,1.53,3.19,"997960",n)
    if m.detail:
        for z in (30.19,30.73,31.34,32.1,33):
            m.column(x,y,z,1.56,.076,steel,n)
    m.cap(circle(x,y,1.68,n)[::-1],33.2,rail)
    m.column(x,y,33.2,1.68,.59,rail,n,.1)
