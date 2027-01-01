"""The former Bliss works, in axes parallel to Plymouth and Adams."""
from art import brick, glass, metal, room_window

PLACE = dict(name="135 Plymouth Street", at=[-73.98799565, 40.70414415],
             angle=-2.514, group="building", replace=[[0, 0, 4, 4]],
             view=[-3, -5, 13, 18.95, 57, -12])

RED = brick("974f3f")
BROWN = brick("84483f")
STONE = "c9af8c"
PALE = "cdc4b1"
IRON = metal("33383c")
ROOF = "dad6ca"
X, Y = 31.37, 30.35


def build(m):
    # Register common roof edges once. The low interior ranges fill the block.
    def mass(points, h, paint, roof=ROOF, base=0):
        m.prism(points, base, h, paint, cap=roof)

    mass([(-X,-Y),(16.2,-Y),(16.2,-14.55),(11.23,-14.55),
          (11.23,-11.16),(3.5,-11.16),(3.5,-14.65),(-15.13,-14.65),
          (-15.13,-11.16),(-X,-11.16)], 26.9, RED)
    mass([(-X,-11.16),(-15.13,-11.16),(-15.13,14.4),(-.3,14.4),
          (-.3,Y),(-X,Y)], 23.4, BROWN)
    mass([(16.2,-Y),(X,-Y),(X,Y),(-.3,Y),(-.3,17),(16.2,17)], 16.6, PALE)
    mass([(-15.13,-14.65),(3.5,-14.65),(3.5,-11.16),(11.23,-11.16),
          (11.23,-14.55),(16.2,-14.55),(16.2,17),(-.3,17),
          (-.3,14.4),(-15.13,14.4)], 6.2, BROWN, "77716a")
    mass([(-15.13,-14.65),(3.5,-14.65),(3.5,-9.42),(9.88,-9.42),
          (9.88,6.7),(16.2,6.7),(16.2,17),(-.3,17),(-.3,14.4),
          (-15.13,14.4)], 12.1, BROWN, "aaa398", 6.2)
    mass([(-4.25,-9.42),(9.88,-9.42),(9.88,6.7),(-.58,6.7),
          (-.58,.32),(-4.25,.32)], 17.5, RED, base=12.1)

    def hut(x,y,w,d,z,h,color=PALE,cap=ROOF):
        m.box(x,y,z,w,d,h,color,top=cap,bottom=False)

    hut(-25.17,-13.06,4.3,3.8,26.9,5.7,BROWN)
    hut(14.74,13.5,2.88,6.95,12.1,7.4,BROWN)
    hut(-9.5,.75,4.3,21.2,12.1,2,"928575","ad9a89")
    hut(-11,-22,4.5,4,26.9,2.25)
    hut(-5,-22,18,1.7,26.9,.75,"a29987")
    hut(-13.2,21,2.8,3,23.4,2.5,BROWN)
    hut(6.6,14.2,12,4,12.1,.42,"575d50","657565")
    if m.detail:
        for x,y,z in [(-17.5,2,23.4),(-17.5,11,23.4),(18.8,-7,16.6),
                      (18.8,5,16.6),(-16,-17,26.9),(2,-6,17.5),(18,24,16.6)]:
            hut(x,y,4.3,3.8,z,.22,IRON,"928e81")
            for dx in (-1.15,0,1.15):
                hut(x+dx,y,1,2.2,z+.22,1.15,metal("aaa9a0"))
                for dy in (-.55,.55):
                    m.column(x+dx,y+dy,z+1.37,.38,.12,IRON,8)
        for x,y,z in [(-23,16,23.4),(-23,6,23.4),(-23,-4,23.4),
                      (23,12,16.6),(23,-15,16.6),(-28,-22,26.9)]:
            hut(x,y,1.7,4,z,.38,"bcb5a6","899599")
            for dy in (-1.8,0,1.8):
                hut(x,y+dy,1.8,.18,z+.38,.13,PALE)

        hut(-25.17,-13.06,4.52,4.02,32.32,.24,STONE)
        for x,y,w,d,z in [(-5.8,-14.85,18.6,.27,26.9),
                          (-15.3,1.6,.27,25.5,23.4),
                          (16.4,1.2,.27,31.5,16.6),
                          (7.9,17.2,16.2,.27,16.6)]:
            hut(x,y,w,d,z,.46,BROWN,STONE)
        for i in range(5):
            hut(-25.17,-15,28.6+i*.24,2.24,.1,.14,IRON)
        for x in (-11.6,-7.4):
            hut(x,.75,.19,21.2,14.1,.13,STONE)
        for i in range(7):
            hut(-9.5,-9+i*3.2,4.25,.095,14.1,.1,STONE)

    def sash(w,s,z,b,h,arch=False,trim=STONE):
        pane = room_window("455764", *w.pt(s,z))
        if m.detail:
            if arch:
                w.arch(s,z-.09,b+.23,h+.21,"432f2b",.075,7)
            else:
                w.panel(s,z-.09,b+.23,h+.21,"432f2b",.075)
            w.panel(s,z-.12,b+.28,.13,trim,.16)
            w.panel(s,z+h*.49,b,.095,IRON,.17)
            if z < 18:
                w.panel(s,z,.065,h,IRON,.17)
        if arch:
            w.arch(s,z,b,h,pane,.12,7 if m.detail else 3)
        else:
            w.panel(s,z,b,h,pane,.12)

    def shutter(w,s,b):
        w.panel(s,.06,b,4.18,IRON,.09)
        w.panel(s,.11,b-.25,3.93,metal("735951"),.14)
        if m.detail:
            w.box(s,4.1,b+.2,.44,.32,metal("9a9489"),.18)
            for j in range(11):
                w.panel(s,.36+j*.32,b-.28,.05,"544645",.19)

    def portal(w,s):
        for i,c in enumerate((BROWN,"65372d",RED,"412c26",glass("303e46"))):
            w.arch(s,.02,6.04-i*.42,8.32-i*.23,c,.1+i*.055,14 if m.detail else 6)
        w.panel(s,4.5,4.45,.98,IRON,.39)
        if m.detail:
            for dx in (-1.12,0,1.12):
                w.panel(s+dx,0,.105,6.9 if not dx else 6.45,IRON,.43)
            for z in (2.85,3.7,5.92):
                w.panel(s,z,4.34,.13,IRON,.43)
            w.box(s,3.1,4.45,1.08,.17,IRON,.6)

    def loft(a,b,n,high,side):
        w=m.wall(a,b)
        L=w.length
        step=(L-1.3)/n
        roof=26.9 if high else 23.4
        w.panel(L/2,0,L,4.85,brick("974636"),.03)
        if side in ("west","north"):
            size=18 if side=="west" else 9
            w.panel(size/2,0,size,4.75,brick("bc4935"),.06)
        for z,h,c in [(4.8,.28,BROWN),(8.45,.17,STONE),(15.94,.22,BROWN),
                      (18.74,.15,STONE),(roof-2,.45,STONE),(roof-.6,.27,BROWN)]:
            w.panel(L/2,z,L,h,c,.065)
        w.box(L/2,roof-.08,L,.38,.44,STONE,-.15)
        if side in ("south","west"):
            w.box(L/2,roof+.36,L*.47,.34,.75,RED,-.16)
            for s in (.42,L*.265,L*.735,L-.42):
                w.box(s,roof+.36,.78,.4,.98,STONE,-.14)
        for i in range(n):
            s=.65+(i+.5)*step
            wide=side=="south" and i==5
            width=step*(.67 if wide else .54)
            if m.detail:
                w.box(s-step*.42,8.65,.28,.16,8.25,BROWN,.055)
                if high:
                    w.panel(s,21.55,width+.28,.42,STONE,.08)
            for j,z in enumerate((5.46,9.05,12.51,15.98,19.28,22.56)[:6 if high else 5]):
                if j==0 and side=="south" and 6<=i<=10:
                    continue
                sash(w,s,z,width,2.64 if j==3 else 2.19,j==3,BROWN if j==0 else STONE)
            if side=="south":
                if i in (1,3):
                    shutter(w,s,step*1.95)
                elif i in (5,16,17,18):
                    sash(w,s,.12 if wide or i==18 else 1.05,width,3.28)
            elif side=="return" and i>=3:
                if i==3:
                    shutter(w,s,3.2)
            elif side=="west" and i in (7,8):
                if i==7:
                    sash(w,s+step*.5,.12,step*1.86,4.12)
            else:
                sash(w,s,.85,width,3.37)
        if side=="south":
            for idx in (7.25,9.75):
                portal(w,.65+idx*step)

    loft((-X,-Y),(16.2,-Y),19,True,"south")
    loft((-X,-11.16),(-X,-Y),6,True,"return")
    loft((-X,Y),(-X,-11.16),18,False,"west")
    loft((-.3,Y),(-X,Y),12,False,"north")

    def mill(a,b,n):
        w=m.wall(a,b)
        L=w.length
        step=(L-1)/n
        w.box(L/2,16.38,L,.45,.47,"b7ab96",-.12)
        w.panel(L/2,15.93,L,.28,"968976",.06)
        for i in range(n):
            s=.5+(i+.5)*step
            if i%8==1:
                shutter(w,s+step/2,step*1.84)
            elif i%8!=2 and i%5:
                sash(w,s,.66,step*.53,3.2,trim="978977")
            for j,z in enumerate((5.15,9.01,12.87)):
                if (i in (0,3,8,9,17,26) and j!=1):
                    w.panel(s,z,step*.49,2.24,"b8b09f",.085)
                else:
                    sash(w,s,z,step*.49,2.24,trim="978977")
        if m.detail and n==28:
            for s in (12,45):
                for z in (5,8.86,12.72):
                    w.box(s,z-.2,4.6,1.1,.14,IRON,.61)
                    w.panel(s,z+.74,4.6,.09,IRON,1.16)
                    for j in range(11):
                        w.panel(s+j*.44-2.2,z-.06,.06,.81,IRON,1.16)
                    m.beam(w.pt(s-1.9,z-.1,1),w.pt(s+1.9,z+3.76,1),.11,IRON,4)
    mill((16.2,-Y),(X,-Y),6)
    mill((X,-Y),(X,Y),28)
    mill((X,Y),(-.3,Y),12)
    for a,b,z,n in [((16.2,-Y),(16.2,-14.55),19.28,6),
                    ((-15.13,-11.16),(-15.13,14.4),15.98,10),
                    ((3.5,-14.65),(-15.13,-14.65),19.28,7),
                    ((-15.13,14.4),(-.3,14.4),15.98,5),
                    ((11.23,-11.16),(3.5,-11.16),19.28,3)]:
        w=m.wall(a,b)
        for i in range(n):
            for level in (z,z+3.28):
                sash(w,(i+.5)*w.length/n,level,1.23,2.15)
