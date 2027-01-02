"""The Cortland, with the river on local west and 23rd Street on north."""
from math import pi, sin, cos
from art import brick, ashlar, metal, glass, room_window, rectangle

PLACE = dict(name="The Cortland", at=[-74.00677898,40.7483856], angle=-29.18,
             group="building", replace=[[0,0,4,4]], detail=65,
             view=[-7,1,34,18.12,56,149])

clay = brick("ae6248")
stone = ashlar("d2bfa8")
cap = "efdbc2"
bronze = metal("393337")
zinc = metal("54545a")
deck = "b9b3aa"


def level(n):
    return [0,4.25,7.66][n] if n <= 2 else 7.66 + (n-2)*2.89478


def build(m):
    # A continuous street base split at the through drive.
    A,B,C,D = (-30.349,-28.515),(-6.192,-28.415),(-6.155,-36.664),(8.632,-36.584)
    E,F,G = (8.138,-11.067),(23.596,-10.853),(23.934,-4.525)
    H,I = (39.38,-4.466),(39.27,24.429)
    J = (-30.421,24.428)
    west = [A,B,C,(1,-36.625),(1,24.429),J]
    east = [(7,-36.593),D,E,F,G,H,I,(7,24.429)]
    for ring in [west,east]:
        m.prism(ring,0,level(2),stone,cap=cap)
    m.prism([(1,-36.625),(7,-36.593),(7,24.429),(1,24.429)],0,.08,"958982")
    # Stone voussoirs and the soffit of the south gate.
    segments=16 if m.detail else 8
    for i in range(segments):
        def curve(j,r,y):
            return (4+r*cos(pi*j/segments),y,3.15+r*sin(pi*j/segments))
        p,q = curve(i,3,-36.63),curve(i+1,3,-36.63)
        u,v = curve(i,3,-34),curve(i+1,3,-34)
        for a,b in [(q,p),(u,v)]:
            m.quad(a,b,(*b[:2],7.66),(*a[:2],7.66),stone)
        m.quad(p,q,v,u,stone)
        m.quad(curve(i+1,3,-36.71),curve(i,3,-36.71),
               curve(i,3.52,-36.71),curve(i+1,3.52,-36.71),cap if i%2 else "d9c6ae")
    m.box(4,-35.315,7.66,6,2.63,.21,cap,bottom=False)
    m.box(4,15,6.98,6,18.86,.68,stone)

    def pane(w,s,n,width,h=None,out=.1,lit=True):
        z = level(n)
        h = h or (3.5 if n==0 else 2.18)
        sill = z + (.12 if n==0 else .32)
        paint = room_window("597281",*w.pt(s,sill)) if lit else glass("36454c")
        if m.detail:
            w.panel(s,sill-.08,width+.19,h+.22,bronze,out-.055)
            w.panel(s,sill-.11,width+.23,.105,cap,out+.04)
            w.panel(s,sill+h-.45,width,.07,bronze,out+.05)
            if width>1.45:
                w.panel(s,sill,.085,h,bronze,out+.07)
        w.panel(s,sill,width,h,paint,out)

    def rail(w,s,z,width):
        w.box(s,z,width,.61,.14,bronze,.24)
        posts=max(4,round(width/1.25)+1)
        for i in range(posts):
            x=s+width*(i/(posts-1)-.5)
            m.wire(w.pt(x,z+.08,.51),w.pt(x,z+1,.51),.045,"393337")
        m.wire(w.pt(s-width/2,z+1,.51),w.pt(s+width/2,z+1,.51),.06,"393337")

    def row(w,count,lo,hi,project=(),balconies=(),tall=False):
        step=w.length/count
        for k in range(count):
            s=step*(k+.5)
            bay=k in project
            if bay:
                z=level(lo)
                w.box(s,z,step*.74,.5,level(hi)-z,bronze,.18)
                if m.detail:
                    for side in (-1,1):
                        for j in (-.07,.07):
                            w.box(s+side*step*.42+j,z,.085,.18,level(hi)-z,clay,.06)
            for n in range(lo,hi):
                width=step*(.61 if bay else .68)
                pane(w,s,n,width,2.48 if tall or bay else None,.5 if bay else .1)
                if m.detail and bay and (n-lo)%2==1:
                    w.box(s,level(n+1)-.16,step*.78,.55,.16,clay,.22)
                if k in balconies and n%2==0:
                    rail(w,s,level(n)+.15,width+.45)

    def block(r,lo,hi,counts,accent=None):
        m.prism(r,level(lo),level(hi)-.23,clay,cap=False)
        m.prism(r,level(hi)-.23,level(hi),cap,cap=deck)
        for j,w in enumerate(m.walls(r)):
            if counts[j]:
                row(w,counts[j],lo,hi,**(accent or {}).get(j,{}))
            if m.detail and counts[j]:
                w.box(w.length/2,level(hi)-.21,w.length,.19,.19,cap,.03)
        return m.walls(r)

    avenue=m.wall(J,A)
    north=m.wall(I,J)
    for wall,num in [(avenue,11),(m.wall(I,(7,24.429)),8),(m.wall((1,24.429),J),7)]:
        for k in range(num):
            s=(k+.5)*wall.length/num
            pane(wall,s,0,wall.length/num*.72,lit=False)
            pane(wall,s,1,wall.length/num*.61)
            if m.detail:
                wall.box(s,3.34,wall.length/num*.77,.22,.24,bronze,.06)
                for dz in (1,2,3,4,5,6,7):
                    wall.panel(s+wall.length/num*.43,dz,wall.length/num*.12,.062,"998570",.06)
        wall.box(wall.length/2,7.41,wall.length,.35,.25,cap,.09)
    door=m.wall(C,(1,-36.625))
    pane(door,3.55,0,3.35,lit=False)
    pane(door,3.55,1,3.55)
    door.box(3.55,3.96,4.65,2.62,.18,zinc,1.26)
    for x in (1.48,5.62):
        m.wire(door.pt(x,6.98),door.pt(x,4.1,2.52),.052,"483f39")
        door.box(x,.05,.22,.34,3.91,bronze,.13)

    # Low central street wall between the nine-storey corner pavilions.
    podium=[A,B,C,(1,-36.625),(1,6),(7,6),(7,-11.082),E,F,G,H,I,J]
    block(podium,2,5,[0,0,1,10,0,0,0,0,0,0,0,17,11])
    for w in (avenue,north,door):
        for dz in (.29,.97,1.65,2.33):
            w.panel(w.length/2,7.66+dz,w.length,.115,cap,.024)
    lower=[A,B,C,(1,-36.625),(1,6),(7,6),(7,-11.082),E,F,G,H,I,J,
           (-30.4,10),(-25,10),(-25,-14),(-30.37,-14)]
    block(lower,5,9,[0,0,1,10,0,4,0,0,0,4,0,17,3,1,6,1,3],
          {12:dict(project=(1,)),16:dict(project=(1,)),11:dict(project=(3,5,9,14))})

    if m.detail:
        for y in (17.2,-21.25):
            w=m.wall((-30.39,y+7),(-30.39,y-7))
            w.box(7,level(7)-.14,14,.4,.18,cap,.1)
        for x in (-2,10):
            north.box(39.27-x,level(3),.32,.38,level(9)-level(3),clay,.09)
    # Secondary facades above the roofs to the south and east.
    row(m.wall(A,B),6,5,9)
    row(m.wall(E,F),4,5,9)
    row(m.wall(H,I),6,7,9)
    row(m.wall((7,6),(7,-11.082)),4,2,5)
    for y in (-21.25,17.22):
        rail(m.wall((-30,y+6.55),(-30,y-6.55)),6.55,level(9),13.1)
    # 23rd Street wing, receding in three stages with a screened roof.
    block([(7,6),(23.934,-4.525),H,I,(7,24.429)],9,11,[5,4,6,9,3],
          {3:dict(project=(3,5))})
    block(rectangle(23,12,31,19),11,13,[8,5,8,5],{2:dict(tall=True)})
    block(rectangle(23,12,29,15),13,14,[7,3,7,3])
    m.box(23,12,level(14),27,10,1.05,zinc)
    m.box(11,12,level(14)+1.05,4.5,9,1.52,stone)
    if m.detail:
        for x in range(15,36,3):
            m.box(x,12,level(14)+1.05,.09,10,.13,bronze)

    # West shaft. Two flanking glazed shoulders stop below the crown.
    shaft=rectangle(-12,-2,22,36)
    for y in (-23,19):
        block(rectangle(-10,y,14,6),9,17,[3 if y<0 else 0,2,3 if y>0 else 0,2])
        m.box(-10,y,level(17),13.8,5.8,2.75,glass("445565"))
        m.box(-10,y,level(18)-.15,14,6,.15,zinc)
        for x in range(-16,-3,2) if m.detail else ():
            m.box(x,y,level(17),.13,5.89,2.75,bronze)
    # Windows only on exposed portions either side of the shoulders.
    for edge in m.walls(shaft)[::2]:
        for k in range(5):
            s=(k+.5)*4.4
            if edge.xy(s)[0]<-17:
                for n in range(9,18):
                    pane(edge,s,n,2.75)
            else:
                pane(edge,s,17,2.75)
    block(shaft,9,18,[0,9,0,9],{3:dict(project=(2,6),balconies=(1,7)),1:dict(project=(4,))})
    block(shaft,18,21,[5,9,5,9],{3:dict(tall=True,balconies=(1,7))})
    block(rectangle(-12,-2,20,29),21,22,[4,7,4,7])
    top=block(rectangle(-12,-2,18,23),22,24,[4,5,4,4],{3:dict(tall=True)})
    for j in range(5):
        top[3].box(j*5.56+.38,level(22),.67,.55,5.56,clay,.22)
    top[3].box(11.5,level(24)-.24,23,.67,.24,cap,.22)
    rail(top[3],11.5,level(22)+.04,20)
    block(rectangle(-11,-2,15,21),24,25,[3,5,3,5],{3:dict(tall=True)})
    # Strong projecting center below the penthouse.
    face=m.wall((-23,16),(-23,-20))
    for s in (8,12,16,20,24,28) if m.detail else ():
        face.box(s,level(18),.54,.54,8.47,clay,.22)
    rail(face,18,level(20)+.13,19.8)
    for s in (10,26):
        rail(face,s,level(18)+.08,4.75)
    # White coping, fan well, paired exhausts and low service pipes.
    z=level(25)
    m.box(-11,5.4,z,13,5.4,1.2,zinc)
    for x in (-14.5,-7.5):
        m.column(x,5.4,z+1.2,1.98,.64,bronze,12)
        m.column(x,5.4,z+1.84,1.65,.08,"999891",12)
        for i in range(6):
            m.wire((x,5.4,z+1.93),(x+1.57*cos(i*pi/3),5.4+1.57*sin(i*pi/3),z+1.93),.03,"555556")
    for y in (-3,-6):
        m.box(-10,y,z,5.8,1.32,1.12,"dbd6cc")
        m.box(-8,y,z+1.12,1.45,1.32,.72,zinc)
    for w in m.walls(rectangle(-11,-2,14.7,20.7)):
        w.box(w.length/2,z,w.length,.22,.48,cap)
