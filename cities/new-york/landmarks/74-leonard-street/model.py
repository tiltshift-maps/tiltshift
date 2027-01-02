from art import brick, metal, glass, room_window

PLACE = dict(name="74 Leonard Street", at=[-74.00541306, 40.71727759],
             angle=-31.142, group="building", replace=[[0, 0, 3, 3]],
             view=[0, 12.8, 9.4, 20.63, 32, -143], frame=320)


def build(m):
    fine = m.detail
    box = m.box
    stone, light, shade = "d9c3a3", "f0dec1", "a28a70"
    iron, sash = metal("303038"), metal("414447")
    F = 14.565
    wall = brick("98705b")
    # Local X increases to the viewer's left. Ease the west toe past No. 66.
    m.prism([(-6.362,-10.8),(6.368,-10.8),(6.36,F),(-6.31,F),
             (-6.31,13.55),(-6.368,13.52)], 0, 24.8, wall, cap="837a70")
    m.prism([(-6.361,-14.565),(6.369,-14.566),(6.368,-10.8),(-6.362,-10.8)],
            0, 13, wall, cap="635f5b")

    def band(z, h, depth, paint):
        box(0,F+depth/2,z,12.6,depth,h,paint)

    band(0,5.28,.06,iron)
    band(5.28,19.52,.13,stone)
    # Four pairs of gallery doors and a separate apartment entrance.
    for j in range(5):
        x = (j-2)*2.42
        entry = j == 4
        box(x,F+.09,3.62,1.97,.08,1.51,glass("67808a" if not entry else "373d42"))
        for dx in (-.49,.49):
            box(x+dx,F+.105,.06,.945,.09,3.37,sash)
            box(x+dx,F+.16,.86 if not entry else .32,.68,.06,
                2.32 if not entry else 2.86,glass("577079"))
            if fine:
                box(x+dx,F+.157,.18,.67,.04,.49 if not entry else .1,iron)
                box(x+dx*.32,F+.19,1.07,.042,.08,.54,metal("bda782"))
        if fine and not entry:
            m.beam((x,F+.06,3.68),(x,F+.72,3.54),.036,iron)
            m.column(x,F+.72,3.39,.16,.15,iron,8,upper=.04)
    for i in range(6):
        x = (i-2.5)*2.42
        box(x,F+.31,0,.59,.62,.44,light)
        profile = [(.28,.44),(.28,.54),(.212,.62),(.18,4.72),(.28,5.01),(.29,5.28)]
        if fine:
            profile[2:2] = [(.24,.56),(.265,.59)]
            profile[5:5] = [(.21,4.75),(.19,4.8)]
        else:
            profile = [profile[k] for k in (0,2,3,5)]
        m.lathe(x,F+.315,profile,light,12 if fine else 6)
    band(5.28,.55,.65,light)
    band(5.83,.16,.77,"fff1d8")
    band(5.99,.18,.43,shade)

    for level,(z,head) in enumerate([(6.17,11.33),(11.33,15.98),(15.98,20.18),(20.18,24.05)]):
        top = level == 3
        band(z,.18,.46,shade)
        band(z+.18,.09,.51,light)
        for i in range(6):
            x = (i-2.5)*2.42
            if not top or i in (0,5):
                box(x,F+.23,z+.27,.42,.28,head-z-.87,stone)
                box(x,F+.28,head-.6,.59,.37,.22,light)
                if fine:
                    box(x,F+.28,z+.27,.55,.39,.26,light)
                    for dx in (-.18,0,.18):
                        m.column(x+dx,F+.39,head-.86,.055,.26,shade,6,upper=.107)
                    box(x,F+.23,head-.38,.52,.25,.38,stone)
        for j in range(5):
            x = (j-2)*2.42
            b, t = z+.66, head-.66
            pane = room_window(["456071","526b79","384e61"][(j+level)%3],x,F,b)
            box(x,F+.17,b-.1,1.78,.12,t-b+.24,shade)
            if fine:
                box(x,F+.235,b,1.56,.07,t-b,pane)
                box(x,F+.285,(b+t)/2,1.61,.075,.076,sash)
            else:
                m.quad((x+.78,F+.27,b),(x-.78,F+.27,b),
                       (x-.78,F+.27,t),(x+.78,F+.27,t),pane)
            box(x,F+.255,b-.17,1.92,.34,.14,light)
            # Shallow segmental arch with a stepped intrados.
            n = 8 if fine else 3
            for k in range(n):
                a, c = 2*k/n-1, 2*(k+1)/n-1
                def arch(u, dz, y):
                    return (x+.78*u,F+y,t+.18*(1-u*u)+dz)
                m.quad(arch(c,0,.27),arch(a,0,.27),arch(a,.17,.27),arch(c,.17,.27),light)
                m.tri((x,F+.27,t),arch(c,0,.27),arch(a,0,.27),pane)
                if fine:
                    m.quad(arch(c,0,.27),arch(a,0,.27),arch(a,0,.36),arch(c,0,.36),shade)
                    m.quad(arch(c,0,.36),arch(a,0,.36),arch(a,.09,.36),arch(c,.09,.36),stone)
            if fine:
                for dx in (-.8,.8):
                    box(x+dx,F+.265,b,.08,.09,t-b,sash)
                box(x,F+.26,t+.23,.21,.25,.2,light)
                if (level,j) in [(1,3),(2,1),(3,4)]:
                    box(x-.33,F+.43,b,.72,.5,.39,"b7b4a7")
                    box(x-.33,F+.69,b+.055,.61,.05,.26,sash)
    band(24.05,.14,.45,light)
    band(24.19,.4,.36,shade)
    for i in range(19):
        box((i-9)*.66,F+.48,24.19,.23,.62,.4,light)
    band(24.59,.21,.94,light)
    band(24.8,.13,1.02,stone)
    if fine:
        for i in range(45):
            box((i-22)*.28,F+.38,23.91,.14,.12,.14,stone)

    # Iron stairs climb in the same direction on each run.
    def rod(a,b,r=.031):
        if fine:
            m.beam(a,b,r,iron,5)
        else:
            m.wire(a,b,r,iron)
    stages = [5.18,6.65,11.81,16.46,20.66,24.98]
    for i,z in enumerate(stages):
        left,right = (-5.95,1.86) if i==0 else ((.68,2.5) if i==5 else (-1.39,3.22))
        box((left+right)/2,F+1,z-.13,right-left,1.54,.13,iron)
        for x in (left+.08,right-.08):
            rod((x,F+.14,z-.88),(x,F+1.65,z-.09),.046)
            rod((x,F+.24,z+.91),(x,F+1.76,z+.91))
            rod((x,F+.24,z),(x,F+.24,z+.91))
        count = int((right-left)/(.21 if fine else .72))
        for k in range(count+1):
            x = left+.08+(right-left-.16)*k/count
            rod((x,F+1.76,z),(x,F+1.76,z+.91))
        for h in (.47,.91):
            rod((left+.08,F+1.76,z+h),(right-.08,F+1.76,z+h))
        if i:
            low = stages[i-1]
            start = -.88 if i>1 else .52
            end = 1.74
            for y in (F+.87,F+1.65):
                rod((start,y,low),(end,y,z),.079)
                rod((start,y,low+.78),(end,y,z+.78))
                for u in (0,.5,1):
                    x,h = start+(end-start)*u,low+(z-low)*u
                    rod((x,y,h),(x,y,h+.78))
            count = round((z-low)/(.29 if fine else .68))
            for k in range(count):
                u = (k+.5)/count
                box(start+(end-start)*u,F+1.26,low+(z-low)*u,.25,.84,.065,iron)

    # Rear sash and low annex.
    for y,rows in [(-14.565,[1,6.7]),(-10.8,[13.35,16.75,20.85])]:
        for b in rows:
            for x in (-4.47,-1.49,1.49,4.47):
                box(x,y-.045,b,1.44,.12,2.63,room_window("465967",x,y,b))
                if fine:
                    box(x,y-.1,b-.13,1.69,.27,.13,stone)
                if fine:
                    box(x,y-.119,b+1.31,1.46,.06,.08,sash)
    # Cross-gabled penthouse, with a terrace facing Leonard.
    box(0, -2,24.8,11.72,14,2.32,"d4c9b2")
    roof="aa7959"
    e,r = 27.12,29.14
    for sign in (-1,1):
        y= -2+7*sign
        valley=(0,y-3*sign,r)
        peak=(0,y,r)
        for side in (-1,1):
            corner=(side*3.1,y,e)
            m.tri((0,y,e),corner,peak,light)
            m.tri(corner,peak,valley,roof)
            m.tri(corner,valley,(side*5.86,y,e),roof)
            m.tri((side*.16,y+sign*.05,e),(side*2.45,y+sign*.05,e),
                  (side*.16,y+sign*.05,r-.32),glass("567281"))
            for dx in (.65,2,4.25):
                box(dx*side,y+sign*.05,25.12,1.12,.13,1.79,glass("597485"))
        x=5.86*sign
        m.quad((x,-9,e),(x,5,e),(0,2,r),(0,-6,r),roof)
    box(0,9.55,24.8,12.11,8.85,.07,"a98970")
    box(4.88,10.77,24.87,2.18,5.9,2.61,"77736a")
    box(4.88,10.77,27.48,2.28,6,.16,"a49e91")
    box(3.75,10.68,24.87,.11,1.27,2.09,sash)
    for x in (-2.3,-.52):
        box(x,11.55,24.87,1.12,2.38,.23,"ded1b8")
        box(x,11.55,25.1,.92,2.18,.12,metal("754f49"))
    for x in (-6.1,6.1):
        box(x,1.67,24.8,.24,25,.49,stone)
    box(0,F-.25,24.8,12,.42,.57,light)
    for x in (-4.82,4.82):
        box(x,-9.87,24.8,1.35,1.31,.91,"ada697")
        m.column(x,-9.87,25.71,.49,.09,sash,10)
