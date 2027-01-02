from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="56 Court Street", group="building", at=[-73.99141253,40.6922485],
             angle=-19.9062, replace=[[0,0,3,3]], view=[8.8,0,14.6,20.19,37,-111], frame=320)

def build(m):
    ring = [(-9.575,-5.962),(9.5805,-5.962),(9.575,5.9636),(-9.5802,5.9635)]
    f,n,r = [m.wall(ring[i],ring[(i+1)%4]) for i in (1,2,3)]
    chalk, stone, shade = 'eee4cf', ashlar('ded6c5'), '968778'
    iron, sash = metal('563e38'), metal('39363a')
    roof = 'd3cebb'
    m.prism(ring,0,26.55,brick('b8aa98'),roof)
    f.box(5.96,0,11.91,.16,10.9,stone)
    f.box(5.96,25.98,11.91,.27,1.82,stone)
    for z,h,d in [(7.05,.21,.42),(10.8,.16,.48),(25.94,.22,.47),(27.67,.13,.42)]:
        f.box(5.96,z,11.89,d,h,chalk,.09)
        if m.detail:
            f.box(5.96,z-.07,11.86,.31,.07,shade,.11)

    def pane(w,s,z,width,height,out):
        assert width>.25 and height>.3
        w.panel(s,z,width,height,sash,out)
        w.panel(s,z+.1,width-.17,height-.19,room_window('526474',*w.pt(s,z+height/2)),out+.044)
        if m.detail:
            w.panel(s,z+height*.48,width-.14,.065,sash,out+.073)
            w.box(s,z-.09,width+.13,.29,.095,'d9cab0',out-.045)

    bays=[2.18,5.96,9.74]
    for c in bays:
        f.panel(c,7.68,2.52,2.56,shade,.105)
        for side in (-1,1):
            pane(f,c+side*.596,7.8,1.19,2.34,.14)
            for floor in range(4):
                pane(f,c+side*.733,11.34+3.78*floor,1.085,2.34,.045)
    for j in range(3):
        for s in (3,4.45,10.2,14.9,16.35):
            pane(n,s,15.12+3.78*j,1.03,2.12,.04)
    for j in range(6):
        for s in (1.25,2.68,5.23,6.67,9.22,10.65):
            pane(r,s,4.02+3.78*j,1,2.04,.04)

    # Two pointed shop openings with different spring lines.
    def pointed(s,z,w,h,out,tint,edge):
        half=w/2
        path=[(-1,0),(-.94,.34),(-.77,.62),(0,1),(.77,.62),(.94,.34),(1,0)]
        pts=[f.pt(s+x*half,z+y*h,out) for x,y in path]
        for a,b in zip(pts,pts[1:]):
            m.tri(f.pt(s,z,out),b,a,tint)
            if m.detail:
                m.beam(a,b,edge,chalk,4)
    for s,w,spring,bars in [(2.09,3.28,5.32,3),(7.8,7.44,5.48,7)]:
        f.panel(s,0,w,spring,sash,.12)
        pointed(s,spring,w,6.88-spring,.12,sash,.097)
        pitch=w/bars
        for i in range(bars):
            t=s-w/2+(i+.5)*pitch
            f.panel(t,4.02,pitch-.105,spring-4.04,glass('475361'),.16)
            f.panel(t,.19,pitch-.11,2.68,room_window('385261',*f.pt(t,.19)),.16)
            if m.detail:
                f.panel(t,2.26,pitch-.09,.075,iron,.19)
                if i==bars//2:
                    f.box(t+.3,.88,.045,.16,.68,chalk,.23)
        fabric='743c3c' if bars==3 else '244644'
        f.box(s,2.87,w-.08,.72,.6,fabric,.37)
        f.box(s,2.8,w-.03,.81,.11,iron,.39)
    f.box(7.8,3.49,7.42,.26,.43,stone,.12)
    f.box(4.73,.05,1.06,.4,3.38,iron,.22)
    f.panel(4.73,.24,.86,2.50,glass('576878'),.46)
    f.box(4.73,3.09,1.16,.99,.23,'273437',.5)

    # Clustered shafts, corbels and miniature gables.
    for s in (.4,4.07,7.85,11.52):
        outer=s<1 or s>11
        f.box(s,7.23,.61,.46,20.48 if outer else 3.58,stone,.15)
        f.box(s,6.92,.74,.58,.31,chalk,.19)
        if m.detail:
            for dx in (-.22,.22):
                f.box(s+dx,7.29,.075,.22,20.29 if outer else 3.46,chalk,.34)
            for z in (6.71,6.52):
                f.box(s,z,.4 if z>6.6 else .26,.38,.19,shade,.15)
        if outer:
            f.box(s,27.6,.7,.71,.3,chalk,.12)
            for i in range(4):
                d=.56-.105*i
                f.box(s,27.9+i*.48,d,d,.48,stone,.12)
                if m.detail:
                    f.box(s,28.24+i*.48,d+.105,d+.105,.1,chalk,.12)
            f.box(s,29.82,.15,.15,.34,shade,.12)
        else:
            pointed(s,10.94,.93,.68,.2,stone,.081)
            if m.detail:
                for z in (8.03,9.63):
                    pointed(s,z,.4,.34,.39,shade,.045)
    for i in range(12):
        s=1.23+.86*i
        f.panel(s,26.44,.72,.51,shade,.158)
        pointed(s,26.95,.72,.43,.158,shade,.052)
        if m.detail:
            for dx in (-.178,.178):
                f.arch(s+dx,26.46,.285,.39,chalk,.194,6)
            f.arch(s,26.82,.21,.24,chalk,.197,6)
    for s in (4.52,5.15,6.77,7.4):
        f.box(s,26.09,.24,.45,1.89,chalk,.135)
        f.box(s,27.98,.135,.19,.31,shade,.135)

    # Flight stringers and open railings on the left pair.
    f.box(2.14,3.89,3.32,1.2,.11,iron,.64)
    for i,z in enumerate((7.51,11.05,14.83,18.61,22.39)):
        f.box(2.14,z,3.24,1.22,.132,iron,.67)
        for a,b in [((.52,.11),(.52,1.28)),((.52,1.28),(3.76,1.28)),((3.76,1.28),(3.76,.11))]:
            def rail(t,h):
                return f.pt(a[0]+t*(b[0]-a[0]),z+h,a[1]+t*(b[1]-a[1]))
            m.wire(rail(0,1),rail(1,1),.037,iron)
            count=(16 if a[1]==b[1] else 6) if m.detail else 3
            for j in range(count+1):
                m.wire(rail(j/count,.1),rail(j/count,1),.021,iron)
        low=(4.0,7.51,11.05,14.83,18.61)[i]
        for d in (.62,1.12):
            m.wire(f.pt(2.95,low,d),f.pt(1.13,z,d),.048,iron)
        if m.detail:
            for j in range(1,13):
                x=2.95-1.82*j/13
                h=low+(z-low)*j/13
                m.wire(f.pt(x,h,.62),f.pt(x,h,1.12),.035,iron)

    # Low pale coping, service penthouse and adjacent lower enclosure.
    for y in (-5.84,5.84):
        m.box(0,y,26.55,19.1,.21,.49,stone)
    m.box(-9.43,0,26.55,.22,11.4,.49,stone)
    m.box(.38,-3.21,26.55,4.42,5.42,5.86,brick('ad9985'))
    m.box(.38,-3.21,32.41,4.55,5.46,.19,chalk)
    m.box(-3.61,-4.47,26.55,3.56,2.53,2.2,stone)
    m.box(-3.61,-4.47,28.75,3.62,2.65,.18,shade)
    m.box(6.07,-2.95,26.55,5.91,5.23,.12,'ae9888')
    for x,y,z in [(-7.9,3.92,26.55),(7.83,-1.48,26.67)]:
        m.box(x,y,z,1.54,1.94,.32,chalk)
        m.box(x,y,z+.32,1.29,1.71,.09,glass('718187'))
    for x in (-3.89,-2.13,-.37):
        m.box(x,2.89,26.55,1.35,1.54,1.04,metal('948d81'))
        m.column(x,2.89,27.59,.55,.12,sash,10)
        if m.detail:
            m.column(x,2.89,27.71,.38,.05,shade,10)
            for j in range(4):
                m.box(x,3.665,26.72+j*.19,1.16,.06,.082,iron)
