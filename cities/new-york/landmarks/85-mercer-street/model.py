"""85–87 Mercer. Local x increases along Mercer toward Spring Street."""
from art import brick, glass, metal, room_window

PLACE = dict(name="85–87 Mercer Street", at=[-74.00022677, 40.72307231],
             angle=57.2554, group="building", view=[0, -5, 13, 19.53, 37, -99],
             detail=52, replace=[[0, 0, 2, 2]])

F = -14.707
W = 15.25
ivory = "f4e8d5"
cream = "dfceb7"
shadow = "a69481"
iron = metal("998d7e")
slate = "584f4a"


def build(m):
    box = m.box
    fine = m.detail
    # Main roof and lower tail have a common wall at y=12.22.
    box(0, (F+12.22)/2, 0, W, 12.22-F, 24.6, brick("ae795e"),
        top="766e68", bottom=False)
    box(0, 13.4635, 0, W, 2.487, 8, brick("a57d69"), top="89827b", bottom=False)
    for s in (-1, 1):
        box(s*7.51, -1.24, 24.6, .22, 26.9, .47, "baa797")
        box(s*7.51, 13.46, 8, .22, 2.48, .35, "baa797")
    box(0, 12.11, 24.6, 14.8, .22, .38, cream)
    box(0, 14.59, 8, 14.8, .22, .35, cream)

    # Registered roof polygon with a bite on the north side.
    pent = [(x+.71, y+.61) for x,y in [
        (-4.66,-7.03),(3.21,-7.02),(3.13,-3.21),(1.05,-3.21),
        (1.01,1.59),(4.13,1.59),(4.11,7.75),(3.07,7.75),
        (3.07,6.93),(-3.57,6.97),(-3.55,3.71),(-4.68,3.73)]]
    m.prism(pent, 24.6, 28, "86776e", cap="ede5d6")
    m.prism([(-3.69,-6.16),(3.62,-6.16),(3.62,-2.84),
             (1.48,-2.84),(1.48,1.94),(-3.69,1.94)],28,28.09,"526251",cap="445443")
    for x in (-2.9,-1, .9, 2.8):
        box(x,-6.47,25,1.7,.12,2.52,room_window("48616a",x,-6.47,25))
    box(-1.65,5.2,28,2.3,3,.24,slate)
    box(-1.65,5.2,28.24,2,2.72,.18,glass("879899"))
    for x,y,z in [(1,6,28),(2.7,5.7,28),(2.7,3.7,28),(-5.6,7,24.6),
                  (5.83,-6,24.6),(5.83,-8.2,24.6),(-4,-10.5,24.6)]:
        box(x,y,z,1.32,1.63,.68 if fine else .79,"c1b9ac")
        if fine:
            m.column(x,y,z+.68,.49,.06,slate,8)
            m.column(x,y,z+.74,.16,.05,cream,6)
    if fine:
        for y in (4.6,5.3,6):
            box(-1.65,y,28.42,2.06,.055,.05,cream)
        for x in (-6.8,6.8):
            box(x,1,24.6,.32,16,.25,"99928b")

    def trim(x,z,w,h,d,color=ivory):
        if d <= .2 or (w < 1 and d <= .24):
            pane(x,F-d,z,w,h,color)
        else:
            box(x,F-d/2,z,w,d,h,color)

    def pane(x,y,z,w,h,color):
        half = w/2 if y<0 else -w/2
        m.quad((x-half,y,z),(x+half,y,z),(x+half,y,z+h),(x-half,y,z+h),color)

    # Rear loft openings above the low roof.
    for z in (8.45,12.8,17.05,21.05):
        for j in range(6):
            x = (j-2.5)*2.34
            pane(x,12.26,z,1.44,2.83,room_window("455965",x,12.26,z))
            if fine:
                box(x,12.31,z-.13,1.68,.23,.14,"c7ab92")
                pane(x,12.31,z+1.43,1.44,.08,slate)
                pane(x,12.29,z+2.84,1.64,.19,"885746")

    box(0,F-.03,0,W,.06,24.65,cream)
    # Two shop fronts divided by a square pier. The last opening is service access.
    for i in range(8):
        x = (i-3.5)*1.82
        door = i in (0,2,5,6)
        z = .85 if door else 1.06
        pane(x,F-.1,z,1.59,4.27-z,room_window("394851",x,F,z))
        trim(x,3.27,1.64,.13,.17)
        if i==7:
            trim(x,.16,1.58,3.08,.18)
        if fine:
            trim(x,z, .11 if door else .045,3.27-z,.19)
            if door:
                for dx in (-.39,.39):
                    trim(x+dx,.34,.62,.4,.15,cream)
                    trim(x+dx,.39,.53,.3,.17)
                trim(x+.13,1.16,.055,.42,.25,iron)
            elif i!=7:
                trim(x,.18,1.45,.76,.13,slate)
                for j in range(9):
                    trim(x+(j-4)*.16,.18,.035,.76,.16)
                trim(x,2.17,1.58,.05,.16)
            else:
                for j in range(7):
                    trim(x,2.48+j*.1,1.48,.052,.21,iron)
    for x in (-5.46,-1.82,5.46):
        trim(x,0,3.5,.16,.87,slate)
        trim(x,.16,3.5,.12,.53,iron)
    for i in range(-4,5):
        x = i*1.82
        if i in (-4,0,4):
            trim(x,0,.49,4.45,.37)
        else:
            m.column(x,F-.26,.12,.157,4.2,ivory,8)
            if fine:
                m.column(x,F-.26,0,.21,1.14,cream,10)
                for z in (.08,1.09,4.02):
                    m.column(x,F-.26,z,.226,.09,ivory,10)
                m.column(x,F-.26,4.11,.17,.22,cream,8,.29)
                trim(x,4.33,.57,.12,.54)

    # Decreasing floor heights, baluster apron at the piano nobile.
    levels = [(5.94,10.12),(11.17,14.85),(15.89,19.13),(20.17,23.23)]
    for k,(z,t) in enumerate(levels):
        for i in range(8):
            x = (i-3.5)*1.82
            tint = ("475964","64737a","384b5b","526071")[(i*3+k+i//3)%4]
            pane(x,F-.12,z,1.48,t-z,room_window(tint,x,F,z))
            trim(x,(z+t)/2,1.52,.092,.18,"857b71")
            if fine:
                trim(x,z,.043,t-z,.166,"999288")
                for dx in (-.76,.76):
                    trim(x+dx,z,.064,t-z,.2,shadow)
                trim(x,t,1.57,.105,.23)
                if not k:
                    trim(x,5.34,1.5,.46,.14,slate)
                    for j in range(8):
                        b=x+(j-3.5)*.18
                        trim(b,5.34,.081,.46,.24)
                        trim(b,5.54,.138,.16,.28)
        for j in range(-4,5):
            x=j*1.82
            if j in (-4,0,4):
                trim(x,z-.22,.425,t-z+.45,.35)
            else:
                m.column(x,F-.245,z,.151,t-z,ivory,6 if fine else 5)
            if fine:
                for base,w,h,d in [(z-.2,.45,.26,.43),(z+.06,.38,.1,.42),
                                    (t-.17,.39,.11,.43),(t-.06,.5,.17,.47)]:
                    trim(x,base,w,h,d)
                if k:
                    trim(x,z+.22,.22,.27,.41,cream)
                    trim(x,z+.28,.115,.15,.44)
        trim(0,z-.22,W,.21,.41)
        trim(0,t+.14,W,.22,.3)
        if fine:
            trim(0,t+.36,W,.09,.39,shadow)
            trim(0,t+.45,W,.095,.46)
    for base,d in [(4.47,.54),(23.78,.79)]:
        trim(0,base,W,.29,.34,cream)
        trim(0,base+.53,W,.18,d)
        trim(0,base+.71,W,.13,d+.12,cream)
        if fine:
            for i in range(35):
                trim((i-17)*.425,base+.26,.17,.27,d-.06)
            for s in (-1,1):
                trim(s*7.3,base-.08,.48,.85,d+.04)
    # Center iron escape, parallel diagonal flights with open balustrades.
    decks = [5.81,11.04,15.76,20.04,24.68]
    for i,z in enumerate(decks[:-1]):
        rise=decks[i+1]-z
        trim(0,z-.12,4.05,.12,1.64,iron)
        box(0,F-1.59,z+.93,4.06,.07,.073,iron)
        for j in range(19 if fine else 5):
            x=-2+4*j/(18 if fine else 4)
            pane(x,F-1.61,z,.046,.94,iron)
        for s in (-1,1):
            box(s*2,F-1,z+.93,.06,1.18,.07,iron)
            if fine:
                m.beam((s*1.65,F-.28,z-.91),(s*1.65,F-1.5,z-.12),.048,iron,4)
        for y in (-1.39,-.77):
            m.beam((-1.46,F+y,z),(1.46,F+y,z+rise),.084,iron,4)
            m.beam((-1.46,F+y,z+.84),(1.46,F+y,z+rise+.84),.041,iron,4)
        if fine:
            for j in range(1,17):
                x=-1.46+2.92*j/17
                step = z+rise*j/17
                m.quad((x-.095,F-1.39,step),(x+.095,F-1.39,step),
                       (x+.095,F-.77,step),(x-.095,F-.77,step),iron)
                if j%2==0:
                    pane(x,F-1.41,z+rise*j/17,.042,.84,iron)
    box(1.46,F-.765,24.64,.81,1.53,.085,iron)
