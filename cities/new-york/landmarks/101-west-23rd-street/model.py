"""Chelsea corner co-op. X runs down 23rd toward Sixth, Y up Sixth."""
from art import brick, glass, metal, room_window

PLACE = dict(name="101 West 23rd Street", at=[-73.99295206, 40.74338685],
             group="building", angle=-28.98, replace=[[0, 0, 5, 5]],
             view=[4, -10, 9, 18.95, 57, -10], frame=388)

W, S, E, N = -16.895, -25.31, 21.36, 12.24
LOT = [(W,S),(E,S),(E,N),(.79,N),(.79,34.80),(W,34.80)]
# City roof plate, including the stepped light courts and two unequal wings.
PLATE = [(-13.55,S),(E,S),(E,-6.94),(11.8,-6.94),(11.8,-1.49),
         (14.9,-1.49),(14.9,4.71),(E,4.71),(E,N),(12.76,N),
         (12.76,8.46),(12.25,8.46),(12.25,7.82),(4.1,7.82),(4.1,N),
         (.79,N),(.79,23.52),(-12.02,23.52),(-12.02,-4.25),
         (-2.59,-4.25),(-2.59,-3.18),(.24,-3.18),(.24,-9.78),
         (-12.18,-9.78),(-12.18,-13.84),(-13.55,-13.84)]
RED = brick("a25b49")
IRON = metal("302e32")
CAP = "e2d7bf"
FRAME = metal("cfccc0")


def escape(m, wall, c, width):
    def bar(x, y, z, u, v, h, r=.035):
        m.wire(wall.pt(c+x,z,y), wall.pt(c+u,h,v), r, IRON)

    a = width/2
    for level in range(5):
        z = 5.37+level*2.96
        wall.box(c,z-.13,width,1.01,.13,IRON,.49)
        bar(-a,.97,z+1,a,.97,z+1,.048)
        count = 22 if m.detail else 4
        for j in range(count+1):
            x = width*j/count-a
            bar(x,.97,z-.04,x,.97,z+1)
        for x in (-a,a):
            bar(x,0,z+1,x,.97,z+1)
            bar(x,0,z-.64,x,.92,z-.08,.05)
        if level:
            for d in (.19,.81):
                bar(-1.14,d,z-2.97,1.14,d,z-.06,.079)
                bar(-1.14,d,z-2.07,1.14,d,z+.84)
                for t in (0,.5,1):
                    x,h = 2.28*t-1.14,z-2.97+t*2.91
                    bar(x,d,h,x,d,h+.9)
            if m.detail:
                for j in range(1,12):
                    x,h = -1.14+.19*j,z-2.97+.2425*j
                    bar(x,.18,h,x,.82,h,.064)


def apartments(m, wall, bays, street=False, deck=5.3):
    for i,(s,w) in enumerate(bays):
        assert w > .36 and w/2 < s < wall.length-w/2
        for row in range(5):
            z = max(5.93+2.96*row, deck+.18)
            tint = room_window(("41525c","536572","394753")[(row+2*i)%3],
                               *wall.pt(s,z))
            if m.detail:
                wall.panel(s,z-.08,w+.16,1.85,"5d3931",.035)
                wall.panel(s,z-.035,w+.08,1.75,FRAME,.065)
                wall.panel(s,z+.04,w-.08,1.60,tint,.094)
                wall.panel(s,z+.79,w,.059,FRAME,.124)
                if w>1.5:
                    wall.panel(s,z,.085,1.7,FRAME,.14)
                if street:
                    wall.box(s,z-.09,w+.15,.21,.09,CAP,.075)
                    if w>1.5 or (i+row)%4==1:
                        dx = s+.29 if w>1.5 else s
                        wall.panel(dx,z-.54,.65,.4,"483834",.055)
                        if (2*i+row)%5==1:
                            wall.box(dx,z-.51,.62,.33,.35,"afa99b",.14)
                            wall.panel(dx,z-.47,.51,.26,"595959",.325)
            else:
                wall.panel(s,z,w,1.68,tint,.06)
                if w>1.5 and street:
                    wall.panel(s,z,.09,1.68,FRAME,.1)
        if street and w==1:
            wall.panel(s,18.98,.45,.29,"564442",.05)


def shops(m, wall, divisions, lobby):
    for i,(left,right) in enumerate(zip(divisions, divisions[1:])):
        s,w = (left+right)/2,right-left
        assert w>1.5
        door = i==lobby
        wall.panel(s,.06,w-.09,3.73,IRON,.035)
        wall.panel(s,.18,w-.33,3.39,glass("30404b" if door else "48606a"),.08)
        wall.box(left+.09,.01,.18,.24,3.88,"b6a897",.06)
        if m.detail:
            wall.panel(s,2.86,w-.23,.105,FRAME,.13)
            for j in (-1,0,1):
                wall.panel(s+j*w*.222,.19,.07,2.66,FRAME,.135)
            wall.panel(s,.08,w-.26,.24,IRON,.155)
        if door:
            wall.box(s,3.37,w+.12,1.63,.28,"343c3c",.79)
            for side in (-1,1):
                m.wire(wall.pt(s+side*w*.4,4.34),wall.pt(s+side*w*.4,3.6,1.44),.03,IRON)
        else:
            corner = i>lobby if lobby==4 else i<2
            color = "255490" if corner else ("923c36","4c4746")[i%2]
            wall.box(s,3.78,w-.04,.36,.91,color,.16)
            if m.detail:
                wall.panel(s,3.81,w-.1,.08,"a7a396",.36)


def build(m):
    m.prism(LOT,0,5.3,RED,"99938b")
    m.prism(PLATE,5.3,20.08,RED,"e5e2d6")
    for court,h in [([(11.8,-6.94),(E,-6.94),(E,4.71),(14.9,4.71),
                      (14.9,-1.49),(11.8,-1.49)],6.4),
                    ([(4.1,7.82),(12.25,7.82),(12.25,8.46),(12.76,8.46),
                      (12.76,N),(4.1,N)],5.9)]:
        m.prism(court,5.3,h,RED,"716c66")
    walls = list(m.walls(PLATE))
    for i,wall in enumerate(walls):
        wall.box(wall.length/2,20.08,wall.length,.2,.12,CAP)
        if i in (0,1,7):
            wall.box(wall.length/2,5.31,wall.length,.14,.09,"c59479",.04)
    front = walls[0]
    apartments(m,front,[(1.65,1),(4.1,1),(7,2),(10.15,2),(12.97,1),
                        (15.25,.82),(18.1,2),(21.3,2),(24.27,1),
                        (27.49,2),(30.63,1)],True)
    for s in (8.575,19.7):
        escape(m,front,s,5.05)
    apartments(m,walls[1],[(1.8,1),(4.18,.54),(6.63,1),(9.95,2),
                           (13.62,2),(16.92,1)],True)
    escape(m,walls[1],11.785,5.5)
    apartments(m,walls[7],[(.78,.86),(2.65,1.63),(4.94,1.63),(6.83,.86)],True)
    escape(m,walls[7],3.795,4)
    for i,count in [(2,3),(3,2),(4,1),(5,2),(6,2),(12,3),
                    (13,1),(15,4),(16,5),(17,10),(18,3),(20,1),
                    (21,2),(22,4),(23,1),(25,4)]:
        wall = walls[i]
        apartments(m,wall,[(wall.length*(j+.5)/count,1.74 if j%3==1 else 1)
                           for j in range(count)],
                   deck=6.4 if 2 <= i <= 6 else 5.9 if i in (12,13) else 5.3)
    south,east,_,_,north,_ = m.walls(LOT)
    shops(m,south,[3.35,8.2,13,18.8,24,27.35,32.8,south.length],4)
    shops(m,east,[0,4.5,9,14.2,18.6,24.7,30.1,east.length],5)
    for wall,s,w in [(south,1.68,3.08),(north,7,7.8)]:
        wall.panel(s,.04,w,4.09,"363333",.05)
        wall.box(s,4.13,w+.24,.34,.46,"cdc3ad",.14)
        if m.detail:
            for j in range(9):
                wall.panel(s,.47+j*.39,w-.15,.045,"666564",.1)
    north.panel(14,.16,1.68,2.8,IRON,.06)

    # Elevator and stair heads have different outlines and heights.
    for ring,h in [([(4.2,-14.56),(8.44,-14.56),(8.44,-9.28),(7.06,-9.28),
                     (7.06,-7.98),(6.77,-7.98),(6.77,-5.5),(4.2,-5.5)],24.3),
                   ([(4.05,-2.94),(8.39,-2.94),(8.39,.7),(6.76,.7),
                     (6.76,1.61),(5.78,1.61),(5.78,2.75),(4.05,2.75)],22.8)]:
        m.prism(ring,20.08,h,brick("966052"),"c5bfb2")
        for wall in m.walls(ring):
            if wall.length>3:
                wall.panel(wall.length/2,h-1.32,1,.8,"504c49",.06)
    for x,y,z in [(17,-3.7,6.4),(18.7,-3.7,6.4),(9,9,5.9),
                  (5.6,-12.4,24.3),(6.1,-1.2,22.8),(-5,29,5.3)]:
        m.box(x,y,z,1.42,1.93,.48 if m.detail else .55,metal("96938a"))
        if m.detail:
            for dy in (-.44,.44):
                m.column(x,y+dy,z+.48,.38,.07,"444649",10)
    if m.detail:
        for x,y in [(-8,18),(-5,7),(-9,-20),(12,-19),(8,6),(17,8),
                    (-6,1),(2,-18),(16,-11)]:
            m.box(x,y,20.08,.62,.62,.21,"98948c")
            m.column(x,y,20.29,.15,.53,IRON,8)
