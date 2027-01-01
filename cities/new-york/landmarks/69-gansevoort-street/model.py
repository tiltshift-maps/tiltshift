"""The stepped R&L / Florent building before the proposed addition."""
from art import brick, metal, glass, window

W, D = 7.895, 23.33
F, B = -D/2, D/2
S = F + 11.08
PLACE = dict(name="69 Gansevoort Street (Former Florent)", group="building",
             at=[-74.00756072, 40.73960297], angle=.377,
             view=[0,-8,3.45,20.95,61,-9], detail=52, frame=365,
             replace=[[0,0,2,2]],
             buildingCut=[[-3.855,0,.18,23.32]])


def build(m):
    red = brick("b76349")
    old = brick("956450")
    zinc = metal("b9b7ac")
    bright = metal("e2dac7")
    iron = metal("514c49")
    shadow = "372f2c"
    # Leave a real pocket behind the right-hand jambs.
    m.box(0,.36,0,W,D-.72,3.7,old,top="aaa59d",bottom=False)
    m.box(-.83,F+.36,0,W-1.66,.72,3.7,red,top="aaa59d",bottom=False)
    m.box(0,(S+B)/2,3.7,W,B-S,2.9,old,top="dfd8c5",bottom=False)

    def front(x,z,w,h,paint,depth=.08,out=0):
        m.box(x,F-out+depth/2,z,w,depth,h,paint)

    # Stainless steel surround, recessed vestibule and separate east door.
    front(0,3.39,W,1.45,red,.38)
    front(0,4.84,W,.085,zinc,.43,.035)
    front(0,3,W,.39,zinc,.46,.04)
    front(0,3.39,W,.115,iron,.54,.09)
    front(0,3.55,W,.74,"12685f",.28,.16)
    for z in (3.505,4.29):
        front(0,z,W,.05,bright,.31,.19)
    for x,w in [(-3.69,.51),(2.14,.31),(3.74,.41)]:
        front(x,0,w,3.04,zinc,.73,.04)
    front(2.92,.015,1.24,.07,"aaa395",.71)
    front(2.92,.08,1.23,2.94,iron,.09,-.65)
    front(2.92,.15,1.04,2.79,zinc,.09,-.59)
    front(2.92,.53,.89,1.65,glass("445059"),.06,-.55)
    front(2.92,2.29,.89,.58,glass("34404b"),.06,-.55)
    front(-1.55,0,3.8,.55,zinc,.14,.05)
    # A single occupied display bay, paired leaves remain dark.
    for x,w,z,pane in [(-2.47,1.84,.54,glass("37505b")),
                       (-.59,1.83,.54,window("455967")),
                       (.79,.81,.05,glass("293e4b")),
                       (1.6,.81,.05,glass("354958"))]:
        front(x,z,w,3.02-z,pane,.06,.075)
        if z < .1:
            front(x,z,w,.4,zinc,.07,.105)
    for x,z,w in [(-1.53,.51,.075),(.35,0,.11),(1.2,0,.075),(1.98,0,.09)]:
        front(x,z,w,3.04-z,bright,.09,.125)
    if m.detail:
        for x in (1.13,1.27):
            front(x,1.14,.035,.45,bright,.11,.215)
        for z in (.49,.56,2.98,3.32):
            front(-1.55 if z<1 else 0,z,3.83 if z<1 else W,.045,bright,.09,.16)
        for i in range(34):
            front(-3.36+.11*i,.045,.025,.41,metal("938e83"),.04,.076)
        for x in (-3.45,2.31,3.53):
            front(x,.03,.045,2.98,bright,.1,.09)
        for x in (-2.18,1.11,3.07):
            front(x,3.56,.025,.72,"205751",.04,.18)
        front(2.92,1.09,.8,.045,bright,.08,-.49)

    # Shallow returns and flashing along both membranes.
    for x in (-3.86,3.86):
        for a,b,z in ((F+.38,S,3.7),(S,B,6.6)):
            m.box(x,(a+b)/2,z,.17,b-a,.19,old,top=zinc)
    for y in (S+.11,B-.11):
        m.box(0,y,6.6,7.54,.22,.36,red,top=iron)
    for side,y in ((-1,S),(1,B)):
        def trim(x,z,w,h,c,offset=.06,d=.08):
            m.box(x,y+side*offset,z,w,d,h,c)
        for i,x in enumerate((-3,-1.21,1.06,2.94) if side<0 else (-3.05,-1.95,.72,2.32)):
            door = side<0 and i==2
            z = 3.77 if door else (3.92 if side<0 else 4.24)
            h = 5.75-z
            pane = window("47565b") if (side,i) in [(-1,1),(1,3)] else glass("37434b")
            trim(x,z,.96,h,shadow,.025)
            trim(x,z+.04,.86,h-.08,"d6ccba",.075)
            trim(x,z+(.24 if door else .11),.61 if door else .72,h-(.34 if door else .2),pane,.122,.045)
            trim(x,5.75,1.1,.16,"a89888",.09,.21)
            trim(x,z-.06,1,.085,iron,.11,.24)
            if m.detail and not door:
                trim(x,z+h*.47,.78,.055,zinc,.16)
    m.box(2.3,B+.05,0,1.28,.13,2.44,iron)
    m.box(2.3,B+.13,.04,1.11,.08,2.31,"afa99d")
    # Bank of paired condenser fans facing the courtyard.
    m.box(.67,B+.41,2.5,3.96,.83,.1,iron)
    for x in (-.6,.67,1.94):
        m.box(x,B+.43,2.6,1.18,.62,1.49,"c8bfae")
        for z in (2.98,3.7):
            m.box(x,B+.76,z,.66,.055,.62,iron)
            if m.detail:
                for j in range(5):
                    m.box(x,B+.8,z-.22+.11*j,.67,.04,.033,zinc)
    for x,y,z in ((2.52,-4,3.7),(2.42,6.44,6.6)):
        m.box(x,y,z,1.04,1.69,.18,iron)
        m.box(x,y,z+.18,.91,1.55,1.04,"c6bfb0")
        m.column(x,y,z+1.22,.33,.04,iron,12)
        if m.detail:
            for j in range(7):
                m.box(x-.47,y,z+.29+.11*j,.045,1.26,.045,iron)
    if m.detail:
        for y in (1.3,2.6,4,5.3):
            m.column(2.3,y,6.6,.105,.39,zinc,8)
        for i in range(9):
            m.box(0,F+1.1+i*1.12,3.71,7.53,.035,.025,"918d85")
