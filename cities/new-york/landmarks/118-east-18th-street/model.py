"""The Ingalls brownstone, looking southwest across East 18th."""
from math import cos, sin, pi
from art import glass, metal, brick, room_window

PLACE = dict(name="118 East 18th Street", at=[-73.98754786, 40.73651809],
             angle=-28.98, group="building", replace=[[0, 0, 1.5, 1.5]],
             view=[.75, 9.3, 9.65, 20.35, 49, -170], frame=365)

stone, edge, shade = "a16c5a", "c28d73", "764e46"
iron, sash, bronze = metal("302d32"), "392e2e", metal("59403a")
F = 9.615
west, east = -3.11, 4.615
bays = [-1.69, .75, 3.19]


def build(m):
    fine = m.detail
    plan = [(west,-10.78),(2.37,-10.78),(2.37,-5.97),(4.65,-5.97),
            (4.635,-2.28),(east,F),(west,F)]
    m.prism(plan,-.32,18.77,brick("805346"),cap="928a82")

    def block(x,z,w,h,paint,depth=.12,start=-.025):
        assert min(w,h,depth)>0
        m.box(x,F+start+depth/2,z,w,depth,h,paint)

    def line(x,z,x2,z2,out,r,paint=iron):
        m.wire((x,F+out,z),(x2,F+out,z2),r,paint)

    # Brownstone facing and channelled garden story
    block(.75,2.78,7.71,15.04,stone,.065)
    for j in range(5):
        block(.75,j*.55,7.71,.517,stone,.095)
    block(.75,2.75,7.71,.21,shade,.26)
    block(.75,2.96,7.71,.10,edge,.32)
    block(.75,3.52,7.71,.105,edge,.225)

    def hood(x,z,w):
        block(x,z,w,.22,shade,.265)
        block(x,z+.22,w+.13,.105,edge,.39)
        if fine:
            block(x,z+.10,w+.06,.055,stone,.32)

    def opening(x,z,h,w,level):
        assert w>.2 and h>.2
        block(x,z,w+.20,h+.11,sash,.128)
        pane=room_window(("68808a","566773","718997")[(level+bays.index(x))%3],x,F+.125,z)
        block(x,z+.045,w,h-.04,pane,.08,.045)
        for side in (-1,1):
            block(x+side*(w/2+.18),z,.16,h+.18,shade,.19)
            if fine:
                block(x+side*(w/2+.22),z,.055,h+.18,edge,.23)
                block(x+side*(w/2+.30),z,.075,h+.38,stone,.155)
        block(x,z+h+.1,w+.52,.15,shade,.205)
        if fine:
            block(x,z+h+.18,w+.64,.07,edge,.235)
        for frac in ((.34,.67) if level==1 else (.52,)):
            block(x,z+frac*h,w+.06,.065,sash,.064,.098)
        hood(x,z+h+.39,w+.66)
        block(x,z-.11,w+.62,.11,edge,.31)
        if level>1:
            for side in (-1,1):
                block(x+.62*side,z-.30,.21,.19,shade,.21)
                if fine:
                    block(x+.62*side,z-.22,.3,.06,stone,.25)
        if fine and (level,bays.index(x)) in [(2,1),(2,2),(3,0),(3,2),(4,1),(4,2)]:
            block(x+.13,z,.62,.38,"c9beb0",.46,.09)
            block(x+.13,z+.058,.51,.265,iron,.04,.535)
            for j in range(4):
                line(x-.09,z+.105+.05*j,x+.35,z+.105+.05*j,.58,.012,"958d83")

    for level,(z,h,w) in enumerate([(3.65,3.20,1.15),(8.52,2.20,1.12),
                                     (12.04,1.96,1.1),(15.29,1.42,1.08)],1):
        for x in bays[level==1:]:
            opening(x,z,h,w,level)

    def arch(x,z,rx,rz):
        # Radiating stone surround and dark fanlight
        n=18 if fine else 8
        def pt(i,r,d):
            return (x+(rx+r)*cos(i*pi/n),F+d,z+(rz+r)*sin(i*pi/n))
        for i in range(n):
            m.tri((x,F+.134,z),pt(i+1,0,.134),pt(i,0,.134),glass("394449"))
            m.quad(pt(i,0,.185),pt(i+1,0,.185),pt(i+1,.165,.185),pt(i,.165,.185),shade)
            if fine:
                m.wire(pt(i,.115,.19),pt(i+1,.115,.19),.032,edge)
        block(x,z+rz-.06,.20,.27,stone,.29)

    for x in bays[1:]:
        block(x,.22,1.35,1.81,glass("536064"),.16)
        arch(x,2.03,.675,.23)
        for s in [-1,1]:
            block(x+s*.755,.18,.16,1.85,shade,.21)
        if fine:
            for i in range(-5,6):
                line(x+i*.112,.21,x+i*.112,2.08,.205,.017)
            block(x,3.15,1.79,.28,shade,.145)
            block(x,3.205,1.66,.17,stone,.16,.01)

    # Former stoop, now an iron balcony above the entrance
    x=bays[0]
    block(x,.02,1.64,2.72,sash,.15)
    block(x,.32,1.19,1.88,glass("39464b"),.18)
    block(x,2.32,1.36,.32,glass("ac8d61"),.19)
    block(x,3.08,1.43,3.1,"50342b",.165)
    for s in [-1,1]:
        block(x+s*.84,3.07,.25,3.14,shade,.235)
        block(x+s*.337,3.46,.53,2.03,glass("47535b"),.21)
        block(x+s*.84,6.01,.39,.18,edge,.35)
        if fine:
            block(x+s*.84,3.21,.11,2.71,edge,.275)
            block(x+s*.337,3.54,.045,1.94,bronze,.1,.165)
            block(x+s*.88,.02,.16,2.64,shade,.34)
    arch(x,6.18,.72,.69)
    block(x,5.69,1.27,.395,glass("554d43"),.19)
    block(x,7.16,2.21,.13,shade,.31)
    m.tri((x-1.1,F+.215,7.28),(x,F+.215,7.68),(x+1.1,F+.215,7.28),stone)
    for s in [-1,1]:
        line(x+s*1.18,7.25,x,7.68,.25,.105,shade)
        line(x+s*1.18,7.34,x,7.77,.28,.07,edge)
    block(x,2.74,2.31,.22,stone,1.01)
    block(x,2.96,2.37,.11,edge,1.07)

    def rails(a,b,z,h,out,n):
        for dz in [.14,h]:
            line(a,z+dz,b,z+dz,out,.037)
        for i in range(n+1):
            u=a+(b-a)*i/n
            line(u,z-.04,u,z+h+.05,out,.028 if i%4==0 else .018)
    rails(x-1.06,x+1.06,3.06,.94,.96,16 if fine else 8)
    for s in [-1,1]:
        u=x+s*1.06
        for z in [3.2,4]:
            m.wire((u,F,z),(u,F+.96,z),.035,iron)
        for i in range(1,6):
            line(u,3.04,u,4,.16*i,.019)
    block(1.95,0,5.19,.18,shade,.27,1.22)
    rails(-.62,4.52,.17,1.08,1.35,40 if fine else 16)
    for u in [-.62,4.52]:
        m.wire((u,F,1.25),(u,F+1.35,1.25),.04,iron)

    # Paired consoles and deep shadow under the metal cornice
    for z,h,d,col in [(17.61,.14,.27,bronze),(17.75,.59,.19,iron),
                      (18.34,.18,.53,bronze),(18.52,.25,.68,iron),
                      (18.77,.09,.73,bronze)]:
        block(.75,z,7.69,h,col,d)
    for center in [-2.75,-.47,1.97,4.25]:
        for dx in [-.13,.13]:
            block(center+dx,17.54,.18,.8,iron,.405)
            if fine:
                block(center+dx,18.04,.21,.28,bronze,.49)
    if fine:
        for j in range(31):
            block(-2.85+j*.24,18.19,.105,.15,"78594c",.31)

    # Courtyard windows on the stepped rear
    for a,b in [(plan[0],plan[1]),(plan[2],plan[3]),(plan[1],plan[2])]:
        wall=m.wall(a,b)
        count=2 if wall.length>4 else 1
        for i in range(count):
            u=(i+.5)*wall.length/count
            for z in [.62,4.16,8.48,12,15.4]:
                wall.box(u,z,1.17,.11,1.87,sash)
                wall.panel(u,z+.08,1,1.71,room_window("61757b",*wall.pt(u,z)),.075)
                if fine:
                    wall.box(u,z-.08,1.34,.3,.1,"b09983")
                    wall.box(u,z+.93,1.08,.07,.06,sash,.08)

    for a,b in zip(plan,plan[1:]):
        wall=m.wall(a,b)
        wall.box(wall.length/2,18.75,wall.length,.16,.38,shade,-.09)
    m.box(-1.83,-1,18.76,1.93,5.75,1.73,brick("725047"))
    m.box(-1.83,-1,20.49,2.05,5.9,.11,"685e59")
    for y in [-6.4,4.32]:
        m.box(.82,y,18.76,1.38,1.91,.22,"665f5a")
        m.box(.82,y,18.98,1.23,1.76,.16,glass("849496"))
        if fine:
            for i in [-.42,0,.42]:
                m.box(.82,y+i,19.12,1.29,.05,.06,iron)
    for y in [-8.3,2.95,6.56]:
        m.column(-2.32,y,18.75,.22,.76,bronze,8)
        m.column(-2.32,y,19.51,.29,.12,iron,8)
