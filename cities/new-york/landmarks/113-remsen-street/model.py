"""The rectory between the church hall and 115, in street-aligned metres."""
from art import brick, ashlar, glass, metal, room_window

PLACE = dict(name="Our Lady of Lebanon Rectory · 113 Remsen Street",
             at=[-73.99380423, 40.69411241], angle=-19.52, group="building",
             replace=[[0, 0, 2, 2]], view=[0, -7, 8.5, 20.25, 51, 12], frame=365)

F = -9.82
stone = ashlar("b8876e")
edge = "d0a48a"
shade = "875f51"
iron = metal("393439")
tin = metal("625b58")
slate = "575965"
sash = "433938"


def build(m):
    front = m.wall((0, F), (1, F))
    bays = (-2.23, .16, 2.55)
    split = 3.46
    main = [(-3.813, F), (4.108, F), (4.103, split), (-3.818, split)]
    rear = [main[3], main[2], (4.102, 7.835), (1.384, 7.836),
            (1.384, 9.047), (.418, 10.872), (-3.82, 10.872)]
    red = brick("966457")
    m.prism(rear, 0, 11, red, "c6c0b5")
    m.prism(main, 0, 13.12, red, False)
    front.panel(.1475, 0, 7.921, 2.14, ashlar("926957"), .015)
    front.panel(.1475, 2.14, 7.921, 10.98, stone, .015)
    front.box(.15, 2.05, 7.88, .21, .15, edge, .09)
    high = [(-3.813, -8.83), (4.108, -8.83), *main[2:]]
    m.prism(main, 13.12, 16.1, slate, "aaa9a3", roof=high)
    for z, depth, h, color in [(12.43,.21,.12,tin), (12.55,.13,.36,iron),
                                (12.91,.53,.13,tin), (13.04,.62,.12,iron),
                                (13.16,.68,.07,"948379")]:
        front.box(.15, z, 7.9, depth, h, color, depth/2-.02)
    for i in range(15):
        x = -3.56 + .53*i
        front.box(x, 12.51, .145, .41, .4, tin, .2)
        if m.detail:
            front.box(x, 12.36, .105, .29, .15, iron, .14)
            front.box(x, 12.81, .21, .5, .10, "827169", .24)
    if m.detail:
        for i in range(1, 11):
            z = 13.16+.258*i
            y = F+(z-13.12)*.99/2.98-.018
            m.wire((-3.79,y,z),(4.08,y,z),.012,iron)

    def pediment(x, y, z, half, rise, depth, color, lip):
        a,b,c = (x-half,y,z), (x+half,y,z), (x,y,z+rise)
        d,e,f = [(u,y+depth,v) for u,_,v in (a,b,c)]
        m.tri(a,b,c,color)
        m.tri(e,d,f,color)
        m.quad(a,d,e,b,color)
        m.quad(a,c,f,d,color)
        m.quad(c,b,e,f,color)
        if m.detail:
            for u in (a,b):
                m.beam(u,c,.055,lip,5)
            m.tri((x-half*.65,y-.025,z+.052),(x+half*.65,y-.025,z+.052),
                  (x,y-.025,z+rise*.77),lip)

    def light(w, x, z, width, h, color, arch=False):
        assert width > .18 and h > width/2+.2
        paint = room_window(color, *w.pt(x,z))
        if arch:
            w.arch(x,z,width,h,sash,.045,8)
            w.arch(x,z+.08,width-.16,h-.16,paint,.072,8)
        else:
            w.panel(x,z,width,h,sash,.045)
            w.panel(x,z+.08,width-.16,h-.16,paint,.072)
        if m.detail:
            w.panel(x,z+.49*h,width-.14,.065,tin,.093)
            for sign in (-1,1):
                w.box(x+sign*(width/2+.035),z,.07,.13,h,shade,.06)

    for i,x in enumerate(bays):
        for j,(z,h) in enumerate([(2.45,2.9),(6.27,2.38),(9.82,2.03)]):
            if i==0 and not j:
                continue
            light(front,x,z,1.14,h,("677a82","879596","586877")[(i+j)%3])
            front.box(x,z-.13,1.44,.32,.13,edge,.15)
            front.box(x,z+h,1.51,.31,.17,shade,.145)
            if m.detail:
                front.box(x,z+h+.17,1.63,.39,.075,edge,.18)
                front.box(x,z-.19,1.34,.23,.06,shade,.105)
                for sign in (-1,1):
                    front.box(x+sign*.56,z-.35,.13,.2,.16,shade,.09)
                    if j==0:
                        front.box(x+sign*.69,z+h-.43,.14,.25,.43,edge,.115)
                        front.box(x+sign*.69,z+h-.21,.18,.34,.21,shade,.16)
            if j==0:
                light(front,x,.38,1.06,1.23,"39474f")
        # Individual projecting attic lights in the continuous slate slope.
        y = F-.045
        m.box(x,y+.5,13.23,1.43,1,2.15,tin)
        dormer = m.wall((0,y),(1,y))
        light(dormer,x,13.33,1.02,1.92,"87969b",True)
        if m.detail:
            for sign in (-1,1):
                dormer.box(x+sign*.65,13.24,.115,.18,2.13,"978476",.08)
        dormer.box(x,15.38,1.83,.53,.12,iron,.02)
        pediment(x,y-.31,15.5,.94,.43,1.24,tin,"aa9685")
    front.box(.15,15.98,7.88,.23,.2,tin,-.97)

    # Arched walnut entry, paired pilasters and projecting stone hood.
    x = bays[0]
    front.box(x,2.15,1.94,.16,3.35,shade,.08)
    front.arch(x,2.16,1.53,3.22,"402624",.185)
    front.arch(x,2.19,1.33,3.04,"794131",.21)
    for sign in (-1,1):
        u=x+sign*.89
        front.box(u,2.15,.245,.41,2.49,stone,.2)
        front.box(u,4.64,.32,.5,.32,edge,.24)
        front.box(u,4.96,.35,.63,.54,stone,.31)
        if m.detail:
            front.box(u,4.82,.37,.57,.105,shade,.28)
            front.box(u,2.15,.34,.48,.39,edge,.23)
            for z,h in [(2.34,.64),(3.1,1.44)]:
                front.panel(x+sign*.326,z,.47,h,"522b23",.235)
                front.panel(x+sign*.326,z+.07,.35,h-.14,"8c5036",.25)
    front.box(x,5.5,2.35,.77,.17,edge,.375)
    pediment(x,F-.81,5.67,1.22,.47,.82,shade,edge)

    # Landing with stairs descending across the front to the right.
    m.box(-2.21,F-1.12,0,2.26,2.24,2.15,shade)
    m.box(-2.21,F-1.12,2.15,2.32,2.27,.09,edge)
    for i in range(12):
        h = (12-i)*2.24/13
        u = -1.08+.29*(i+.5)
        m.box(u,F-1.48,0,.29,1.54,h,stone)
        if m.detail:
            m.box(u+.018,F-1.48,h,.326,1.56,.035,edge)
    for y in (F-.78,F-2.18):
        a,b=(-1.08,y,3.05),(2.4,y,.98)
        m.wire(a,b,.05,iron)
        for i in range(13):
            if m.detail or i%3==0:
                u=-1.08+.29*i
                z=3.05-2.07*i/12
                m.wire((u,y,z-.96),(u,y,z),.03,iron)
        m.box(2.43,y,0,.28,.28,1,stone)
        m.box(2.43,y,1,.34,.34,.12,edge)
    m.wire((-3.26,F-2.18,3.05),(-1.08,F-2.18,3.05),.044,iron)
    for i in range(9):
        u=-3.26+i*.2725
        m.wire((u,F-2.18,2.22),(u,F-2.18,3.05),.027,iron)
    for u in (-3.13,-1.30):
        m.box(u,F-2,2.24,.4,.44,.76,stone)
        m.box(u,F-2,3,.49,.49,.12,edge)
        if m.detail:
            m.column(u,F-2,3.12,.13,.37,iron,8,upper=.26)
            m.dome(u,F-2,3.49,.235,.38,"445444",8,3)

    # Rear returns follow the skewed end of the lower wing.
    for a,b,centres in [(rear[6],rear[5],[-2.73,-.65]),(rear[3],rear[2],[2.75])]:
        w = m.wall(b,a)
        for u in centres:
            for z in (.87,4.31,7.72):
                light(w,b[0]-u,z,.98,1.89,"627781")
                if m.detail:
                    w.box(b[0]-u,z-.12,1.19,.22,.12,"baa599",.1)
    w=m.wall(main[2],main[3])
    for u in (1.55,3.97,6.38):
        light(w,u,13.47,.96,1.77,"65767d")
    for a,b in zip(rear[1:],rear[2:]):
        w=m.wall(a,b)
        w.box(w.length/2,11,w.length,.14,.19,"ad998b",-.07)
    for u in (-3.5,3.78):
        m.box(u,-2.63,16.1,.22,12.14,.19,"958478")
    m.box(3.29,-5.15,16.1,.63,1.02,1.08,red)
    m.box(3.29,-5.15,17.18,.74,1.13,.14,"baa497")
    m.box(.5,-1.35,16.1,1.22,1.52,.22,tin)
    m.box(.5,-1.35,16.32,1.08,1.38,.11,glass("82949c"))
    m.box(-1.7,6.35,11,1.57,1.27,.32,"8b8882")
    m.box(-1.7,6.35,11.32,1.46,1.16,.13,"dedad2")
    if m.detail:
        for u in (-2.86,2.64):
            m.column(u,-.18,16.1,.115,.48,tin,8)
            m.column(u,-.18,16.58,.17,.09,iron,8)
