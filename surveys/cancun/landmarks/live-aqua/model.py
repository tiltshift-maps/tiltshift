"""Live Aqua · a high breezeway through the bowed lagoon-side block."""
from art import glass, warm, water, rectangle, circle

ARC=[(6,-56),(-1,-36),(-3,-17),(0,0),(5,14),(11,31),(23,53)]
PLACE=dict(name='Live Aqua Beach Resort Cancún',at=[-86.762904899,21.107295779],
           angle=-23,group='building',view=[28,0,15,18.05,57,109],detail=157,
           replace=[[4,-8,36,102],[33,-56,65,20],[49,53,72,21],[-29,17,30,24]])
IVORY='f7eedb'
SAND='d6c8b1'
SEA=glass('3c827e')
DARK=glass('365f63')


def build(m):
    # East and west wall strips share every rib. The fourth bay spans
    # the entrance only above the fifth residential floor.
    for i,((x,y),(u,v)) in enumerate(zip(ARC,ARC[1:])):
        ring=[(x-10,y),(x+10,y),(u+10,v),(u-10,v)]
        base=5 if i==3 else 0
        m.prism(ring,base*3.65,40.15,IVORY,cap=SAND,bottom=bool(base))
        for f in (m.wall(ring[1],ring[2]),m.wall(ring[3],ring[0])):
            bays=round(f.length/4.45)
            step=f.length/bays
            for k in range(base,11):
                z=k*3.65
                f.panel(f.length/2,z+.25,f.length-.14,3.03,DARK)
                f.panel(f.length/2,z+.34,f.length,.89,SEA,1.41)
                if m.detail:
                    f.box(f.length/2,z,f.length,1.77,.27,IVORY,.74)
                    for j in range(bays):
                        if (7*i+2*k+5*j)%17<4:
                            f.panel((j+.5)*step,z+.6,step-.4,2.48,warm('ffda9d'),.16)
            for j in range(bays):
                f.box(step*j,base*3.65,.34,1.72,(11-base)*3.65,IVORY,.74)
        if i in (2,3,4):
            m.prism([(x-6,y),(x-3,y),(u-3,v),(u-6,v)],40.15,45.1,SEA,cap='618282')
        if i==3:
            m.light(x,y+7,15.4,11,'ffd092')
    m.box(-23,17,0,34,21,6.78,SAND,top=IVORY,bottom=False)
    for side,start,end,y in [(1,19,85,53),(-1,5,64,-56)]:
        for k in range(10):
            length=end-start-k*5.1
            z=k*3.65
            m.box(start+length/2,y,z,length,20,3.65,IVORY,bottom=False)
            for dy in (-10,10):
                f=m.wall((start,y+dy),(start+length,y+dy)) if dy<0 else m.wall((start+length,y+dy),(start,y+dy))
                f.row(max(1,round(length/5)),z+.54,2.71,3.97,SEA)
            f=m.wall((start+length,y-10),(start+length,y+10))
            f.row(4,z+.4,2.83,4.43,SEA)
            if m.detail:
                for j in range(5):
                    f.box(5*j,z+.14,.3,4.99,1.18,SAND,2.5)
            f.panel(10,z+.28,20,.83,SEA,4.97)
        m.light(end,y,3.3,6,'ffd393')
    # Shallow curved infinity basin and individual round plunge pools.
    m.prism([(89,-43),(97,-43),(106,-12),(109,21),(109,42),
             (100,42),(100,20),(97,-11)],0,.73,IVORY,cap=water('178fbb'))
    for x,y,r in [(108,-22,8),(88,21,7),(82,12,4),(79,-24,5),(98,58,7)]:
        m.column(x,y,0,r,.8,IVORY,16,cap=water('29b6cb'))
    for i,(x,y) in enumerate([(28,-32),(39,-25),(46,-35),(57,-31),(70,-18),
                              (79,-7),(73,16),(68,30),(55,35),(45,31),(36,20)]):
        m.tree(x,y,0,6.5+i%5,'palm')
