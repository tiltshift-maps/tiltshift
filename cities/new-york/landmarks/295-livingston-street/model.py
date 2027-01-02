"""Livingston Street shop and flats. The long local axis points toward Grove Place."""
from math import cos, sin, tau
from art import brick, glass, metal, window

PLACE = dict(name="295 Livingston Street", group="building",
             at=[-73.9817593, 40.68840452], angle=-26.96406,
             replace=[[0, 0, 2, 2]], view=[0, -18.6, 4.95, 21.32, 58, 5], frame=320)

F = -18.945
STONE = "cfb697"
EDGE = "e5cfaf"
SHADE = "927961"
AL = metal("b8b6ae")
IRON = metal("413e3b")
WALL = brick("997060")


def build(m):
    # The two party lines are continuous across the lower rear extension.
    step = 5.44
    m.box(0, 0, 0, 6.1, 37.89, 5.04, WALL)
    m.box(0, (step+F)/2, 5.04, 6.1, step-F, 4.85, WALL)
    for a,b,z,roof in [(F,step,9.89,"a69e91"), (step,-F,5.04,"beb6a7")]:
        m.box(0,(a+b)/2,z,6.1,b-a,.09,roof)
        for x in [-2.94,2.94]:
            m.box(x,(a+b)/2,z+.09,.22,b-a,.36,brick("856153"))
            m.box(x,(a+b)/2,z+.45,.22,b-a,.08,"c79e83")
        m.box(0,b-.11,z+.09,5.66,.22,.38,"b1927a")

    # Shallow pilasters, recessed spandrel and a plain round boss.
    def front(x,z,w,h,out,paint):
        assert min(w,h,out)>0
        m.box(x,F-out/2,z,w,out,h,paint)

    front(0,3.76,6.1,6.47,.08,STONE)
    for x in (-2.85,2.85):
        front(x,0,.4,10.26,.16,EDGE)
        if m.detail:
            front(x,.03,.44,.46,.21,SHADE)
            front(x,8.82,.48,.19,.22,EDGE)
            front(x,5.14,.46,.14,.215,EDGE)
    for z,h,w,d,c in [(3.69,.17,5.36,.36,IRON),(3.86,.12,5.46,.4,AL),
                      (5.03,.11,5.35,.18,SHADE),(5.14,.13,5.36,.23,EDGE),
                      (8.94,.12,6.1,.25,SHADE),(9.06,.21,6.1,.33,EDGE),
                      (10.23,.12,6.1,.24,EDGE)]:
        front(0,z,w,h,d,c)
    m.box(0,F+.09,9.98,5.66,.18,.34,STONE)
    if m.detail:
        for z in (4.1,4.9,9.48,9.99):
            front(0,z,4.94,.05,.115,EDGE)
        for x in (-2.45,2.45):
            front(x,4.15,.05,.75,.12,EDGE)
        front(0,3.52,5.32,.17,.21,IRON)
        m.beam((-2.6,F-.23,3.61),(2.6,F-.23,3.61),.08,metal("766453"),8)
    rings = [(.45,.075),(.45,.18),(.385,.225),(.32,.17),(.20,.225)]
    for (r,y1),(end,y2),c in zip(rings,rings[1:],(SHADE,EDGE,SHADE,STONE)):
        m.beam((0,F-y1,4.5),(0,F-y2,4.5),r,c,16 if m.detail else 10,r2=end)

    count = 16 if m.detail else 10
    rim = [(.2*cos(tau*j/count),F-.225,4.5+.2*sin(tau*j/count)) for j in range(count)]
    for j in range(count):
        m.tri(rim[j-1],rim[j],(0,F-.245,4.5),EDGE)

    # Two broad sash groups. Occupancy is fixed per room at both scales.
    for x in (-1.32,1.32):
        front(x,5.59,2.28,2.98,.135,SHADE)
        front(x,5.69,2.11,2.78,.16,IRON)
        front(x,5.77,1.95,2.62,.19,window("72939c") if x>0 else glass("476372"))
        front(x,5.74,.09,2.7,.24,AL)
        front(x,7.12,2.03,.085,.25,AL)
        front(x,5.46,2.42,.19,.28,EDGE)
        if m.detail:
            front(x,8.55,2.4,.14,.19,EDGE)
            for j in (-1,1):
                front(x+j*1.035,5.74,.07,2.66,.22,AL)
            front(x,7.96,2.01,.055,.235,AL)

    # Projecting displays flank a recessed glazed entry.
    door = -.22
    front(door,.04,1.24,2.42,.055,IRON)
    front(door,.18,1.09,2.17,.095,glass("425159"))
    front(door,1.07,1.14,.065,.145,AL)
    front(door,0,1.24,.04,.68,"847f75")
    for left,right in ((-2.65,door-.62),(door+.62,2.13)):
        width=right-left
        assert width>.19
        x=(left+right)/2
        front(x,0,width,.17,.69,"877c70")
        front(x,.17,width,.61,.66,AL)
        front(x,.78,width,2.74,.6,IRON)
        front(x,.84,width-.12,2.62,.63,glass("45606a") if x<0 else window("799097"))
        for jamb in (left+.033,right-.033):
            front(jamb,.78,.066,2.73,.68,AL)
        if m.detail:
            for i in range(1,16):
                front(left+i*width/16,.21,.024,.52,.68,metal("97948e"))
            for z in (.76,3.44):
                front(x,z,width,.056,.705,AL)
            # Metal returns along the inner edges of both display cases.
            m.box(right+.012 if x<0 else left-.012,F-.34,.15,.024,.57,3.33,AL)
    front(2.39,0,.52,3.52,.14,STONE)
    front(door,2.46,1.24,1.06,.52,IRON)
    front(door,3.12,1.11,.34,.56,glass("64808a"))
    front(door,2.5,.93,.58,.71,AL)
    front(door,2.56,.79,.45,.74,IRON)
    if m.detail:
        for i in range(6):
            front(door,2.6+i*.068,.73,.025,.76,metal("787877"))
        front(door+.46,.88,.046,.45,.18,AL)

    # Rear sash and service opening.
    for x in (-1.85,0,1.85):
        m.box(x,step+.035,6.02,1.25,.07,2.2,"664739")
        m.box(x,step+.085,6.12,1.07,.05,2,window("69848b") if x==0 else glass("384d56"))
        m.box(x,step+.08,5.95,1.4,.16,.12,"ceb79d")
        if m.detail:
            m.box(x,step+.125,7.11,1.12,.05,.07,AL)
    m.box(-1.76,-F+.04,0,1.32,.08,2.62,IRON)
    m.box(.83,-F+.055,.03,3.25,.11,3.34,metal("766f68"))
    if m.detail:
        for i in range(14):
            m.box(.83,-F+.13,.22+i*.21,3.17,.04,.035,IRON)

    # Pale patched roofing, short exhausts and mechanical curbs.
    for x,y,z in ((-.96,-7,9.98),(.77,-5.1,9.98),(1.1,14.9,5.13)):
        m.box(x,y,z,1.56,1.96,.18,IRON)
        m.box(x,y,z+.18,1.4,1.8,.62,metal("aeaaa0"))
        m.column(x,y,z+.8,.5,.09,IRON,12)
        m.column(x,y,z+.89,.16,.055,AL,8)
        if m.detail:
            for j in range(-3,4):
                m.box(x,y+j*.105,z+.89,.65,.028,.03,AL)
    for x,y in ((2.46,-12),(-2.45,-2.2),(2.42,3.6)):
        m.column(x,y,9.98,.165,.73,metal("7f7465"),8)
        m.column(x,y,10.71,.23,.09,AL,8)
    if m.detail:
        for j in range(12):
            m.box(0,F+1.3+j*1.93,9.98,5.62,.065,.022,"8e8476")
