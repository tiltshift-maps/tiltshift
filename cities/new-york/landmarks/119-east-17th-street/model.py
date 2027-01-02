from art import ashlar, brick, clear_glass, glass, metal, room_window

PLACE = dict(name="119 East 17th Street", group="building",
             at=[-73.98774056, 40.73625239], angle=-28.963,
             view=[0, -7, 10.8, 20.07, 57, 17], frame=340,
             replace=[[0, 0, 1.5, 1.5]])

F, P, B, R = -11.889, -7.31, 6.80, 11.889
W, E, L = -3.738, 3.738, -3.165
stone = ashlar("c7ab86")
cream = "ead8b6"
sash = metal("c8c7ae")
bronze = metal("674733")
iron = metal("464443")
clay = brick("994e42")
party = "bcae9b"


def build(m):
    # Street wall is an open grid in front of a dark reveal plane.
    ring = [(W,F+.25),(E,F+.25),(E,P),(L,P),(L,-10.64),(W,-10.64)]
    m.prism(ring,-.28,18.46,party,"cbb69e")
    m.wall(ring[0],ring[1]).panel(3.738,0,7.476,18.46,"453930",.01)
    front = m.wall((W,F),(E,F))
    width = front.length
    centers = [width/2+i*2.11 for i in (-1,0,1)]

    def strip(z,h,color):
        front.box(width/2,z,width,.28,h,color,-.14)

    def openings(z,h,w,base=False):
        assert w > .42 and h > 1
        edge = 0
        for x in centers+[width+w/2]:
            stop = x-w/2
            assert stop > edge
            front.box((edge+stop)/2,z,stop-edge,.275,h,stone if base else clay,-.1375)
            if base and m.detail:
                for i in range(1,5):
                    front.panel((edge+stop)/2,z+i*.63,stop-edge,.035,"80654e",.016)
            edge = x+w/2
        for i,x in enumerate(centers):
            door = base and i==1
            frame = bronze if base else sash
            inset = -.178 if door else -.099
            pane = room_window("344545" if base else ["52676c","46595e","596968"][i],
                               *front.pt(x,z))
            front.panel(x,z,w,h,frame,inset)
            front.panel(x,z+.095,w-.16,h-.19,pane,inset+.02)
            if not base or door:
                front.panel(x,z+.09,.077,h-.18,frame,inset+.045)
            if base:
                front.box(x,z,w,.31,.095,bronze,-.08)
                if m.detail:
                    for j in (-1,1):
                        front.box(x+j*(w/2-.046),z,.09,.09,h,bronze,inset+.036)
                        if door:
                            front.box(x+j*.105,.88,.035,.14,.54,metal("c19859"),-.085)
                continue
            front.box(x,z-.09,w+.17,.32,.09,cream,-.025)
            front.box(x,z+h,w+.13,.305,.095,stone,-.03)
            if m.detail:
                for j in (-1,1):
                    front.box(x+j*(w/2-.032),z,.064,.092,h,sash,-.077)
                front.box(x,z+h-.09,w,.095,.09,sash,-.073)
                front.box(x,z+h-.03,w,.19,.03,"705041",.006)
            if z>5:
                front.panel(x,z,w-.025,.91,clear_glass("bddbdc"),.056)
                front.box(x,z+.895,w+.02,.045,.035,sash,.056)
                for j in (-1,1):
                    front.box(x+j*(w/2-.025),z,.035,.086,.9,sash,.04)

    strip(-.28,.33,stone)
    openings(.05,3.12,1.49,True)
    strip(3.17,1.01,stone)
    for z,d,h,c in [(3.17,.4,.09,cream),(3.94,.36,.11,"a88868"),
                    (4.05,.53,.13,cream)]:
        front.box(width/2,z,width,d,h,c,-.002)
    last = 4.18
    for z,h in [(4.29,3.04),(8.19,2.88),(11.96,2.51),(15.21,2.43)]:
        strip(last,z-last,clay)
        openings(z,h,1.345)
        last = z+h
    strip(last,18.12-last,clay)
    strip(18.12,.34,stone)
    for z,d,h,c in [(18.12,.38,.08,cream),(18.40,.55,.12,stone),
                    (18.52,.72,.105,cream),(18.625,.42,.275,stone)]:
        front.box(width/2,z,width,d,h,c,0)
    for x in (.58,2.683,4.793,6.896):
        front.box(x,4.97,.16,.16,.42,iron,.05)
        tip = front.pt(x,7.62,1.48)
        m.beam(front.pt(x,5.12,.08),tip,.038,iron,6)
        if m.detail:
            m.column(*tip,.064,.095,metal("cb9c46"),8)

    # Keep a shoulder between the two eastern neighbors.
    mid = [(L,P),(E,P),(E,-3.97),(4.31,-3.97),(4.288,3.176),(4.277,B),(L,B)]
    back = [(L,B),(4.277,B),(4.272,8.882),(4.288,11.17),
            (E,11.17),(E,R),(L,R)]
    m.prism(mid,-.28,21.38,party,"b58162")
    m.prism(back,-.28,8.8,brick("986458"),"847f76")

    def lights(wall,z,n,h):
        step = wall.length/n
        w = step*.68
        assert w>.36 and h>.3
        for i in range(n):
            x = (i+.5)*step
            wall.panel(x,z,w,h,iron)
            wall.panel(x,z+.09,w-.16,h-.18,room_window("465e69",*wall.pt(x,z)),.065)
            if m.detail:
                wall.panel(x,z,.055,h,sash,.092)
                wall.box(x,z-.09,w+.1,.23,.09,stone,.06)

    lights(m.wall(mid[0],mid[1]),18.56,3,2.48)
    rear = m.wall(mid[-2],mid[-1])
    for z in (9.39,12.64,15.66,18.63):
        lights(rear,z,3,2.17)
    for z in (.78,4.92):
        lights(m.wall(back[-2],back[-1]),z,3,2.84)
    # Returns facing the front terrace and garden.
    for x in (L+.1,E-.1):
        m.box(x,(F+P)/2,18.43,.17,P-F-.08,.52,stone)
    for x in (L+.12,4.14):
        m.box(x,(R+B)/2-.4,8.76,.18,R-B-.8,.29,iron)
    for x in (-2.45,2.99):
        m.box(x,-9.53,18.45,.85,2.37,.38,"9b7056")
        m.box(x,-9.53,18.83,.73,2.26,.34,"657047")
    m.box(.29,-10.14,18.46,1.62,.73,.38,"ede2c9")
    m.box(.29,-10.44,18.84,1.62,.15,.35,"c2ae92")

    # Upper deck, skylight curb, screened plant and condenser bank.
    for a,b in zip(mid,mid[1:]+mid[:1]):
        wall=m.wall(a,b)
        wall.box(wall.length/2,21.35,wall.length,.115,.42,"ede1ce",-.07)
    m.box(-1.92,-5.54,21.37,1.91,2.55,.74,iron)
    m.box(.28,-4.83,21.37,1.74,1.93,.32,cream)
    m.box(.28,-4.83,21.69,1.48,1.68,.08,glass("344954"))
    m.box(3.08,1.18,21.37,1.52,2.68,.37,metal("818482"))
    m.box(-2.04,1.9,21.37,1.63,2.45,.48,metal("a6a49c"))
    for i in range(6):
        x=-2.35+1.11*i
        m.box(x,5.73,21.37,.86,1.03,.69,metal("c9c6b8"))
        m.column(x,5.73,22.06,.34,.12 if m.detail else .14,iron,12 if m.detail else 8)
        if m.detail:
            m.column(x,5.73,22.18,.105,.02,"a9a89d",8)
    if m.detail:
        for i in range(9):
            m.box(-1.92,-6.64+i*.275,22.11,1.84,.065,.045,metal("979a98"))
        for i in range(4):
            m.box(3.08,.26+i*.58,21.74,1.37,.095,.04,"c5c8c5")
        for x in (.03,.53):
            m.box(x,-4.83,21.77,.037,1.68,.03,iron)
