"""Former industrial loft on North Sixth. Local +x runs toward the Music Hall."""
from art import brick, glass, metal, room_window

F = -14.25943
PLAN = [(-11.344,F), (11.35151,F), (11.3504,-10.56525), (11.34344,13.11668),
        (11.34312,14.25966), (8.6231,14.25959), (-11.35241,14.25958), (-11.34753,-2.26369)]
PLACE = dict(name="70 North 6th Street", at=[-73.96160874,40.71905389],
             group="building", angle=140.455255, view=[0,-9.5,4.6,20.48,49,-167],
             frame=350, detail=52, replace=[[0,0,3,3]],
             buildingCut=[[(10.65,-13.68),(11.351,-13.68),(11.343,14.259),(10.65,14.259)]])

red = brick("b66247")
iron = metal("303237")
limestone = "c2ab8f"


def build(m):
    box = m.box
    # Deep shop glazing behind a pierced street wall.
    m.prism(PLAN, 4.08, 9.38, red, cap="c4b6a3")
    m.prism([(-11.345,F+.42),(11.351,F+.42),*PLAN[2:]], 0, 4.08, brick("875344"), cap=False)

    def trim(x,z,w,h,tint,depth=.12,out=.03):
        box(x,F-out,z,w,depth,h,tint)

    def pane(x,y,z,w,h,tint):
        a,b=x-w/2,x+w/2
        m.quad((a,y,z),(b,y,z),(b,y,z+h),(a,y,z+h),tint)

    openings = [(-10.62,-9.9,2.45),(-8.96,-3.54,4.08),(-3.04,-.46,3.54),
                (2.27,9.32,3.54),(9.85,10.74,2.34)]
    last=-11.344
    for a,b,h in openings:
        trim((last+a)/2,0,a-last,4.08,red,.42,-.21)
        if h<4.08:
            trim((a+b)/2,h,b-a,4.08-h,iron if h>3 else red,.42,-.21)
        if h<3:
            trim((a+b)/2,0,b-a,h,iron,.10,-.25)
            if m.detail:
                trim(a+.16,1,.055,.29,limestone,.08,-.16)
                trim((a+b)/2,2.85,.42,.18,iron,.23,.07)
        last=b
    trim((last+11.351)/2,0,11.351-last,4.08,red,.42,-.21)

    # Three shop openings. Doors recess a further step between metal returns.
    for x,w,h,doors in [(-6.25,5.42,4.08,True),(-1.75,2.58,3.54,True),
                        (3.47,2.4,3.54,False),(5.8,2.26,3.54,True),(8.125,2.39,3.54,False)]:
        tint=room_window("47616a",x,-14.3,.4)
        dw=2.17 if doors else w
        pane(x,F+.10,2.51,w,h-2.51,tint)
        pane(x,F+.29 if doors else F+.10,.09,dw,2.42,tint)
        trim(x,2.45,w,.115,iron,.23,-.09)
        trim(x,0,w,.10,iron,.37,-.17)
        for side in [-1,1]:
            trim(x+side*(w/2-.04),0,.08,h,iron,.17,-.075)
            if doors:
                pane(x+side*(w+dw)/4,F+.10,.09,(w-dw)/2,2.42,tint)
                trim(x+side*dw/2,0,.10,h,iron,.31,-.15)
                if m.detail:
                    trim(x+side*.12,.65,.038,1.12,metal("c1ad88"),.08,-.18)
            elif m.detail:
                trim(x+side*w*.24,0,.046,h,iron,.10,-.065)
        if doors:
            trim(x,0,.09,2.47,iron,.13,-.25)
            trim(x,0,dw,.23,iron,.12,-.25)
            trim(x,2.27,dw,.18,iron,.15,-.25)

    # Shallow segmental arches with two courses of contrasting headers.
    for i,x in enumerate([-9.85,-7.85,-4.7,-2,.4,2.8,5.2,7.6,10]):
        z=4.9 if i<3 else 5.1
        head=6.96 if i<3 else 7.47
        tint=room_window(("506878","435669","637888")[i%3],x,-14.3,z)
        pane(x,F-.035,z,1.16,head-z,iron)
        pane(x,F-.065,z+.075,1.01,head-z-.15,tint)
        trim(x,z-.105,1.34,.115,limestone,.23,.075)
        trim(x,(z+head)/2,.99,.065,iron,.07,.091)
        if m.detail:
            for j in range(11):
                def arch(k,r):
                    t=k/5.5-1
                    return x+t*(.57+r*.23),F-.085,head+.125*(1-t*t)+r*.215
                m.quad(arch(j,0),arch(j+1,0),arch(j+1,1),arch(j,1),
                       ("964530","c47654","ad5237")[j%3])
                m.tri((x,F-.085,head),arch(j+1,0),arch(j,0),iron)
            trim(x,head-.12,1.08,.066,iron,.08,.09)
    trim(0,7.98,22.65,.105,brick("a64e38"),.20,.07)
    trim(0,8.76,22.66,.16,red,.28,.11)
    if m.detail:
        for i in range(10):
            x=-10.08+i*2.24
            for row in range(3):
                trim(x,8.15+row*.2,.18+row*.18,.20,red,.18,.05)
        # Blank projecting circular shop sign and its bracket.
        trim(-9.37,3.23,.085,.09,iron,.75,.36)
        m.beam((-9.44,F-.67,3.2),(-9.30,F-.67,3.2),.325,iron,16)
        for x in (-8.1,-1.8,1.6,8.55):
            trim(x,4.43,.065,.06,iron,.36,.16)
            trim(x,4.38,.23,.09,iron,.14,.33)

    # Crenellated street coping, low perimeter flashing and pale roof curbs.
    for i in range(13):
        w=22.68/13
        x=(i-6)*w
        z=9.56 if i%2==0 or i==9 else 9.39
        if z>9.4:
            box(x,F+.16,9.38,w,.32,z-9.38,red)
        box(x,F+.13,z,w,.43,.08,metal("706964"))
    for side in [-1,1]:
        box(11.23*side,.16,9.38,.2,28.12,.16,"938577")
    box(0,14.13,9.38,22.65,.22,.19,"938577")
    for x in [-4.9,5.45]:
        for y in [-6.4,7.7]:
            box(x,y,9.38,2.35,3.13,.24,"978979")
            box(x,y,9.62,2.43,3.21,.09,"ded3bd")
            if m.detail:
                box(x,y,9.71,2.18,2.96,.04,"bfb49e")
    box(-4.9,-6.4,9.71,1.62,1.82,.84,metal("948d80"))
    box(-4.9,-6.4,10.55,1.78,1.95,.10,"d6cdbd")
    for x,y in [(-4.9,-6.39),(-4.9,7.7),(8.6,-10.7),(-2.4,-2),(3.5,10.55)]:
        base=10.65 if y==-6.39 else 9.75 if y==7.7 else 9.38
        m.column(x,y,base,.36,.32,metal("797571"),10)
        m.column(x,y,base+.32,.45,.12,"b2a99a",10)
        if m.detail or base>10:
            m.column(x,y,base+.44,.32,.035,iron,10)
    if m.detail:
        for x in range(-10,11,2):
            box(x,.12,9.38,.037,27.67,.022,"ac9f8c")
        for j in range(5):
            box(-4.9,-7.34,9.84+j*.13,1.34,.09,.055,iron)
