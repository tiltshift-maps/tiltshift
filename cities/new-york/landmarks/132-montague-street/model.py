"""Montague Street, north-facing shopfront over a garden level."""
from art import brick, glass, metal, room_window

PLACE = dict(name="132 Montague Street", at=[-73.9940958, 40.69450325],
             angle=-19.96, group="building", replace=[[0, 0, 2, 2]],
             view=[0, 13.35, 7.95, 20.72, 46, -105], frame=365)

def build(m):
    box = m.box
    green = metal("305350")
    seam = "4b3935"
    iron = metal("2c3035")
    stone = "debba4"
    light = "efd2b5"
    shadow = "896352"
    roof = "514f55"
    # Split at the survey vertices where the high party walls end.
    m.prism([(-3.779,-13.34),(3.786,-13.341),(3.785,-10.914),
             (3.783,-5.276),(-3.781,-5.275)],0,3.2,brick("906859"),"946f62")
    m.prism([(-3.781,-5.275),(3.783,-5.276),(3.779,13.34),
             (-3.786,13.342)],0,15.8,brick("a47b66"),roof)
    box(0,13.36,5.86,7.54,.16,9.43,stone)
    for side in (-1,1):
        box(side*3.65,4.02,15.8,.23,18.58,.32,"af9583")
        box(side*3.64,-9.34,3.2,.24,7.98,.29,"bd9379")
    box(0,-5.14,15.8,7.02,.22,.24,"a48d7d")
    box(0,-13.19,3.2,7,.23,.24,"be9379")
    if m.detail:
        for j in range(10):
            box(0,-4.3+j*1.76,15.8,7.04,.045,.025,"625f62")
        for j in range(6):
            box(-2.9+j*1.16,-9.33,3.2,.05,7.38,.05,"b28a76")

    # Graduated sash heights, projecting stone eyebrows and corbels.
    for front in (True, False):
        s = 1 if front else -1
        y = 13.44 if front else -5.275
        rows = [(6.43,2.27),(9.72,1.98),(12.73,1.68)]
        if not front:
            rows = [(3.84,1.83)] + rows
        for i,(z,h) in enumerate(rows):
            for j,x in enumerate((-2.31,0,2.31)):
                w = 1.13 if front else .99
                pane = room_window(("577183","435b6b","657e8a")[(i+j)%3],x,y,z)
                box(x,y+s*.04,z,w+.19,.13,h+.14,seam)
                box(x,y+s*.12,z+.07,w,.055,h,pane)
                box(x,y+s*.158,z+h*.52,w+.03,.044,.075,seam)
                box(x,y+s*.09,z-.12,w+.39,.31,.12,light if front else "b79781")
                if front:
                    box(x,y+.06,z+h+.14,w+.36,.25,.17,"c39982")
                if m.detail:
                    if front:
                        box(x,y+.1,z+h+.31,w+.52,.36,.09,light)
                    for dx in (-.54,.54):
                        box(x+dx,y+s*.07,z-.29,.14,.19,.17,shadow)
                    for dx in ((-.59,.59) if front else ()):
                        box(x+dx,y+.14,z+.04,.055,.06,h+.05,"835f4e")

    for z,d,h,c in [(15.21,.34,.16,shadow),(15.37,.45,.15,light),
                    (15.52,.39,.48,"b98e75"),(16,.85,.17,shadow),
                    (16.17,.99,.17,light)]:
        box(0,13.31+d*.31,z,7.55,d,h,c)
    for j in range(11):
        x = -3.45+.69*j
        box(x,13.69,15.55,.21,.46,.45,"e6bea1")
        if m.detail:
            box(x,13.77,15.87,.28,.49,.13,light)
            box(x,13.65,15.44,.15,.32,.11,"c89c81")
            for dx in (.23,.46):
                if j<10:
                    box(x+dx,13.66,15.88,.105,.21,.12,light)

    # Two lower doors, then a broad display under the angled oriel.
    box(0,13.36,0,7.52,.14,5.86,green)
    for x,w in [(2.55,1.01),(1.59,.51),(.62,.92),(-1.87,3.44)]:
        box(x,13.47,.32,w,.12,1.57,glass("465c61"))
        box(x,13.48,1.98,w,.14,.27,glass("70878a"))
        if m.detail:
            box(x,13.49,.08,w-.09,.15,.16,"456562")
            if w>2:
                box(x,13.54,.27,.07,.1,2.03,green)
            elif w>.8:
                box(x-.34,13.55,.85,.05,.07,.28,metal("c9a46d"))
    box(0,13.51,2.31,7.5,.34,.31,"466862")
    box(0,13.54,2.62,7.53,.45,.1,green)
    box(2.42,13.5,2.72,2.32,.17,2.99,"233638")
    for x in (1.83,2.98):
        box(x,13.63,2.92,.91,.12,1.96,glass("526b73"))
        box(x,13.62,4.99,.93,.14,.48,glass("708589"))
    corners = [(1.05,13.41),(.14,14.22),(-2.63,14.22),(-3.59,13.41)]
    for z,h,c in [(2.72,.18,green),(2.9,2.07,room_window("698898",-1,14,3)),
                  (4.97,.13,green),(5.1,.59,glass("536f7d")),(5.69,.19,green)]:
        m.prism(corners,z,z+h,c,bottom=z==2.72)
    for x,y in corners+ [(-1.24,14.22)]:
        box(x,y,2.74,.12,.15,3.13,green)
    for x in (-3.64,1.13,3.61):
        box(x,13.52,2.73,.19,.26,3.11,"426662")
        if m.detail:
            box(x,13.54,5.42,.27,.32,.24,"547672")
            box(x,13.65,3,.08,.07,2.33,green)
    box(0,13.47,5.88,7.5,.44,.19,green)
    m.prism([(1.21,13.45),(.23,14.38),(-2.74,14.38),(-3.72,13.45)],
            5.88,6.12,metal("49716c"),bottom=True)
    if m.detail:
        for j in range(24):
            box(-3.51+j*.19,13.69,2.4,.095,.08,.12,"927f59")

    # Raised left entry and iron balustrades.
    box(2.44,13.97,2.54,2.41,.85,.18,iron)
    for i in range(14):
        box(2.88,14.52+i*.245,2.54-i*.18,1.49,.245,.18,"625953")
    box(2.88,17.705,0,1.49,.245,.2,iron)
    for x in (2.19,3.57):
        for i in range(14):
            if m.detail or i in (0,4,8,13):
                box(x,14.52+i*.245,2.67-i*.18,.055,.055,1,iron)
        for height in ([3.61,2.92] if m.detail else [3.61]):
            m.beam((x,14.52,height),(x,17.705,height-2.34),.053,iron,6)
        m.beam((x,14.52,2.57),(x,17.705,.23),.095,iron,6)
    for i in range(6):
        box(1.32+i*.16,14.35,2.72,.05,.05,.9,iron)
    box(1.75,14.35,3.59,.94,.075,.08,iron)
