"""The twin outfield bleachers and russet canopy of the Cancún ballpark."""
from math import atan2, cos, sin, pi, hypot
from art import glass, metal, pavement, seats, turf, lit

SITE = [(-86,-42),(-42,-88),(22,-88),(91,-29),(91,27),(34,82),(-21,82),(-86,19)]
PLACE = dict(
    name="Estadio Beto Ávila",
    at=[-86.83699248, 21.15253663], angle=-8, group="stadium",
    view=[0, 0, 3, 17.8, 52, 37], detail=204,
    replace=[SITE], clear=[SITE],
)
IVORY = "e2d9c4"
RUST = "ac513b"
CLAY = "ac6644"
STEEL = metal("56595b")


def segment(m,a,b,z,w,h,c):
    x,y = a
    u,v = b
    m.box((x+u)/2,(y+v)/2,z,hypot(u-x,v-y),w,h,c,atan2(v-y,u-x),bottom=False)


def build(m):
    m.cap(SITE,.06,pavement("cbb89f"))
    edge = [(69,-39),(72,-25),(72,19),(63,34),(38,57),(23,64),(-16,64),(-37,61)]
    m.cap(edge+[(-59,16),(-61,-26),(-29,-58),(15,-56)],.12,turf("4c803b"))
    # Grass infield, infield dirt arc and warning track beneath the fence.
    def fan(r):
        return [(-37+r*cos(i*pi/40),-39+r*sin(i*pi/40)) for i in range(21)]
    m.cap([(-37,-39)]+fan(47),.16,CLAY)
    m.box(-23.3,-25.3,.17,24.6,24.6,.04,turf("618946"),bottom=False)
    for x in (-37,-9.6):
        for y in (-39,-11.6):
            m.column(x,y,.22,3.6,.05,CLAY,12)
            m.box(x,y,.27,.65,.65,.07,IVORY)
    m.column(-23.96,-25.96,.23,3,.24,CLAY,14)
    for end in (edge[0],edge[-1]):
        segment(m,(-37,-39),end,.32,.21,.05,IVORY)
        m.column(*end,.12,.21,14,"ebbd30",6)
    for a,b in zip(edge,edge[1:]):
        segment(m,a,b,.13,4,.05,CLAY)
        segment(m,a,b,.18,.64,3.16,"214538")
        segment(m,a,b,3.34,.73,.19,"d8ac44")
    for a,b in [((62,35),(47,49)),((46,50),(38,57))]:
        segment(m,a,b,3.35,.75,10,"1b2626")
    # Paired pale bleachers in the outfield.
    for i in range(9):
        for j in (0,1):
            x,y = 7.9,67+i*1.48
            if j:
                x,y = y+9,-1
            m.box(x,y,.1,1.56 if j else 50,50 if j else 1.56,2.6+i*.72,seats(IVORY),bottom=False)
    steps = 10 if m.detail else 6
    def arc(r):
        return [(-10-r,13)]+[(-10-r*cos(i*pi/(2*steps)),-10-r*sin(i*pi/(2*steps)))
                            for i in range(steps+1)]+[(18,-10-r)]
    def curve(r,R):
        return arc(r)+arc(R)[::-1]
    m.prism(curve(57,72),.08,6.9,"b27a67")
    m.prism(curve(57,69),6.9,9.74,glass("45565c"))
    for i in range(7 if m.detail else 4):
        s = i*(2 if m.detail else 3.5)
        m.prism(curve(45+s,47.2+s if m.detail else 48.6+s),.08,1.1+.43*s,seats("9f4a3b"))
    m.prism(curve(54,70),9.75,10.26,RUST,bottom=True)
    m.prism(curve(58,74),3.66,3.92,IVORY)
    for x,y in arc(69):
        m.box(x,y,0,.56,.56,9.84,IVORY)
    for x,y in arc(57):
        m.box(x,y,5.25,.31,.31,4.69,STEEL)
    if m.detail:
        for a,b in zip(arc(54),arc(70)):
            segment(m,a,b,10.25,.14,.16,"ca7658")
        for a,b in zip(arc(45),arc(58)):
            m.beam((*a,1.27),(*b,6.8),.53,IVORY,4)
    for x,y in [(-62,14),(-25,63),(34,63),(70,28),(73,-30),(18,-64)]:
        m.column(x,y,.06,.53,23,STEEL,6,upper=.31)
        a = atan2(y,x)
        m.box(x,y,23,.8,6,2.43,STEEL,a)
        m.box(x-.43*cos(a),y-.43*sin(a),23.24,.12,5.72,2,lit("fff0ce"),a)
        m.light(x*.63,y*.63,21,36,"ffeec5",True)
    # Distinct foul lines, shaded dugouts and outfield stairways.
    for side in range(2):
        def pt(x,y):
            return (y,x) if side else (x,y)
        def part(x,y,z,w,d,h,c):
            m.box(*pt(x,y),z,d if side else w,w if side else d,h,c,bottom=False)
        part(-5,-49,.12,24,4,.32,IVORY)
        part(-5,-50.75,.44,24,.19,2.32,"303b3d")
        part(-5,-49,2.76,25,4.7,.25,RUST)
        part(-5,-50,.44,23,1,.61,seats("475966"))
        for j in range(-16,8,5):
            part(j,-47,.44,.17,.17,2.33,STEEL)
        for j in range(4):
            for k in range(9):
                part((7.9 if not side else -1)+(j-1.5)*12,67+k*1.48+9*side,
                     2.7+k*.72,1.15,1.56,.1,"938573")
        if m.detail:
            part(-4,-83,.17,33,8,.25,pavement("bda898"))
            for k in range(3):
                part(-14+k*10,-80,.42,6,.41,2.82,"513d38")
                part(-14+k*10,-80,3.24,7,5,.25,RUST)
    if m.detail:
        net = arc(44)[4:9]
        for x,y in net:
            m.column(x,y,0,.104,12.7,STEEL,6)
        for a,b in zip(net,net[1:]):
            for z in [3.2,7.9,12.6]:
                segment(m,a,b,z,.065,.065,STEEL)
        for x,y in [(-62,14),(-25,63),(34,63),(70,28),(73,-30),(18,-64)]:
            a = atan2(y,x)
            for s in (-1,1):
                m.beam((x,y,18),(x-s*2.74*sin(a),y+s*2.74*cos(a),23),.13,STEEL,5)
            for k in range(-2,3):
                m.box(x-.52*cos(a)-k*sin(a),y-.52*sin(a)+k*cos(a),23,.15,.1,2.45,STEEL,a)
