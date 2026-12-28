"""Fitzroy row, looking from West 23rd towards the gardens."""
from art import ashlar, brick, glass, metal, room_window, warm

PLACE = dict(name="Fitzroy Townhouse at 450 West 23rd Street",
             at=[-74.00339997, 40.74713368], angle=-29.06, group="building",
             replace=[[0, 0, 2, 2]], frame=320, view=[.55, 2.2, 11.7, 20.49, 51, -137])

IRON = metal("353335")
BROWN = metal("4a3931")
STONE = "d3bda0"
LIGHT = "f1e0c3"
CREAM = "ede1cd"
BAYS = (-1.78, .55, 2.88)


def build(m):
    box = m.box
    # Interpolate each adjoining wall at the terrace breaks.
    back = [(-3.115,-8.71),(4.214,-8.71),(4.205,-3.39),(-3.104,-3.39)]
    mid = [back[3],back[2],(4.196,2.31),(-3.093,2.31)]
    front = [mid[3],mid[2],(4.188,7.228),(-3.084,7.191)]
    masonry = brick("a67960")
    m.prism(back, 0, 18.4, masonry, "c4ab91")
    m.prism(mid, 0, 21.96, brick("bfaa94"), "cccac1")
    m.prism(front, 0, 2.94, ashlar("dccbb5"))
    m.prism(front, 2.94, 18.92, CREAM, "87756a")

    def pane(x, y, z, w, h, color):
        a,b = x-w/2,x+w/2
        if y > 0:
            a,b = b,a
        m.quad((a,y,z),(b,y,z),(b,y,z+h),(a,y,z+h),color)

    def sash(x, y, z, w, h, ornate=False, barred=False):
        s = 1 if y>0 else -1
        paint = room_window("52616a",x,y,z)
        pane(x,y+s*.044,z-.07,w+.16,h+.15,IRON)
        pane(x,y+s*.068,z,w,h,paint)
        box(x,y+s*.1,z-.15,w+.35,.29,.13,STONE)
        if ornate:
            box(x,y+.1,z+h+.11,w+.4,.30,.24,STONE)
            box(x,y+.14,z+h+.35,w+.53,.41,.10,LIGHT)
            if m.detail:
                box(x,y+.12,z+h+.24,w+.46,.37,.055,"ae937a")
                box(x,y+.09,z+h+.055,w+.26,.27,.07,LIGHT)
        if m.detail:
            pane(x,y+s*.095,z+h*.48,w,.08,IRON)
            pane(x,y+s*.10,z,.043,h,IRON)
            for edge in (-1,1):
                box(x+edge*(w/2+.05),y+s*.07,z-.015,.075,.13,h+.08,BROWN)
            if barred:
                rail(x,y+.23,z,w+.12,h,8)

    def rail(x,y,z,w,h,n):
        for t in (0,h*.76,h):
            box(x,y,z+t,w,.065,.055,IRON)
        for i in range(n+1):
            u=x-w/2+i*w/n
            box(u,y,z,.035,.04,h,IRON)
            if m.detail:
                box(u,y,z+h*.68,.065,.07,.08,BROWN)

    # Glazed walnut doors between stone piers, with a shadowed reveal.
    door = 2.88
    pane(door,7.26,.04,1.68,2.69,"302723")
    box(door,7.42,0,1.81,.54,.105,"b9aa97")
    for sign in (-1,1):
        x = door+sign*.351
        box(x,7.306,.11,.68,.065,2.46,"71462d")
        pane(x,7.35,.37,.47,2.04,glass("413f38"))
        u = door+sign*.85
        box(u,7.37,.06,.32,.37,2.57,STONE)
        box(u,7.4,2.54,.4,.45,.14,LIGHT)
        box(u,7.65,2.15,.14,.16,.23,warm("ffdd94"))
        if m.detail:
            box(x-sign*.28,7.39,.94,.036,.065,.39,metal("d8b074"))
            for z in (2.1,2.38):
                box(u,7.65,z,.19,.2,.05,IRON)
    box(door,7.39,2.68,2.12,.49,.21,STONE)
    box(.55,7.31,2.89,7.26,.34,.15,LIGHT)
    # Shallow segmental heads above the two guarded garden windows.
    for x in BAYS[:2]:
        sash(x,7.22,.51,1.06,1.76,barred=True)
        for i in range(8):
            a,b = i/4-1,(i+1)/4-1
            p,q = x+a*.61,x+b*.61
            m.quad((q,7.30,2.29),(p,7.30,2.29),(p,7.30,2.5-.16*a*a),
                   (q,7.30,2.5-.16*b*b),IRON)
    for x in BAYS:
        for z,w,h in [(3.15,1.11,3.24),(8.02,1.04,2.51),
                      (12.12,1.03,2.06),(15.71,.98,1.55)]:
            sash(x,7.22,z,w,h,True)
        rail(x,7.49,3.09,1.28,.73,9 if m.detail else 4)
        if m.detail:
            for d in (-.61,.61):
                box(x+d,7.37,3.79,.055,.29,.055,IRON)
            pane(x,7.34,5.81,1.1,.06,IRON)

    # Paneled dark wood entablature and paired modillions.
    for z,d,h,c in [(18,.31,.14,BROWN),(18.14,.29,.62,"49352c"),
                    (18.76,.62,.17,IRON),(18.93,.83,.17,BROWN)]:
        box(.55,7.196+d/2,z,7.26,d,h,c)
    for x in (-2.82,-.62,1.72,3.92):
        for dx in (-.108,.108):
            box(x+dx,7.53,17.99,.155,.41,.78,IRON)
            if m.detail:
                box(x+dx,7.62,18.54,.19,.46,.21,BROWN)
                box(x+dx,7.61,18.02,.17,.29,.16,"745441")
    for x in BAYS:
        pane(x,7.51,18.26,1.54,.37,"61483b")

    # Garden elevation and the setback sixth level.
    for x in BAYS:
        for z in (.65,3.87,8.06,12.04,15.52):
            sash(x,-8.71,z,1.14,2.36 if z==3.87 else 1.93)
        for y in (2.31,-3.39):
            sash(x,y,19.12,1.64,2.23)
    for x in (-2.98,4.08):
        box(x,4.75,18.92,.17,4.87,.57,STONE)
        box(x,-6.05,18.4,.17,5.29,.83,STONE)
        box(x,-.54,21.96,.16,5.7,.24,"ede6d6")
    box(.55,-8.62,18.4,7.29,.18,.83,STONE)
    box(.55,7.08,18.92,7.24,.21,.55,BROWN)
    for y in (-3.29,2.21):
        box(.55,y,21.96,6.91,.19,.24,"ece3d7")
    # Rear rectangular skylight and flues beside the central roof edge.
    box(-.53,-6.41,18.4,2.41,1.36,.22,BROWN)
    box(-.53,-6.41,18.62,2.26,1.22,.07,glass("7c8583"))
    if m.detail:
        for x in (-1.1,-.53,.04):
            box(x,-6.41,18.69,.05,1.22,.04,IRON)
        for i in range(13):
            box(.55,2.65+i*.33,18.92,6.88,.028,.019,"604d42")
    box(3.64,-4.02,18.4,.95,.96,2.64,brick("95624b"))
    for x in (3.42,3.87):
        m.column(x,-4.02,21.04,.19,.67,metal("a79d8f"),8)
        m.column(x,-4.02,21.71,.22,.15,IRON,8,upper=.14)
    box(3.5,-.93,21.96,.64,2.52,.16,metal("928d84"))
    for y in (-1.77,-.9):
        m.column(3.5,y,22.12,.23,.08,IRON,8)
    # Short front garden enclosure with the entry walk open.
    box(-.93,9.02,0,4.10,3.27,.16,"685545")
    rail(-.93,10.65,.16,4.14,.88,26 if m.detail else 10)
    for x in (-2.99,1.13,3.97):
        for z in (.18,1.04):
            box(x,9.04,z,.07,3.3,.065,IRON)
        for i in range(17 if m.detail else 5):
            box(x,7.44+i*(.2 if m.detail else .8),.1,.04,.04,.96,IRON)
    m.column(1.13,10.65,.1,.067,1.87,IRON,8)
    m.column(1.13,10.65,1.97,.116,.32,warm("ffe4ad"),8,upper=.18)
    m.column(1.13,10.65,2.29,.21,.16,IRON,8,upper=.04)
