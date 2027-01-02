"""Three iron fronts around the corner of Grand and Broadway."""
from art import circle, brick, glass, metal, room_window

PLACE = dict(name="462 Broadway", group="building", at=[-74.00008829, 40.72081594],
             angle=-32.208057, frame=320, view=[3, -4, 15, 19.19, 56, -17],
             replace=[[0, 0, 3, 3]],
             buildingCut=[[18.38, 15.263, 25.5, .766]])

# In the long-axis frame, preserve even the small shear of the end walls.
PLAN = [(-31.4001, -15.6469), (31.4078, -15.6468),
        (31.4002, 15.6461), (-31.4079, 15.6461)]
PORCELAIN = "f6f1df"
IRON = "e7decd"
SHADE = "c8b99f"
SASH = "203038"
RAIL = "eddfc6"
STORIES = [0, 6.15, 10.87, 15.48, 19.94, 24.31, 28.45]


def frontage(m, wall, grand, crosby):
    length = wall.length
    mid = length / 2
    groups = [3, 7, 4, 7, 3] if grand else [6, 6]
    # Slender shafts flank dark recessed frames. Broad piers divide the orders.
    pitch = (length - 1.9 - .83*(len(groups)-1)) / sum(groups)
    piers = [.475]
    bays = []
    shafts = []
    s = .95
    for g, count in enumerate(groups):
        for j in range(count):
            bays.append((s + pitch/2, grand and g in (1, 3)))
            s += pitch
            if j+1 < count:
                shafts.append((s, grand and g in (1, 3)))
        piers.append(s + .415)
        s += .83
    piers[-1] = length - .475
    for i, x in enumerate(piers):
        w = .95 if i in (0, len(piers)-1) else .83
        wall.box(x, 0, w, .44, 28.25, IRON, .175)
        if m.detail:
            for k in range(5):
                wall.box(x, k*1.12, w+.04, .16, 1.045, PORCELAIN, .36)
            for z in (10.87, 19.94):
                for dz, size in ((-.82, .17), (.21, .26)):
                    wall.box(x, z+dz, size, .15, size, PORCELAIN, .435)
    for floor, (z, top) in enumerate(zip(STORIES, STORIES[1:])):
        heavy = floor in (0, 2, 4)
        h = .61 if heavy else .48
        head = top-h
        wall.box(mid, head, length, .52, h, IRON, .22)
        if m.detail:
            wall.box(mid, top-.22, length, .26, .15, PORCELAIN, .495)
            wall.box(mid, head+.055, length, .16, .09, SHADE, .458)
        for j, (x, inner) in enumerate(bays):
            door = floor == 0 and j in ((10, 13) if grand else
                                        (4, 7, 10) if crosby else (2, 4, 6))
            sill = z + (.14 if door else .87 if floor == 0 else .15)
            width = pitch - (.69 if inner and floor else .48)
            height = head-sill-.17
            tint = room_window(("48606b", "344959", "405362")[(j+floor*2)%3],
                               *wall.pt(x, sill))
            vent = inner and j in (3, 20) and floor in (1, 2)
            if vent:
                tint = metal("263940")
            if inner and floor == 5:
                wall.panel(x, head-.55, pitch-.27, .55, IRON, .03)
                # Shallow segmental heads in the two long fields on Grand.
                wall.panel(x, sill, width, height-.31, tint, .055)
                for sign in (-1, 1):
                    a, b = x+sign*width/2, x+sign*width*.28
                    m.quad(wall.pt(a, sill+height-.31, .055),
                           wall.pt(x, sill+height-.31, .055),
                           wall.pt(x, sill+height, .055),
                           wall.pt(b, sill+height-.05, .055), tint)
            else:
                wall.panel(x, sill, width, height, tint, .055)
            if not floor:
                if door:
                    wall.box(x, 3.35, pitch-.28, .32, .36, SASH, .17)
                    wall.panel(x, sill, .095, 3.21, SASH, .105)
                    if m.detail:
                        for side in (-.14, .14):
                            wall.box(x+side, 1.2, .05, .13, .76, SHADE, .14)
                else:
                    wall.panel(x, .14, width, .59, "30444a", .08)
            if m.detail:
                if vent:
                    for k in range(8):
                        wall.panel(x, sill+.21+.35*k, width-.18, .09, SASH, .085)
                else:
                    wall.panel(x, sill+height*(.76 if not floor else .54),
                               width, .105, SASH, .09)
        for x, square in shafts:
            r = .235 if square and floor else .155
            if not m.detail:
                wall.panel(x, z, 2*r, head-z, IRON, .19)
                continue
            if square and floor:
                wall.box(x, z+.12, 2*r, .38, head-z-.24, IRON, .15)
            else:
                m.column(*wall.xy(x, .185), z+.12, r, head-z-.24, PORCELAIN, 6, cap=False)
            # Stepped foot and flaring capital, sharing the shaft axis.
            foot = .76 if not floor else .19
            wall.box(x, z, 2*r+.18, .485, foot, IRON, .185)
            wall.box(x, head-.17, 2*r+.21, .51, .19, PORCELAIN, .185)
            m.column(*wall.xy(x, .185), head-.38, r, .21, SHADE, 6, upper=r+.085, cap=False)

    wall.box(mid, 28.45, length, .34, 1.33, "303638", .13)
    wall.box(mid, 28.48, length, .64, .18, PORCELAIN, .31)
    n = 38 if grand else 18
    for j in range(n+1):
        x = .25 + j*(length-.5)/n
        if not m.detail and j % 2:
            wall.panel(x, 28.66, .26, 1.12, IRON, .53)
        else:
            wall.box(x, 28.66, .26, .74, 1.12, IRON, .63)
        if m.detail:
            wall.box(x, 29.5, .34, .52, .28, SHADE, .87)
    wall.box(mid, 29.78, length + (2.48 if grand else 0), 1.28, .37, PORCELAIN, .60)


def escape(m, wall):
    # Five Crosby landings, front and return rails and sloping ladder flights.
    x = wall.length/2 + 2.83
    def bar(a, b, r=.036):
        m.wire(wall.pt(*a), wall.pt(*b), r, RAIL)
    for i, z in enumerate(STORIES[1:-1]):
        wall.box(x, z-.16, 5.0, 1.85, .16, SHADE, 1.02)
        for k in range(6):
            u = x-2.5+k
            bar((u,z,1.9), (u,z+1,1.9))
            if k in (0,5):
                bar((u,z+1,.23), (u,z+1,1.9))
                bar((u,z,.23), (u,z+1,.23))
            if m.detail and k<5:
                for a,b in ((0,1),(1,0)):
                    bar((u+a,z+.13,1.9), (u+b,z+.93,1.9), .021)
        for h in (.45, 1):
            bar((x-2.5,z+h,1.9), (x+2.5,z+h,1.9))
        if i == 4:
            break
        end = STORIES[i+2]
        for depth in (.82, 1.62):
            for h in (0,.84):
                bar((x-2,z+h,depth), (x+2,end+h,depth), .06)
            for t in (0,.5,1):
                u,v = x-2+4*t,z+(end-z)*t
                bar((u,v,depth), (u,v+.84,depth))
        for k in range(1,16):
            u,v = x-2+k/4,z+(end-z)*k/16
            bar((u,v,.82), (u,v,1.62), .048)


def roof(m):
    deck = "bcb6aa"
    steel = metal("697376")
    m.box(0, 0, 29.68, 62.67, 31.15, .24, deck)
    for y in (-15.42,15.42):
        m.box(0,y,29.88,62.4,.31,.46,IRON)
    for x in (-31.19,31.19):
        m.box(x,0,29.88,.31,30.52,.46,IRON)
    # Pitched light over the western mechanical court.
    m.box(-14, 1, 29.92, 11, 4.8, .65, steel)
    for sign in (-1,1):
        y = 1+sign*2.4
        m.quad((-19.5,y,30.57), (-8.5,y,30.57), (-8.5,1,31.82),
               (-19.5,1,31.82), glass("65757a"))
        if m.detail:
            for k in range(12):
                m.wire((-19.5+k,y,30.57),(-19.5+k,1,31.82),.065,"a8a294")
    for x in (-19.5,-8.5):
        m.tri((x,-1.4,30.57),(x,3.4,30.57),(x,1,31.82),steel)
    for x,y,w,d,h in [(-21,-6,10,6,2.1), (14,8,17,9,3.25),
                      (-27,1,4,4,2.7), (26,-4,5,6,1.65)]:
        m.box(x,y,29.92,w,d,h,"91887a",top="d5cbb8")
        m.box(x,y,29.92+h,w-.35,d-.35,.19,"ada699")
    for x,y,z in [(-20,7,29.92),(-16,7,29.92),(7,-4,29.92),
                  (10.5,-4,29.92),(10,8,33.36),(17,8,33.36)]:
        m.box(x,y,z,3,3.1,1.65,steel,top="a5a7a1")
        m.column(x,y,z+1.65,1.12,.17,"41494b",10)
        if m.detail:
            m.column(x,y,z+1.82,.36,.12,steel,8)
    # Low service runs with elbows between the mechanical banks.
    for path in [[(-27,1),(-27,7),(-20,7)], [(-16,7),(-8,7),(-8,-5),(-16,-5)],
                 [(7,-4),(4,-4),(4,9),(6,9)], [(10,-4),(16,-4),(16,4)],
                 [(26,-4),(26,7),(22,7)]]:
        for (x,y),(u,v) in zip(path,path[1:]):
            m.box((x+u)/2,(y+v)/2,29.92,abs(x-u)+.53,abs(y-v)+.53,.57,"9b9b93")
    for x,y,r,h in [(-3,-4,1.92,4.25),(2,9,1.58,3.65),(21,.2,1.36,3.35)]:
        for a in (-.54,.54):
            for b in (-.54,.54):
                m.box(x+a*r,y+b*r,29.92,.24,.24,1.78,steel)
        n = 16 if m.detail else 10
        m.column(x,y,31.7,r+.08,.26,steel,n)
        m.cap(circle(x,y,r+.08,n,0),31.7,steel)
        m.column(x,y,31.96,r,h,"a38463",n,cap=False)
        if m.detail:
            for k in range(4):
                m.column(x,y,32.26+k*(h-.6)/3,r+.045,.085,steel,n)
        m.column(x,y,31.96+h,r+.12,.84,"77736a",n,upper=0)


def party_wall(m):
    # Command 3 runs slightly oblique to the survey line. Fit only up to
    # its roof, rounding inward on the 5 mm mesh grid at both ends.
    z = 8.8
    y = 15.645
    east, west = (.365, y), (-29.585, y)
    a, b = (.365, 15.620), (-.85, 15.625)
    cross, c = (-13.75, y), (-29.585, 15.665)
    masonry = brick("967567")
    run = [PLAN[2], east, a, b, cross, c, west, PLAN[3]]
    for p, q in zip(run, run[1:]):
        m.quad((*p, 0), (*q, 0), (*q, z), (*p, z), masonry)
    # Close the underside and the narrow ledge where the two lines cross.
    m.quad((*east, z), (*a, z), (*b, z), (*cross, z), masonry)
    m.tri((*cross, z), (*c, z), (*west, z), masonry)
    m.quad((*PLAN[2], z), (*PLAN[3], z), (*PLAN[3], 29.69),
           (*PLAN[2], 29.69), masonry)


def build(m):
    party_wall(m)
    for index in (0,1,3):
        p, q = PLAN[index], PLAN[(index+1)%4]
        m.quad((*p, 0), (*q, 0), (*q, 29.69), (*p, 29.69), SASH)
        wall = m.wall(p, q)
        frontage(m, wall, index==0, index==1)
        if index == 1:
            escape(m, wall)
    roof(m)
