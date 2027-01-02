"""Washington Square Hotel. Local x follows Waverly toward the park."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window, warm

PLACE = dict(name="Washington Square Hotel", group="building",
             at=[-73.998894229287, 40.732459093965], angle=-32.79,
             view=[12, 8, 15, 19.51, 61, -25], frame=390, anchor=[8, 12, 33],
             replace=[[13.81, 15.08, 2, 2]])

# CityGML step in the rear and both through-courts registered to BUILDING.
tower = [(0,0),(15.94,0),(15.94,8.48),(14.02,8.48),(14.02,11.11),
         (15.94,11.11),(15.94,15.81),(13.66,15.81),(13.66,20.14),
         (15.94,20.14),(15.94,26.77),(11.52,26.77),(11.52,26.96),
         (8.18,26.96),(7.3,28.52),(4.58,28.52),(4.58,29.47),
         (0,29.47),(0,24.42),(1.61,24.42),(1.61,6.51),(0,6.51)]
rear = [(4.58,28.52),(7.3,28.52),(8.18,26.96),(11.52,26.96),
        (11.52,28.92),(8.71,28.92),(8.71,31.56),(5.57,31.56),
        (5.57,29.47),(4.58,29.47)]
# Follow the taller registered wall and its diagonal return behind the low roof.
wing = [(15.94,0),(26.52,0),(26.52,31.1465),(16.7522,31.1691),
        (15.96,31.87),(15.94,31.87),
        (15.94,19.70),(19.63,19.70),(19.63,15.96),(15.94,15.96)]
stone, shade, ivory = 'eadbc3', 'b9a68f', 'fff0d3'
iron, bronze = metal('343339'), metal('93653a')
red, buff = brick('a05444'), brick('b9a080')


def build(m):
    fine = m.detail
    m.prism(tower, 0, 32.7, brick('aa7865'), cap='dedcd1')
    m.prism(rear, 0, 29.6, brick('96695a'), cap='bdbab0')
    m.prism(wing, 0, 12.3, buff, cap='b49c83')
    f = m.wall(*tower[:2])
    a = m.wall(*wing[:2])
    b = m.wall(*wing[1:3])

    def sash(w, x, z, width, h, panes=1, trim=stone, offset=0):
        pane = room_window('40515a', *w.pt(x,z))
        if fine or panes > 1:
            w.panel(x,z-.07,width+.16,h+.15,trim,.095+offset)
        w.panel(x,z,width,h,pane,.13+offset)
        for i in range(1,panes):
            w.panel(x+width*(i/panes-.5),z,.084,h,trim,.17+offset)
        if fine:
            w.panel(x,z+h*.73,width,.066,trim,.19+offset)
            w.box(x,z-.13,width+.29,.29+offset,.13,shade,.09+offset/2)

    # Limestone first two levels, striped second storey and three quoin chains.
    f.panel(7.97,0,15.94,8.18,stone,.04)
    f.panel(7.97,8.18,15.94,24.5,red,.04)
    for j in range(5):
        f.panel(7.97,5.05+j*.65,15.94,.31,'af7964',.08)
    if fine:
        for j in range(1,8):
            f.panel(7.97,j*.56,15.94,.045,shade,.075)
    for x in (.38,7.97,15.56):
        f.panel(x,8.2,.52,24.07,stone,.088)
        if fine:
            for j in range(42):
                f.panel(x,8.29+j*.57,.74 if j%2 else .54,.49,ivory,.13)
    for z,depth,h,color in [(4.57,.45,.23,ivory),(8.02,.65,.29,stone),
                            (25.36,.98,.32,stone),(25.68,1.23,.18,ivory),
                            (31.98,.73,.44,iron),(32.42,1.04,.28,shade)]:
        f.box(7.97,z,15.94,depth,h,color,depth*.36)
    bays = [2.19,5.62,10.32,13.75]
    for x in bays:
        for j in range(7):
            z = 5.38+3.39*j
            sash(f,x,z,2.07,2.17,3,ivory,.04)
            f.panel(x,z+2.17,2.33,.35,stone,.16)
            if fine:
                f.box(x,z+2.08,.39,.31,.58,ivory,.16)
                for dx in (-1.0,1.0):
                    f.box(x+dx,24.84,.22,.66,.52,shade,.26)
        for dx in (-.74,.74):
            sash(f,x+dx,29.32,.93,2.05,1,stone,.04)
            f.panel(x+dx,31.37,1.2,.36,ivory,.16)
    # Open balustrade under the added ninth floor.
    f.box(7.97,26.56,15.92,.21,.15,stone,.81)
    count = 55 if fine else 23
    for j in range(count):
        f.box(.16+15.62*j/(count-1),25.86,.15 if j%6 else .29,.18,.7,stone,.81)
    for x in (2.04,5.16,7.97,10.78,13.90):
        door = x == 7.97
        z = .82 if door else .69
        f.arch(x,z,2.48,3.68,shade,.11)
        f.arch(x,z,2.2,3.51,warm('ac7445') if door else glass('353c3c'),.15)
        f.panel(x,z,.095,2.46,bronze if door else iron,.21)
        f.panel(x,z+2.34,2.2,.105,bronze if door else iron,.23)
        if fine:
            f.box(x,4.02,.4,.35,.48,stone,.17)
            for dx in (-1.07,1.07):
                f.panel(x+dx,z,.105,2.43,bronze if door else iron,.2)
    for i in range(5):
        m.box(7.97,-1.8+.4*i,0,3.65,.4,.17*(i+1),shade)
    # Horseshoe marquee with pendant glass and paired spherical lamps.
    arc = [(7.97-1.87*cos(i*pi/12),-1.05-1.24*sin(i*pi/12)) for i in range(13)]
    m.prism([(6.1,0)]+arc+[(9.84,0)],3.27,3.72,iron,bottom=True)
    if fine:
        for p,q in zip(arc,arc[1:]):
            w=m.wall(p,q)
            w.box(w.length/2,3.07,w.length*.83,.085,.21,glass('ad9679'))
    for x in (6.45,9.49):
        m.beam((x,-.06,4.67),(x,-1.67,3.68),.055,iron)
        m.column(x,-1.31,.24,.078,1.64,iron,8)
        m.column(x,-1.31,.24,.155,.38,iron,8)
        m.ellipsoid(x,-1.31,1.84,.2,.2,.22,warm('fff2da'),8,4)

    # Buff annex with a central three-light group and a diamond frieze.
    for w, xs in [(a,[1.33,3.97,5.29,6.61,9.25]),
                  (b,[1.6,4.36,5.72,7.08,9.83,12.76,15.66,18.55,21.44,24.34,27.24,30.14])]:
        for j in range(3):
            for x in xs:
                if w is b and j == 0 and x < 5:
                    continue
                sash(w,x,1.04+j*3.53,.91,1.99,1,'d9cdb6')
        mid=w.length/2
        w.box(mid,10.89,w.length,.37,.22,shade,.12)
        w.box(mid,12.07,w.length,.46,.23,stone,.13)
        for x in (.51,2.79,7.82,w.length-.51):
            w.box(x,10.52,.32,.41,.98,stone,.14)
            if fine:
                m.quad(w.pt(x-.36,11.08,.38),w.pt(x,10.67,.38),
                       w.pt(x+.36,11.08,.38),w.pt(x,11.49,.38),shade)
    a.box(5.29,4.24,4.09,.86,.25,shade,.31)
    for x in (3.66,4.76,5.82,6.92):
        m.beam(a.pt(x,3.64),a.pt(x,4.25,.66),.06,iron)
    b.box(2.45,3.13,4.81,1.09,.32,iron,.44)
    b.panel(2.45,.05,4.58,3.08,metal('663838'),.22)
    for x in (1,2.45,3.9):
        b.panel(x,.42,1.27,2.49,glass('394442'),.26)

    # Windowless front party wall above the annex, lit returns in both wells.
    for idx, start, xs in [(1,13,[7.64]),(3,13,[1.32]),(5,13,[.91,3.66]),
                           (7,1,[1.08,3.18]),(9,13,[1.02,3.27,5.54]),
                           (10,1,[1,3.35]),(16,1,[1.02,3.31]),
                           (19,1,[1.15,3.74,6.28,8.95,11.53,14.15,16.68])]:
        w=m.wall(tower[idx],tower[idx+1])
        for j in range(9):
            z=1.69+j*3.46
            if z>=start:
                for x in xs:
                    sash(w,x,z,.96,1.81,1,'cfb79f')
    for x in (6.32,7.96):
        for j in range(8):
            sash(m.wall(rear[6],rear[7]),x-5.57,1.7+3.55*j,.86,1.84)
    m.column(16.24,14.87,12.3,.43,19.2,brick('b56341'),10)
    m.column(16.24,14.87,31.5,.5,.25,shade,10)

    # Roof edge, plant banks, duct bridge and rear water tank.
    for w,z in [(m.wall(tower[0],tower[21]),32.7),(m.wall(tower[1],tower[2]),32.7),
                (a,12.3),(b,12.3)]:
        w.box(w.length/2,z,w.length,.19,.35,shade)
    for x,y,z,dx,dy,h in [(4,3,32.7,5.3,2.62,1.27),(12.68,4,32.7,2.1,5,1.15),
                          (9,14,32.7,2.94,4.6,1.91),(9,22,32.7,2.3,3.6,1.19),
                          (23.7,11,12.3,4,3.5,2.21),(24.34,26,12.3,1.9,6,1),
                          (18.5,5,12.3,1.7,3.2,.81)]:
        m.box(x,y,z,dx,dy,h,metal('898683'),top='c6c4b8')
        if fine:
            for i in range(4):
                m.box(x,y-dy/2,z+.12+i*.16,dx*.83,.1,.072,iron)
    for y in (2.4,4.29,6.18):
        for x in (8,9.94):
            m.box(x,y,32.7,1.77,1.72,.84,metal('868a87'))
            m.column(x,y,33.54,.64,.13,iron,10)
            if fine:
                m.column(x,y,33.67,.22,.068,shade,8)
    m.box(18.95,10.91,13.37,6.12,1.43,1.01,metal('c2b9a8'))
    m.box(2.16,27.16,32.7,2.92,3.1,1.18,iron)
    m.column(2.16,27.16,33.88,1.41,2.99,'85654d',14)
    if fine:
        for i in range(5):
            m.column(2.16,27.16,34.06+i*.63,1.45,.087,iron,14)
    m.column(2.16,27.16,36.87,1.53,1.03,metal('636565'),14,upper=.08)

    # Capped conduits run back from the condenser bank to the stair head.
    m.box(6.73,15.27,32.7,.52,17.5,.36,metal('98978e'))
    m.box(7.62,18.82,32.7,1.32,.54,.28,metal('998e81'))
    m.box(18.81,21.91,12.3,4.94,.71,.64,metal('958574'))
    m.box(21.44,24.48,12.3,.77,5.84,.68,metal('ab9984'))
    for x,y,z in [(3.46,15,32.7),(4,19,32.7),(12,22,32.7),(23.8,21,12.3)]:
        m.box(x,y,z,1.39,1.47,.32,'ada69b')
        m.column(x,y,z+.32,.51,.65,metal('868687'),8,upper=.34)
        m.column(x,y,z+.97,.56,.16,metal('c5bfb1'),8)
