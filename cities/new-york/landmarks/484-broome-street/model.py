"""The two Romanesque arcades at Broome and Wooster."""
from math import cos, sin, pi
from art import brick, metal, room_window, glass

PLACE = dict(name="484–490 Broome Street", at=[-74.0022631, 40.72321751],
             angle=-32.67638, group="building", replace=[[0, 0, 2, 2]],
             view=[2, -3, 12.7, 19.37, 56, -7], detail=55)

red = brick("b7765b")
stone, edge, shade = "a36350", "d09270", "814b40"
iron, trim = metal("303942"), metal("596069")
roof = "928a81"
X, Y = 15.12, 11.375


def build(m):
    fine = m.detail
    # The rear court bottoms out above the shops.
    outline = [(-X,-Y),(X,-Y),(X,Y),(-.58,Y),(-.58,7.55),
               (-7.57,7.55),(-7.57,Y),(-X,Y)]
    m.prism(outline, 0, 24.5, red, roof)
    m.box(-4.075,9.4625,0,6.99,3.825,6.2,stone,top="635955")
    front, side = m.wall(*outline[:2]), m.wall(*outline[1:3])

    def arc(w, x, z, r, thickness, paint, depth, n):
        def point(i, radius):
            a = i*pi/n
            return w.pt(x+radius*cos(a), z+radius*sin(a), depth)
        for i in range(n):
            m.quad(point(i,r),point(i,r+thickness),point(i+1,r+thickness),
                   point(i+1,r),paint)

    def pane(w, x, z, width, height, rounded=False, frame=shade, blind=False):
        tint = stone if blind else room_window("435564", *w.pt(x,z))
        if rounded:
            w.arch(x,z,width+.22,height+.11,frame,.07,10 if fine else 5)
            w.arch(x,z,width,height,tint,.11,10 if fine else 5)
            if fine:
                arc(w,x,z+height-width/2,width/2+.11,.125,
                    edge if frame == shade else trim,.155,12)
        else:
            w.panel(x,z,width+.21,height+.12,frame,.07)
            w.panel(x,z,width,height,tint,.11)
        if fine and not blind:
            w.box(x,z-.105,width+.34,.28,.11,frame,.055)
            w.panel(x,z+height*.49,width,.085,iron,.146)
            w.panel(x,z,.055,height-.06,iron,.17)

    def tower(w, start, span, count):
        mid = start+span/2
        w.box(mid,24.48,span,.62,.99,red,-.21)
        w.box(mid,25.47,span,.88,.21,shade,-.09)
        for j in range(count):
            w.arch(start+.43+(j+.5)*(span-.86)/count,23.32,
                   (span-.86)/count*.73,1.18,stone,.15,5)
        if fine:
            w.box(mid,25.01,span,.45,.12,edge,.06)
            w.box(mid,23.2,span,.32,.1,shade,.04)
            for j in range(count*2):
                w.panel(start+(j+.5)*span/(2*count),25.14,.105,.29,shade,.17)
        for x in (start+.24,start+span-.24):
            m.column(*w.xy(x,.05),12.76,.18,12.71,edge,8 if fine else 5)
            w.box(x,24.92,.42,.52,.9,stone,.14)
            if fine:
                for j in range(6):
                    w.box(x,7.94+j*.84,.41,.31,.49,stone,.09)

    def arcade(w, mid, count, span):
        step = span/count
        w.panel(mid,0,span+.48,7.84,stone,.034)
        for j in range(count):
            x = mid+(j-(count-1)/2)*step
            pane(w,x,.06,step-.5,3.93,True)
            w.panel(x,.09,step-.6,2.76,glass("293442"),.19)
            if fine:
                arc(w,x,3.99-(step-.5)/2,(step-.5)/2+.15,.19,edge,.2,12)
                w.panel(x,2.83,step-.45,.13,iron,.21)
                w.panel(x,.1,.09,2.72,iron,.23)
            for s in (-1,1):
                pane(w,x+s*step/4,4.94,step/2-.34,2.38,True)
        w.box(mid,4.77,span+.2,.38,.16,edge,.09)
        if fine:
            for j in range(1,2*count):
                x = mid-span/2+j*step/2
                m.column(*w.xy(x,.1),4.93,.15,1.86,edge,8)
                w.box(x,6.69,.41,.38,.17,stone,.14)
            for j in range(3):
                w.panel(mid,4.08+j*.21,span+.28,.045,shade,.06)

    for w in (front,side):
        w.box(w.length/2,12.5,w.length,.34,.29,stone,.1)
        if fine:
            w.box(w.length/2,12.79,w.length,.51,.11,edge,.08)
            for j in range(round(w.length/.46)):
                w.panel(.23+.46*j,12.53,.2,.22,shade,.3)

    # Twin shop halls, each with three tall lights behind one great arch.
    for mid in (9.6,20.64):
        front.arch(mid,.03,6.96,11.85,iron,.08,18)
        arc(front,mid,8.4,3.46,.32,edge,.23,20 if fine else 10)
        if fine:
            arc(front,mid,8.4,3.29,.16,shade,.215,20)
        for dx in (-3.49,3.49):
            front.box(mid+dx,0,.29,.42,8.4,stone,.08)
            front.box(mid+dx,7.91,.56,.54,.49,edge,.11)
        for j in (-1,0,1):
            x = mid+j*2.2
            for z,h in ((.1,3.61),(4.54,2.8)):
                front.panel(x,z,2.01,h,room_window("435664",*front.pt(x,z)),.125)
                if fine:
                    front.panel(x,z,.07,h,iron,.164)
                    front.panel(x,z+h*.77,2,.08,iron,.19)
            # Stepped tessellation of the curved transom.
            for k in range(5 if fine else 2):
                n = 5 if fine else 2
                a = x-1+k*2/n
                b = a+2/n
                def head(u):
                    return front.pt(u,8.26+(3.22**2-(u-mid)**2)**.5,.13)
                m.quad(front.pt(a,8.14,.13),front.pt(b,8.14,.13),
                       head(b),head(a),room_window("485a68",*front.pt(x,8.14)))
            pane(front,x,13.12,1.78,2.23,frame=iron)
            pane(front,x,16.29,1.94,2.34,frame=iron)
            pane(front,x,19.48,1.94,3.47,True,iron)
        for z in (3.8,7.43,15.62,18.76):
            front.box(mid,z,6.6,.32,.59,trim,.04)
            if fine:
                front.box(mid,z+.44,6.66,.44,.1,iron,.07)
        for dx in (-1.1,1.1):
            front.box(mid+dx,0,.17,.42,11.21,iron,.08)
            m.column(*front.xy(mid+dx,.14),12.9,.235,2.72,stone,8)
            front.box(mid+dx,16.21,.21,.43,5.73,iron,.09)
            if fine:
                front.box(mid+dx,15.28,.58,.58,.34,edge,.09)
                front.box(mid+dx,21.71,.38,.48,.24,trim,.11)
        front.box(mid,23.93,7.6,.68,.42,shade,.05)
        if fine:
            for j in range(15):
                front.box(mid+(j-7)*.49,23.68,.22,.46,.29,edge,.07)

    for w, sections in ((front,[(0,5.8,8),(13.4,3.44,4),(24.44,5.8,8)]),
                        (side,[(0,5.8,8),(16.95,5.8,6)])):
        for start, span, count in sections:
            tower(w,start,span,count)
            mid = start+span/2
            arcade(w,mid,1 if count==4 else 2,span-1.17)
            w.box(mid,7.75,span,.4,.23,edge,.07)
            for x in ([mid] if count==4 else [mid-1.13,mid+1.13]):
                for z,h in ((8.64,3.28),(13.06,2.41),(16.32,2.57),(19.72,3.08)):
                    pane(w,x,z,1.39,h,z>19,blind=count==6 and x<mid)
    for j in range(4):
        x = 7.35+j*2.69
        for z,h in ((.84,2.87),(4.9,2.63),(8.65,3.2),(13.06,2.42),
                    (16.32,2.53),(19.72,2.72)):
            pane(side,x,z,1.27,h,z>19)
    for j in range(11):
        for z in (22.98,23.71):
            side.panel(6.37+j, z,.51,.4,stone,.065)
    side.box(11.375,24.32,11.15,.49,.25,shade)
    m.column(X-.18,-Y+.18,0,.47,25.68,stone,12)

    # Raised west service block and dogleg penthouse, registered to the walls.
    m.box(-13.16,6.075,24.5,3.92,10.3,3.7,"a59b8e",top="c9bda8")
    m.prism([(-.08,.7),(10.86,.7),(10.86,5.85),(6.15,5.85),
             (6.15,3.2),(-.08,3.2)],24.5,28.1,"98816b","cfbd9f")
    for x,y,w,d in [(-8,-6,3,3),(-7.8,1.4,3.3,3),(3,-2.9,4,3.7),
                     (12,7,2.7,2.6),(1.6,8,3.7,2)]:
        m.box(x,y,24.5,w,d,.37,trim)
        m.box(x,y,24.87,w-.29,d-.29,.12,glass("51606a"))
        if fine:
            for i in (-1,0,1):
                m.box(x+i*w/4,y,24.99,.08,d,.07,"c4b8a6")
    m.box(-2.8,-7.47,24.5,3.9,7.3,.38,"e4dece")
    for x,y in ((9,-6),(12,-3),(-5,5),(3,2)):
        z = 28.1 if x==3 else 24.5
        m.box(x,y,z,1.9,1.26,.81,"ada89e")
        if fine:
            m.column(x,y,z+.81,.47,.11,iron,10)
    # Circular tank on the rear of the west housing.
    m.box(-13.15,9.14,28.2,3.22,3.22,.48,iron)
    m.column(-13.15,9.14,28.68,1.5,3.43,"977359",16)
    m.column(-13.15,9.14,32.11,1.6,.68,"b89372",16,.12)
    if fine:
        for z in (28.84,29.7,30.6,31.84):
            m.column(-13.15,9.14,z,1.54,.086,iron,16)
