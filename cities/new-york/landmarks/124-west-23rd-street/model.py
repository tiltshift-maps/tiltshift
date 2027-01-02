"""Citizen, looking south across West 23rd. Local east is screen left."""
from art import brick, metal, glass, room_window

PLACE = dict(name="Citizen", at=[-73.9939298, 40.74306216], angle=-29,
             group="building", view=[0, 9, 24, 19.04, 43, -178],
             replace=[[0, 0, 4, 4]])

buff = brick("c19375")
party = "c3b8a8"
zinc = metal("79858a")
frame = metal("39454c")
stone = "ddcbb1"
roof = "878787"
E, W, F = 7.72, -7.69, 15.735


def build(m):
    def box(x,y,z,w,d,h,c):
        assert min(w,d,h) > .025
        m.box(x,y,z,w,d,h,c)

    # Preserve the oblique rear lot edge. Accommodate the three heights
    # of the existing west neighbor only where they reach this lot.
    for z,h,x,y in [(0,.8,-7.14,-14.66),(.8,4.6,-7.14,-3.08)]:
        ring = [(W,-15.94),(E,-15.52),(E,F),(W,F),(W,15),
                (x,15),(x,y),(W,y)]
        m.prism(ring,z,h,stone,roof if h==4.6 else False)
    for z,h,x in [(4.6,11.5,-7.14),(11.5,14.4,-7.13),(14.4,34.9,W)]:
        ring = [(W,-4.99),(E,-4.99),(E,F),(W,F)]
        if x!=W:
            start = -3.08 if z<11 else 1.07
            ring += [(W,15),(x,15),(x,start),(W,start)]
        m.prism(ring,z,h,buff,roof,bottom=z>4.6)
    # Stepped terraces behind and in front of the upper apartments.
    box(.015,5.48,34.9,15.41,14.9,18,buff)
    box(5.505,14.3325,34.9,4.43,2.805,2.5,buff)
    box(-.25,-6.03,4.6,7.81,2.08,28.8,party)
    for x,w,h in [(-5.55,4.28,36.4),(-.195,6.43,43.6),(5.37,4.7,35.6)]:
        box(x,-3.48,34.9,w,3.02,h-34.9,party)
    # Light west return, sparse punched lights and a narrow brick reveal.
    for x,d,z in [(W,-.05,14.4)]:
        box(x+d*.4,3.52,z,.08,16.9,34.87-z,party)
        box(x+d*.4,4.63,34.9,.08,13.14,17.95,party)
        for j in range(15):
            sill=5+j*3.03
            if sill<z: continue
            ys=[11.64] if j<10 else [11.55]
            if j<10: ys.append(4.3)
            elif j<12: ys.extend([1.5,3.5])
            else: ys.append(7.1)
            for y in ys:
                box(x+d*1.4,y,sill,.13,.68,1.52,room_window("405562",x,y,sill))

    def pane(x,y,z,w,h,n,side=1):
        # One occupancy decision per room including its transom.
        color=room_window("537587" if w>2 else "405865",x,y,z)
        box(x,y+side*.044,z,w,.14,h,color)
        if m.detail:
            for i in range(1,n):
                box(x-w/2+i*w/n,y+side*.136,z+.02,.065,.07,h-.04,frame)
            box(x,y+side*.161,z+h-.52,w+.04,.065,.072,zinc)
            box(x,y+side*.085,z-.085,w+.13,.22,.09,stone)

    # Ten regular rows and four taller rows straddling the setback.
    for j in range(14):
        upper=j>=10
        y=12.93 if upper else F
        z=4.6+3.03*j if not upper else 35.35+4.32*(j-10)
        for x in (-4.9,4.9):
            pane(x,y,z+.43,1.84,2.08 if upper else 1.86,2)
            if m.detail:
                box(x,y+.04,z+2.63 if upper else z+2.4,2.05,.16,.23,brick("98654b"))
        if j in (10,11):
            continue
        floor=4.32 if upper else 3.03
        box(0,y+.035,z,5.38,.11,floor-.03,frame)
        for x in (-1.32,1.32):
            pane(x,y+.081,z+.29,2.59,floor-.68,3)
        if j==9: continue
        for k in range(4 if m.detail else 1):
            b=z+floor-.62+k*.167
            box(0,y+.36,b,5.55,.66,.077 if m.detail else .23,zinc)
            if m.detail or k==0:
                for sign in (-1,1):
                    box(sign*4.41,y+.056,b,3.17,.15,.068,stone)
        if m.detail:
            for t in range(-3,4):
                box(.87*t,y+.48,z+floor-.79,.052,.25,.77,frame)

    # Tall glazed oriel spans two upper levels.
    box(0,12.95,41.7,5.38,.14,2.28,frame)
    for x in (-1.32,1.32):
        pane(x,13.01,41.88,2.59,1.96,3)
    box(.25,14.29,35.01,6.08,2.89,6.69,zinc)
    for z in (35.28,38.42):
        for x in (-1.15,1.65):
            pane(x,F,z,2.72,3,3)
    for x in (-2.79,3.29):
        box(x,14.31,35.32,.12,2.43,5.99,glass("506b79"))
    box(.01,15.79,34.58,15.39,.67,.21,frame)
    for x in (-5.16,5.18):
        box(x,12.93,52.05,5.05,.29,.78,zinc)

    # Rusticated pale base, utility door, lobby canopy and retail glazing.
    for x,w in [(6.65,1.9),(-6.53,2.21)]:
        for i in range(7 if m.detail else 1):
            box(x,F+.05,1.45+i*.32,w,.23,.29 if m.detail else 2.2,stone)
    box(6.65,F+.16,.04,1.04,.11,2.48,metal("716c62"))
    for i in range(8):
        x=-4.75+i*1.36
        pane(x,F,.16,1.29,3.09,2 if i>=6 else 1)
    box(0,F+.09,3.32,11.29,.31,.52,zinc)
    box(4.31,F+.7,3.19,2.7,1.53,.17,metal("b6ab98"))
    for i in range(3):
        box(0,F+.05,3.93+i*.19,15.33,.28,.11,stone)

    # Rear fenestration and recessed terrace edges.
    for j in range(14):
        z=5.04+j*3.04 if j<10 else 35.52+(j-10)*4.29
        for x in (-5.35,-1.93,1.59,5.24):
            y=-7.07 if j<9 and abs(x)<3 else -4.99
            if j>=10 and (abs(x)>3 or j>=12): y=-1.97
            pane(x,y,z,2.36,2.12,2,-1)
    for z,y,w,x in [(33.4,-7,7.25,-.49),(43.6,-4.9,6.26,-.2),
                    (36.4,-4.87,4.1,-5.55),(35.6,-4.88,4.52,5.37),
                    (34.9,15.62,4.71,-5.23),(37.4,15.62,4.21,5.51)]:
        box(x,y,z+.91,w,.09,.085,frame)
        for i in range(5):
            box(x+w*(i/4-.5),y,z-.03,.075,.075,.95,zinc)
    # Roof membrane, parapets and dogleg mechanical headhouse.
    box(.01,5.45,52.86,15.1,14.48,.09,roof)
    for x in (-7.57,7.59):
        box(x,5.48,52.89,.18,14.9,.39,stone)
    for y in (-1.86,12.82):
        box(0,y,52.89,15.05,.19,.39,stone)
    dog=[(-1.55,4.38),(-.55,4.38),(-.55,3.4),(5.06,3.4),
         (5.06,1.56),(E,1.56),(E,9.1),(-1.55,9.1)]
    m.prism(dog,52.9,56.6,party,"bdbab0")
    for x,y in [(-4.6,2),(-4.6,5.28),(2,10.86),(-1.4,.17)]:
        box(x,y,52.93,2.43,1.92,1.07,zinc)
        if m.detail:
            for t in (-.55,.55):
                m.column(x+t,y,53.98,.46,.14,frame,12)
                m.column(x+t,y,54.1,.21,.08,zinc,8)
    if m.detail:
        for i in range(5):
            box(1.45,9.12,53.65+i*.31,4.12,.16,.17,frame)
        for i in range(3):
            box(-5+i*4,-12,4.57,2.7,1.7,.36,zinc)
