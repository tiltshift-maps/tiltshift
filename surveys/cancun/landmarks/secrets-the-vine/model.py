"""Secrets The Vine · offset fins, cantilevered suites and a double-height crown."""
from art import water, rectangle, glass, metal, warm

PLACE = dict(name='Secrets The Vine Cancún',at=[-86.769642759,21.090613837],
             angle=-23, group='building', view=[-2,-7,34,18.0,56,132], detail=155,
             replace=[[-1,-5,110,35],[-40,-37,26,42],[-24,-54,53,8],
                      [-7,26,36,46]])
ICE='e9f1ef'
TRIM='c8d6d7'
SEA=glass('42768a')
SLATE=metal('384656')
SMOKE=glass('264555')
TEAL='75b4ba'


def build(m):
    # Reception, conference rooms, south return and the pool gallery.
    for x,y,w,d,h in [(-1,-4,108,34,12),(-40,-37,25,42,19),
                       (-23,-54,52,8,15),(-7,28,36,33,9)]:
        m.box(x,y,0,w,d,h,TRIM,top='a4b7b8',bottom=False)
        for f in m.walls(rectangle(x,y,w,d)):
            f.panel(f.length/2,1.4,f.length-1.4,h-2.7,SEA)
            if m.detail:
                for i in range(2,int(f.length),4):
                    f.panel(i,1.4,.26,h-2.7,ICE,.1)
    m.box(-18,-48,5.7,21,4,.45,'a27856')
    for x in range(-27,-7,4):
        m.column(x,-46.3,0,.21,5.77,'936944',8)
    m.box(-54,-1,5,19,15,1.1,SLATE)
    for y in (-7,5):
        m.column(-61,y,0,.53,5,ICE,8)
        m.light(-60,y,4.62,7.4,'ffd696',True)
    # Glazed volumes with different eave levels. The marine end is split
    # by a solid vertical spine that continues into the upper frame.
    for side,x,y,w,d,levels in [(-1,0,-7,98,13,17),(1,1.5,6.5,104,14,18)]:
        z=12+3.68*levels
        m.box(x,y,12,w,d,z-12,SEA,top=SLATE,bottom=False)
        for j,f in enumerate(m.walls(rectangle(x,y,w,d))):
            if (side<0 and j==2) or (side>0 and j==0):
                continue
            n=22 if j%2==0 else 3
            if m.detail:
                for i in range(1,n):
                    f.panel(i*f.length/n,12,.31,z-12,TRIM)
            for k in range(0,levels,1 if m.detail else 2):
                h=12+3.68*k
                f.box(f.length/2,h,f.length+1.5,2,.33,ICE,.85)
                f.panel(f.length/2,h+.33,f.length+1.4,.93,TEAL,1.79)
                if m.detail or j==1:
                    f.panel(f.length/2,h+1.27,f.length+1.48,.1,TRIM,1.82)
                    for i in range((j+2*k)%7,n,7):
                        f.panel((i+.5)*f.length/n,h+.4,f.length/n-.75,2.56,
                                warm('ffd8a3'),.09)
        m.box(x,y,z,w+3,d+2.8,.57,ICE)
        m.box(x-2,y,z+.57,w-5,d-2.3,6.8,SMOKE,bottom=False)
        m.box(x-1,y,z+7.37,w+1,d+.87,.77,ICE)
        for u in (x-w/2+1,x+w/2-4):
            m.box(u,y,z,.97,d+.85,7.55,ICE)
    m.box(50,-.36,0,8.5,1.34,86.71,ICE)
    m.box(-48,-.5,12,4.34,4,70.1,TRIM)
    if m.detail:
        for x in range(-40,36,6):
            m.box(x,6,86.38,3.5,4,1.3,TRIM,top=SLATE,bottom=False)
    # The pools are stepped down toward the ocean, separated by a pale
    # coping. The shaded pergola marks the opposite end of the court.
    for x,y,w,d,h in [(-9,-35,13,22,.67),(19,-35,29,13,.52),
                        (59,-37,15,14,.41),(71,-8,8,28,.46)]:
        m.box(x,y,0,w,d,h,ICE,top=water('2da9bd'),bottom=False)
        for f in m.walls(rectangle(x,y,w,d)):
            f.box(f.length/2,h-.13,f.length+.35,.65,.26,ICE)
    for x in (5,18,31,44,57,70):
        for s in (-1,1):
            y=-35+s*14
            if s==-1:
                m.tree(x,y,0,6.7+x%4,'palm')
            if m.detail:
                m.box(x,y,.12,4.4,1.48,.38,TRIM)
                m.box(x,y,.5,4.4,1.48,.13,ICE)
        m.light(x,-48,1,5.2,'ffd399',True)
    for x,y,w,d in [(-40,-37,25,42),(-23,-54,52,8),(-7,28,36,33)]:
        top=19 if x==-40 else 15 if x==-23 else 9
        for f in m.walls(rectangle(x,y,w,d)):
            f.box(f.length/2,top,f.length,.42,.67,ICE)
            f.box(f.length/2,top-1.6,f.length+1.83,1.94,.35,ICE,.74)
    # Ocean-side crown has a deep two-storey glazed recess and a
    # lighter, projecting frame at the two different roof levels.
    for x,y,h in [(49,-7,75.13),(53.5,6.5,78.81)]:
        m.box(x,y,h+6.48,6,15,.67,ICE)
        for dy in (-6,6):
            m.box(x+1.12,y+dy,h,.58,.68,6.51,ICE)
        if m.detail:
            for dy in range(-5,6,2):
                m.box(x-4.38,y+dy,h,.42,.19,6.46,TRIM)
