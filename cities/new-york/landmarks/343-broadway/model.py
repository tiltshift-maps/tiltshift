"""88 Leonard. Local east faces Broadway, north faces Leonard."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window

PLACE = dict(name="88 Leonard", at=[-74.00470265, 40.71692605],
             angle=-31.145, group="building", replace=[[0, 0, 4, 4]],
             anchor=[16.85, 1.8, 72], frame=360, view=[16, 3, 30, 18.69, 43, -79])

clay = brick("776e6c")
silver = metal("c7c8c2")
shadow = metal("3e4144")
roof = "aaa49c"
west, east, north = -39.08, 36.75, 16.95


def build(m):
    def slab(x1, x2, y1, y2, z, h, paint, lid=None):
        assert x2 > x1 and y2 > y1 and h > 0
        m.box((x1+x2)/2, (y1+y2)/2, z, x2-x1, y2-y1, h, paint, top=lid)

    # Ground floor court. Fit the small service dogleg to the existing shop.
    m.prism([(west,-12.72), (-16.65,-12.72), (-16.65,-15.5),
             (-16.06,-15.5), (-16.06,-21.74), (-9.71,-21.74),
             (-9.71,-18.8), (18,-18.8), (18,-3.22), (west,-3.22)],
            0, 3.9, "928980", "827c73")

    # Roof fields, with separate lower ribbons on each street.
    def mass(ring, height, paint=clay):
        m.prism(ring, 0, height, paint, roof)

    mass([(west,-3.22),(-17.2,-3.22),(-17.2,-.61),(west,-.61)],24.8)
    mass([(west,-.61),(-17.2,-.61),(-17.2,-3.22),(-6.8,-3.22),
          (-6.8,13),(west,13)],36.8)
    mass([(-6.8,-3.22),(8.27,-3.22),(8.27,13),(-6.8,13)],54.8)
    mass([(8.27,-3.22),(18,-3.22),(18,-18.8),(34.15,-18.8),
          (35.1,13),(8.27,13)],64.1)
    mass([(34.15,-18.8),(east,-18.8),(east,-5.2),(35.72,-5.2),
          (35.72,5.8),(34.885,5.8)],39.8)
    mass([(34.885,5.8),(east,5.8),(east,north),(26.72,north),
          (26.72,13),(35.1,13)],51.7)
    slab(35.72,east,-5.2,5.8,0,7,silver,roof)
    # Projecting glazed bays alternate with shallow brick recesses.
    for l,r,y,h in [(west,-30.18,north,25.3),(-30.18,-19,15.55,25.3),
                    (-19,-6.8,north,30.8),(-6.8,3.78,15.4,36.2),
                    (3.78,15.6,north,39.7),(15.6,26.72,15.48,39.7)]:
        slab(l,r,13,y,0,h,clay,roof)
        if y < north:
            slab(l,r,y,north,0,6.6,silver,roof)

    def facade(a,b,lo,hi,rows,bays,ribbon=False):
        w = m.wall(a,b)
        pitch = (hi-lo)/rows
        dx = w.length/bays
        assert dx > 1 and pitch > 2
        for j in range(rows):
            z = lo+j*pitch
            if m.detail or ribbon:
                w.panel(w.length/2,z,w.length,.14,silver,.055)
            for i in range(bays):
                s = (i+.5)*dx
                corner = ribbon and i in (0,bays-1)
                width = dx-(.105 if ribbon else .79)
                sill = .26 if corner else .91
                ht = pitch-sill-.17
                assert width > .2 and ht > .3
                tint = ("79939a","68818c","92a6a9","667d87")[(i*3+j+j//3)%4]
                pane = room_window(tint,*w.pt(s,z+sill))
                w.panel(s,z+sill,width,ht,pane,.073)
                if m.detail:
                    if not corner:
                        w.panel(s,z+.28,dx*.36,.4,shadow,.052)
                    for f in (-.255,.255):
                        w.panel(s+width*f,z+sill,.097,ht,silver,.15)
                    if ribbon:
                        w.panel(s-dx*.5+.046,z+.14,.092,pitch-.14,silver,.086)
                        if corner:
                            w.panel(s,z+.8,width,.085,silver,.139)
                    if not j:
                        w.panel(s,z+pitch-.62,width,.074,silver,.19)

    # Leonard, including the exposed glass cheeks beside recessed runs.
    for l,r,y,h,n,k in [(west,-30.18,north,25.3,6,3),(-30.18,-19,15.55,25.3,6,3),
                        (-19,-6.8,north,30.8,8,4),(-6.8,3.78,15.4,36.2,10,3),
                        (3.78,15.6,north,39.7,11,4),(15.6,26.72,15.48,39.7,11,3),
                        (26.72,east,north,51.7,15,4)]:
        facade((r,y),(l,y),6.6,h,n,k,y==north)
    for x,y,h,n,side in [(-30.18,15.55,25.3,6,1),(-19,15.55,30.8,8,-1),
                          (-6.8,15.4,30.8,8,1),(3.78,15.4,39.7,11,-1),
                          (15.6,15.48,39.7,11,1),(26.72,15.48,51.7,15,-1)]:
        p,q = (x,y),(x,north)
        facade(p if side==1 else q,q if side==1 else p,6.6,h,n,1,True)
    facade((east,-18.8),(east,-5.2),7,39.8,11,5,True)
    facade((35.72,-5.2),(35.72,5.8),7,39.8,11,3)
    facade((east,5.8),(east,north),7,51.7,15,4,True)
    facade((east,-5.2),(35.72,-5.2),7,39.8,11,1,True)
    facade((35.72,5.8),(east,5.8),7,51.7,15,1,True)
    # Cascading upper floors and courtyard elevations.
    facade((-6.8,13),(west,13),30.8,36.8,2,10,True)
    facade((-19,13),(west,13),25.3,30.8,2,6)
    facade((8.27,13),(-6.8,13),39.7,54.8,5,5,True)
    facade((26.72,13),(8.27,13),39.7,64.1,8,6,True)
    facade((35.1,13),(26.72,13),51.7,64.1,4,3)
    facade((34.15,-18.8),(34.885,5.8),39.8,64.1,8,8,True)
    facade((34.885,5.8),(35.1,13),51.7,64.1,4,2,True)
    facade((west,-3.22),(-17.2,-3.22),6.6,24.8,6,6)
    facade((west,-.61),(-17.2,-.61),24.8,36.8,4,6)
    facade((-17.2,-3.22),(18,-3.22),6.6,36.8,10,11)
    facade((-6.8,-3.22),(18,-3.22),36.8,54.8,6,8)
    facade((8.27,-3.22),(18,-3.22),54.8,64.1,3,3)
    facade((18,-3.22),(18,-18.8),6.6,64.1,19,5,True)
    facade((18,-18.8),(east,-18.8),7,39.8,11,6)
    facade((18,-18.8),(34.15,-18.8),39.8,64.1,8,5)
    facade((west,13),(west,-.61),25.3,36.8,4,4)
    facade((-6.8,13),(-6.8,-3.22),36.8,54.8,6,5)
    facade((8.27,13),(8.27,-3.22),54.8,64.1,3,5)

    def shops(a,b,count,garage=False):
        w = m.wall(a,b)
        dx = w.length/count
        assert dx > 1
        w.box(w.length/2,0,w.length,.2,6.58,silver)
        w.panel(w.length/2,4.97,w.length,.57,shadow,.14)
        for i in range(count):
            s = (i+.5)*dx
            door = i in (2,count-3)
            low = .08 if door else .46
            paint = glass("45646c" if door else "57757b")
            if garage and i<3:
                paint = shadow
            w.panel(s,low,dx-.105,4.34-low,paint,.16)
            if m.detail:
                w.panel(s,2.84,dx-.105,.1,silver,.204)
                if door:
                    w.panel(s,.09,.1,2.75,silver,.205)
                for j in range(3):
                    w.panel(s,5.04+.17*j,dx-.06,.045,silver,.19)

    shops((east,-18.8),(east,north),16)
    shops((east,north),(3.78,north),15)
    shops((-6.8,north),(west,north),14,True)
    # The dark entry surround and suspended glass hood.
    slab(-6.8,3.78,16.92,17.15,0,6.59,shadow)
    slab(-5.7,2.68,17.12,17.25,.06,5.66,glass("345962"))
    slab(-4.95,1.93,17.2,19.3,2.98,.16,metal("acd2d0"))
    for x in (-4.4,1.38):
        m.beam((x,17.21,5.62),(x,19.12,3.1),.047,silver)
    for x in (-4.65,-3,-1.5,0,1.65):
        slab(x-.05,x+.05,17.22,17.32,.06,5.58,silver)

    # Rounded mechanical screen, with visible lower equipment well.
    def oval(r):
        return [(16.85+(2.15 if i<9 else -2.15)+r*cos(t),
                 1.78+r*sin(t)) for i in range(18)
                for t in [(i%9-4)*pi/8+(pi if i>=9 else 0)]]
    m.prism(oval(4.2),64.1,69.9,"dedad1","817c76")
    outer,inner = oval(4.2),oval(3.74)
    m.sides(outer,69.9,outer,72,silver)
    m.sides(inner[::-1],69.9,inner[::-1],72,silver)
    m.sides(outer,72,inner,72,"edeae0")
    for x,y,z,w,d,h in [(16,1.7,69.9,4,3,1.3),(20,1,69.9,2,2,1),
                        (25,-10.6,64.1,4.6,2.5,2.9),(29.5,-6.8,64.1,4.7,2.4,2.7),
                        (29.8,2.8,64.1,4.9,4.5,2.7),(9.55,1.6,64.1,2.35,10,2.5),
                        (-16.7,3.7,36.8,14,4.8,2.4),(-12.5,9.3,36.8,5,4.6,2)]:
        slab(x-w/2,x+w/2,y-d/2,y+d/2,z,h,"908d86","c6c5bd")
        if m.detail:
            m.column(x,y,z+h,min(w,d)*.28,.14,shadow,10)
    for i in range(6):
        slab(-5.6,2.7,-2+i*2.15,-.72+i*2.15,54.8,.95,"858683","c5c6bf")
    slab(-38,-23.8,.2,12,36.8,.12,"b39179")
    for i in range(5):
        slab(-37+i*2.8,-35.8+i*2.8,1,2.9,36.92,.48,"e4dacc")
        if m.detail:
            m.column(-36+i*2.6,10,36.92,.64,.5,"697150",8)

    # Low metal coping around the sundeck and mechanical terraces.
    for x1,x2,y,z in [(-39,-6.9,12.83,36.8),(-6.7,8.17,12.83,54.8),
                      (8.38,34.85,12.83,64.1),(18.12,33.92,-18.64,64.1),
                      (-39,-17.4,-.44,36.8)]:
        slab(x1,x2,y-.09,y+.09,z,.45,silver)
    slab(-38.97,-38.8,-.33,12.72,36.8,.45,silver)
    slab(17.99,18.19,-18.52,-3.32,64.1,.45,silver)
    slab(-6.65,-6.46,-3,12.7,54.8,.45,silver)
    if m.detail:
        for i in range(6):
            for x in (-4.5,-2.4,-.3,1.8):
                m.column(x,-1.36+i*2.15,55.75,.45,.12,shadow,8)
