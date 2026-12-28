"""321 Wythe. The local long axis runs down South 2nd Street."""
from art import glass, metal, clear_glass, room_window

PLACE = dict(name="321 Wythe Avenue", at=[-73.96475357, 40.71379459],
             angle=-19.194086, group="building", view=[-9,-3,30,18.26,61,58],
             detail=95, replace=[[0,0,4,4]])

# City scale with the street rotation undone, including the short NW joint.
PLAN = [(-27.9245,9.5955), (-27.924,-20.216), (21.0549,-20.2433),
        (22.0799,-12.4285), (22.1979,10.0804), (22.0923,27.5145),
        (-1.5837,27.4982), (-1.7175,9.1982), (-25.4077,9.6095)]
IVORY = "f2e9dd"
SLATE = "485561"
INK = metal("222c36")
RIM = metal("a8b3b6")
DECK = "b0a496"
STEP = 3.06
BASE = 13.0
LEDGE = BASE + 11*STEP
HIGH = LEDGE + 4*STEP


def build(m):
    def block(x, y, a, b, z, h, color, top=None):
        m.box((x+a)/2, (y+b)/2, z, a-x, b-y, h, color, top=top)

    def pane(w, s, z, width, height=2.36, depth=.095):
        tint = room_window("537184", *w.pt(s,z))
        if m.detail:
            w.panel(s,z-.09,width+.18,height+.18,INK,depth-.04)
        w.panel(s,z,width,height,tint,depth)
        if m.detail and width>1.85:
            w.panel(s-.16*width,z,.075,height,INK,depth+.04)
            w.panel(s,z+height-.48,width,.075,INK,depth+.04)

    def rail(w, s, z, width, proj):
        w.box(s,z,width,proj+.04,.17,RIM,proj/2)
        w.panel(s,z+.17,width,.89,clear_glass("8498a4"),proj)
        if m.detail:
            w.box(s,z+1.06,width,.08,.075,INK,proj)
            for side in (-1,1):
                x = s+side*width/2
                w.box(x,z+.17,.07,proj,.91,clear_glass("8294a0"),proj/2)
            n = round(width/1.8)
            for j in range(n+1):
                w.panel(s+width*(j/n-.5),z+.16,.06,.92,INK,proj+.04)

    # Low wing, loading opening on South 2nd and glass lobby on Wythe.
    m.prism(PLAN,0,6.55,"606c74",cap=DECK)
    for k,(a,b) in enumerate(zip(PLAN,PLAN[1:]+PLAN[:1])):
        if k==8:
            continue
        w=m.wall(a,b)
        n=max(1, round(w.length/3.25))
        step=w.length/n
        w.box(w.length/2,6.32,w.length,.22,.45,INK)
        for j in range(n):
            s=(j+.5)*step
            if k==5 and j<2:
                w.panel(s,.12,step-.08,4.1,INK)
                if m.detail:
                    for t in range(9):
                        w.panel(s,.4+.42*t,step-.13,.12,SLATE,.09)
            else:
                pane(w,s,.2,step-.52,4.95 if k==0 else 4.25)
                if m.detail:
                    w.box(s-step/2,0,.23,.25,6.3,RIM)
        if k==0:
            w.box(step*3,3.66,step*2.35,2.05,.28,INK,.99)
            w.box(step*3,3.61,step*2.35,2.05,.055,RIM,.99)
            for j in (2,3):
                w.box(step*(j+.5),.12,.12,.13,3.49,INK,.18)
                w.panel(step*(j+.5),3.36,step,.14,INK,.2)

    # Recessed amenity level and open supports below the porcelain wrap.
    block(-25,-17,6.8,8.95,6.55,6.45,SLATE)
    for a,b,n in [((-25,8.95),(-25,-17),8),((-25,-17),(6.8,-17),10),
                  ((6.8,-17),(6.8,8.95),8),((6.8,8.95),(-25,8.95),10)]:
        w=m.wall(a,b)
        for j in range(n):
            for z in (6.95,10.05):
                pane(w,w.length*(j+.5)/n,z,w.length/n-.52,2.26)
    for x,y in [(-26.9,6),(-26.9,-2),(-26.9,-10),(-26.9,-18.8),
                (-19,-18.8),(-11,-18.8),(-3,-18.8),(5,-18.8)]:
        m.box(x,y,6.55,.84,.84,6.45,"a6a9a6")

    block(-27.92,-20.21,6.8,9,BASE,LEDGE-BASE,SLATE,DECK)
    south=m.wall((-27.92,-20.21),(6.8,-20.21))
    west=m.wall((-27.92,9),(-27.92,-20.21))
    # Two-storey dark loggias alternate with paired limestone-coloured
    # lintels. The pale corner changes from two slots to wraparound glazing.
    for w,start,end,corner,sign in [(west,6,22,29.21,-1),(south,9.5,29,0,1)]:
        left,right=(6,29.21) if sign<0 else (0,30)
        w.panel((left+right)/2,BASE,right-left,LEDGE-BASE,IVORY,.055)
        for level in (0,1,2,3,5,6,7,9):
            w.box((start+end)/2,BASE+level*STEP-.34,end-start+.24,1.18,.64,IVORY,.51)
        w.box(start-.42,BASE,.8,.96,LEDGE-BASE,IVORY,.42)
        if sign>0:
            w.box(end+.46,BASE,.92,.96,LEDGE-BASE,IVORY,.42)
        for level in (1,5):
            w.box(start+2.78,BASE+level*STEP,.58,.96,2*STEP,IVORY,.42)
        w.box((left+right)/2,LEDGE-.36,right-left,.38,.72,IVORY)
        for i in range(11):
            z=BASE+i*STEP
            ribbon=i in (1,2,5,6)
            if ribbon:
                width=7.1 if sign<0 else 3.65
                w.panel(corner+sign*width/2,z+.29,width,2.44,INK,.1)
                for j in range(2 if sign<0 else 1):
                    pane(w,corner+sign*(1.9+3*j),z+1.15,1.68,1.37,.16)
                if sign>0:
                    pane(w,8.12,z+.38,1.12,2.21,.16)
            else:
                for j in range(2):
                    s=corner+sign*((1.9,4.65)[j] if sign<0 else (3.3,5.85)[j])
                    pane(w,s,z+.37,1.48 if sign<0 else .94,2.21,.16)
            a=start+(3.1 if ribbon else 0)
            length=end-a
            w.panel((a+end)/2,z+.25,length,2.49,INK,.1)
            if ribbon:
                pane(w,start+1.32,z+.34,1.82,2.3,.17)
            n=round(length/2.56)
            for j in range(n):
                pane(w,a+(j+.5)*length/n,z+.34,length/n-.29,2.26,.18)
            if not ribbon and i:
                if i in (4,8,10):
                    w.panel((a+end)/2,z-.36,length,.69,INK,.11)
                    if sign>0:
                        rail(w,a+3,z,5.95,1.65)
                        rail(w,end-5.7,z,9.5,1.65)
                    else:
                        rail(w,(a+end)/2,z,length-1,1.65)
                else:
                    rail(w,(a+end)/2,z,length-.25,.94)
            elif ribbon:
                w.panel((a+end)/2,z+.31,length,.08,INK,.56)
                w.panel((a+end)/2,z+.38,length,.71,glass("394552"),.55)

    # Three graphite roof steps above the south terrace.
    for x,a,count in [(-27.92,-14,4),(-14,0,3),(0,6.8,2)]:
        block(x,-12.15,a,9,LEDGE,count*STEP,SLATE,DECK)
        m.box((x+a)/2,-12.15,LEDGE+count*STEP-.4,a-x,.34,.68,SLATE)
    for i in range(4):
        z=LEDGE+i*STEP
        w=m.wall((-27.92,-12.15),(6.8,-12.15))
        for s,width in [(1.3,1.3),(4,2.4),(7,1.85),(9.5,1.8),(12,1.8),
                        (15,2.1),(17.7,2),(21,2.5),(24,1.4),(26.5,1.4),
                        (29.4,1.45),(32,1.8)]:
            if i < (4 if s<14 else 3 if s<28 else 2):
                pane(w,s,z+.33,width)
        if i:
            rail(w,9.35,z,7.3,1.33)
    # Continuous outer stacks, including the tall narrow end balconies.
    for a,b,n in [((6.8,-20.21),(6.8,9),10), ((6.8,9),(-27.92,9),12),
                  ((-27.92,9),(-27.92,-20.21),10)]:
        w=m.wall(a,b)
        for j in range(n):
            s=w.length*(j+.5)/n
            if a[0]<0:
                low,high=(0,14) if j<2 else (11,15) if j<7 else (0,0)
            elif a[1]<0:
                low,high=0,11 if j<3 else 13
            else:
                low,high=0,13 if j<2 else 14 if j<7 else 15
            for i in range(low,high):
                pane(w,s,BASE+i*STEP+.33,1.72 if j%3==1 else 2.22)
            if a[1]>0 and a[0]>0 and j==1:
                for i in range(1,13):
                    rail(w,s,BASE+i*STEP,5.4,1.12)
            if a[0]<0 and j==4:
                for i in range(12,15):
                    rail(w,s,BASE+i*STEP,10.7,1.3)
            if a[1]<0 and j==0:
                for i in range(11):
                    rail(w,s,BASE+i*STEP,2.63,.92)
    for i in range(11):
        pane(south,31.48,BASE+i*STEP+.36,1.54)
        pane(south,33.56,BASE+i*STEP+.36,1.65)
    # Parapets follow each step, with a glazed rail above the planted terrace.
    for x,a,count in [(-27.92,-14,4),(-14,0,3),(0,6.8,2)]:
        h=LEDGE+count*STEP
        for y in (-11.99,8.84):
            m.box((x+a)/2,y,h,a-x,.29,.58,SLATE,top=RIM)
        m.box(a-.15,-1.57,h,.28,20.5,.58,SLATE,top=RIM)
    m.box(-27.77,-1.57,HIGH,.28,20.5,.58,SLATE,top=RIM)
    m.box(-12.8,-20,LEDGE,29.9,.12,.86,clear_glass("9baab0"))
    if m.detail:
        for j in range(17):
            m.box(-27.6+j*1.85,-20,LEDGE,.055,.14,.92,INK)
        m.box(-12.8,-20,LEDGE+.9,29.9,.14,.07,INK)
        for j in range(4):
            m.box(-22+j*6,-15.4,LEDGE,2.6,1.25,.51,"d9cbad")
            m.box(-22+j*6,-16,LEDGE+.51,2.6,.17,.44,"eaddc5")
        for j in range(7):
            m.box(-18.25-.59*j,-1,HIGH,.62,1.66,3.3-.43*j,"b3a799")
        for j in range(3):
            m.box(-23,-8+j*4,HIGH,2.7,2.7,.17,"927a65")
            m.box(-23,-8+j*4,HIGH+.17,1.8,.7,.44,"e5daca")
        for j in range(4):
            m.box(3,-8+4*j,LEDGE+STEP*2,1.5,2.1,.85,RIM)
            m.column(3,-8+4*j,LEDGE+STEP*2+.85,.56,.1,INK,8)
        for j in range(3):
            m.box(5,13.3+2*j,9.55,4.2,1.4,.42,RIM)
            m.box(5,13.3+2*j,9.97,3.8,1.1,.07,INK)
    # Shared roof garden, planters, stair and screened condenser bank.
    block(-13,-7,-3,2,HIGH-STEP,4.87,"c3aa91")
    block(-18,-4,-10,2,HIGH+1.81,64.62-HIGH-1.81,"d8c3a9")
    block(-18,-4,-13,2,HIGH,1.81,"c3aa91")
    for j in range(6):
        x=-12+j*1.51
        m.box(x,-5,HIGH+1.81,1.33,2,1.18,RIM)
        if m.detail:
            m.box(x,-6.04,HIGH+1.96,1.07,.12,.82,INK)
            m.column(x,-5,HIGH+2.99,.47,.07,INK,8)
    for j in range(5):
        m.box(19,23-3.5*j,6.55,3.6,3,.5,"76675b",top="788365")
    block(2,12,8,19,6.55,3,SLATE)
    block(9,5,14,9,6.55,1.6,RIM)
    for j in range(4):
        m.box(-23+j*7,-18.7,LEDGE,6,1.25,.58,"897667",top="70815b")
    if m.detail:
        for j in range(3):
            m.box(18,-15+j*6,6.55,3.5,4,.25,"986e52")
            m.box(18,-15+j*6,9,3.5,4,.17,IVORY)
            for x in (16.38,19.62):
                for y in (-16.85,-13.15):
                    m.box(x,y+j*6,6.8,.12,.12,2.2,INK)
