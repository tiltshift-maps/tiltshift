"""200 Hudson • printing loft at the fork of Canal and Hudson."""
from art import brick, glass, metal, room_window

PLACE = dict(name="200 Hudson Street", at=[-74.00765487, 40.72293484],
             group="building", view=[0, 1, 24, 18.56, 55, 160],
             detail=52, replace=[[0, 0, 5, 5]])

# CCW from Hudson and Vestry. The two short eastern runs meet 12 Vestry.
toe = (-15.02, 43.59)
plan = [(-23.75,-24.76), (17.86,-30.08), (19.79,-14.98),
        (32.68,-1.38), (-5.127,34.263), (-16.038,35.619)]
masonry = brick("ae7954")
rib = brick("c18e63")
stone = "e1ceb2"
trim = "f4e3c6"
iron = metal("343d40")
zinc = metal("858886")


def street(m, wall, spans, face):
    # Narrow terminal bays interrupt the larger five-light industrial sashes.
    length = wall.length
    unit = (length-1.22)/sum(spans)
    x = .61
    wall.box(length/2, 9.02, length, .78, .35, stone, .16)
    wall.box(length/2, 46.98, length, .39, .42, trim)
    wall.box(length/2, 47.4, length, .31, .72, stone, -.155)
    for i, panes in enumerate(spans):
        pitch = unit*panes
        s = x+pitch/2
        width = pitch-1.28
        for j in range(11):
            sill = 5.68 if j == 0 else 9.58+(j-1)*3.74
            height = 2.92 if j == 0 else 2.63
            w = width-.32 if j == 0 else width
            tint = ("51636a","465661","61757b")[(i+2*j+j//3)%3]
            wall.panel(s,sill,w,height,room_window(tint,*wall.pt(s,sill)),.074)
            if m.detail:
                wall.panel(s,sill-.085,w+.16,height+.17,iron,.036)
                for k in range(1,panes):
                    wall.panel(s+w*(k/panes-.5),sill,.091,height,iron,.126)
                for dz in (.86,1.91):
                    wall.panel(s,sill+dz,w,.085,iron,.127)
                wall.panel(s,sill-.24,w+.23,.13,trim,.088)
        # Portal on Vestry beside loading shutters, glazed Hudson lobby.
        if face != 'nose':
            dock = face == 'vestry' and i >= 2
            door = (face == 'vestry' and i == 1) or (face == 'hudson' and i == 5)
            h = 4.36 if dock or door else 3.68
            z = .12 if dock or door else .74
            wall.panel(s,z,width,h,metal("524f48") if dock else glass("34444a"),.08)
            if m.detail:
                wall.box(s,4.55,width+.38,.64,.22,stone)
                if dock:
                    for k in range(10):
                        wall.panel(s,.37+k*.41,width,.083,"736e65",.13)
                    for side in (-1,1):
                        wall.box(s+side*width*.47,0,.16,.24,1.18,"ca994a",.23)
                else:
                    for k in range(1,panes):
                        wall.panel(s+width*(k/panes-.5),z,.099,h,iron,.15)
                    wall.panel(s,3.27,width,.13,iron,.15)
            if door:
                wall.box(s,4.29,width+.48,1.82,.24,iron,.86)
                for side in (-1,1):
                    wall.box(s+side*1.18,0,.19,.31,3.39,zinc,.16)
                wall.panel(s,3.21,2.4,.18,zinc,.28)
        x += pitch
    x = .61
    for n in spans+[0]:
        wall.box(x,9.37,1.22,.54,39.29 if m.detail else 39.87,masonry,.105)
        if m.detail:
            wall.box(x,9.37,.79,.33,39.74,rib,.39)
            wall.box(x,49.11,.94,.51,.13,iron,.38)
            for z in (43.1,46.84):
                wall.panel(x,z,.28,.31,"805739",.59)
        x += n*unit


def roof(m):
    # Survey heights above grade and registered outlines of the two headhouses.
    core = [(.57,2.29),(-8.62,3.41),(-10.31,-9.77),(-4.31,-10.52),
            (-4.93,-15.9),(1.63,-16.71),(2.25,-11.96),(5.88,-12.4),
            (4.63,-22.27),(16.13,-23.77),(17.69,-11.52),(12.19,-10.84),
            (4.94,-3.59),(3.5,-4.46),(0,-2.15)]
    stair = [(-2.5,6.35),(-8.18,7.04),(-8.62,3.41),(-2.93,2.73)]
    for ring, h in [(core,52.2),(stair,50.4)]:
        m.prism([(x-.13,y+.91) for x,y in ring],47.4,h,brick("90705e"),"ada79a")
    def plant(x,y,z,w,d,h,color=zinc,angle=-.127):
        m.box(x,y,z,w,d,h,color,angle,bottom=False)
    for x,y,r in [(-1.94,-7.4,2.89),(-2.35,-12.7,1.73)]:
        m.column(x,y,52.2,r*.86,1.24,iron,12)
        m.column(x,y,53.44,r,4.25,"90674a",16)
        m.column(x,y,57.69,r+.17,.94,"b4916d",16,.12)
        if m.detail:
            for z in (53.6,55.3,57.42):
                m.column(x,y,z,r+.06,.11,iron,16,cap=False)
    plant(10.98,-16.59,52.2,6.3,9,2.18,metal("b0b7b4"))
    for y in (-18.59,-14.59):
        m.column(11+(y+16.59)*.128,y,54.38,1.87,.25,iron,12)
        if m.detail:
            for angle in (.36,1.93):
                plant(11+(y+16.59)*.128,y,54.64,3.61,.32,.1,zinc,angle)
    plant(-13,-18.6,47.4,13.5,10.2,1.05,"796e65")
    plant(-9,-18,48.45,4.3,5,.48,glass("789092"))
    for x,y,w,d,a in [(-6,11,11,2,-.127),(1.5,12.36,6.2,2,.78),
                       (10.5,9.25,21.8,2,-.76)]:
        plant(x,y,47.4,w,d,1.4,metal("c6c5b9"),a)
    if m.detail:
        for i in range(4):
            plant(-10.5+i,-17.8-i*.127,48.94,.09,5,.08)
        for i in range(3):
            plant(-6,-1.9+i*1.54,52.2,4.9,1.36,1.18,"d0cbc0")
            plant(3+i*2,-5-i*1.9,52.2,1.2,2,.64,iron,-.76)


def build(m):
    m.prism(plan,-.34,9.37,"bca88e",False)
    m.cap(plan,47.4,"d9d3c3")
    walls = m.walls(plan)
    for i,wall in enumerate(walls):
        wall.panel(wall.length/2,9.37,wall.length,38.03,
                   masonry if i in (1,2) else stone,0)
    street(m,walls[0],[3,5,5,5,5,5,4],"vestry")
    street(m,walls[3],[4,5,5,5,5,5,5,5,3],"canal")
    street(m,walls[4],[4,4],"nose")
    street(m,walls[5],[3]+[5]*8+[3],"hudson")
    for wall in walls[1:3]:
        wall.box(wall.length/2,47.4,wall.length,.32,.76,masonry,-.16)
    # Low prow and screen at the tunnel approach.
    m.prism([plan[4],toe,plan[5]],-.34,5.6,"b6a38d","a79e8d")
    for a,b in [(plan[4],toe),(toe,plan[5])]:
        wall = m.wall(a,b)
        wall.box(wall.length/2,5.6,wall.length,.42,.31,stone)
        if m.detail:
            for i in range(16):
                wall.box((i+.5)*wall.length/16,5.91,.065,.08,.85,iron)
            wall.box(wall.length/2,6.72,wall.length,.11,.09,iron)
    roof(m)
