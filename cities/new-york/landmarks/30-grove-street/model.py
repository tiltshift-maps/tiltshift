"""Grove Street faces local north. Stair climbs west across the areaway."""
from art import brick, glass, metal, room_window

PLACE = dict(name="30 Grove Street", group="building", at=[-74.00478988, 40.73249294],
             angle=23.3194, replace=[[0, 0, 2, 2]], clear=[[-1.3, 11.31, .8, .8]],
             frame=370, view=[0, 4, 7.9, 20.35, 57, 145])

IRON = "282932"
STONE = "a57a67"
SASH = "382f2f"
COPING = "c5b4a4"


def build(m):
    # West follows the registered wall up to its front corner. East is
    # shared with the pending replacement, independent of generated eaves.
    lower = [(-3.383,-8.086), (3.139,-8.088), (3.147,2.217), (3.152,8.082),
             (-3.142,8.085), (-3.424,7.19), (-3.369,2.265), (-3.391,-4.259)]
    upper = [(-3.388,-3.36), (3.143,-3.36), *lower[2:-1]]
    m.prism(lower, 0, 2.69, "a37661", cap=False)
    m.prism(lower, 2.69, 7.3, brick("b76247"), cap="746d66")
    m.prism(upper, 7.3, 14.3, brick("b76247"), cap="918579")
    box = m.box

    def rail(a,b,count):
        for i in range(count+1):
            x,y,z = [p+(q-p)*i/count for p,q in zip(a,b)]
            box(x,y,z-.04,.052,.052,1.01,IRON)
            if m.detail and i < count:
                dx,dy,dz = [(q-p)/count for p,q in zip(a,b)]
                diamond = [(x+dx*t,y+dy*t,z+dz*t+h)
                           for t,h in ((0,.48),(.5,.68),(1,.48),(.5,.28))]
                for p,q in zip(diamond,diamond[1:]+diamond[:1]):
                    m.wire(p,q,.017,IRON)
        for h in (.12,.94):
            m.beam((*a[:2],a[2]+h),(*b[:2],b[2]+h),.041,IRON,4)

    def bay(x,y,z,w,h,sign,parlor=False):
        assert w > .3 and h > .4
        pane = room_window("526875",x,y,z)
        box(x,y,z,w,.14,h,SASH)
        wall = m.wall((x+sign*w/2,y),(x-sign*w/2,y))
        wall.panel(w/2,z+.09,w-.18,h-.18,pane,.085)
        box(x,y,z-.10,w+.18,.33,.13,STONE)
        box(x,y,z+h,w+.26,.24,.24,STONE)
        box(x,y+sign*.093,z+h*.51,w-.12,.07,.065,SASH)
        if m.detail:
            for k in ([0] if parlor else [-1,1]):
                box(x+k*w*.14,y+sign*.09,z+.06,.038,.047,h-.12,SASH)
            for f in (.26,.78):
                box(x,y+sign*.087,z+f*h,w-.12,.04,.035,SASH)
        if parlor:
            rail((x-.51,8.27,z),(x+.51,8.27,z),5 if m.detail else 2)

    for x in (2.08,.18,-1.88):
        if x > -1:
            bay(x,8.08,.35,1.13,1.73,1)
            bay(x,8.08,2.97,1.16,3.06,1,True)
        bay(x,8.08,7.23,1.13,2.33,1)
        bay(x,8.08,10.85,1.08,1.69,1)
        for y,z,h in [(-8.086,.24,1.96),(-8.086,3.02,3.12),
                      (-3.36,7.63,2.34),(-3.36,10.91,1.87)]:
            bay(x,y,z,1.42,h,-1)
    box(0,8.1,2.55,6.28,.24,.16,"bc9380")
    if m.detail:
        for z in (.65,1.35,2.05):
            box(0,8.09,z,6.27,.052,.032,"825742")
        for x in (.18,2.08):
            for i in range(-3,4):
                box(x+.132*i,8.202,.33,.028,.034,1.76,IRON)

    # Paired doors, deep brownstone surround and a shallow triangular hood.
    x = -1.88
    for z,h in [(0,2.21),(2.68,2.61)]:
        box(x,8.1,z,1.36,.21,h,"392625")
        for dx in (-.29,.29):
            if z == 0:
                box(x+dx,8.2,.32,.48,.055,1.63,glass("544f49"))
            elif m.detail:
                for base,height in [(2.85,.64),(3.65,.87),(4.66,.43)]:
                    box(x+dx,8.213,base,.47,.055,height,"583731")
                    box(x+dx,8.239,base+.06,.35,.05,height-.12,"412925")
    box(x,8.11,5.29,1.33,.18,.47,glass("8c7661"))
    for dx in (-.81,.81):
        box(x+dx,8.14,2.67,.28,.35,3.16,STONE)
    box(x,8.14,5.76,1.9,.38,.29,STONE)
    box(x,8.19,6.05,2.13,.51,.106,"c09480")
    for y in (8.07,8.42):
        m.tri((x+1.06,y,6.156),(x-1.06,y,6.156),(x,y,6.48),STONE)
    for dx in (-1.07,1.07):
        m.beam((x+dx,8.23,6.15),(x,8.23,6.48),.067,"caa28b",4)
        m.quad((x+dx,8.06,6.15),(x+dx,8.42,6.15),(x,8.42,6.48),(x,8.06,6.48),STONE)

    # Open iron stair leaves the lower entry visible.
    box(-1.88,8.91,2.45,2.08,1.7,.23,IRON)
    for i in range(14):
        box(-.71+i*.26,9.07,(14-i)*2.68/14-.105,.26,1.38,.105,IRON)
    for y in (8.42,9.72):
        m.beam((-.97,y,2.47),(2.72,y,-.01),.129,IRON,4)
        rail((-.84,y,2.68),(2.8,y,0),14 if m.detail else 7)
    rail((-2.88,9.72,2.68),(-.9,9.72,2.68),8 if m.detail else 3)
    rail((-2.88,8.16,2.68),(-2.88,9.65,2.68),5 if m.detail else 2)
    for x in (-2.86,-.94):
        box(x,9.66,0,.087,.087,2.46,IRON)
    rail((-3,10.12,0),(2.99,10.12,0),24 if m.detail else 9)

    for z,d,h in [(13.14,.26,.17),(13.31,.32,.52),(13.83,.85,.21),(14.04,1,.26)]:
        box(0,8.076,z,6.27,d,h,metal("34403d"))
    for i in range(13):
        box(-2.94+.49*i,8.32,13.43,.14,.36,.4,"536058")
    for y,z,width in [(-5.73,7.3,4.68),(2.35,14.3,11.4)]:
        for x in (-3.22,3.035):
            box(x,y,z,.18,width,.38,COPING)
        box(-.1,y-width/2+.09,z,6.05,.18,.38,COPING)
    for x in (-1.55,0,1.55):
        box(x,-5.55,7.3,1.24,1.37,.83,metal("918f87"))
        m.column(x,-5.55,8.13,.46,.08,"494d4e",10)
        if m.detail:
            m.column(x,-5.55,8.21,.14,.05,"aaa99d",8)
    greenhouse(m)


def greenhouse(m):
    frame = "dae0d8"
    pane = glass("98b5b8")
    m.box(-.25,.25,14.3,4.94,5.78,.34,"b8b2a5")
    m.box(-.25,.25,14.64,4.8,5.6,1.84,pane)
    for y in (-2.55,3.05):
        m.box(-.25,y,16.4,4.94,.13,.14,frame)
        for i in range(9 if m.detail else 5):
            m.box(-2.65+i*(.6 if m.detail else 1.2),y,14.6,.068,.095,1.83,frame)
        m.quad((-2.65,y,16.48),(2.15,y,16.48),(2.15,.25,17.42),(-2.65,.25,17.42),pane)
        for i in range(11 if m.detail else 5):
            x = -2.65+i*(.48 if m.detail else 1.2)
            m.beam((x,y,16.48),(x,.25,17.42),.045,frame,4)
    for x in (-2.65,2.15):
        m.tri((x,-2.55,16.48),(x,3.05,16.48),(x,.25,17.42),pane)
        for y in (-1.15,.25,1.65):
            m.box(x,y,14.6,.09,.065,2.81 if y == .25 else 2.34,frame)
    m.box(-.25,.25,17.38,4.96,.14,.15,frame)
    m.box(.25,6,14.3,2.36,1.2,.66,"b7aa94")
    for x in (-2.46,2.37):
        m.box(x,5.54,14.3,.84,2.52,.54,"726257")
        m.box(x,5.54,14.84,.78,2.44,.46,"52674b")
