"""18 East 23rd Street. Local north faces Madison Square Park."""
from art import glass, metal, room_window, brick

PLACE = dict(name="18 East 23rd Street", at=[-73.98824308, 40.7406676],
             angle=-28.93, group="building", view=[0, 13, 11, 20.42, 64, -143],
             detail=52, replace=[[0, 0, 2, 2]])

W, F, STEP = -3.832, 15.515, -3.75
BLUE, IRON, EDGE = "5378b5", metal("202936"), metal("495565")
ROOF, COPING = "787678", "b3b1ac"


def east(y):
    # The built One Madison podium diverges slightly from the city outline.
    return 3.855 + .116 * (y + 15.636) / 31.108


def build(m):
    box = m.box
    side = brick("95786b")
    court = [(2.662,-8.641),(-2.029,-8.754),(-2.103,-5.539),(2.587,-5.425)]
    low = [(W,-16.381),(3.868,-16.381),(3.855,-15.636),(east(STEP),STEP),(W,STEP)]
    for a,b in zip(low,low[1:]+low[:1]):
        if a[1] != STEP or b[1] != STEP:
            m.quad((*a,0),(*b,0),(*b,7.2),(*a,7.2),side)
    m.sides(court, 0, court, 7.2, "75675f")
    m.cap(low, 7.2, ROOF, [court])
    for ring in (low, court):
        for a,b in zip(ring,ring[1:]+ring[:1]):
            if a[1] == b[1] == STEP:
                continue
            wall = m.wall(a,b)
            wall.box(wall.length/2,7.2,wall.length,.13,.27,COPING,out=-.07)
    # Front wall recessed behind the blue surround.
    high = [(W,STEP),(east(STEP),STEP),(east(F-.26),F-.26),(W,F-.26)]
    m.cap(high,19.91,ROOF)
    for a,b in zip(high,high[1:]+high[:1]):
        base = 7.2 if a[1] == b[1] == STEP else 0
        m.quad((*a,base),(*b,base),(*b,19.91),(*a,19.91),side)
    for x in (W+.1,3.78):
        box(x,5.72,19.91,.19,18.94,.42,COPING)
    box(0,STEP+.1,19.91,7.68,.2,.4,COPING)
    for z in (8.15,11.55,14.85,17.7):
        for x in (-2.55,-1.02,1.03,2.56):
            box(x,STEP-.04,z,1.02,.08,1.77,room_window("566675",x,STEP,z))
            if m.detail:
                box(x,STEP-.1,z-.09,1.18,.21,.1,COPING)
                box(x,STEP-.1,z+.9,1.02,.06,.07,IRON)

    # Broad painted spandrels between four recessed window banks.
    def front(x,z,w,h,color,depth=.26,out=0):
        box(x,F+out-depth/2,z,w,depth,h,color)

    for x,w in [(-3.445,.774),(3.53,.87)]:
        front(x,4.84,w,13.48,BLUE)
    last = 4.84
    for row,(z,h) in enumerate(((5.24,2.09),(8.36,2.06),(11.52,2.48),(15.14,1.93))):
        front(.018,last,6.152,z-last,BLUE)
        front(.018,z,6.152,h,IRON,.14,-.1)
        for j,x in enumerate((-2.25,-.74,.77,2.28)):
            tint = ["879baa","a5b1bc","647b90","96a6b7"][(row+3*j)%4]
            front(x,z+.1,1.28,h-.2,room_window(tint,x,F,z),.045,-.055)
            if m.detail:
                front(x,z+h-.35,1.31,.055,IRON,.06,-.01)
                front(x-.67,z,.065,h,EDGE,.105)
                if (row,j) in ((1,1),(2,0),(3,2)):
                    front(x,z+.09,.76,.38,"b2b4ae",.46,.38)
                    for k in range(3):
                        front(x-.06,z+.16+.09*k,.53,.04,EDGE,.04,.41)
        if m.detail:
            front(.018,z,6.16,.085,EDGE,.3,.075)
            front(.018,z+h-.08,6.16,.08,IRON,.29,.045)
        last = z+h
    front(.018,last,6.152,18.32-last,BLUE)

    # Dark bracketed cornice with a toothed lower rail and flared upper shelf.
    front(.05,18.32,7.76,1.59,IRON)
    for z,d,h,paint in [(17.69,.19,.12,EDGE),(17.81,.31,.13,IRON),
                        (18.27,.41,.13,EDGE),(19.25,.54,.16,EDGE),
                        (19.41,.74,.32,IRON),(19.73,.83,.18,EDGE)]:
        front(.04,z,7.74,h,paint,d+.04,d)
    for x in (-3.44,-1.7,.04,1.78,3.52):
        front(x,18.32,.25,1,EDGE,.57,.55)
        front(x,18.93,.39,.47,IRON,.73,.69)
        if m.detail:
            front(x,18.42,.13,.5,IRON,.08,.6)
            front(x,18.85,.34,.13,EDGE,.74,.71)
    if m.detail:
        for j in range(29):
            front(-3.6+.26*j,18.05,.13,.23,IRON,.31,.28)

    # Separate apartment entrance at viewer right. Red retail frame at left.
    red, tile = metal("962037"), "e2ded6"
    front(.06,0,7.78,4.84,IRON,.11,-.15)
    front(.06,4.16,7.78,.68,tile)
    for x,w in [(-3.68,.304),(-2.13,.3),(3.76,.4)]:
        front(x,0,w,4.16,tile)
    front(-2.98,.15,1.02,3.72,glass("435462"),.06,-.09)
    front(-2.98,2.58,1.14,.13,IRON)
    front(.79,0,5.54,4.16,red,.13,-.02)
    for x in (-1.04,2.62):
        front(x,1.02,1.73,1.58,room_window("79645a",x,F,1.02),.05,.02)
        front(x,2.67,1.73,1.39,glass("738994"),.05,.02)
        if m.detail:
            front(x,.12,1.6,.8,"aa2d40",.06,.03)
    for x in (.32,1.26):
        front(x,.05,.91,2.55,glass("534849"),.05,.02)
    if m.detail:
        for x in (-3.31,.68,.90):
            front(x,.94,.045,.93,metal("c7b9a1"),.21,.13)
        front(.79,2.64,5.55,.055,red,.12,.07)
        front(-2.98,.08,1.1,.13,EDGE,.26,.05)

    # Recessed lift/stair housing and compact roof services.
    box(-.23,3.25,19.91,4.3,4.45,2.26,brick("92594e"))
    box(-.23,3.25,22.17,4.55,4.7,.17,COPING)
    box(-1.29,5.51,20.02,1.2,.1,1.94,EDGE)
    box(1,5.52,20.34,1.12,.1,.94,IRON)
    for x,y,z in ((2.63,8.8,19.91),(-2.48,-12.4,7.2),(.05,-13.3,7.2)):
        box(x,y,z,1.25,1.77,.71,"a4a6a3")
        if m.detail:
            m.column(x,y,z+.71,.47,.09,EDGE,12)
            m.column(x,y,z+.8,.19,.06,COPING,8)
    if m.detail:
        for i in range(5):
            front_y = 5.59
            box(1,front_y,20.42+.17*i,1.12,.09,.055,EDGE)
        for x in (-3.2,3.15):
            m.column(x,-1,19.91,.17,1.21,EDGE,8)
            m.column(x,-1,21.12,.26,.11,IRON,8)
