"""348 West 23rd. Positive local Y faces the street, east is viewer left."""
from math import atan2, cos, sin, pi
from art import brick, metal, glass, room_window

PLACE = dict(name="348 West 23rd Street", group="building",
             at=[-74.00050284, 40.74586298], angle=-28.31,
             replace=[[0, 0, 2, 2]],
             view=[.3, 11, 9.6, 20.65, 62, -145])

F = 13.058
plan = [(-3.617,-14.175), (3.233,-14.175), (3.233,-7.222),
        (2.49,-7.222), (2.49,-.436), (4.23,-.436), (4.23,F), (-3.617,F)]
rust, clay, edge = brick("a45443"), "9c4838", "bd6b53"
cream, bone = "f4e1bc", "d6bfa4"
shadow, iron = "572e2a", metal("32383a")
sash = metal("734136")


def build(m):
    box = m.box
    fine = m.detail
    m.prism(plan, 0, 18.70, brick("926753"), cap="aaa59a")
    box(.3065,F,0,7.847,.10,3.12,cream)
    box(.3065,F,3.12,7.847,.10,15.48,rust)
    # A continuous folded oriel above the office windows.
    def bay(z,h,out,c):
        m.prism([(-.84,F+.03),(3.6,F+.03),(3.6,F+.14+out),
                 (2.67,F+.57+out),(.09,F+.57+out),(-.84,F+.14+out)],
                z,z+h,c,bottom=True)

    bay(2.8,.17,.15,bone)
    bay(2.97,.57,0,cream)
    bay(3.54,14.22,0,clay)
    bay(17.76,.16,.12,edge)

    def panel(x,y,z,w,h,c,d=.08):
        box(x,y+d/2,z,w,d,h,c)

    def arch(x,y,z,r,c,fill=False):
        n = 14 if fine else 8
        for i in range(n):
            a,b = i*pi/n,(i+1)*pi/n
            def pt(t,k):
                return x+k*cos(t),y,z+k*sin(t)
            if fill:
                m.tri((x,y,z),pt(b,r),pt(a,r),c)
            else:
                m.quad(pt(a,r),pt(a,r+.09),pt(b,r+.09),pt(b,r),c)

    def pane(x,y,z,w,h,angle=0,head=False):
        tint = room_window("526672",x,y,z)
        def layer(off,dz,width,depth,height,col):
            box(x-off*sin(angle),y+off*cos(angle),z+dz,width,depth,height,col,angle)
        layer(.025,-.07,w+.14,.09,h+.14,shadow)
        layer(.08,0,w,.04,h,tint)
        if fine:
            layer(.105,h*.49,w+.03,.04,.052,sash)
            if head:
                layer(.105,h-.47,w+.03,.045,.085,sash)
                for t in (-.15,0,.15):
                    box(x+t,.116+y,z+h-.39,.027,.035,.4,sash)
            layer(.06,-.13,w+.24,.19,.09,edge)
        return tint

    for i,(z,h) in enumerate([(3.72,2.94),(7.66,2.62),(11.4,2.34),(14.95,2.2)]):
        for x in (.55,1.38,2.21):
            pane(x,F+.57,z,.61,h,head=i>0)
        for sign in (-1,1):
            x = 1.38+sign*1.755
            a = -sign*atan2(.43,.93)
            pane(x,F+.355,z,.51,h-.22,a)
            if fine:
                # Round hood over the narrow return sash.
                for k in range(8):
                    def p(j):
                        t=j*pi/8
                        return (x+.31*cos(t)*cos(a)-.12*sin(a),
                                F+.355+.31*cos(t)*sin(a)+.12*cos(a),
                                z+h-.17+.31*sin(t))
                    m.beam(p(k),p(k+1),.043,shadow,4)
            panel(1.38+sign*2.25,F+.04,z-.06,.18,h-.1,cream,.23)
            if fine:
                for j in range(7):
                    panel(1.38+sign*2.25,F+.26,z+.08+j*.28,.10,.11,bone,.04)
        # Single western bay, square-headed on the former parlour floor.
        x = -2.18
        height = [2.34,2.04,1.62,1.46][i]
        tint = pane(x,F+.05,z,.96 if not i else 1.15,height)
        if i:
            spring = z+height
            arch(x,F+.141,spring,.58,tint,True)
            arch(x,F+.16,spring,.58,shadow)
            arch(x,F+.145,spring,.91,cream)
            panel(x,F+.04,spring+.64,.18,.46,cream,.19)
            for t in (-.96,.96):
                panel(x+t,F+.04,spring-.1,.15,.16,bone,.15)
            if fine:
                panel(x,F+.14,spring-.02,1.24,.07,sash,.04)
                for t in (pi/4,pi/2,3*pi/4):
                    m.beam((x,F+.17,spring),(x+.58*cos(t),F+.17,spring+.58*sin(t)),.019,sash,4)
        if i==1:
            panel(x,F+.05,z+.64,1.32,.055,cream,.26)
            for j in range(9):
                panel(x-.6+j*.15,F+.24,z-.1,.035,.76,cream,.05)
        if i<3:
            ledge = [6.82,10.53,14.06][i]
            bay(ledge,.135,.12,edge)
            bay(ledge+.16,.07,.069,shadow)
            if fine:
                for j in range(9):
                    for dz in (.29,.51):
                        cx = .30+.27*j
                        panel(cx,F+.56,ledge+dz,.17,.165,edge,.075)
                        if i<2:
                            panel(cx,F+.63,ledge+dz+.03,.094,.096,clay,.036)
                for side in (-1,1):
                    box(1.38+side*1.755,F+.355,ledge+.29,.48,.14,.36,
                        edge,-side*atan2(.43,.93))

    # Bracketed crown and low end piers.
    for z,d,h,c in [(17.96,.24,.12,shadow),(18.08,.18,.35,clay),
                    (18.43,.31,.11,edge),(18.54,.38,.16,clay)]:
        panel(.306,F+.035,z,7.82,h,c,d)
    for x in (-3.4,-.94,4.01):
        panel(x,F+.04,17.85,.27,1.19,edge,.4)
        panel(x,F+.03,19.04,.35,.11,clay,.45)
    if fine:
        for j in range(35):
            panel(-3.28+.21*j,F+.20,18.28,.098,.145,edge,.11)
        for j in range(3):
            for k in range(7):
                panel(-3.25+.74*j+.093*k,F+.21,18.12+.015*(k-3)**2,.08,.075,edge,.06)

    # Cream ground storey, barred lights, deep dark portal and iron area fence.
    panel(-2.25,F+.04,.02,1.62,2.58,"332a29",.10)
    panel(-2.26,F+.13,.21,1.05,1.96,glass("34424a"))
    panel(-2.25,F+.05,2.60,2.03,.24,bone,.24)
    for x in (-3.14,-1.36):
        panel(x,F+.05,0,.16,2.6,bone,.19)
    for x in (-.02,2.82):
        panel(x,F+.045,.54,1.26,1.84,glass("38464e"))
        if fine:
            for j in range(7):
                panel(x-.54+j*.18,F+.12,.51,.035,1.9,iron,.05)
            panel(x,F+.16,2.08,1.28,.05,iron,.035)
    panel(2.22,F+.56,3.05,.66,.35,iron)
    for x,w in ((1.78,4.74),(-3.26,.52)):
        box(x,F+1.42,1.22,w,.07,.07,iron)
        count = round(w/(.15 if fine else .42))
        for j in range(count+1):
            box(x-w/2+j*w/count,F+1.42,0,.045,.045,1.41,iron)

    # Rear and recessed light court.
    for i in range(5):
        z = [.68,4.06,7.84,11.55,15.02][i]
        for x in (-2.36,-.18,2):
            pane(x,-14.175,z,1.04,1.87,pi)
        for y in (-2.01,-5.61):
            pane(2.49,y,z,.85,1.78,-pi/2)

    for (x,y),(u,v) in zip(plan,plan[1:]+plan[:1]):
        if y==v==F:
            continue
        dx,dy=u-x,v-y
        length=(dx*dx+dy*dy)**.5
        box((x+u)/2-.085*dy/length,(y+v)/2+.085*dx/length,18.7,
            length,.17,.27,"857266",atan2(dy,dx))
    # Low roof fittings in the shadow of the adjoining high roofs.
    box(-1.84,8.86,18.7,2.06,3.1,.37,"7a7871")
    box(-1.84,8.86,19.07,2.17,3.22,.11,"c4bfb1")
    box(2.68,11.77,18.7,.68,.94,1.06,clay)
    box(2.68,11.77,19.76,.78,1.03,.13,bone)
    for y in (-10.6,-6.8,2.44):
        box(-1.02,y,18.7,1.36,1.69,.21,"756f63")
        box(-1.02,y,18.91,1.15,1.47,.16,glass("829297"))
    for y in (-9,1,5):
        m.column(1.64,y,18.7,.16,.56,iron,8)
        m.column(1.64,y,19.26,.24,.12,bone,8)
