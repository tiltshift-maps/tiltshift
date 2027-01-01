"""Hartford Building. Local +x runs down East 17th towards the square."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Hartford Building", at=[-73.99092852, 40.73719242],
             angle=-28.90554, group="building", replace=[[0, 0, 2, 2]],
             view=[5, 1, 31, 18.56, 62, -98])

W, E, N, S = -23.444, 37.447, 8.421, -.624
T = -15.845
PLAN = [(W,-16.186),(T,-16.186),(T,-19.605),(-10.155,-19.605),
        (-10.155,-8.099),(-8.287,-8.099),(-8.287,S),(E,S),(E,N),(W,N)]
stone = ashlar("dccdb6")
trim, shadow, ivory = "deceb6", "af9980", "f4e6ce"
rear, buff = brick("976654"), brick("bd916d")
roof = "dedbd1"
iron = metal("494348")


def build(m):
    m.prism(PLAN, 0, 41.3, rear, roof)
    # Street skins wrap around the first bay of the south party wall.
    square = m.wall((E,S),(E,N))
    street = m.wall((E,N),(W,N))
    south = m.wall((-8.287,S),(E,S))
    south.panel(south.length-1, 5.12, 2, 36.18, stone)
    for wall, long in ((square,False),(street,True)):
        L = wall.length
        mid = L/2
        wall.panel(mid, 0, L, 41.3, stone, .04)
        wall.panel(mid, 0, L, 9.7, ashlar("bca68d"), .08)

        def course(z, h, depth, paint):
            wall.box(mid,z,L+.16,depth,h,paint,.08)

        for spec in [(5.2,.28,.46,trim),(9.45,.35,.64,ivory),
                     (28.1,.36,.77,trim),(36.1,.36,.68,trim),
                     (39.45,.45,.78,ivory),(39.9,.63,.96,trim),
                     (41.2,.17,.45,ivory)]:
            course(*spec)
        if m.detail:
            for z in (9.25,27.92,35.9,39.04):
                course(z,.16,.48,shadow)
            count = 96 if long else 15
            for j in range(count):
                wall.box((j+.5)*L/count,39.22,.25,.4,.23,ivory,.22)
            for j in range(count*2):
                wall.panel((j+.5)*L/(count*2),40.62,.17,.49,"75665a",.12)
        for j in range(8 if long else 2):
            wall.box(.42+j*(L-.84)/(7 if long else 1),40.53,.67,.48,.95,trim,.06)

        def light(x,z,w,h,arched=False):
            paint = room_window("374653", *wall.pt(x,z))
            if arched:
                wall.arch(x,z-.09,w+.31,h+.26,shadow,.15,8)
                wall.arch(x,z,w,h,paint,.22,8)
            else:
                wall.panel(x,z,w,h,paint,.21)
            if m.detail:
                wall.panel(x,z+h*.47,w,.095,iron,.28)
                wall.box(x,z-.13,w+.28,.33,.13,trim,.18)
                if not arched:
                    wall.panel(x,z+h,w+.26,.12,shadow,.17)

        # The central five giant arches bind pairs of shaft windows.
        pitch = (L-1.65)/(20 if long else 3)
        centers = [.825+(j+.5)*pitch for j in range(20 if long else 3)]
        if long:
            for j in range(5):
                x = mid+(j-2)*pitch*2
                wall.arch(x,9.81,5.32,17.92,"856e59",.09)
                wall.arch(x,9.81,4.83,17.54,"c8b69f",.13)
                wall.arch(x,25.11,4.36,2.2,glass("4a5056"),.17)
                wall.panel(x,25.11,.22,2.21,trim,.31)
                if m.detail:
                    wall.box(x,25.03,4.86,.38,.2,ivory,.21)
                    for offset in (-1.36,1.36):
                        m.beam(wall.pt(x,25.12,.25),wall.pt(x+offset,26.8,.25),.06,trim)
                    wall.box(x,9.81,.46,.23,15.16,trim,.17)
                    for k in range(4):
                        wall.box(x,12.92+k*3.65,4.72,.28,.18,ivory,.18)
        for j,x in enumerate(centers):
            paired = long and 5 <= j < 15
            light(x,6.05,1.36 if long else 2.27,2.76)
            for k in range(5):
                z = 10.48+3.65*k
                light(x,z,1.42 if paired else 1.34,1.84 if paired and k==4 else 2.15)
            light(x,28.93,1.36,2.26)
            light(x,32.55,1.36,2.54,True)
            if m.detail:
                wall.panel(x,31.53,1.55,.69,shadow,.12)
                wall.panel(x,31.66,1.21,.42,trim,.18)
            if j:
                a=x-pitch/2
                if m.detail:
                    m.column(*wall.xy(a,.22),28.46,.37,7.04,ivory,8,upper=.305)
                    wall.box(a,35.5,.92,.71,.4,trim,.22)
                    wall.box(a,28.46,.88,.68,.28,trim,.21)
                else:
                    wall.panel(a,28.46,.61,7.43,ivory,.19)
        count = 30 if long else 5
        for j in range(count):
            x=1.22+(j+.5)*(L-2.44)/count
            light(x,36.83,1.08 if long else .94,1.92)
            if j and m.detail:
                wall.box(x-(L-2.44)/count/2,36.46,.32,.52,2.57,ivory,.14)

        # Shopfronts, the separate arched portals and the square pediment.
        door = L-4.06 if long else 2.1
        for j in range(10 if long else 1):
            x = 2.87+j*5.32 if long else 6.34
            wall.panel(x,.23,4.59,4.48,glass("34454b"),.14)
            wall.box(x,3.71,4.72,.45,.99,iron,.17)
            if m.detail:
                for dx in (-1.12,0,1.12):
                    wall.panel(x+dx,.23,.095,3.48,iron,.24)
        wall.arch(door,.02,3.09,4.52,ivory,.2)
        wall.arch(door,.02,2.41,4.19,glass("302d30"),.29)
        wall.box(door,2.87,2.44,.17,.18,metal("c09e62"),.34)
        for dx in (-1.49,1.49):
            wall.box(door+dx,0,.42,.58,3.24,trim,.26)
            wall.box(door+dx,3.24,.71,.68,.25,ivory,.26)
        wall.box(door,4.52,3.66,.63,.29,trim,.28)
        if not long:
            m.tri(wall.pt(door-1.86,4.81,.59),wall.pt(door+1.86,4.81,.59),
                  wall.pt(door,5.54,.59),ivory)
            wall.box(door,3.39,3.02,1.87,.36,"b3936d",1.07)

    # Lower white roof, stair heads, then the much narrower west tower.
    m.prism([(T,-15.15),(-10.155,-15.15),(-10.155,-8.099),(-8.287,-8.099),
             (-8.287,S),(31.5,S),(31.5,2.05),(34.28,2.05),(34.28,5.85),
             (T,5.85)],41.3,43.6,buff,roof)
    def head(x,y,w,d,z,h):
        m.box(x,y,z,w,d,h-z,rear,top="87827d",bottom=False)
        if m.detail:
            m.box(x,y,h-.16,w+.21,d+.21,.16,"aaa7a2",bottom=False)
    head(-13,-17.3775,5.69,4.455,41.3,46.3)
    head(-3.55,1.076,4.2,3.4,43.6,46.6)
    head(28.82,.376,5.2,2,43.6,49)
    m.box((W+T)/2,-3.8825,41.3,T-W,24.607,20.1,buff,top=roof,bottom=False)
    head(-20.24,-6.55,6.4,4.8,61.4,67.2)
    head(-19.55,-11.9,4.64,5.9,61.4,64.3)
    m.prism([(W,-4.15),(-17.04,-4.15),(-17.04,-2.89),(-18.85,-2.89),
             (-18.85,-.15),(-21.05,-.15),(-21.05,3.85),(W,3.85)],61.4,64,buff,roof)
    # Back-of-house sash runs stop at the party roofs.
    def sash(wall, positions, zs):
        for z in zs:
            for x in positions:
                wall.panel(x,z,1.24,1.92,room_window("414550",*wall.pt(x,z)),.075)
                if m.detail:
                    wall.panel(x,z+.96,1.24,.1,iron,.14)
                    wall.panel(x,z+1.92,1.53,.17,"754e41",.15)
    sash(south,[2,4.65,9,11.5,14,18.6,21.3,25.5,28.1,30.7,35,37.6,41.5],
         [6.25+3.71*k for k in range(9)])
    sash(m.wall((-8.287,-8.099),(-8.287,S)),[1.7,4.8],[10+3.71*k for k in range(8)])
    levels=[42.03+3.19*k for k in range(6)]
    sash(m.wall((T,N),(W,N)),[1.45,3.8,6.15],levels)
    sash(m.wall((W,N),(W,-16.186)),[2,5,8,12,15,19,22],[38.54]+levels)
    sash(m.wall((T,-16.186),(T,N)),[2,4.5,8,11,15.9,19,22.4],levels[1:])
    sash(m.wall((W,-16.186),(T,-16.186)),[1.9,4.8],[27,30.7,34.4,38.1]+levels)
    m.box(-19.645,8.42,60.91,7.6,.62,.49,trim)
    x,y=-19.34,5.53
    for dx in (-1,1):
        for dy in (-1,1):
            m.box(x+dx,y+dy,61.4,.18,.18,2.1,iron)
    m.column(x,y,63.48,1.58,2.84,"a07d5e",12)
    m.column(x,y,66.32,1.67,.78,"73635a",12,upper=.08)
    if m.detail:
        for z in (63.49,64.15,65.4,66.19):
            m.column(x,y,z,1.62,.09,iron,12)
