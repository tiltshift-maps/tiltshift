from art import brick, glass, metal, room_window
from math import sin, cos, pi

PLACE = dict(name="29 East 28th Street", group="building", angle=-28.92342,
             at=[-73.98493007, 40.74393257], replace=[[0, 0, 2, 2]],
             view=[.22, -11.65, 8.35, 20.86, 35, 30], frame=320)

F, B, E = -13.942, 13.942, 3.953
buff, cream, iron = 'e4b782', 'eee0c5', metal('333840')
roof, slate = '847e79', metal('48505c')


def build(m):
    fine = m.detail
    # Follow the actual returns of 79 Madison up to its rear corner.
    west = [(-3.427,F),(-3.448,-13.598),(-3.412,-11.227),(-3.421,-9.658)]
    front = [west[0], (E,F), (E,2.18), (-3.49,2.18), *west[:0:-1]]
    rear = [(-3.49,2.18),(E,2.18),(E,B),(-3.952,B),(-3.952,8.772),
            (-3.538,8.772),(-3.518,7.072)]
    m.prism(front,0,14.8,brick('aa5039'),cap=False)
    m.prism(front,14.8,17.5,slate,roof=[(x,max(y,F+1.05)) for x,y in
            [front[0],front[1],front[2],front[3],front[4],front[5],
             (-3.437,F+1.06)]],cap=roof)
    m.prism(rear,0,12,brick('956251'),cap='716a67')
    # Street relief measured outward from the brick.
    def panel(x,z,w,h,p,out=.09,start=0):
        assert w>0 and h>0 and out>start
        m.box(x,F-(start+out)/2,z,w,out-start,h,p)

    def bay(x,z,w,h,rows,cols,base=0):
        assert min(w,h)>.2
        panel(x,z,w,h,iron,base+.09,base)
        panel(x,z+.085,w-.15,h-.17,room_window('506071',x,F,z),base+.115,base+.09)
        for i in range(1,rows if fine else 2):
            panel(x,z+h*i/(rows if fine else 2),w-.1,.048,iron,base+.15,base+.11)
        if fine:
            for i in range(1,cols):
                panel(x+w*(i/cols-.5),z+.06,.04,h-.12,iron,base+.165,base+.115)

    # Recessed dark shopfront, projecting red fascia and separate apartment door.
    panel(.26,0,7.34,3.47,'38383b')
    for x,w in [(-2.69,1.15),(-1.48,1.12),(-.25,1.18),(1.07,1.26),(2.87,1.41)]:
        bay(x,.09,w,2.45,2,2,.09)
        if fine:
            panel(x,1.05,.055,.42,'d2b887',.31,.20)
    panel(2.87,2.54,2.08,.93,'474851',.33,.09)
    panel(-.77,2.41,5.22,1.11,'802237',.58,.09)
    if fine:
        for z in (2.41,3.45):
            panel(-.77,z,5.26,.07,'b59778',.63,.56)
        for x in (-2.74,-.83,1.08):
            m.beam((x,F,3.8),(x,F-.81,3.65),.034,iron)
            m.column(x,F-.81,3.55,.14,.11,iron,8,.05)
    # Toothed yellow brick quoins and window reveals.
    def teeth(x,z,h,direction):
        if fine:
            n=round(h/.235)
            for i in range(0,n,2):
                panel(x+direction*.077,z+i*h/n,.154,h/n,buff,.045)
    for x,d in [(-3.25,1),(3.78,-1)]:
        panel(x,3.47,.3,10.68,buff,.055)
        teeth(x+d*.15,3.47,10.68,d)
    panel(.265,4.48,6.72,.18,buff,.06)
    panel(.265,3.48,4.65,2.67,buff,.075)
    for x,w in [(-1.34,.82),(.265,1.66),(1.87,.82)]:
        bay(x,3.54,w,2.24,3,round(w*2),.075)
        if fine and w<1:
            panel(x,5.06,.55,.43,'d5c8af',.36,.19)
            panel(x,5.12,.44,.29,iron,.375,.36)
    for x in (-1.86,-.76,1.29,2.39):
        panel(x,5.83,.14,.34,'b88157',.27,.07)
    panel(.265,6.12,4.92,.15,cream,.38,.075)
    panel(.265,6.27,5.05,.08,iron,.42)
    for z,h,out in [(6.8,.21,.13),(14.1,.63,.14),(14.73,.12,.29)]:
        panel(.265,z,7.34,h,cream if z>14 else buff,out)
    for d in (-1,1):
        panel(.265+d*2.87,10.6,1.6,.2,buff,.19)
    panel(.265,6.91,3.88,.18,cream,.34,.13)
    panel(.265,7.01,3.83,3.16,buff,.10)
    for d in (-1,1):
        teeth(.265+d*1.915,7.13,2.92,d)
    for x,w in [(-.96,.71),(.265,1.24),(1.49,.71)]:
        bay(x,7.14,w,2.73,7,round(w*3),.10)
    # Segmental hood with stepped mouldings and radiating dentils.
    def curve(t,r,out):
        return (.265+r*sin(t),F-out,6.59+r*cos(t))
    count=24 if fine else 10
    for r,s,p,out in [(4.06,4.23,buff,.29),(4.23,4.29,iron,.34),(4.29,4.35,cream,.38)]:
        for i in range(count):
            t=(i/count-.5)*1.02
            u=t+1.02/count
            for pts in [[(t,r,out),(u,r,out),(u,s,out),(t,s,out)],
                        [(t,s,out),(u,s,out),(u,s,0),(t,s,0)],
                        [(u,r,out),(t,r,out),(t,r,0),(u,r,0)]]:
                m.quad(*(curve(*v) for v in pts),p)
    if fine:
        for i in range(-22,23):
            x,_,z=curve(i*.022,4.145,0)
            panel(x,z-.075,.047,.15,'976240',.32,.29)
        for d in (-1,1):
            for i in range(14):
                panel(.265+d*(2.14+.11*i),10.48,.052,.12,buff,.17)
    for d in (-1,1):
        x=.265+d*1.62
        panel(x,11.25,1.91,2.76,buff,.06)
        for side in (-1,1):
            teeth(x+side*.955,11.26,2.73,side)
        bay(x,11.29,1.22,2.43,3,2,.06)
        panel(x,11.16,1.39,.13,cream,.28)
    panel(.265,13.05,.45,.37,cream,.14)
    m.tri((.04,F-.14,13.05),(.265,F-.14,12.87),(.49,F-.14,13.05),cream)
    # Slate slope, paired gabled dormers with returned rakes.
    if fine:
        for i in range(1,13):
            m.box(.26,F+1.05*i/13,14.8+2.7*i/13,7.33,.073,.032,'606771')
    for x in (-1.355,1.885):
        m.box(x,F+.39,14.81,1.54,1.16,1.98,cream)
        bay(x,14.91,1.13,1.76,2,1,.19)
        m.tri((x-.77,F-.19,16.79),(x+.77,F-.19,16.79),(x,F-.19,17.59),cream)
        for d in (-1,1):
            for y,r,p in [(.33,.105,slate),(-.31,.069,cream)]:
                a=(x,F+y,17.59)
                b=(x+d*.94,F+y,16.71)
                if y>0:
                    m.quad((x,F-.31,17.59),(x+d*.94,F-.31,16.71),
                           (x+d*.94,F+1.1,16.71),(x,F+1.1,17.59),slate)
                else:
                    m.beam(a,b,r,p,6)
    # Two roof levels, rear court openings and small plant.
    for y,z in [(2.12,17.5),(B-.09,12)]:
        m.box(.23,y,z,7.34,.18,.2,'b5967c')
        for x in (-1.91,.23,2.37):
            for sill in ([13.1,15.43] if z>13 else [.95,3.9,6.85,9.8]):
                plane=2.18 if z>13 else B
                m.box(x,plane+.04,sill,1.03,.08,1.64,room_window('475665',x,plane,sill))
                if fine:
                    m.box(x,plane+.08,sill-.09,1.24,.16,.09,buff)
                    m.box(x,plane+.09,sill+.85,1.07,.035,.065,iron)
    for x,y,z,w,d,h in [(-2,-8,17.5,2.05,3,.84),(2.37,-5.6,17.5,1.55,2,.56),
                        (-1.81,4,12,1.9,2.35,.83),(2.51,11.3,12,1.5,2,.42)]:
        m.box(x,y,z,w,d,h,'b5aca0',top='ccc8be')
        if fine:
            m.column(x,y,z+h,.51,.09,iron,12)
            for i in range(-3,4):
                m.box(x+i*.12,y,z+h+.09,.04,.68,.03,'949797')
    for x in (-3.21,3.82):
        m.box(x,-5.32,17.5,.22,14.8,.22,'ac8468')
        m.box(x,8,12,.22,11.54,.22,'986e59')
    m.box(.6,-3.4,17.5,.53,8.42,.32,'aea9a3')
    m.box(-.28,.62,17.5,1.23,.77,.94,brick('925343'))
    m.box(-.28,.62,18.44,1.38,.9,.12,'d0beaa')
    m.box(.27,8.31,12,6.42,1.84,.26,metal('414650'))
    for i in range(9):
        m.box(.27+(i-4)*.7,8.31,12.26,.64,1.71,.05,glass('405369'))
