"""256 Fifth Avenue. Local X runs uptown, Y into the block."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLAN = [(-3.693, -13.722), (3.699, -13.721), (3.692, 13.722),
        (-3.700, 13.721), (-3.699, 10.748), (-3.693, -13.405)]
PLACE = dict(name="256 Fifth Avenue", at=[-73.98739386, 40.74509664],
             group="building", angle=61.1, replace=[[0, 0, 1.6, 1.6]],
             view=[0, -12, 12.9, 20.15, 57, -53])

cream, honey, clay = "efdbc0", "d6b891", "b58c6c"
iron, slate = metal("39383a"), metal("627380")
front = -13.722


def build(m):
    fine = m.detail
    m.prism(PLAN, 0, 25.1, brick("c9b69b"), cap="918981")

    def block(x, z, width, height, depth, paint):
        assert min(width, height, depth) > .035
        m.box(x, front-depth/2+.018, z, width, depth+.036, height, paint)

    def panel(x, z, width, height, paint, depth):
        assert min(width, height) > .035
        y = front-depth
        a, b = x-width/2, x+width/2
        m.quad((a,y,z), (b,y,z), (b,y,z+height), (a,y,z+height), paint)

    def jewel(x, z, w, h, d, paint):
        assert min(w,h,d) > .035
        y = front-d
        m.quad((x-w,y,z), (x,y,z-h), (x+w,y,z), (x,y,z+h), paint)

    def light(x, z):
        return room_window("526573", x, front, z)

    # Dark stone portal, recessed lobby pair and broad retail opening.
    block(0, 0, 7.36, 4.72, .09, "393637")
    for x,w in [(-2.44,1.37), (.98,4.43)]:
        panel(x,.11,w,3.82,glass("40515a"),.125)
        block(x,3.18,w,.13,.21,iron)
        if fine:
            for edge in (-1,1):
                block(x+edge*w/2,.08,.09,3.94,.195,slate)
            block(x,.06,w,.17,.19,iron)
            block(x,3.97,w,.12,.24,iron)
    block(-2.44,.18,.085,2.96,.18,iron)
    for x in (-.18,1.03,2.1):
        block(x,.19,.08,2.96,.175,iron)
    if fine:
        for x in (-2.58,-2.30):
            block(x,1.02,.05,.59,.25,honey)
        block(.98,3.30,4.52,.57,.26,"807269")

    # Round intrados beneath a pointed outer hood. Individual radial stones
    # and a continuous return give the glazing a deep shadow at oblique angles.
    def hood(x,z,r,span):
        assert span > r > .1
        n = 12 if fine else 6
        def arc(i):
            t = pi*i/n
            u = cos(t)
            return (x+r*u,z+r*sin(t)), (x+span*u,z+span*1.22*(1-abs(u))**.56)
        def point(p,d):
            return (p[0],front-d,p[1])
        for i in range(n):
            a,b = arc(i)
            c,d = arc(i+1)
            m.quad(point(a,.017),point(a,.215),point(c,.215),point(c,.017),clay)
            m.quad(point(a,.215),point(b,.215),point(d,.215),point(c,.215),
                   cream if i%3 != 1 else "e5ceb1")
            m.quad(point(b,.215),point(b,-.01),point(d,-.01),point(d,.215),honey)
            if fine:
                m.beam(point(b,.225),point(d,.225),.043,clay,5)
        if fine:
            jewel(x,z+span*1.22,.09,.155,.27,honey)

    def opening(x,z,w,h,arched=False):
        paint = light(x,z)
        assert w>.3 and h>w/2+.4
        if arched:
            m.wall((-w/2+x,front),(w/2+x,front)).arch(w/2,z,w,h,paint,.048,12 if fine else 6)
        else:
            panel(x,z,w,h,paint,.048)
        if fine:
            panel(x,z+h*.48,w,.088,iron,.085)
            for sign in (-1,1):
                panel(x+sign*(w/2-.045),z,.09,h-(w/2 if arched else 0),iron,.09)
            block(x,z-.095,w+.08,.095,.145,cream)

    for x in (-2.04,0,2.04):
        opening(x,5.18,1.58,2.97)
        opening(x,9.25,1.54,2.27)
        opening(x,12.79,1.54,3.29,True)
        hood(x,15.31,.77,1.02)
        block(x,11.64,1.63,1.01,.135,honey)
        if fine:
            for k in range(-2,3):
                u=x+k*.29
                panel(u,11.87,.19,.52,clay,.16)
                jewel(u,12.34,.095,.19,.175,cream)
                block(u,11.85,.078,.37,.19,cream)
            for z in (11.69,12.50):
                block(x,z,1.68,.085,.21,cream)
            for z in (4.935,8.43):
                block(x,z-.155,1.62,.31,.105,honey)
                for k in range(-3,4):
                    jewel(x+k*.205,z,.088,.132,.132,clay)
        # The fifth storey alone has three pairs of lights with transoms.
        for u in (x-.46,x+.46):
            panel(u,17.53,.71,2.22,light(u,17.53),.047)
            if fine:
                panel(u,18.38,.71,.07,iron,.081)
        block(x,19.08,1.73,.14,.17,honey)
        block(x,17.48,.125,2.55,.16,cream)
        block(x,19.89,1.78,.24,.18,clay)
        if fine:
            for k in range(-3,4):
                jewel(x+k*.235,20.01,.095,.096,.2,cream)

    for x in (-3.06,-1.02,1.02,3.06):
        block(x,4.76,.385,3.98,.15,honey)
        block(x,17.42,.267,2.75,.19,honey)
        if fine:
            for i in range(12):
                jewel(x,4.96+i*.32,.134,.147,.17,clay)
            for i in range(8):
                jewel(x,17.65+i*.31,.104,.128,.208,cream)

    def shaft(x,base,top,r):
        assert top-base > 1 and r > .1
        m.column(x,front-.057,base,r,top-base,cream,10 if fine else 6)
        block(x,base-.04,2*r+.12,.18,.29,honey)
        block(x,top-.19,2*r+.13,.19,.31,honey)
        if fine:
            for z in (base+.21,top-.32):
                m.column(x,front-.057,z,r+.036,.08,clay,10)
            start = base
            if base < 10:
                for i in range(5):
                    m.column(x,front-.057,base+.48+i*.41,r+.022,.074,honey,10)
                start += 2.25
            for i in range(9):
                jewel(x,start+.48+(top-start-.98)*i/8,r*.57,.112,r+.07,honey)

    for x in (-3.06,-1.02,1.02,3.06):
        shaft(x,9.18,15.31,.21)
    for i in range(5):
        x=(i-2)*1.224
        opening(x,20.57,.85,2.52,True)
        hood(x,22.665,.425,.612)
    for i in range(6):
        x=(i-2.5)*1.224
        shaft(x,20.51,22.665,.139)
        block(x,24.05,.23,.53,.45,honey)
        block(x,24.39,.32,.21,.675,cream)
        if fine:
            block(x,24.12,.15,.18,.51,clay)
        m.column(x,front+.012,25.13,.162,.39,honey,6,upper=.025)
    for x in (-3.48,3.48):
        block(x,24.91,.325,.69,.235,honey)
        m.column(x,front-.05,25.59,.155,.21,cream,6,upper=.055)
    for z,w,h,d,c in [(8.74,7.3,.32,.25,honey),(9.06,7.36,.12,.42,cream),
                      (17.14,6.78,.22,.24,cream),(20.21,6.25,.24,.21,slate),
                      (20.45,6.42,.105,.32,cream),(23.71,6.49,.28,.22,honey),
                      (24.60,7.35,.24,.77,cream),(24.84,7.38,.19,.8,slate),
                      (25.03,7.26,.15,.285,cream)]:
        block(0,z,w,h,d,c)
    if fine:
        for z,n,w,d in [(8.68,34,6.76,.24),(17.03,32,6.32,.2),
                        (23.6,36,6.25,.245),(24.52,32,7.16,.725)]:
            for i in range(n):
                block((i-(n-1)/2)*w/n,z,.092,.16,d,cream)

    rear = m.wall((3.69,13.722),(-3.69,13.722))
    for z in (5.42,9.62,13.56,17.62,21.12):
        for s in (1.38,3.69,6):
            rear.panel(s,z,1.18,2.17,room_window("485b64",*rear.pt(s,z)),.05)
            if fine:
                rear.box(s,z-.12,1.34,.235,.12,honey)
                rear.panel(s,z+1.13,1.18,.09,iron,.09)

    # Two raised survey planes against the downtown party wall.
    for y,length,top in [(-7.11,4.65,28),(10.93,5.57,27.5)]:
        m.box(-2.29,y,25.08,2.79,length,top-25.08,brick("a28671"),top="b4ada1")
        if fine:
            m.box(-2.29,y,top-.18,2.81,length+.035,.11,slate)
            for dy in (-.54,.54):
                m.box(-.87,y+dy,25.52,.14,.75,.87,iron)
                for j in range(4):
                    m.box(-.79,y+dy,25.58+j*.21,.068,.73,.071,slate)
    for x in (-3.59,3.59):
        m.box(x,0,25.07,.18,27.4,.27,honey)
    m.box(0,13.6,25.07,6.98,.2,.29,honey)
    m.box(.06,.85,25.08,1.31,7.1,.29,slate)
    for j in range(5):
        y=-1.89+j*1.37
        m.box(.06,y,25.34,1.13,1.18,.52,"bdb9ac")
        if fine:
            m.column(.06,y,25.84,.395,.085,iron,10)
            m.column(.06,y,25.92,.16,.059,slate,8)
