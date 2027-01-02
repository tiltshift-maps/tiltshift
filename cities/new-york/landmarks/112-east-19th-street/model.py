"""Ruggles House. Local +Y faces East 19th, +X points toward Irving."""
from art import circle, ashlar, brick, glass, metal, room_window

PLACE = dict(name="Ruggles House", at=[-73.98718266, 40.73709072], angle=-29.04,
             group="building", view=[0, 4, 25, 19.28, 36, -163], frame=385, detail=55,
             replace=[[0, 0, 2, 2]])

stone = ashlar("d9c6aa")
buff = brick("cdb999")
wall = brick("925f50")
trim = "eedcc1"
iron = metal("e6dfc9")
sash = metal("343335")
slate = "777570"
front = 13.63
rear = -11.19


def build(m):
    b = m.box
    # Command 107 projects east of the common footprint. Follow its two
    # roof edges only up to contact, then resume our surveyed west wall.
    back = (-6.626, rear)
    step = (-6.60475, 9.53631)
    end = (-6.60997, 12.89331)
    west_back = (-7.185, rear)
    west_step = (-7.178, step[1])
    west_end = (-7.177, 12.894)
    street = [(7.24,rear), (7.249,13.627), (-7.177,13.632)]
    m.prism([(-6.6284,-13.789),(3.197,-13.793),(3.197,-13.203),
             (7.239,-13.204),street[0],back], 0, 4.4, wall, slate)
    m.prism([back, *street, west_end, end, step], 0, 10.7, wall, cap=False)
    m.prism([west_back, *street, west_end, end, step, west_step],
            10.7, 17.7, wall, cap=False)
    m.prism([west_back, *street], 17.7, 43.6, wall, "c4b9a8")
    for z, corners in [(10.7, (west_back, west_step, step, back)),
                       (17.7, (west_step, west_end, end, step))]:
        m.quad(*[(*point, z) for point in corners], wall)

    def belt(z, h, d, paint):
        b(.03, front+d/2-.012, z, 14.42, d, h, paint)

    belt(0, 8.53, .16, stone)
    belt(8.53, 35.07, .16, buff)
    for z, d, h in [(4.28,.32,.16),(8.25,.51,.28),(11.9,.36,.17),
                    (39.35,.39,.23),(42.72,.42,.24),(43.25,.63,.35)]:
        belt(z,h,d,trim)
        if m.detail:
            belt(z-.115,.115,d-.08,"a89075")
    # Tall edge piers and narrow pilasters between single and double lights.
    for x in (-6.91,6.97):
        b(x,13.84,8.53,.52,.19,34.19,stone)
    for x in (-4.93,-1.71,1.71,4.93):
        b(x,13.81,8.53,.29,.13,34.19,stone)
        if m.detail:
            for z in (12.14,22.4,32.62,39.06,42.43):
                b(x,13.93,z,.42,.15,.27,trim)
    if m.detail:
        for j in range(31):
            b(-6.75+j*.45,14.01,43.04,.21,.32,.21,trim)
        for j in range(16):
            for x in (-6.57,6.57):
                b(x,13.83,8.64+j*2.1,.19,.16,.32,stone)

    entrance(m)
    for floor in range(1,12):
        z = 4.71 if floor == 1 else 8.94+(floor-2)*3.41
        h = 3.14 if floor==1 else (2.1 if floor==11 else 2.39)
        for j,x in enumerate((-5.79,-4.02,-2.62,-1.01,1.01,2.62,4.02,5.79)):
            pane(m,x,13.78,z,1.23,h,0,j+floor)
            if m.detail and (floor*7+j*3)%13==1:
                b(x,14.03,z+.05,.78,.52,.48,"b2ada1")
                b(x,14.3,z+.13,.61,.05,.28,slate)
            pane(m,x,rear,z,1.29,h-.15,1,j+floor)
        # Party walls have sparse punched openings only above lower neighbours.
        if floor >= 5:
            for y in (-9.25,-7.46,-4.65,-.95,6.65,11.46):
                pane(m,7.24,y,z,1.04,h-.24,2,floor)
            for y in (-9.25,-7.46,-3.5,1.3,9.95):
                pane(m,-7.18,y,z,1.04,h-.24,3,floor)
        escape(m,z-.29,floor)
    roof(m)


def pane(m,x,y,z,w,h,side,i):
    dx,dy = [(1,0),(-1,0),(0,-1),(0,1)][side]
    def sheet(sill,height,width,offset,paint):
        a,b = x-dy*offset,y+dx*offset
        u,v = dx*width/2,dy*width/2
        m.quad((a+u,b+v,sill),(a-u,b-v,sill),
               (a-u,b-v,sill+height),(a+u,b+v,sill+height),paint)
    tint = room_window(("465661","62727a","384955")[i%3],x,y,z)
    if m.detail:
        sheet(z-.055,h+.11,w+.12,.045,sash)
        sheet(z+h*.49,.095,w,.12,sash)
        if side==0:
            m.box(x,y+.105,z-.12,w+.15,.25,.12,stone)
            m.box(x,y+.06,z+h+.04,w+.09,.16,.085,"a79479")
    sheet(z,h,w,.08,tint)


def entrance(m):
    b = m.box
    teal = "227477"
    b(5.46,13.83,.09,2.14,.19,3.88,"955928")
    for x in (4.95,5.97):
        b(x,13.96,.57,.84,.12,2.14,glass("504339"))
        b(x,13.95,.14,.91,.10,.33,metal("bb8c49"))
    for x in (4.26,6.66):
        b(x,13.91,0,.26,.31,4.28,trim)
    b(5.46,13.92,3.92,2.45,.29,.36,trim)
    b(5.46,14.99,2.97,2.27,2.2,.48,teal)
    for x in (4.51,6.41):
        m.wire((x,13.9,4.24),(x,15.87,3.42),.035,"373a39")
    b(-1.52,13.82,.34,10.8,.13,3.45,glass("394a4c"))
    b(-1.52,13.87,0,10.83,.23,.34,slate)
    for j in range(9):
        b(-6.88+1.34*j,13.94,.34,.1,.17,3.17,sash)
    if m.detail:
        for j in range(1,6):
            b(-1.52,14.05,.34+.46*j,10.78,.09,.055,sash)
        for x in (5.33,5.59):
            b(x,14,1.12,.055,.16,.48,"cfaa62")
        m.ellipsoid(5.46,14.11,4.02,.22,.095,.28,stone)
    m.prism([(-6.99,13.79),(3.97,13.79),(3.97,14.92),(-6.99,14.92)],
            2.85,3.13,teal,bottom=True)
    m.quad((-6.99,14.92,3.13),(3.97,14.92,3.13),(3.97,13.77,3.93),(-6.99,13.77,3.93),teal)
    for x in (-6.99,3.97):
        m.tri((x,13.79,3.13),(x,14.92,3.13),(x,13.79,3.93),teal)


def escape(m,z,floor):
    m.box(-4.22,14.44,z,4.5,1.45,.14,iron)
    y = 15.09
    m.box(-4.22,y,z+1.03,4.46,.076,.085,iron)
    n = 20 if m.detail else 5
    for j in range(n+1):
        x = -6.41+4.38*j/n
        m.wire((x,y,z+.12),(x,y,z+1.06),.028,iron)
    for x in (-6.41,-2.03):
        m.wire((x,13.76,z+1.07),(x,15.09,z+1.07),.044,iron)
        m.wire((x,13.78,z-.66),(x,14.98,z+.02),.048,iron)
    if floor<11:
        rise = 4.23 if floor==1 else 3.41
        for x in (-5.92,-5.31):
            m.wire((x,15.15,z+.1),(x+1.13,15.15,z+rise+.07),.052,iron)
        if m.detail:
            for j in range(1,10):
                x = -5.92+1.13*j/10
                m.wire((x,15.15,z+rise*j/10),(x+.61,15.15,z+rise*j/10),.032,iron)


def roof(m):
    b = m.box
    for x in (-7.05,7.11):
        b(x,1.22,43.6,.25,24.82,.54,wall,top=trim)
    for y in (-11.06,13.5):
        b(.03,y,43.6,13.91,.25,.54,wall,top=trim)
    # Roof bays registered relative to the front and side walls.
    b(-3.74,7.28,43.6,6.48,4.74,3,"a39785",top="b3afa2")
    b(4.73,4.61,43.6,4.36,6.72,3.8,stone,top="ddd7ca")
    b(4.73,-.08,43.6,4.36,2.66,2.2,stone,top=slate)
    b(-3.49,1.39,43.6,6.77,2.31,.72,slate)
    for j in range(8):
        b(-6.46+j*.85,1.39,44.32,.74,2.11,.095,glass("607986"))
    b(5.1,4.52,47.4,1.83,4.19,.17,metal("767a75"))
    if m.detail:
        for i in range(6):
            b(-3.74,5.32+i*.78,46.6,6.44,.06,.07,"89877d")
        for j in range(3):
            b(5.1,3.18+1.34*j,47.57,1.6,1.22,.06,glass("46555e"))
    for x in (-5.1,-2.34,.25):
        b(x,-6.86,43.6,1.24,2.18,.56,"908879")
        m.column(x,-6.86,44.16,.48,.17,metal("535858"),10)
    # Drum on a four-legged cradle with a solid underside.
    x,y = 4.75,-6.43
    for u in (-1,1):
        for v in (-1,1):
            b(x+u,y+v,43.6,.24,.24,2.1,sash)
    b(x,y,45.7,3.06,3.06,.25,metal("645e54"))
    m.column(x,y,45.95,1.51,3.48,"ac815e",16)
    for dz in (.1,1.22,2.34,3.32):
        m.cap(circle(x,y,1.55,16),45.95+dz,sash,[circle(x,y,1.51,16)])
        m.column(x,y,45.95+dz,1.55,.085,sash,16)
    m.cap(circle(x,y,1.61,16),49.43,"80644b", [circle(x,y,1.51,16)])
    m.column(x,y,49.43,1.61,.81,"80644b",16,.07)
