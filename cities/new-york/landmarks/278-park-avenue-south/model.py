"""Gramercy Place. Local X follows East 22nd towards Park Avenue South."""
from math import cos, sin, pi
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Gramercy Place", group="building",
             at=[-73.98743205, 40.73953724], angle=-29.45,
             view=[-2, 1, 40, 17.98, 56, -92],
             replace=[[0, 0, 3, 3]])

buff = brick("d6b99a")
stone = ashlar("c5b5a4")
coping = "eadac4"
shadow = "857462"
bronze = metal("443c40")
deck = "938680"
awning = "214544"


def bank(m):
    ring = [(12,-16.332),(28.102,-16.329),(28.098,7.845),
            (22.287,13.623),(2.684,13.619),(2.685,7.85),
            (9.9,7.85),(9.9,7.13),(12,7.13)]
    m.prism(ring, 0, 15.6, stone, deck)
    for i, w in enumerate(m.walls(ring)[1:4]):
        corner = i == 1
        L = w.length
        for z,h,d,col in [(4.98,.25,.36,shadow),(5.24,.55,.24,stone),
                           (5.8,.16,.41,coping),(13.7,.3,.31,shadow),
                           (14,.55,.63,stone),(14.56,.19,.83,coping),
                           (15.6,.94,.42,stone),(16.54,.16,.59,coping)]:
            w.box(L/2,z,L,d,h,col)
        count = 1 if corner else 3
        span = (L-3.6)/count
        for j in range(count):
            s = 1.8+(j+.5)*span
            width = 5 if corner else span*.72
            pane = room_window("42565c",*w.pt(s,6.6))
            if corner:
                w.panel(s,6.4,width+.45,6.65,shadow,.07)
                w.panel(s,6.6,width,6.2,pane,.13)
            else:
                for extra,tint,offset in [(.92,shadow,.06),(.68,coping,.1),
                                          (.32,bronze,.14),(0,pane,.19)]:
                    if m.detail or extra in (.92,0):
                        w.arch(s,6.63,width+extra,6.18+extra/2,tint,offset,12 if m.detail else 6)
            w.box(s,6.35,width+.55,.5,.26,coping)
            w.panel(s,6.6,.15,5.95,bronze,.25)
            w.panel(s,10.66,width,.22,bronze,.26)
            entry = 5.5 if corner else width*.78
            w.panel(s,.1 if corner else 1,entry,4.7 if corner else 3.3,glass("314247"),.08)
            w.panel(s,1,.12,3,bronze,.14)
            w.box(s,2.78,entry+.22,1.26,.68,awning,.57)
            if m.detail:
                for side in (-1,1):
                    pos = s+side*(width/2+.28)
                    w.box(pos,6.62,.29,.42,3.95,stone,.11)
                    w.box(pos,10.57,.52,.64,.37,coping,.1)
                    w.panel(s+side*width*.3,6.65,.09,4,bronze,.245)
                w.box(s,2.73,entry+.25,.16,.16,"172e32",1.17)
        if m.detail:
            n = int(L/.64)
            for j in range(n):
                s = L*(j+.5)/n
                w.box(s,13.46,.23,.45,.38,stone,.14)
                w.panel(s,15.69,.31,.72,shadow,.25)
            for j in range(count+1):
                w.box(.4+(L-.8)*j/count,15.6,.75,.64,1.06,coping)


def apartments(m):
    # Slightly folded projecting bays flank the recessed spandrel stacks.
    plan = [(-2.1,-16.335),(12,-16.332),(12,7.13),(9.9,7.13),
            (9.9,7.85),(2.685,7.85),(2.685,12.163),(-26.089,12.157),
            (-26.818,11.316),(-26.815,-6.797),(-26.329,-7.3),(-2.102,-7.295)]
    m.prism(plan,0,75.6,buff,deck)
    west = [(-34.179,-7.328),(-26.815,-7.326),(-26.819,12.157),(-34.183,12.156)]
    m.prism(west,0,40.4,buff,deck)

    def face(w, n, first, stop, ribbons=(), folds=()):
        pitch = w.length/n
        for j in range(n):
            s = pitch*(j+.5)
            width = pitch*(.81 if j in ribbons else .71)
            out = .1
            if j in folds:
                # Faceted brick bay with a glazed cheek on each side.
                out = .59
                edge = width/2+.09
                bay = [w.xy(s-edge-.33),w.xy(s-edge,.5),
                       w.xy(s+edge,.5),w.xy(s+edge+.33)]
                m.prism(bay,4.5+first*2.72,4.5+stop*2.72,buff,coping, bottom=True)
            if j in ribbons:
                w.panel(s,4.5+first*2.72,width+.13,(stop-first)*2.72,bronze,.045)
            for k in range(first,stop):
                z = 5.35+2.72*k
                tint = room_window("627887",*w.pt(s,z))
                w.panel(s,z,width,1.59,tint,out)
                if m.detail:
                    w.panel(s,z+1.59,width+.07,.105,bronze,out)
                    for side in (-1,1):
                        w.panel(s+side*width/6,z,.085,1.59,bronze,out+.06)
                    if j not in ribbons:
                        w.panel(s,z-.54,width*.46,.31,bronze,out)
                if j in folds:
                    for a,b in [(bay[0],bay[1]),(bay[2],bay[3])]:
                        cheek = m.wall(a,b)
                        cheek.panel(cheek.length/2,z,cheek.length-.06,1.59,tint,.05)

    walls = m.walls(plan)
    face(walls[0],4,0,26,(1,2))
    face(walls[1],7,4,26,(2,3,4),(1,5,6))
    face(walls[4],2,4,26,(1,))
    face(walls[5],1,4,26)
    face(walls[6],9,0,26,(3,4,5),(0,2,6,8))
    face(walls[8],5,13,26,(2,))
    face(walls[10],8,0,26,(2,5))
    face(walls[11],2,0,26)
    annex = m.walls(west)
    for i in (0,2):
        face(annex[i],2,0,13)
    for w in (walls[6],annex[2]):
        L = w.length
        w.box(L/2,0,L,.25,4.48,stone)
        for j in range(round(L/3.55)):
            s = (j+.5)*L/round(L/3.55)
            w.panel(s,.25,2.88,3.55,glass("36444b"),.18)
            w.panel(s,.25,.14,3.55,bronze,.25)
        w.box(L/2,4.27,L,.7,.21,coping)
    walls[6].box(5,3.37,5.7,3.6,.5,awning,1.73)
    for s in (2.45,7.55):
        walls[6].box(s,0,.15,.15,3.37,bronze,3.2)


def crown(m):
    # Pool pavilion and its long glazed roof monitor.
    pool = [(-25.8,-6.5),(-25.27,-7.27),(-1.39,-7.27),(-1.39,3.55),
            (1.38,3.55),(1.38,8.05),(.75,8.7),(-9,8.7),(-9.55,8.15),
            (-9.55,6),(-25.8,6)]
    m.prism(pool,75.6,80.7,stone,"c7bbae")
    for i,n in [(1,8),(9,6),(6,3)]:
        w = m.walls(pool)[i]
        w.row(n,76.3,3.43,w.length/n-.27,glass("536e77"),out=.08)
    m.box(-17.5,-3.4,80.7,14,4,.48,metal("767473"))
    m.box(-17.5,-3.4,81.18,13.7,3.7,.25,glass("537580"))
    if m.detail:
        for i in range(12):
            m.box(-24.1+i*1.2,-3.4,81.43,.1,3.72,.1,coping)
    m.box(-4.78,.5,80.7,6.75,3.07,2,"aea39a")
    m.box(1.98,-1.95,75.6,6.74,11,10.3,"aa9483")
    m.column(1.98,-1.95,85.9,3.02,5.9,metal("876b55"),16)
    if m.detail:
        for z in (86.35,88.7,91.42):
            m.column(1.98,-1.95,z,3.09,.14,bronze,16)
    # East screen with circular opening and quadrant shoulder.
    m.box(8.58,-4.07,75.6,6.46,9.86,3.9,stone)
    w = m.wall((11.81,-9),(11.81,.86))
    w.box(4.93,79.5,9.86,.45,1.6,stone,-.225)
    w.box(7.43,81.1,4.86,.45,3.1,stone,-.225)
    for j in range(24):
        def point(k,r,d):
            a = 2*pi*k/24
            return w.pt(5+r*cos(a),81.1+r*sin(a),d)
        m.tri(w.pt(5,81.1,.09),point(j,2,.09),point(j+1,2,.09),glass("456472"))
        m.quad(point(j,2,.1),point(j,2.28,.1),point(j+1,2.28,.1),point(j+1,2,.1),shadow)
        if j < 12:
            m.tri(w.pt(5,81.1,.03),point(j,3.1,.03),point(j+1,3.1,.03),stone)
    w.panel(5,79.14,.13,3.92,bronze,.16)
    w.panel(5,81.05,3.96,.13,bronze,.17)
    for x,y in [(7,-12),(8,4),(0,-12)]:
        m.box(x,y,75.6,3,3,1.55,metal("928d86"))
        m.box(x,y,77.15,2.6,2.6,.2,glass("46525c"))


def build(m):
    bank(m)
    apartments(m)
    crown(m)
