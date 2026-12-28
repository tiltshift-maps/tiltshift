"""Two concrete loft wings and their shared garden deck."""
from art import glass, metal, room_window, warm, leaf

PLACE = dict(name="205 Water Street", group="building",
             at=[-73.98582624, 40.70342464], angle=-2.7,
             view=[-4, 14, 15, 18.96, 48, -150], frame=420,
             replace=[[0, 0, 3, 3]],
             buildingCut=[[(-19.35,-3.91),(-19.10,-3.91),
                           (-19.10,27.5),(-19.35,27.5)]])

cast = "beb6aa"
rim = "d6cfc2"
iron = "262c30"
rust = metal("af5027")
oxide = "743d29"
roof = "c9c7bd"


def build(m):
    # Block axes, with the two street lines fixed by the photogrammetric ring.
    W, L, E = -19.35, -11.32, 16.1
    S, N = -32.175, 28.36

    def block(a,b,c,d,z,h,color=cast,top=roof):
        m.box((a+c)/2,(b+d)/2,z,c-a,d-b,h-z,color,top=top,bottom=False)

    def pane(w,s,z,width,height,grid=True,accent=False):
        color = ("50636a","667980","485a61","768688")[round(s*7+z*3)%4]
        light = room_window(color,*w.pt(s,z))
        if accent:
            w.panel(s,z-.26,width+.34,height+.6,rust,.045)
            width *= .74
        w.panel(s,z,width,height,iron,.08)
        w.panel(s,z+.1,width-.21,height-.22,light,.125)
        if m.detail:
            for j in range(1,6 if grid else 3):
                w.panel(s+width*(j/(6 if grid else 3)-.5),z,.065 if j%2==0 else .038,
                        height,iron,.17)
            for j in ((.18,.38,.58,.78) if grid else (.2,)):
                w.panel(s,z+j*height,width,.075 if j==.18 else .04,iron,.175)
            if grid:
                w.box(s,z+height-.07,width,.25,.12,"514f4b",.11)
                w.box(s,z-.07,width+.06,.24,.09,rim,.11)

    def seam(w,z):
        if m.detail:
            w.panel(w.length/2,z,w.length,.043,"7e786f",.032)

    def loft(w,n,levels):
        for z in levels:
            for i in range(n):
                pane(w,(i+.5)*w.length/n,z,min(2.58,w.length/n*.72),2.6,False)

    # A low connecting plinth fills the notch between the two apartment bars.
    m.prism([(L,S),(E,S),(E,N),(W,N),(W,-3.91),(-11.31,-3.91)],
            0,5.9,cast,cap="847c70")
    # Water Street. The three western bays continue up through the setback.
    m.prism([(L,S),(E,S),(E,-12.47),(-3.8,-12.47),(-3.8,-12.9),(L,-12.9)],
            5.9,19.1,cast,cap="ac9781")
    m.prism([(L,S),(-.4,S),(-.4,-27.4),(E,-27.4),(E,-12.47),
             (-3.8,-12.47),(-3.8,-12.9),(L,-12.9)],19.1,25.9,cast,cap=roof)
    m.prism([(-8.73,-21.15),(-3.8,-21.15),(-3.8,-12.9),
             (-6.74,-12.9),(-6.74,-15.45),(-8.73,-15.45)],25.9,28.6,cast,cap=rim)
    water=m.wall((L,S),(E,S))
    step=(E-L)/8
    for i in range(8):
        s=(i+.5)*step
        for f in range(2 if i==0 else 1,7 if i<3 else 5):
            pane(water,s, .52+3.56*f,2.29,2.83)
        width=3.1 if not i else 2.28
        height=6.96 if not i else 3.18
        water.panel(s,.04,width,height,oxide if i==2 else "302522",.05)
        if i!=2 and m.detail:
            for j in range(16):
                water.panel(s+width*((j+.5)/16-.5),3.2 if not i else .08,
                            .058,height-3.2 if not i else 3.08,"976049",.13)
    for i in range(1,8):
        seam(m.wall((L,S),(E if i<6 else -.4,S)),3.56*i)
    water.panel(1.57,.09,2.24,2.98,warm("91785a"),.16)
    water.panel(1.57,.1,.09,2.95,iron,.2)
    water.box(1.49,3.09,2.85,1.72,.21,rust,.8)
    water.box(.27,0,.32,.43,3.1,oxide,.2)
    loft(m.wall((-.4,-27.4),(E,-27.4)),5,[19.23,22.35])
    loft(m.wall((E,-12.47),(-3.8,-12.47)),6,[7.64,11.2,14.76,18.32,21.88])
    loft(m.wall((-3.8,-12.9),(L,-12.9)),2,[7.64,11.2,14.76,18.32,21.88])
    loft(m.wall((L,-13),(L,S)),5,[11.2,14.76,18.32,21.88])

    # Plymouth garage and stepped loft front. The western return wraps the core.
    block(W,9.43,E,N,5.9,18.6)
    block(W,-3.91,-13.48,9.43,5.9,27.3)
    block(W,-.16,-13.48,9.43,27.3,30.7)
    block(W,9.43,E,24.17,18.6,24.2)
    block(-.55,24.17,E,N,18.6,24.2)
    block(W,24.17,-16.56,N,18.6,30.4)
    block(-16.56,24.17,-7.05,N,18.6,21,"aba194","aa9078")
    block(W,18.68,-13.48,24.17,24.2,30.4)
    block(W,9.43,-11.68,18.68,24.2,34)
    block(-16.56,18.68,-13.48,24.17,30.4,30.65,"99948a")
    ply=m.wall((E,N),(W,N))
    # Four full-height bays, two intermediate, three beneath the truss.
    centers=[2.38,6.42,10.46,14.5,18.5,22.15,25.8,29.4,33.0]
    for i,s in enumerate(centers):
        if i>=3:
            ply.panel(s,0,2.65,5.83,"573628",.055)
            if m.detail:
                for j in range(12):
                    ply.panel(s-1.21+.22*j,0,.04,5.81,"392a26",.11)
        for f in range(1 if i<3 else 2,8 if i<4 else 6 if i<6 else 7):
            pane(ply,s,.04+(f-1)*3.03+2.85,2.62,2.39,True,i in (1,2) and f in (4,5))
    ply.panel(6.42,0,7.13,2.55,"211f20",.07)
    ply.panel(1.6,0,2.78,2.58,rust,.07)
    for f in range(8):
        seam(m.wall((E,N),(W if f<6 else -7.05 if f==6 else -.55,N)),2.67+3.03*f)
    loft(m.wall((E,9.43),(E,N)),5,[9,12,15,18,21])
    loft(m.wall((-13.48,9.43),(E,9.43)),8,[6,9,12,15,18,21])
    loft(m.wall((-13.48,-.16),(-13.48,9.43)),3,[9,12,15,18,21,24,27])
    loft(m.wall((-.55,24.17),(-7.05,24.17)),2,[21])

    # Weathering steel duplex. Leave the outermost span open to the sky behind it.
    block(-13.48,18.68,-7.05,24.17,24.2,30.38,oxide,rim)
    block(-14.1,24.17,-9.55,27.64,24.2,30.38,oxide,rim)
    loft(m.wall((-7.05,24.17),(-13.48,24.17)),2,[21.1])
    for z in (24.45,27.6):
        loft(m.wall((-9.55,27.64),(-14.1,27.64)),2,[z])
        loft(m.wall((-9.55,24.17),(-9.55,27.64)),2,[z])
        loft(m.wall((-7.05,18.68),(-7.05,24.17)),2,[z])
        loft(m.wall((-7.05,24.17),(-9.55,24.17)),1,[z])
    for z,h in [(23.87,.58),(27,.59),(30.16,1.25)]:
        m.box(-11.8,26.25,z,9.57,4.16,h,rust,top="b59982")
    for x in (-16.44,-14.12,-11.8,-9.48,-7.16):
        m.box(x,28.32,23.87,.2,.23,7.54,oxide)
    for y in (24.22,26.27):
        m.box(-7.16,y,23.87,.2,.2,7.54,oxide)
    for z in (24.41,27.55):
        for x in (-16.44,-14.12):
            m.beam((x,28.44,z),(x+2.32,28.44,z+2.68),.14,rust,4)
        m.beam((-16.48,24.24,z),(-16.48,28.3,z+2.68),.15,rust,4)
    loft(m.wall((-13.48,18.68),(-7.05,18.68)),3,[24.45,27.6])
    # Terraces, parapet strips, rooftop plant and garden beds.
    for x,y,w,d,z in [(-5.9,-17.5,4.1,6,28.6),(-15.4,14,6.8,8,34),
                       (8,19,15,17,24.2),(2,-20,26,14,25.9)]:
        for side in (-1,1):
            m.box(x+side*w/2,y,z-.05,.16,d,.23,rim)
            m.box(x,y+side*d/2,z-.05,w,.16,.23,rim)
    for x,y,z,w,d in [(3,-15,25.9,5,3),(-6,-17,28.6,2,3),
                       (8,19,24.2,3.5,4),(-15.6,14,34,2.35,6.6),(-16,5,30.7,3,2)]:
        m.box(x,y,z,w,d,.64,"827f76",top="abaeaa")
        if m.detail:
            for i in range(2):
                m.column(x,y+(i-.5)*d*.47,z+.64,min(w,d)*.2,.12,"50585a",10)
    for x,y,z,d in [(5,-30,19.1,3),(10,-30,19.1,3),(-5,17,24.2,10),
                    (11,-20,25.9,11),(-8,-2,5.9,17),(13,-2,5.9,17)]:
        m.box(x,y,z,.64,d,.62,oxide,top=leaf("607442"))
    if m.detail:
        # Dividers between the private roof gardens and service screens.
        for x in (3,8):
            m.box(x,-21.5,25.9,.16,9,1.25,oxide)
        for x in (-9,-4):
            m.box(x,17.1,24.2,.14,11,1.12,"766354")
        for a,b,z in [(8,19,24.2),(-15.6,14,34),(-6,-17,28.6)]:
            for sign in (-1,1):
                m.box(a+sign*1.97,b,z,.12,4.4,.73,"56585a")
        for i in range(3):
            for j in range(2):
                m.box(3+i*1.52,25+j*1.1,24.2,1.32,.93,.22,"505861")
        for x,y,z,w in [(7.8,-32,19.1,16),(-3.88,28.12,18.6,6.1),(-6,23.9,24.2,10)]:
            m.box(x,y,z+1,w,.09,.09,iron)
            for j in range(9):
                m.box(x+w*(j/8-.5),y,z,.07,.07,1,iron)
        for j in range(4):
            m.box(1,-9+5*j,5.91,12,3.8,.08,"ab9278")
