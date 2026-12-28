"""96 Spring Street, southeast corner of Mercer. Local +Y faces Spring."""
from art import ashlar, brick, glass, metal, room_window, standing_seam

PLACE = dict(name="96 Spring Street", at=[-73.99948991, 40.72318705],
             angle=-33.49349, group="building", view=[-1, 2, 17, 19.49, 46, -172],
             detail=52, replace=[[0, 0, 3, 3]])

# NYC photogrammetry, retaining even the small skew between street lines.
SW, SE = (-14.550, -9.409), (14.550, -9.416)
NE, NW = (14.550, 9.409), (-14.549, 9.416)
stone = ashlar("c9bbac")
buff = brick("d5c4aa")
trim, shade, reveal = "e8d9be", "a18e77", "745f50"
iron, bronze = metal("302d30"), metal("564b40")
deck = 33.915


def elevation(m, wall, count):
    length = wall.length
    step = (length - 1.1) / count
    # Return ledges around the projecting street corner.
    def course(z, projection, height, paint):
        tail = projection if count == 5 else 0
        wall.box(length/2 + tail/2, z, length + tail, projection+.04,
                 height, paint, projection/2-.02)

    for band in [(1.02,.10,.12,shade), (9.38,.24,.21,shade),
                 (9.59,.38,.17,trim), (29.40,.28,.22,trim),
                 (32.80,.28,.24,shade), (33.04,.43,.22,trim),
                 (33.58,.74,.28,trim), (33.86,.79,.12,shade)]:
        course(*band)
    if m.detail:
        for band in [(9.24,.14,.14,trim), (29.16,.16,.23,shade),
                     (29.62,.32,.09,shade), (32.69,.19,.11,trim),
                     (33.48,.62,.1,shade), (33.98,.8,.08,trim)]:
            course(*band)
        for j in range(count*6):
            wall.box((j+.5)*length/(count*6),33.24,.33,.49,.34,trim,.29)

    def arch(s, z, width, rise, paint, out):
        # Segmental arch over a shared pair of lights.
        for j in range(6):
            def point(k, top):
                t = k/3-1
                return wall.pt(s+t*width/2,z+(rise*(1-t*t) if top else 0),out)
            m.quad(point(j,False),point(j+1,False),point(j+1,True),point(j,True),paint)

    for i in range(count):
        s = .55 + (i+.5)*step
        # Two retail levels inside one stone opening. The left Spring bay
        # includes lobby access, with shop entry one bay toward Mercer.
        entry = count == 5 and i < 2
        b = .12 if entry else 1.06
        w = step*.69
        wall.panel(s,b,w,8.5-b,iron,.05)
        arch(s,8.5,w,.44,iron,.05)
        for side in (-1,1):
            u = s+side*w*.24
            wall.panel(u,b+.16,w*.433,3.72-b,room_window("485259",*wall.pt(u,b)),.09)
            wall.panel(u,5.07,w*.433,3.39,room_window("50606a",*wall.pt(u,5.07)),.09)
            if m.detail:
                wall.box(s+side*w*.49,b,.14,.19,8.48-b,bronze,.09)
                wall.panel(u,3.99,w*.433,.47,glass("515657"),.10)
                wall.panel(u,7.00,w*.435,.12,iron,.13)
                if entry:
                    wall.box(u,0,.105,.13,3.95,iron,.15)
                    wall.panel(u,2.84,w*.44,.13,bronze,.15)
        wall.box(s,b,.21,.20,8.81-b,iron,.13)
        wall.box(s,4.53,w,.27,.48,bronze,.13)
        if m.detail:
            wall.box(s,4.88,w+.16,.46,.14,iron,.22)
            wall.box(s,5.61,w,.08,.08,bronze,.4)
            for j in range(15):
                wall.panel(s+(j-7)*w/15,5.02,.052,.59,iron,.4)
            if entry:
                wall.box(s,.01,w+.18,.56,.13,shade,.24)
            else:
                wall.box(s,.1,w,.19,.91,bronze,.11)
        if count==5 and i==1:
            wall.box(s,4.24,w+.12,1.18,.32,iron,.55)

        for floor in range(6):
            attic = floor==5
            z = 30.02 if attic else 10.18+floor*3.86
            h = 2.41 if attic else (2.74 if floor==4 else 2.82)
            half = step*(.157 if attic else .178)
            if floor == 4:
                arch(s,z+h,4*half,.39,reveal,.055)
            for sign in (-1,1):
                u = s + sign*(step*.223 if attic else half)
                tint = room_window(("50606c","63717a","465661")[(i+floor+sign)%3],*wall.pt(u,z))
                wall.panel(u,z,2*half-.04,h,reveal,.05)
                wall.panel(u,z+.11,2*half-.32,h-.21,tint,.085)
                wall.panel(u,z+h*.47,2*half-.28,.105,iron,.12)
                if m.detail:
                    wall.box(u,z+h-.11,2*half-.09,.16,.14,iron,.095)
                    wall.box(u,z-.12,2*half,.26,.14,shade,.12)
                    for edge in (-1,1):
                        wall.panel(u+edge*(half-.16),z+.06,.095,h-.13,iron,.125)
            wall.box(s,z-.09,.38 if attic else .31,.22,h+.1,buff,.10)
            if m.detail and attic:
                for dx in (-step*.47,0,step*.47):
                    wall.box(s+dx,29.76,.31,.26,2.9,stone,.13)
                    wall.box(s+dx,32.41,.47,.35,.23,trim,.17)
            if m.detail and floor==4:
                wall.box(s,29.02,.32,.25,.28,trim,.16)


def roof(m):
    # Survey offsets removed. The main block follows the footprint height,
    # the three raised roofs retain CityGML relief relative to its deck.
    for wall in m.walls([SW,SE,NE,NW]):
        wall.box(wall.length/2,deck,wall.length,.23,.55,shade,-.12)
    m.box(11.37,1.61,deck,6.32,7,2.4,brick("957360"),top="867c71")
    m.box(5.49,-.36,deck,3,9.8,4,brick("9e7968"),top="45494a")
    m.box(-9.47,-8.39,deck,10.14,2,3.2,brick("a16c56"),top=standing_seam("747d80"))
    m.box(-3.28,-1.03,deck,12.6,7.3,.23,"514f4c")
    for x,y,r,z,h in [(-6.25,-1,2.12,deck+.25,4.7),(11.36,2.58,1.37,deck+2.4,2.78)]:
        n = 16 if m.detail else 10
        for dx in (-.62,.62):
            for dy in (-.62,.62):
                m.box(x+dx*r,y+dy*r,z-.06,.21,.21,.82,iron)
        m.column(x,y,z+.72,r,h-.72,"95745a",n)
        m.column(x,y,z+h,r+.12,r*.38,"b19070",n,.09)
        if m.detail:
            for j in range(5):
                m.column(x,y,z+.78+j*(h-.91)/4,r+.027,.07,bronze,n,cap=False)
    for x,y,w,d in [(-.25,-1.2,2.55,4.56),(1.42,-6.97,3,1.6),
                    (10.87,-.82,2.1,2.5),(-12.85,2,1.12,4.9)]:
        z = deck+(2.4 if x>9 else .23 if y>-4 and x>-9 else 0)
        m.box(x,y,z,w,d,1.05,metal("94999a"),top="b5b9b6")
        if m.detail:
            for j in (-1,1):
                m.column(x,y+j*d*.23,z+1.05,min(w,d)*.21,.09,iron,10)
    if m.detail:
        for x in (4.07,6.91):
            m.box(x,-.36,deck+4,.15,9.8,.14,"b9b8ac")
        for x in (-12,-9,-6):
            m.box(x,-8.39,deck+3.2,.11,2,.09,"adb7ba")


def build(m):
    footprint = [SW,SE,NE,NW]
    m.prism(footprint,0,9.66,stone,cap=False)
    m.prism(footprint,9.66,deck,brick("ac7964"),cap="bc9986")
    for a,b,count in [(NE,NW,5),(NW,SW,3)]:
        wall = m.wall(a,b)
        wall.panel(wall.length/2,9.66,wall.length,deck-9.66,buff,.021)
        elevation(m,wall,count)
    rear = m.wall(SW,SE)
    for i in range(5):
        for j in range(7):
            z = 5.4+j*3.99
            s = 17.82+i*2.36
            rear.panel(s,z,1.45,2.32,room_window("48535a",*rear.pt(s,z)))
            if m.detail:
                rear.panel(s,z+1.14,1.46,.1,iron,.07)
                rear.box(s,z-.12,1.67,.22,.13,shade,.11)
    roof(m)
