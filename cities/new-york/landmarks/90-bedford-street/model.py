from art import brick, glass, metal, room_window, window

PLACE = dict(name="Friends Apartment Building · 90 Bedford Street",
             at=[-74.00524516, 40.73230525], angle=23.29, group="building",
             replace=[[0, 0, 2, 2]], view=[-1, 3, 10, 19.92, 55, 112], frame=410)

# Axes parallel to Grove and Bedford. Start at the little southern spur.
PLAN = [(-4.197,-14.742), (-3.583,-14.742), (-3.583,-14.03), (4.73,-14.03),
        (4.73,-7.71), (3.457,-2.328), (2.695,-2.328), (2.695,1.382),
        (4.73,1.382), (4.73,3.92), (4.178,3.92), (3.391,4.876),
        (3.391,7.70), (4.178,8.545), (4.73,8.545), (4.73,14.21), (-4.197,14.21)]
IRON = "392f30"
STONE = "e2cba8"
SASH = "302e30"
RED = "a53234"
BLUE = "243c73"
SILLS = (4.74,8.11,11.65,15.02,18.34)


def build(m):
    m.prism(PLAN, 0, 10.94, brick("b89f83"), cap=False)
    m.prism(PLAN, 10.94, 21.68, brick("cdb592"), cap="8a8780")
    grove = m.wall(PLAN[-2], PLAN[-1])
    bed = m.wall(PLAN[-1], PLAN[0])

    def opening(w,s,z,arched,width=.97,street=True):
        h = 2.27 if arched else 2.04
        paint = room_window("50606a", *w.pt(s,z))
        if arched:
            if m.detail:
                w.arch(s,z,width+.53,h+.39,"a0866d",.035,8)
                w.arch(s,z,width+.44,h+.32,"d4ba97",.062,8)
            w.arch(s,z,width+.17,h+.09,SASH,.092,7)
            w.arch(s,z+.045,width,h-.045,paint,.13,7 if m.detail else 4)
        else:
            w.panel(s,z,width+.17,h,SASH,.09)
            w.panel(s,z+.06,width,h-.14,paint,.13)
            if street:
                w.panel(s,z+h,width+.37,.25,STONE,.065)
                if m.detail:
                    w.box(s,z+h+.24,width+.46,.18,.073,"a99077",.07)
        if m.detail:
            w.panel(s,z+1,width+.06,.082,SASH,.16)
            w.box(s,z-.105,width+.27,.26,.105,STONE,.082)
            if z==4.74 and street:
                w.panel(s,7.09,.84,.81,STONE,.068)
                w.panel(s,7.17,.68,.65,"a18771",.106)
                m.quad(w.pt(s-.28,7.49,.14),w.pt(s,7.21,.14),
                       w.pt(s+.28,7.49,.14),w.pt(s,7.77,.14),STONE)

    def facade(w,bays):
        L = w.length
        for z,h,c in [(0,.63,"887864"),(1.14,.14,STONE),(3.94,.25,"dec6a3"),
                      (10.91,.26,STONE),(14.57,.10,"e1caac"),(17.94,.09,STONE)]:
            w.box(L/2,z,L,.125,h,c,.016)
        if m.detail:
            for z in (4.72,5.21,5.7,6.19,6.68,7.97,8.49,9.01,9.50,10.86,11.23,15.95,19.65):
                w.panel(L/2,z,L,.042,"967960",.033)
            for z in (9.8,11.29,16.02,19.73):
                w.panel(L/2,z,L,.127,STONE,.049)
        for s in bays:
            for i,z in enumerate(SILLS):
                opening(w,s,z,i in (1,4))
        # Flared projecting crown, extended only around the street corner.
        extension = .53 if w is grove else 0
        for z,d,h,c in [(20.97,.25,.16,"735040"),(21.13,.21,.36,"583e33"),
                        (21.49,.64,.19,"684738"),(21.68,.70,.11,"996e51")]:
            w.box((L+extension)/2,z,L+extension,d,h,c,d/2-.08)
        if m.detail:
            n = round(L/.80)
            for i in range(n):
                s = L*(i+.5)/n
                w.box(s,21.09,.175,.37,.405,"85583f",.16)
                w.box(s,21.34,.245,.55,.15,"906549",.22)

    facade(grove,[1.19,3.36,5.53,7.73])
    facade(bed,[1.12,4.62,7.05,11.04,13.41,14.93,17.28,21.29,23.65,25.36,27.68])
    for s in (9.03,19.30):
        bed.box(s,10.96,1.35,.24,10.61,brick("d0b895"),.065)
        for dx in (-.27,.27):
            bed.arch(s+dx,11.22,.31,5.46,"89694e",.215,5)
            bed.arch(s+dx,11.22,.21,5.37,"b79b79",.24,5)
        bed.box(s,21.48,1.66,.72,.36,"704b39",.32)

    for i,sites in [(2,[1.18,3.08,5.26,7.17]),(3,[1.25,3.63]),
                    (4,[1.34,3.69]),(6,[.92,2.75]),(11,[1.4])]:
        w = m.wall(PLAN[i],PLAN[i+1])
        for s in sites:
            for z in SILLS:
                opening(w,s,z,False,.82,False)
        if i in (2,4,6,11):
            w.box(w.length/2,21.68,w.length,.16,.32,"aa927a",-.09)

    def cafe(w,start,end,panes):
        s = (start+end)/2
        span = end-start
        w.panel(s,.44,span,2.76,glass("374754"),.21)
        step = span/panes
        for j in range(panes):
            if j%3==1:
                w.panel(start+(j+.5)*step,.51,step-.08,1.38,window("a78966"),.23)
        for j in range(panes+1):
            w.panel(start+j*step,.41,.076,2.84,"92272b",.26)
        for z in (.43,1.19,1.94,2.67):
            w.panel(s,z,span,.088,RED,.29)
        a,b = start-.06,end+.06
        m.quad(w.pt(a,2.99,1.09),w.pt(b,2.99,1.09),w.pt(b,3.74,.14),w.pt(a,3.74,.14),BLUE)
        w.box(s,2.76,b-a,.07,.247,BLUE,1.07)
        for v in (a,b):
            m.wire(w.pt(v,2.96,.12),w.pt(v,2.96,1.08),.031,IRON)

    grove.box(4.46,.13,8.91,.23,3.96,RED,.038)
    bed.box(2.36,.13,4.72,.24,3.96,RED,.039)
    cafe(grove,3.61,8.91,6)
    cafe(bed,.03,2.89,3)
    grove.arch(1.08,1.17,.92,1.88,SASH,.21,6)
    for w,s in [(bed,3.77),(grove,2.88)]:
        w.panel(s,.08,1.21,2.94,"661820",.20)
        w.panel(s,1.01,.87,1.79,glass("38454c"),.25)
        w.panel(s,.14,1,.19,"c3995b",.27)
    for s in (6.89,10.93,13.32,15.13,17.55,21.3,23.65,25.36,27.68):
        bed.arch(s,1.27,1.31,2.32,"8e745c",.052,7)
        bed.arch(s,1.29,1.03,2.16,room_window("42474c",*bed.pt(s,1.29)),.102,6)
    bed.arch(9.03,.03,2.44,3.88,STONE,.11,9)
    bed.arch(9.03,.05,1.99,3.61,SASH,.16,9)
    for s in (8.61,9.45):
        bed.panel(s,.28,.77,2.48,"623d2d",.2)
        bed.panel(s,1.02,.58,1.52,glass("41515a"),.24)
    for j in range(3):
        bed.box(9.03,j*.12,2.31-j*.09,.94-j*.24,.12,"ac9885",.39-j*.09)

    def escape(w,s):
        def rod(a,b,r=.027):
            m.wire(w.pt(*a),w.pt(*b),r,IRON)
        for i,z in enumerate(SILLS):
            z -= .19
            a,b = s-2.02,s+2.02
            w.box(s,z-.12,4.04,1.15,.12,metal(IRON),.55)
            rod((a,z+.91,1.1),(b,z+.91,1.1),.043)
            for x in (a,b):
                rod((x,z+.91,0),(x,z+.91,1.1),.04)
                rod((x,z,0),(x,z+.91,0))
                rod((x,z-.73,0),(x,z-.09,1.01),.055)
            n=20 if m.detail else 6
            for j in range(n+1):
                x=a+(b-a)*j/n
                rod((x,z,1.1),(x,z+.91,1.1))
            if i:
                low = SILLS[i-1]-.19
                for d in (.35,.99):
                    rod((a+.26,z,d),(s+.51,low,d),.071)
                for j in range(1,13 if m.detail else 7):
                    t=j/(13 if m.detail else 7)
                    x=a+.26+2.27*t
                    h=z+(low-z)*t
                    rod((x,h,.35),(x,h,.99),.05)
    escape(grove,4.43)
    escape(bed,25.75)
    # Low roof access and skylight near the two courts.
    m.box(1.50,-1.82,21.68,1.94,3.53,1.54,"d5ceb9")
    m.box(1.50,-1.82,23.22,2.12,3.71,.13,"ebe4d5")
    m.box(1.37,-.38,23.35,1.44,.60,.31,"777776")
    m.box(.80,4.95,21.68,2.86,3.06,.27,"665e56")
    m.box(.80,4.95,21.95,2.64,2.85,.13,glass("66747b"))
    if m.detail:
        for x in (-.46,.17,.80,1.43,2.06):
            m.box(x,4.95,22.08,.055,2.85,.06,"aea695")
    for y,l in [(11.7,1.29),(5.52,2.34),(-5.1,2.31),(-12.21,1.32)]:
        m.box(-3.72,y,21.68,.71,l,.87,brick("c4a789"))
        m.box(-3.72,y,22.55,.86,l+.15,.12,STONE)
        if m.detail:
            for d in (-.26,.26):
                m.box(-3.72,y+d,22.67,.37,.37,.04,"544f46")
