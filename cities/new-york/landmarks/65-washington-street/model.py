"""The three connected Ketcham & McDougall mills at York and Washington."""
from art import brick, glass, metal, room_window

PLACE = dict(name="81 Washington Street – Ketcham & McDougall Factories",
             at=[-73.98936121, 40.70189556], angle=-2.61, group="building",
             view=[-2, -3, 12, 19.30, 49, 27], detail=52, replace=[[0, 0, 2, 2]])

red, russet = brick("a85d48"), brick("96513e")
hood, stone, iron = "743d32", "bcab91", metal("343435")
roof = "bbb9af"
W, E, S, N = -15.56, 16.395, -21.99, 22.945
A, B = 4.90, 9.895


def build(m):
    # Raised basement and both courts share a continuous low podium.
    north = [(16.403, 22.947), (7.895, 22.934), (7.880, 21.871),
             (3.942, 21.816), (-4.75, 21.845), (-4.75, N), (W, N)]
    plan = [(W, S), (E, S), (E, A), (6.235, A), (6.235, B),
            (E, B)] + north
    m.prism(plan, -.8, 4.5, red, "817771")
    m.prism([(W,S), (E,S), (E,A), (W,A)], 4.5, 24.39, red, roof)
    m.prism([(W,B), (E,B)] + north, 4.5, 20.8, russet, roof)
    m.box(1.65, 7.3975, 4.5, 4.6, 4.995, 16.3, russet, top=roof, bottom=False)

    def opening(w, s, z, width, h, pair=False):
        pane = room_window("486069", *w.pt(s,z))
        w.panel(s,z,width,h,pane,.065)
        if not m.detail:
            if pair:
                w.panel(s,z,.13,h,iron,.105)
            return
        # Shallow segmental brick eyebrow above the sash.
        r = width/2
        w.panel(s,z-.115,width+.23,.125,stone,.10)
        w.panel(s,z+h*.46,width,.075,iron,.105)
        w.panel(s,z,.12 if pair else .048,h,iron,.11)
        for sign in (-1,1):
            side = s + sign*r
            w.panel(side,z,.085,h,iron,.095)
            if pair:
                w.panel(s+sign*r*.5,z,.046,h,iron,.10)
            t = z+h
            mid = s + sign*r*.62
            curve = [(s,.18), (mid,.135), (side,0)]
            if sign < 0:
                curve.reverse()
            for (x,u),(y,v) in zip(curve,curve[1:]):
                if not u or not v:
                    m.tri(w.pt(x,t,.065), w.pt(y,t,.065), w.pt(mid,t+.135,.065), pane)
                else:
                    m.quad(w.pt(x,t,.065),w.pt(y,t,.065),
                           w.pt(y,t+v,.065),w.pt(x,t+u,.065),pane)
                m.quad(w.pt(x,t+u,.10),w.pt(y,t+v,.10),
                       w.pt(y,t+v+.16,.10),w.pt(x,t+u+.16,.10),hood)
            w.panel(side+sign*.06,t-.14,.14,.30,hood,.12)

    def trim(w, height):
        c = w.length/2
        w.box(c,height-.25,w.length,.49,.38,russet)
        if m.detail:
            w.box(c,height-.55,w.length,.29,.15,hood)
            w.box(c,height+.13,w.length,.51,.085,stone)
            for i in range(int(w.length/.55)):
                w.panel(i*.55+.28,height-.4,.25,.16,red,.17)

    def mill(a,b,count,kind):
        w = m.wall(a,b)
        pitch = w.length/count
        trim(w,24.39)
        w.box(w.length/2,1.88,w.length,.26,.23,stone)
        york = kind == 'york'
        for i in range(count):
            s = pitch*(i+.5)
            if kind == 'link':
                for j in range(6):
                    w.panel(s,2.65+3.51*j,1.36,2.18,
                            room_window("52676b",*w.pt(s,2.65+3.51*j)),.08)
                continue
            door = (kind == 'west' and i==0) or (kind=='east' and i==9)
            w.panel(s,.03,1.62 if door else 1.22,1.81,glass("344249"),.08)
            if door:
                w.box(s,1.84,2,.83,.16,iron,.35)
            if m.detail:
                w.panel(s,.06,.065,1.78,iron,.12)
            if m.detail:
                for z in (6.12, 9.63, 16.65, 20.16):
                    w.panel(s,z-.98,pitch,.078,hood,.045)
            for j in range(6):
                z = 2.62+3.51*j
                if york and j==0 and i in (2,3):
                    if i==2:
                        opening(w,s+pitch/2,z,3.23,2.27,True)
                else:
                    opening(w,s,z,1.39,2.23)
                if york and m.detail and i%2==0:
                    w.panel(s+pitch*.5,z+2.81,.16,.16,iron,.16)
        if kind=='link':
            return
        for i in ((0,2,4,6) if york else (0,2,9,11)):
            s = max(.16,min(w.length-.16,i*pitch))
            w.box(s,2.12,.32,.24,21.65,red)
        if kind=='west':
            for z in (12.32,13.02):
                w.panel(w.length/2,z,w.length,.07,stone,.14)
        if m.detail and kind in ('west','york'):
            for z in (.42,.98):
                w.box(w.length/2,z,w.length,.055,.06,iron,.68)
            for i in range(count+1):
                w.box(i*pitch,0,.06,.06,1,iron,.68)

    mill((W,A),(W,S),11,'west')
    mill((W,S),(-1.6,S),6,'york')
    mill((-1.6,S),(2.45,S),2,'link')
    mill((2.45,S),(E,S),6,'york')
    mill((E,S),(E,A),11,'east')

    # The wider, paired factory sash and the two converted loading bays.
    front = m.wall((W,N),(W,B))
    trim(front,20.8)
    for i in range(4):
        s = .28 + i*(front.length-.56)/3
        front.box(s,0,.54,.42,20.3,russet)
        if m.detail:
            for j in range(12):
                front.box(s,.23+j*.66,.58,.5,.48,red)
    for i in range(3):
        s = front.length*(i+.5)/3
        width = 1.95 if i==1 else 3.44
        opening(front,s,.14,width,3.42,True)
        front.box(s,3.86,width+.25,.42,.23,iron,.13)
        for j in range(4):
            opening(front,s,4.91+j*3.94,2.86,2.49,True)
    for z in (4.54,8.48):
        front.box(front.length/2,z,front.length,.47,.21,stone)
    entry = m.wall((W,B),(W,A))
    entry.panel(2.5,.03,3.55,3.64,glass("35474b"),.08)
    entry.box(2.5,3.32,4.18,1.52,.23,iron,.7)
    for s in (1.43,2.5,3.57):
        entry.panel(s,0,.095,3.29,iron,.13)

    def loft(a,b,n,levels=4,pair=True):
        w = m.wall(a,b)
        trim(w,20.8 if levels==4 else 24.39)
        for i in range(n):
            for j in range(levels):
                opening(w,w.length*(i+.5)/n,4.95+j*3.94 if levels==4 else 6.13+j*3.51,
                        min(2.64 if pair else 1.38,w.length/n-.76),2.25,pair)

    loft((E,B),north[0],4)
    loft(north[0],north[1],2)
    loft(north[2],north[4],3)
    loft(north[5],north[6],2)
    loft((W,B),(-.65,B),3)
    loft((3.95,B),(E,B),3)
    loft((E,A),(3.95,A),4,5,False)
    loft((-.65,A),(W,A),4,5,False)
    loft((3.95,A),(3.95,B),1)
    loft((-.65,B),(-.65,A),1)

    # Roof dividing wall, access room, vent curbs and low skylights.
    m.box(-1.58,-8.545,24.39,.27,26.89,.47,russet,top=stone)
    m.box(.42,-13.65,24.39,2.92,5.27,2.82,"aa9e8b",top=roof)
    m.box(.42,-13.65,27.21,3.13,5.46,.15,"d7d2c5")
    m.box(.46,3,24.39,3.22,3.65,1.61,"a59f92",top=roof)
    m.box(12.9,2.47,24.39,3.82,2.3,1.42,metal("8f9391"),-.58)
    for x,y in [(-8,-8),(-3,-4),(-3,-13),(9,-9),(4,-14)]:
        m.box(x,y,24.39,1.49,2.13,.29,"877d71",top=glass("58666b"))
    if m.detail:
        for i in range(5):
            m.box(11.8+.52*i,3.19-.34*i,25.81,.28,2,.06,iron,-.58)
        for x,y,z in [(-9,-6,24.39),(1,-4,24.39),(8,-15,24.39),
                      (6,19,20.8),(-6,18,20.8),(2,16,20.8)]:
            m.column(x,y,z,.22,.85,metal("837f78"),8)
            m.column(x,y,z+.85,.33,.11,stone,8)
