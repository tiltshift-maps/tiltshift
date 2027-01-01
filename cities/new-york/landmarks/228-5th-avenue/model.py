"""Victoria Building. Local x runs down 27th towards Fifth."""
from art import ashlar, brick, room_window, metal, clear_glass

PLACE = dict(name="Victoria Building · 230 Fifth Avenue",
             at=[-73.98844613, 40.74414531], group="building",
             angle=-29.049, replace=[[0, 0, 4, 4]], view=[0, 0, 43, 18.13, 54, 158])

# Union of City's eight roof faces, preserving the two rear steps.
PLAN = [(40.59, -7.4), (40.61, 11.99), (-33.92, 11.92),
        (-36.19, 8.94), (-25.85, -18.56), (4.03, -18.55),
        (4.03, -10.97), (9.91, -10.99), (9.92, -7.41)]
STONE = ashlar("e4cfac")
TRIM = "f5e4c3"
SHADE = "a88e71"
FRAME = metal("413d39")


def frontage(m, wall, count, entrance):
    length = wall.length
    step = length / count
    bevel = length < 4
    wall.panel(length/2, 0, length, 14, STONE)
    wall.panel(length/2, 64, length, 17, STONE)
    for z, h, depth in [(9.1,.52,.52), (13.65,.48,.64), (64,.35,.5),
                        (68,.47,.69), (79.65,.72,1.47), (80.9,.25,.45)]:
        wall.box(length/2, z, length+.15, depth, h, TRIM)
        if m.detail:
            wall.panel(length/2, z-.21, length, .19, SHADE, .11)
    for j in range(count):
        s = (j+.5)*step
        width = step-1.12
        door = j == entrance
        for z, h in [(0.28,4.65),(5.52,3.25),(9.99,3.25)]:
            pane = room_window("435769", *wall.pt(s,z))
            if door and 5 < z < 6:
                wall.arch(s, z, width+.48, h+.22, SHADE, .11)
                wall.arch(s, z, width, h, pane, .18)
                wall.box(s, 8.46, .51, .68, .59, TRIM)
                continue
            if door and z < 1:
                wall.box(s, 5, width+.5, 1.28, .36, TRIM)
                wall.panel(s,z,width,h,FRAME,.1)
                wall.panel(s,z,width-.76,h-.32,pane,.17)
            else:
                wall.panel(s,z,width,h,pane,.12)
            if m.detail:
                wall.panel(s,z+h-.86,width,.14,FRAME,.24)
                for sign in (-1,1):
                    wall.panel(s+sign*width*.24,z,.13,h,FRAME,.24)
        if m.detail and not door and not bevel:
            wall.box(s, 4.74, width, 1.05, .39, FRAME,.39)
        for floor in range(16):
            z = 14.8 + floor*4.05
            tint = room_window("455967", *wall.pt(s,z))
            for offset in ([0] if bevel else [-step*.18, step*.18]):
                x = s+offset
                w = 1.92 if bevel else step*.286
                wall.panel(x,z,w,2.61,tint,.135)
                if m.detail:
                    wall.panel(x,z+1.37,w,.115,FRAME,.20)
                    wall.panel(x,z-.16,w+.28,.18,SHADE,.21)
                    if floor >= 13:
                        wall.box(x,z+2.63,w+.28,.47,.19,TRIM,.11)
    if bevel:
        return
    for j in range(count+1):
        s = max(.55,min(length-.55,j*step))
        for z,h in [(0,9),(9.6,4),(64.4,3.55),(68.5,11.1)]:
            if m.detail:
                wall.box(s,z,.95,.47,h,TRIM,.06)
                wall.panel(s,z+.4,.57,h-.99,SHADE,.35)
                wall.panel(s,z+.54,.38,h-1.28,STONE,.4)
                wall.box(s,z+h-.47,1.29,.78,.46,TRIM,.12)
            elif z>68:
                wall.panel(s,z,1,h,TRIM,.2)
        if m.detail:
            wall.box(s,63.01,.73,.55,.89,STONE,.16)
            wall.box(s,80.54,1.15,.68,.96,TRIM)
            for d in (-.42,0,.42):
                wall.box(s+d,79.12,.24,.84,.48,STONE,.14)


def roof(m):
    # Set-back service houses and a lower tank platform.
    for x,y,w,d,h in [(36.2,-5.63,5.13,3.45,84.9),(26.56,-5.67,8.96,3.4,84.7),
                      (6.94,-9.2,5.83,3.52,82.6),(15.72,-4,12.57,6.75,87.1),
                      (7.36,-4,4.13,6.75,88.4)]:
        m.box(x,y,81,w,d,h-81,brick("987363"),top=metal("666466"),bottom=False)
    m.prism([(-23.87,-18.5),(3.96,-18.5),(3.96,-14.87),(-1.07,-14.87),
             (-1.07,-12.06),(3.96,-12.06),(3.96,-7.41),(5.28,-7.41),
             (5.28,-.67),(-15.09,-.67),(-15.09,-13.87),(-18.5,-13.87),
             (-18.5,-15.34),(-23.87,-15.34)],81,83.7,brick("936f5b"),"555253")
    for x in (-9,-2.8):
        for y in (-4,-9.84):
            n = 12 if m.detail else 8
            m.column(x,y,83.7,1.86,.75,FRAME,n)
            m.column(x,y,84.45,2.15,3.3,"ad8060",n)
            m.column(x,y,87.75,2.25,.65,"cdab83",n,upper=.16)
            if m.detail:
                for z in (85,86.9):
                    m.column(x,y,z,2.19,.11,FRAME,n)
    for wall in m.walls(PLAN):
        wall.box(wall.length/2,81,wall.length,.29,1.08,STONE,-.16)
    for x,y in [(-30,7),(-24,7),(7,7),(13,7),(22,7),(28,7),(35,7),(35,.2)]:
        sides = 10 if m.detail else 8
        m.dome(x,y,81,2.56,2.68,clear_glass("bbd1d3"),sides,4 if m.detail else 3)
        # Keep the lower hoop to outline the clear shells at a distance.
        for i in range(4 if m.detail else 1):
            t = i*.55
            m.column(x,y,81+t,2.56*(1-(t/2.68)**2)**.5,
                     .078,metal("d4c6b2"),sides,cap=False)
    for y in (-8,-3,2):
        for x in (-27,-20):
            m.column(x,y,81,.1,2.38,FRAME,6 if m.detail else 4)
            m.column(x,y,83.38,1.81,.63,"cb5039",8 if m.detail else 6,upper=.11)
    for x in range(-17,5,3):
        m.box(x,9,81,2,1.1,.87,"d6ae88")
        m.box(x,5,81,2,1.1,.87,"d6ae88")
    for x in (-16,-12,-8,-4,0,4):
        for y in (3.65,10.7):
            if m.detail:
                m.box(x,y,81,3.1,.73,.7,"735849")
                m.box(x,y,81.7,3.04,.7,.51,"556046")
            else:
                m.box(x,y,81,3.1,.73,1.21,"556046",bottom=False)
    if m.detail:
        for x in (12,15,18):
            m.box(x,-4,87.1,2.4,2.6,.72,metal("acaba0"))
            m.column(x,-4,87.82,.83,.12,FRAME,8)


def build(m):
    m.prism(PLAN,0,81,brick("dfcdb3"),"ac7460")
    walls = list(m.walls(PLAN))
    for i,(count,entry) in enumerate([(3,0),(12,-1),(1,-1),(5,2)]):
        frontage(m,walls[i],count,entry)
    for wall,first in zip(walls[4:],(17,5,5,5,5)):
        wall.panel(wall.length/2,0,wall.length,81,brick("a47e66"))
        n = int(wall.length/3.35)
        for j in range(n):
            x = (j+.5)*wall.length/n
            for k in range(first,19):
                z = 14.8+(k-3)*4.05
                wall.panel(x,z,1.45,2.35,room_window("495762",*wall.pt(x,z)),.13)
    roof(m)
