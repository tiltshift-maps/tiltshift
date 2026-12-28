from math import sin, cos, pi
from art import brick, metal, glass, room_window

PLACE = dict(name="Heavenly Body Works — Comme des Garçons",
             at=[-74.00574176, 40.74723612], angle=-29.01, group="building",
             replace=[[0, 0, 2, 2]], view=[0, 14.8, 7.1, 21.09, 49, 161])

W, E, F = -7.61, 8.15, 15.39
red = brick("aa6249")
iron = metal("302f32")
zinc = metal("999d99")
roof = "85837d"


def build(m):
    # The east closure runs out to the existing 510 party wall.
    def slab(a, b, c, d, lo, hi, paint, cap=None):
        m.box((a+b)/2, (c+d)/2, lo, b-a, d-c, hi-lo, paint, top=cap, bottom=False)

    slab(W, E, -F, 12, 0, 5.7, brick("895341"), "849457")
    slab(W, E, 12, F, 3.9, 11.8, red, False)
    slab(W, E, 12, 14.1, 11.8, 13.2, red, zinc)
    # Pitched front parapet and shallow metal coping.
    for a,b,h,k in [(W,.14,11.8,13.96),(.14,E,13.96,11.8)]:
        m.quad((b,F,11.79),(a,F,11.79),(a,F,h),(b,F,k),red)
        m.quad((a,14.1,11.79),(b,14.1,11.79),(b,14.1,k),(a,14.1,h),red)
        m.quad((a,14.1,h),(b,14.1,k),(b,F,k),(a,F,h),zinc)
        m.beam((a,F,h),(b,F,k),.09,iron,5)
        m.beam((a,F,h-.22),(b,F,k-.22),.075,brick("814330"),5)

    def circle(x,z,r,y,paint):
        count=20 if m.detail else 10
        for i in range(count):
            def pt(t):
                return x+r*cos(t*2*pi/count),y,z+r*sin(t*2*pi/count)
            m.tri((x,y,z),pt(i+1),pt(i),paint)
    circle(.14,12.17,.71,F+.04,"853f30")
    circle(.14,12.17,.56,F+.07,red)

    # A real vaulted opening, with a narrowing, bent stainless passage.
    center=1.77
    slab(W,center-1.5,12,F,0,3.9,red,False)
    slab(center+1.5,E,12,F,0,3.9,red,False)
    slab(center-1.5,center+1.5,12,12.08,0,3.9,glass("29373b"))
    slab(center-1.5,center+1.5,12,F,0,.08,"b9ac98")
    def arch(t,r=0,y=F):
        return center+(1.5+r)*cos(t),y,2.49+(.91+r)*sin(t)
    def lining(p):
        x,y,z=p
        return center+.28+.78*(x-center),12.09,z
    steps=16 if m.detail else 8
    for i in range(steps):
        t,u=i*pi/steps,(i+1)*pi/steps
        a,b=arch(t),arch(u)
        m.quad(a,b,(b[0],F,3.9),(a[0],F,3.9),red)
        m.quad(a,lining(a),lining(b),b,metal("b8b5ac"))
        m.quad(arch(t,0,F+.04),arch(u,0,F+.04),arch(u,.2,F+.04),
               arch(t,.2,F+.04),brick(("8c4535","9d523c")[i%2]))
    for t in (0,pi):
        a=arch(t)
        b=lining(a)
        m.quad(a,b,(*b[:2],0),(*a[:2],0),metal("aaa59c"))
    front=m.wall((E,F),(W,F))
    def panel(x,z,w,h,paint,out=.04):
        front.panel(E-x,z,w,h,paint,out)
    for x,w,h in [(6.65,1.28,2.65),(-6.16,1.8,3.25),(-2.57,3.65,3.15)]:
        panel(x,0,w+.22,h+.13,iron)
        panel(x,.06,w,h-.08,metal("595754"),.075)
        m.box(x,F+.09,h,w+.35,.26,.21,"877567")
        if m.detail:
            if w>3:
                for j in range(18):
                    panel(x,.18+j*.16,w,.034,iron,.11)
            else:
                panel(x,1.08,w-.26,h-1.38,glass("394044"),.11)
                panel(x+w*.35,.91,.09,.38,zinc,.14)
    for x in (7.69,4.48,-.17,-4.86,-7.4):
        panel(x,.06,.38,3.46,brick("bf9072"))
    # Three pairs of sashes. Upper heads have segmental brick hoods.
    for row,z in enumerate((4.38,8.31)):
        for x in (6.84,4.93,1.96,-1.34,-3.97,-6.22):
            panel(x,z,1.22,2.34,iron)
            panel(x,z+.1,1.02,2.13,room_window("536268",x,F,z+.2),.08)
            panel(x,z+1.17,1.09,.085,iron,.12)
            if m.detail:
                m.box(x,F+.08,z-.09,1.34,.27,.11,"634638")
            if m.detail:
                panel(x+.43,z+.12,.055,2.04,"9b9186",.11)
                if row:
                    for j in range(-3,4):
                        panel(x+j*.19,z+2.36-.015*j*j,.186,.18,brick("803f31"),.09)
                else:
                    panel(x,z+2.34,1.4,.14,"8e5139")
    # Open steel landings and diagonal ladder.
    for a,b,z in [(-7.52,-.54,4.11),(-2.02,1.96,8.09)]:
        slab(a,b,F,F+1.07,z,z+.13,iron)
        for h in (.6,1.17):
            m.box((a+b)/2,F+1,z+h,b-a,.055,.055,iron)
        for x in (a,b):
            m.box(x,F+.5,z+1.17,.06,1,.055,iron)
            m.beam((x,F,z-.74),(x,F+1,z),.056,iron)
        n=int((b-a)*3) if m.detail else 4
        for j in range(n+1):
            m.box(a+j*(b-a)/n,F+1,z,.046,.046,1.2,iron)
    for y in (F+.23,F+.91):
        m.beam((-1.29,y,4.21),(1.14,y,8.22),.052,iron)
    for i in range(1,14,1 if m.detail else 3):
        m.box(-1.29+i*.174,F+.57,4.21+i*.285,.24,.72,.045,iron)
    m.box(.99,F+1.04,4.38,3.54,.13,1.1,metal("3e4346"))
    m.box(-.69,F+.91,4.27,.12,1.75,1.45,iron)

    # Survey tiers. The central lawn remains open down to the store roof.
    back=[(W,-F),(E,-F),(E,-2.47),(4,-2.47),(4,-6.77),(-5,-6.77),(-5,-7.43),(W,-7.43)]
    high=[(4,-2.47),(E,-2.47),(E,12),(-.71,12),(.23,7.14),(4,7.14)]
    low=[(W,-7.43),(-5,-7.43),(-5,-6.77),(4,-6.77),(4,-3.7),
         (-4.32,-5.51),(-5.96,-5.51),(-5.96,7.24),(-1.12,7.24),
         (-1.15,6.04),(4,5.11),(4,7.14),(.23,7.14),(-.71,12),(W,12)]
    for ring,h in [(back,14.7),(high,16.6),(low,10.4)]:
        m.prism(ring,5.7,h,"aba59a",cap=roof)
    def glazing(a,b,z,h,n):
        wall=m.wall(a,b)
        w=wall.length/n
        wall.panel(w*n/2,z,w*n,h,iron)
        for i in range(n):
            s=w*(i+.5)
            wall.panel(s,z+.13,w-.11,h-.26,room_window("56737a",*wall.pt(s,z)),.08)
            if m.detail:
                wall.panel(s,z+h*.72,w,.055,zinc,.12)
    for a,b,n in [((4,5.11),(4,-3.7),6),((-1.15,6.04),(4,5.11),4),
                  ((4,-3.7),(-4.32,-5.51),6)]:
        glazing(a,b,5.86,4.28,n)
    glazing((4,-6.77),(-5,-6.77),10.53,3.88,6)
    glazing((4,5.1),(4,-2.47),10.44,5.85,5)
    glazing((.23,7.14),(4,7.14),10.5,5.77,3)
    glazing((-.71,12),(.23,7.14),10.54,5.76,3)
    for z in (6.36,10.82):
        glazing((-5.85,-F),(6.22,-F),z,3.24,7)
    slab(-5.86,-4.83,-5.42,6.96,5.71,5.83,"aa906b")
    for x,y,w,d in [(-6.03,-11.6,1.65,3.1),(3,-12,2.4,1.7),(-4.3,9,1.7,1.6)]:
        z=14.7 if y<0 else 10.4
        m.box(x,y,z,w,d,.57,zinc)
        m.column(x,y,z+.57,.52,.1,iron,10 if m.detail else 5)
        if m.detail:
            for i in range(-3,4):
                m.box(x,y+i*.12,z+.68,.76,.04,.035,zinc)
    slab(-6.82,-5.82,8,11,10.4,10.59,"778b51")
    for y in ((8.4,9.5,10.6) if m.detail else (9.5,)):
        m.column(-6.32,y,10.59,.47,.76,"5e7949",7,upper=.32)
