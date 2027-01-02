"""Front & York. Local axes follow the long street fronts and Jay."""
from math import cos, sin, tau
from art import ashlar, brick, glass, metal, room_window, water

PLACE = dict(name="Front & York and Magnolia DUMBO", at=[-73.98572504, 40.70194327],
             angle=-2.66425, group="building", view=[-9, -7, 29, 17.82, 56, -24],
             detail=75, replace=[[0, 0, 5, 5]])

# SW through NW, in the rotated survey frame
LOT = [(-74.886,-41.517), (74.848,-41.689), (74.726,41.702), (-74.898,41.523)]
brickwork = brick("827876")
cream = ashlar("e4dac9")
steel = metal("294458")
sash = "273641"
deck = "cbc4b7"


def point(u, v):
    # Coordinates in facade bays, keeping the slight splay at Bridge.
    a, b = u/36, v/21
    return tuple((1-b)*((1-a)*sw+a*se)+b*((1-a)*nw+a*ne)
                 for sw,se,ne,nw in zip(*LOT))


def facade(m, w, bays, floors, z, step, outer, paint=brickwork):
    dx = w.length/bays
    width, height = dx*.73, step*.72
    assert width > 1 and height > 1
    if not m.detail and floors > 1:
        # Retain masonry between windows without encoding each dark room.
        w.panel(w.length/2, z+.14*step, w.length-.27*dx,
                floors*step-.28*step, glass("486071"), .04)
        for i in range(1,bays):
            if i%3 == 0: continue
            w.panel(dx*i,z,dx-width,floors*step,paint,.09)
        for j in range(1,floors):
            w.panel(w.length/2,z+(j-.14)*step,w.length,step-height,paint,.11)
    for j in range(floors):
        sill = z+(j+.14)*step
        for i in range(bays):
            s = (i+.5)*dx
            tint = room_window("486071", *w.pt(s, sill))
            if m.detail or floors == 1 or tint.kind == 67:
                w.panel(s,sill,width,height,tint,.065)
            if m.detail and outer:
                for side in (-1,1):
                    w.panel(s+side*width/6,sill,.092,height,sash,.119)
                w.panel(s,sill+height*.62,width,.09,sash,.15)
    if floors < 3:
        return
    for i in range(0,bays+1,3):
        s = min(w.length-.21,max(.21,i*dx))
        if m.detail:
            w.box(s,z+.28,.45,.49,step*floors-.56,cream,.21)
        else:
            w.panel(s,z+.28,.48,step*floors-.56,cream,.19)
    for j in range(0,floors+1,6):
        h = z+j*step
        # Each tier owns the band immediately below its top.
        if j or z == 6.8:
            if m.detail:
                w.box(w.length/2,h-.27,w.length,.65,.54,cream,.25)
            else:
                w.panel(w.length/2,h-.27,w.length,.54,cream,.23)


def shops(m, w, count, doors):
    pitch = w.length/count
    for i in range(count):
        s = (i+.5)*pitch
        r = pitch/2-.54
        assert r > 1
        pane = room_window("3c5665", *w.pt(s,.2))
        w.panel(s,.2,2*r,4.3,pane,.06)
        # Clipped steel shoulders, shallow flat header and transom
        m.quad(w.pt(s-r,4.5,.06),w.pt(s+r,4.5,.06),
               w.pt(s+r-.94,5.6,.06),w.pt(s-r+.94,5.6,.06),pane)
        if m.detail:
            for sign in (-1,1):
                edge = s+sign*r
                w.panel(edge,.05,.22,4.45,steel,.14)
                w.panel(s+sign*r*.43,.2,.13,5.36,sash,.11)
                m.quad(w.pt(edge-.11,4.5,.14),w.pt(edge+.11,4.5,.14),
                       w.pt(edge+.11-sign*.94,5.6,.14),w.pt(edge-.11-sign*.94,5.6,.14),steel)
            w.panel(s,3.18,2*r,.19,steel,.18)
            w.panel(s,5.6,2*r-1.66,.18,steel,.14)
            w.box(s-r-.26,.08,.38,.48,6.35,steel,.21)
            for j in range(5):
                w.panel(s,5.89+j*.116,2*r-.5,.053,"55636a",.08)
        if i in doors:
            w.box(s,3.29,pitch-.32,2.88,.25,steel,1.41)
            w.panel(s,.06,2.9,3.03,glass("233a46"),.21)
            w.panel(s,.06,.14,3.03,"ae9975",.26)


def build(m):
    m.prism(LOT,0,6.8,metal("21394b"),cap=False)
    for w,n,doors in zip(m.walls(LOT),(18,10,18,10),((6,),(),(5,12),(5,))):
        shops(m,w,n,doors)

    court = [point(5,6),point(31,6),point(31,15),point(5,15)]
    m.cap(court,6.8,"c7b7a1")
    m.cap(LOT,26.6,deck,holes=[court])
    for ring,nums,street in [(LOT,(36,21,36,21),True),
                             (court[::-1],(26,9,26,9),False)]:
        m.sides(ring,6.8,ring,26.6,brickwork)
        for w,n in zip(m.walls(ring),nums):
            facade(m,w,n,6,6.8,3.3,street)
    # Slim coping on the low terraces, interrupted by tower walls.
    for sign in (1,-1):
        for a,b in [((15,0),(36,0)),((36,0),(36,15)),((31,6),(15,6))]:
            w = m.wall(*[(sign*x,sign*y) for x,y in [point(*a),point(*b)]])
            w.box(w.length/2,26.6,w.length,.31,.8,"d8cfbf",-.22)
            if m.detail:
                w.box(w.length/2,27.4,w.length,.36,.09,steel,-.22)
    # Planted islands on the internal garden slab
    for i in range(11):
        x = -44+i*8.8
        for sign in (-1,1):
            y = sign*(8+(i*5+sign)%7-3)
            reach = 2.6+((i*3+sign)%5)*.45
            bed = [(x-4,y-1),(x-2,y-reach),(x+3,y-reach*.68),
                   (x+4,y+1),(x+1,y+reach),(x-3,y+reach*.64)]
            if m.detail:
                m.prism(bed,6.8,7.28,"78845d","657747")
                m.tree(x-2,y+.8,7.28,2.3+(i*7%5)*.24)
                m.tree(x+2,y-.65,7.28,2.1+i%3)
            else:
                m.box(x,y,6.8,7,5,.48,"697e51",bottom=False)
            m.tree(x,y,7.28,4+i%4)

    for sign in (1,-1):
        def rect(a,b,c,d):
            return [point(u,v) if sign==1 else point(36-u,21-v)
                    for u,v in ((a,b),(c,b),(c,d),(a,d))]

        def block(x,y,z,l,d,h,paint,top=None):
            assert min(l,d,h)>0
            m.box(sign*x,sign*y,z,l,d,h,paint,top=top,bottom=False)

        tower = rect(0,0,15,6)
        m.prism(tower,26.6,66.2,brickwork,"d5cdbf")
        for k,(w,n) in enumerate(zip(m.walls(tower),(15,6,15,6))):
            facade(m,w,n,12,26.6,3.3,k!=2)
        # Two receding penthouse terraces, then screened mechanical galleries.
        for j in range(2):
            ring = rect(1+j,.7+j*.36,14-j,5.3-j*.36)
            z = 66.2+3.4*j
            m.prism(ring,z,z+3.4,cream,"ddd7cb")
            for w,n in zip(m.walls(ring),(13-2*j,5-j,13-2*j,5-j)):
                facade(m,w,n,1,z,3.4,False,cream)
        block(-44,-29,73,39,7,2.4,"c7bfb4","ede9e0")
        block(-55,-28,75.4,9,6,.74 if m.detail else .8,"878783","525c60")
        block(-29,-29,75.4,5,4,.72,"969692")
        if m.detail:
            for i in range(5):
                block(-48+3*i,-29,75.4,2.2,3,.42,"888784","acaea9")
            # Louvers and fan wells interrupt the light service roofs.
            for i in range(6):
                block(-44,-32.55,73.23+i*.32,36,.19,.14,"918c84")
            for x in (-57,-53):
                m.prism([(sign*x+1.62*cos(i*tau/10),-28*sign+1.62*sin(i*tau/10))
                       for i in range(10)],76.14,76.2,"303e46")
            for w in m.walls(rect(1,.7,14,5.3)):
                w.box(w.length/2,69.6,w.length,.24,.67,"b3aba0",-.13)
            for w in m.walls(tower):
                w.box(w.length/2,66.47,w.length,.35,.13,metal("a99987"),.15)
        # Level Eight pavilion and pool on each low wing
        for ring,nums in [(rect(15.2,.8,23.2,5.6),(8,4,8,4)),
                          (rect(31.5,6.3,35.3,14.7),(4,8,4,8))]:
            m.prism(ring,26.6,30.9,cream,"dfd9cf")
            for w,n in zip(m.walls(ring),nums):
                facade(m,w,n,1,26.6,4.3,False,cream)
        for x,y,l,d in [(5,-29,23,7),(64,0,8,24)]:
            block(x,y,30.9,l,d,2.1,"aeaaa3","777f80")
            if m.detail:
                for i in (-1,0,1):
                    block(x+i*l*.3,y+i*d*.3,33,3,3,.46,"aab2b4","4d5b62")
        block(36,-29,26.6,7,17,.23,cream,water("4aafb4"))
        for x in (26,47):
            block(x,-25,26.6,8,10,4,"b7afa3","ece4d8")
        for x in (57,63,69):
            block(x,-36,26.6,5,2,.68,"78855c")
        if m.detail:
            for x in (26,47):
                for i in range(3):
                    block(x,-28+i*3,30.6,5.8,2.1,.42,"899195","596870")
            for i in range(6):
                block(41.5,-35+i*2.35,26.6,2.5,1.25,.31,"e6dfce")
