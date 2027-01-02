"""The Broadmoor. Axes follow the frontage and run back into the lot."""
from art import brick, ashlar, glass, metal, room_window, window

PLACE = dict(name="The Broadmoor", group="building", at=[-73.99913031, 40.74582399],
             angle=-28.713116, replace=[[0, 0, 3, 3]], view=[.7, -5, 21, 18.94, 49, 55])

sand = brick("c5a078")
cream = ashlar("e3cfac")
shadow = "785e4b"
lintel = "b18c69"
iron = metal("303c40")
bronze = metal("516361")
roof = "928c82"
L, R, F, B = -23.376, 24.95, -9.104, 9.867
mid = (L + R)/2
width = R-L


def build(m):
    # The two low roofs close only part of the gaps between the three wings.
    plan = [(L,F),(R,F),(R,-2.236),(21.45,-2.236),(21.45,-.14),
            (21.143,-.14),(21.143,B),(-5.455,B),(-5.455,-2.104),
            (-9.182,-2.104),(-9.182,B),(L,B)]
    m.prism(plan, 0, 3.2, sand, cap=roof)
    plan[-2:] = [(-9.182,B),(-19.9,B),(-19.9,-2.104),(L,-2.104)]
    m.prism(plan, 3.2, 5, sand, cap="645d54")
    plan[6:7] = [(21.143,B),(10.46,B),(10.46,-.60),(6.3,-.60),(6.3,B)]
    m.prism(plan, 5, 41, sand, cap=roof)
    # Penthouse wings, including the narrow west chimney end and terrace.
    west = [(L,F),(-20.15,F),(-20.15,-4.9),(-18.38,-4.9),(-18.38,-7.2),
            (-8.05,-7.2),(-8.05,-5.55),(-3.92,-5.55),(-3.92,B),
            (-5.455,B),(-5.455,-2.104),(-9.182,-2.104),(-9.182,3.86),
            (-10.4,3.86),(-10.4,8.75),(-18.42,8.75),(-18.42,1.53),
            (-19.9,1.53),(-19.9,-2.104),(L,-2.104)]
    east = [(4.93,-5.55),(16.8,-5.55),(16.8,-2.236),(21.45,-2.236),
            (21.45,-.14),(19.6,-.14),(19.6,8.89),(11.76,8.89),
            (11.76,-3.72),(6.3,-3.72),(6.3,2.6),(4.93,2.6)]
    m.prism(west,41,44.3,sand,cap="d2cabc")
    m.prism(east,41,44.9,sand,cap="b87660")
    m.box(.505,.965,41,8.85,13.03,9,brick("b99371"),top="d0c9bc",bottom=False)
    for x,y,w,d,h in [(-1.43,-2.3,2.6,3, .42),(3,-1.6,1.6,1.9,.32),(.6,2,.9,1,.22)]:
        m.box(x,y,50,w,d,h,bronze,top=glass("97afb0"))
        if m.detail or h>.4:
            for dy in (-.24,.24):
                m.box(x,y+dy*d,50+h,w,.07,min(.06,.48-h),iron)
    m.box(-21.88,-6.1,44.3,2,4,2.05,"ad9880",top=roof)
    m.box(-22.76,-3.3,44.3,.88,1.65,4.4,sand,top=shadow)
    m.box(19,-5.3,41,2.7,2.55,.72,bronze,top=glass("889d9e"))
    for i in range(4):
        m.box(7.1+i*1.04,-2.65,41,.86,1.28,1.15,"82796e",top="beb7a8")
    for x,y in [(12.3,7.9),(14,8.25),(18.8,8.05),(19,5),(12.4,3)]:
        m.box(x,y,44.9,.8,.8,.52,"865443")
        m.column(x,y,45.42,.42,.76,"586649",6,upper=.30)

    def fence(a,b,z,height,spacing):
        wall=m.wall(a,b)
        count=max(1,round(wall.length/spacing))
        m.wire(wall.pt(0,z+height),wall.pt(wall.length,z+height),.055,iron)
        for i in range(count+1):
            s=i*wall.length/count
            m.wire(wall.pt(s,z),wall.pt(s,z+height),.032,iron)

    for ring,z in [(east,44.9),(west,44.3)]:
        for a,b in zip(ring,ring[1:]+ring[:1]):
            fence(a,b,z,.93,1.3 if m.detail else 2.6)
    m.box(2.42,F+.15,41,45.1,.3,.51,lintel)
    fence((-20,F+.15),(24.9,F+.15),41.51,.62,1.6)
    facade=m.wall((L,F),(R,F))

    def opening(w,s,z,d,h,front=False):
        assert d>.24 and h>.35
        pane=room_window("455461",*w.pt(s,z))
        if m.detail or (front and d>1):
            w.panel(s,z-.06,d+.16,h+.15,"49392e",.045)
        w.panel(s,z,d,h,pane,.085)
        if m.detail:
            w.panel(s,z+h*.53,d,.075,iron,.115)
            if front:
                w.box(s,z-.14,d+.28,.24,.102,lintel,.08)
                w.panel(s,z+h+.1,d+.24,.17,"b48c66",.06)

    # Ten hotel room rows. Narrow lights interrupt the repeated pairs.
    for j in range(10):
        z=7.24+2.885*j
        for i in range(8):
            for k in (-1,1):
                s=(i+.5)*width/8+k*1.47
                opening(facade,s,z,1.18,1.91,True)
                if m.detail and (i*13+j*7+k*4)%11 in (1,4):
                    facade.box(s,z,.91,.58,.43,"c2b8a6",.27)
                    facade.panel(s,z+.07,.7,.27,bronze,.58)
            if i<7:
                opening(facade,(i+1)*width/8,z+.23,.46,1.48,True)

    for z,h,depth,c in [(6.06,.39,.46,iron),(6.45,.16,.69,bronze),
                        (9.45,.23,.35,lintel),(20.99,.25,.43,cream),
                        (35.51,.34,.53,shadow),(35.85,.16,.68,lintel),
                        (40.56,.23,.41,cream)]:
        facade.box(width/2,z,width,depth,h,c,depth*.42)
        if m.detail:
            facade.box(width/2,z-.085,width-.04,depth*.74,.085,shadow,depth*.36)

    def arcade(w,s,z,d,h,base=False,door=False):
        assert h>d/2+.4 and d>.4
        n=12 if m.detail else 6
        tint=glass("304349") if base else room_window("384854",*w.pt(s,z))
        if m.detail or base:
            w.arch(s,z-.08,d+.38,h+.27,lintel if not base else cream,.14,n)
        w.arch(s,z,d,h,iron,.18,n)
        w.arch(s,z+.1,d-.23,h-.23,tint,.22,n)
        w.panel(s,z+h-d*.5-.19,d,.17,iron,.25)
        if m.detail or base:
            w.panel(s,z,.085,h-.13,iron,.27)
            if base:
                w.panel(s,z+2.76,d,.29,iron,.29)
                for side in (-1,1):
                    w.panel(s+side*d*.26,z,.068,h-d*.5,bronze,.32)
            if m.detail:
                w.box(s,z+h-.13,.33,.42,.36,cream,.16)
                w.box(s,z-.12,d+.26,.46,.12,lintel,.14)
        if door:
            for dx in (-.78,.78):
                w.panel(s+dx,z,1.4,2.67,window("826f51"),.35)
                w.panel(s+dx,z,.08,2.67,iron,.39)

    for i in range(13):
        arcade(facade,(i+.5)*width/13,36.36,2.32,3.77)
    facade.box(width/2,0,width,.13,6.06,cream,.04)
    for i in range(-6,7):
        s=width/2+i*3.46+(.94 if i>0 else -.94 if i<0 else 0)
        arcade(facade,s,.36,2.37 if i else 5.16,5.24,True,i==0)
        if i:
            post=s-(1 if i>0 else -1)*(1.73 if abs(i)>1 else 1.46)
            facade.box(post,0,.43,.4,5.68,bronze,.16)
            facade.box(post,5.68,.65,.49,.31,iron,.19)
    for s in (1.01,width-1.01):
        facade.panel(s,.14,1.27,2.97,iron,.17)
        facade.panel(s,3.87,.89,1.32,glass("374348"),.17)
    # Suspended entrance marquee and the single projecting iron balcony.
    m.box(mid,F-1.92,3.43,7.8,4.05,.47,iron,top="686358")
    m.box(mid,F-1.96,3.9,7.93,4.09,.13,bronze)
    m.box(mid,F-3.84,3.12,7.67,.15,.31,"d6cba9")
    for dx in (-3.59,3.59):
        m.wire((mid+dx,F,6.41),(mid+dx,F-3.9,4),.048,iron)
    if m.detail:
        for i in range(-7,8):
            facade.panel(width/2+i*.5,3.56,.37,.21,bronze,3.98)
        for i in range(97):
            facade.box((i+.5)*width/97,5.99,.21,.27,.16,iron,.34)
    m.box(mid,F-.58,21.24,6,1.28,.23,bronze)
    fence((mid-3,F-1.17),(mid+3,F-1.17),21.47,.92,.19 if m.detail else .65)
    for dx in (-3,3):
        fence((mid+dx,F-1.17),(mid+dx,F),21.47,.92,.32)
        m.beam((mid+dx*.84,F,20.42),(mid+dx*.84,F-1,21.26),.11,bronze,4)

    # Courts and rear elevations. The front portion of the west side is blind.
    for a,b,count in [((21.143,B),(10.46,B),5),((6.3,B),(-5.455,B),5),
                      ((-9.182,B),(-19.9,B),5),((-19.9,B),(-19.9,-2.104),5),
                      ((21.143,-.14),(21.143,B),4),((-9.182,-2.104),(-9.182,B),4),
                      ((-5.455,B),(-5.455,-2.104),4),((10.46,B),(10.46,-.6),4),
                      ((6.3,-.6),(6.3,B),4),((R,-2.236),(21.45,-2.236),1)]:
        w=m.wall(a,b)
        for i in range(count):
            s=(i+.5)*w.length/count
            for j in range(10):
                opening(w,s,7.24+2.885*j,1.03,1.85)
            if count>=5:
                arcade(w,s,36.43,1.48,3.45)
            else:
                opening(w,s,36.5,1.08,2.92)
        if count>=5:
            w.box(w.length/2,35.6,w.length,.33,.24,shadow,.13)
    for a,b,n in [((-18.38,-7.2),(-8.05,-7.2),4),((-3.92,-5.55),(4.93,-5.55),4),
                  ((4.93,-5.55),(16.8,-5.55),5),((19.6,8.89),(11.76,8.89),3),
                  ((-10.4,8.75),(-18.42,8.75),3),((4.93,7.48),(-3.92,7.48),3)]:
        w=m.wall(a,b)
        for i in range(n):
            opening(w,(i+.5)*w.length/n,41.81,1.18,1.85)
    for y in (-5.55,7.48):
        w=m.wall((-3.92,y),(4.93,y))
        for x in (1.6,4.43,7.25):
            w.panel(x,46,1.31,1.45,bronze,.06 if y<0 else -.06)
