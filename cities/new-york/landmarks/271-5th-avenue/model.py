"""Fifth Avenue walk-up. Local +Y runs from the avenue to the back lot."""
from art import brick, glass, metal, room_window

PLACE = dict(name="271 Fifth Avenue", at=[-73.98637489, 40.74539567],
             group="building", angle=-118.974137, replace=[[0, 0, 2, 2]],
             frame=320, view=[0, -14.7, 9.35, 21.02, 50, 124])

F = -15.49
W = 4.254
STEP = 5.79


def build(m):
    rose = "A47162"
    party = brick("957262")
    iron = metal("353638")
    bronze = metal("675348")
    edge = metal("837970")
    stone = "DECDB3"
    sill = "C0977F"
    roof = "C7C6BC"

    def box(x, y, z, w, d, h, paint):
        assert min(w, d, h) > .025
        m.box(x, y, z, w, d, h, paint)

    def face(x, out, z, w, h, paint):
        assert min(w, h) > .025
        a, b, y = x-w/2, x+w/2, F-out
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), paint)

    # Single stepped section. The residential vestibule cuts into the plinth.
    plan = [(-W,F), (1.93,F), (1.93,F+.87), (3.57,F+.87),
            (3.57,F), (W,F), (W,15.49), (-W,15.49)]
    m.prism(plan, 0, 3.1, party, cap=False)
    box(0, 0, 3.1, 2*W, 30.98, 11, party)
    m.box(0, (F+STEP)/2, 14.1, 2*W, STEP-F, 4.6, party,
          top=roof, bottom=False)
    face(0, .025, 6.55, 8.5, 11.81, rose)

    # Pale shop surround, polished jambs and recessed separate stair door.
    face(-1.37, .035, 0, 5.68, 6.55, bronze)
    face(2.77, .04, 3.1, 2.8, 3.45, stone)
    for x, width in [(1.65,.56), (3.87,.60)]:
        face(x, .04, 0, width, 3.1, stone)
    for x in (-4.07,4.07):
        box(x, F-.045, 0, .26, .16, 6.55, "754B41")
    for i in range(3):
        box(2.75, F+.33+i*.105, .16*i, 1.61, 1.06-.21*i, .16, "B8AB97")
    box(2.75, F+.825, .48, 1.48, .12, 2.6, iron)
    if m.detail:
        for x in (2.45,3.05):
            face(x, -.747, .67, .51, 2.15, bronze)
            for j in range(5):
                face(x, -.726, .77+j*.40, .39, .31, iron)
        for x in (1.64,3.79):
            box(x, F-.14, 2.54, .19, .25, .37, "FFE3AC")
            for z in (2.47,2.91):
                box(x, F-.13, z, .26, .31, .07, iron)

    # Two-storey glass bay and folded dark awning.
    box(-1.32, F-.06, .05, 4.81, .18, 6.36, iron)
    for j in range(4):
        x = -3.06+j*1.16
        pane = room_window("536263", x, F, .57)
        face(x, .177, .57, 1.055, 1.78, pane)
        face(x, .18, 2.49, 1.055, 3.72, glass("53666A"))
        if m.detail:
            face(x, .21, .13, .97, .35, bronze)
            for z in (1.89,4.97):
                box(x, F-.188, z, 1.08, .085, .055, iron)
            box(x+(.43 if j%2 == 0 else -.43), F-.22, 1.02, .045, .15, .44, "CDAC77")
    for x in (-3.83,1.19):
        box(x, F-.115, 0, .19, .26, 6.46, bronze)
        if m.detail:
            for dx in (-.055,.055):
                face(x+dx,.26,.1,.045,2.45,edge)
    box(0,F-.15,6.42,8.46,.38,.22,iron)
    box(-1.36,F-.71,6.24,5.61,1.49,.24,iron)
    box(-1.36,F-1.44,6.15,5.67,.13,.42,"292D37")
    if m.detail:
        for i in range(26):
            face(1.58+i*.099,.36,6.45,.045,.16,edge)

    # Three ranks of segmental heads with paired sash lights.
    for row, z in enumerate((7.21,10.88,14.54)):
        for col, x in enumerate((-2.75,0,2.75)):
            h = (2.48,2.38,2.06)[row]
            pane = room_window(("51616A","566368","485863")[col], x, F, z)
            face(x,.06,z,1.45,h,iron)
            face(x,.086,z+.095,1.25,h-.13,pane)
            box(x,F-.115,z-.125,1.59,.29,.125,sill)
            face(x,.126,z+h*.51,1.31,.083,bronze)
            for i in range(4):
                a = x-.745+i*.3725
                b = a+.3725
                za = z+h+.135*(1-((a-x)/.745)**2)
                zb = z+h+.135*(1-((b-x)/.745)**2)
                y = F-.114
                m.quad((a,y,z+h-.04),(b,y,z+h-.04),(b,y,zb+.065),(a,y,za+.065),bronze)
                if m.detail:
                    m.beam((a,y,za+.09),(b,y,zb+.09),.052,"825044",5)
            if m.detail:
                for dx in (-.68,.68):
                    box(x+dx,F-.07,z+.01,.085,.19,h-.02,"684B40")
                if (row,col) in ((0,1),(2,1)):
                    box(x,F-.29,z+.04,.88,.49,.44,"D4CDBD")
                    for j in range(5):
                        face(x,.551,z+.11+j*.059,.68,.03,iron)

    # Projecting pressed-metal cornice, paired consoles and dentils.
    for z, depth, height, paint in [(17.32,.21,.12,bronze),(17.44,.29,.59,iron),
                                    (18.03,.5,.17,bronze),(18.20,.69,.27,iron),
                                    (18.47,.76,.10,edge)]:
        box(0,F-depth/2+.015,z,8.47,depth+.05,height,paint)
    for x in (-3.99,-1.47,1.47,3.99):
        box(x,F-.23,17.04,.29,.52,1.13,iron)
        if m.detail:
            box(x,F-.31,17.78,.37,.65,.39,bronze)
            box(x,F-.215,16.88,.21,.47,.16,bronze)
            box(x,F-.49,17.25,.16,.09,.46,edge)
    if m.detail:
        for j in range(35):
            box(-4.08+.24*j,F-.45,17.94,.11,.18,.15,iron)

    # Windows facing the rear drop and a weathered lower membrane.
    for x in (-2.62,0,2.62):
        box(x,STEP+.015,14.87,1.4,.11,2.25,bronze)
        box(x,STEP+.07,14.98,1.22,.065,2.02,room_window("55616B",x,STEP,14.98))
        if m.detail:
            box(x,STEP+.09,15.95,1.28,.11,.08,iron)
            box(x,STEP+.08,14.76,1.55,.29,.11,sill)
    box(0,10.66,14.09,8.38,9.6,.05,"706F6C")
    for z, start, end in [(18.7,F,STEP),(14.1,STEP,15.49)]:
        for x in (-4.13,4.13):
            box(x,(start+end)/2,z,.21,end-start,.24,edge)
        for y in (start+.105,end-.105):
            box(0,y,z,8.05,.21,.24,edge)
    box(0,-14.83,18.7,8.02,.45,.16,"999890")
    for y, z in ((-.9,18.7),(12.9,14.14)):
        box(-.66,y,z,2.41,1.14,.23,edge)
        box(-.66,y,z+.23,2.24,.98,.09,glass("586369"))
        if m.detail:
            for x in (-1.28,-.66,-.04):
                box(x,y,z+.32,.065,1,.055,edge)
    for x,y,w,d,h in [(-2.9,-4.2,1.11,1.48,.74),(-1.32,-3.98,1.17,1,.59),
                      (2.84,4.22,1.62,1.04,.85)]:
        box(x,y,18.7,w,d,h,"ABA99E")
        m.column(x,y,18.7+h,.39,.09,iron,10)
        m.column(x,y,18.79+h,.12,.055,edge,8)
        if m.detail:
            for j in range(4):
                box(x,y-d/2,18.81+j*.1,w*.81,.07,.047,bronze)
    if m.detail:
        for x,y in ((-3.63,-1.28),(1.83,-3.2),(3.68,2.71)):
            m.column(x,y,18.7,.14,.57,bronze,8)
            m.column(x,y,19.27,.21,.12,edge,8)
