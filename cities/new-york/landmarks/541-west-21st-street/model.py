"""The Frame Building, West Chelsea. X runs down 21st towards Tenth."""
from art import brick, glass, metal, room_window

PLACE = dict(name="The Frame Building", at=[-74.00690291, 40.74741435],
             angle=-29, group="building", replace=[[0, 0, 3, 3]],
             view=[0, -6, 18, 19.52, 49, 18], detail=52)

W, D = 11.586, 14.574
silver = brick("b9b6b2")
side = brick("877871")
stone = "e4d9c7"
bronze = metal("ae6948")
steel = metal("394049")
flashing = metal("73797a")
deck = "d6cfc1"


def build(m):
    # Recess the storefront between short full-depth end piers.
    m.prism([(-W,-D), (-11,-D), (-11,-D+.52), (11,-D+.52),
             (11,-D), (W,-D), (W,D), (-W,D)], 0, 5, side, cap=False)
    m.box(0, 0, 5, 2*W, 2*D, 25.6, side, top=deck)
    front = m.wall((-W,-D), (W,-D))
    front.panel(W, 5, 2*W, 25.6, silver, .035)
    for sign in (-1,1):
        front.panel(W+sign*(W+11)/2, 0, W-11, 1, stone)
        front.panel(W+sign*(W+11)/2, 1, W-11, 4, silver)

    def face(x,z,w,h,t,out):
        assert w > 0 and h > 0
        front.panel(W+x,z,w,h,t,out)

    for j,x in enumerate((-8.25,-2.75,2.75,8.25)):
        # Folded copper liners and narrow glazed strips between portals.
        face(x,.02,4.66,4.96,steel,-.48)
        for s in (-1,1):
            m.box(x+s*2.36,-D+.19,0,.09,.66,4.88,bronze)
        m.box(x,-D+.19,4.88,4.81,.66,.12,bronze)
        if j < 3:
            m.box(x+2.75,-D+.27,.02,.68,.54,4.85,glass("54656b"))
            for z in (1,2.45,4.03):
                face(x+2.75,z,.69,.08,steel,.055)
        for i in range(4):
            u = x+(i-1.5)*1.15
            if j or i >= 2:
                face(u,2.52,1.08,1.58,glass("395467"),-.42)
            if j:
                face(u,.12,1.07,2.31,room_window("486574",u,-D,.12),-.41)
            if m.detail:
                face(u,4.2,1.08,.58,"19242d",-.41)
                for k in range(4):
                    face(u,4.26+.13*k,1.07,.04,steel,-.36)
        if j:
            for s in (-1,1):
                m.box(x+s*.13,-D+.37,.93,.045,.1,.75,stone)
        else:
            face(x-1.71,0,1.08,2.37,"24292c",-.42)
            face(x+.38,1.15,.64,.63,flashing,-.42)
        for f in range(7 if j in (1,2) else 6):
            z = 6.05 + 3.47*f
            tint = room_window(("547591","486880","52708a")[(j+2*f)%3],x,1-D,z)
            m.box(x,-D-.14,z,4.56,.35,2.25,bronze)
            face(x,z+.09,4.38,2.07,tint,.34)
            if m.detail:
                for dx in (-1.095,0,1.095):
                    face(x+dx,z+.09,.055,2.07,steel,.375)
                face(x,z+.05,4.4,.045,stone,.36)
        if m.detail:
            face(x-2.62,5.1,.2,.68,bronze,.1)
            face(x-2.62,8.96,.13,.28,bronze,.1)

    # Twin stair heads with pale recessed-panel outlines and stepped caps.
    for s,w,d,h in ((-1,5.94,4.87,35.2),(1,6.27,4.98,35)):
        x = s*(W-w/2)
        # Separate the stepped street crest from the taller rooftop enclosure.
        m.box(x,-D+d/2+.59,30.6,w,d-1.18,h-30.6,side,top=deck,bottom=False)
        m.box(x,-D+.59,30.6,w,1.18,1.18,silver,top=stone,bottom=False)
        m.box(x,-D+.27,31.78,w*.57,.54,.38,silver,top=stone)
        face(x,30.6,w,1.18,silver,.035)
        face(x,26.65,w-.88,3.46,stone,.08)
        face(x,26.83,w-1.24,3.1,brick("999897"),.12)
        for dx in (-1,1):
            for z in (26.72,29.47):
                u=x+dx*(w/2-.81)
                face(u,z,.57,.57,stone,.16)
                face(u,z+.14,.29,.29,"817c78",.20)
        if m.detail:
            m.box(x,-D+d,31.1,1.22,.14,2.35,flashing)
    m.box(-.165,-D+.12,30.6,10.96,.33,.74,silver,top=stone)
    for z in (29.98,30.48,31.06):
        face(-.165,z,10.89,.13,stone,.11)

    # Old brick on the alley and yard, blind party wall toward 531.
    west = m.wall((-W,D),(-W,-D))
    rear = m.wall((W,D),(-W,D))
    for wall,bays in ((west,(2,4.6,8,11.4,15,18.4,22,25.6,27.64)),
                      (rear,(1.9,4.6,7.35,10.1,13,15.8,18.55,21.3))):
        for f in range(7):
            z=6.12+3.47*f
            for u in bays:
                wall.panel(u,z,1.23,2.04,room_window("394e5a",*wall.pt(u,z)),.05)
                if m.detail:
                    wall.panel(u,z+.96,1.23,.07,steel,.095)
                    wall.box(u,z-.12,1.42,.19,.12,"bab0a0",.07)
    for s in (-1,1):
        m.box(s*(W-.13),2.56,30.6,.26,23.46,.53,side,top=stone)
    m.box(0,D-.14,30.6,2*W,.28,.53,side,top=stone)
    plant(m)


def plant(m):
    # Offset service core, tank saddle and tapered wooden cap.
    m.box(2.43,-.73,30.6,9.84,6.34,4.8,brick("736964"),top=flashing)
    x,y=1.05,-1.25
    n=20 if m.detail else 10
    m.box(x,y,35.4,4.94,4.94,.48,steel)
    m.column(x,y,35.88,2.27,4.38,"a57e5e",n)
    m.column(x,y,40.26,2.39,1.24,"92725b",n,upper=.13)
    for i in range(6 if m.detail else 2):
        m.column(x,y,35.91+i*(.83 if m.detail else 4.15),2.31,.1,steel,n,cap=False)
    m.box(5.44,-.55,35.4,2.33,5,.97,flashing,top="afb6b7")
    for i in range(3):
        m.column(5.44,-2.15+1.6*i,36.37,.66,.13,steel,n)
    for x in (-2.48,2.48):
        m.box(x,-8,30.6,4.29,6,2.66,"8d9090",top="bbb9ab")
        m.column(x,-7.48,33.26,1.65,.84,flashing,n)
        m.column(x,-7.48,34.1,1.43,.09,steel,n)
        m.column(x,-7.48,34.19,.42,.18,"acafad",n)
        if m.detail:
            for i in range(7):
                m.box(x,-11.04,30.91+i*.29,3.96,.12,.11,steel)
    for x,y,w,d,h in ((8.98,-.8,2.7,8.1,2.15),(-9.46,-3.21,2.94,5.55,1.36),
                      (8.96,-7.25,2.6,3.35,1.52)):
        m.box(x,y,30.6,w,d,h,flashing,top="b5bbba")
        if m.detail:
            for k in range(4):
                m.box(x,y+(k-1.5)*d/4,30.6+h,w-.16,.11,.08,steel)
