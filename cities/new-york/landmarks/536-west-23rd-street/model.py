"""West 23rd Street garage. Frontage runs from the storage building westward."""
from art import brick, glass, metal, room_window

PLACE = dict(name="U-Haul of Chelsea", at=[-74.0060771, 40.74819292],
             group="building", angle=-28.96, replace=[[0, 0, 4, 4]],
             view=[0, 4, 8, 19.46, 32, -145])

W, D = 45.735, 28.865
E, F = 22.865, D/2
honey = brick("c99051")
buff = brick("e1c296")
milk = brick("ebe5d8")
iron = metal("38393b")
coping = metal("c5bcb0")
lintel = brick("8f4936")
roof = "d6d4cb"


def build(m):
    front = m.wall((E, F), (E-W, F))
    rear = m.wall((E-W, -F), (E, -F))
    block = front.box
    pane = front.panel
    mid = W/2
    # Recess the service doors behind piers, keeping the piers at the lot line.
    m.box(E-mid, -.24, 0, W, D-.48, 4.48, milk, bottom=False)
    m.box(E-mid, 0, 4.48, W, D, 10.82, honey, top=roof)
    openings = [(2, 5.35), (5.64, 8.99), (9.28, 12.63),
                (14.35, 16.1), (17.85, 21.65), (22.82, 26.62),
                (27.85, 32.35), (32.9, 40.85), (41.32, 43.85)]
    last = 0
    for i, (a, b) in enumerate(openings):
        block((a+last)/2, 0, a-last, .48, 4.48, milk, -.24)
        last = b
        s, w = (a+b)/2, b-a
        pane(s, 0, w, 4.48, iron, -.45)
        if i in (3, 7, 8):
            n = (1 if i == 3 else 5 if i == 7 else 2)
            for j in range(n):
                u = a+(j+.5)*w/n
                z = .18 if i != 7 else .54
                pane(u, z, w/n-.105, 3.08-z, room_window("50616a", *front.pt(u,z)), -.39)
                pane(u, 3.19, w/n-.105, 1.11, glass("424c50"), -.39)
                if m.detail and i != 7:
                    block(u+.31, .98, .05, .08, .53, coping, -.31)
        else:
            pane(s, .08, w-.12, 4.22, metal("29282a" if i != 6 else "17191b"), -.39)
            pane(s, 2.27, w-.1, .095, "605851", -.34)
            if m.detail:
                for k in range(1, 13):
                    pane(s, k*.33, w-.16, .026, "413c39", -.31)
                for side in (-1,1):
                    block(s+side*(w/2-.08), 0, .12, .35, 4.46, iron, -.22)
                if i in (0, 4, 5):
                    for k in range(15):
                        u = a+.18+k*(w-.46)/14
                        pane(u, 2.28, .088, .07, "f1bb49", -.26)
    block((last+W)/2, 0, W-last, .48, 4.48, milk, -.24)
    for s in (1.84, 5.48, 9.13, 12.81, 17.63, 21.84, 22.64, 26.82, 27.65, 32.54, 41.09):
        m.column(*front.pt(s, 0, .16), .087, 1.14, "edb933", 8)
        if m.detail:
            m.column(*front.pt(s, 0, .16), .17, .24, "efb226", 8, upper=.095)
    # Painted lintel and the long, unlettered fascia.
    pane(mid, 4.49, W, .56, lintel)
    block(mid, 5.06, W, .18, 1.72, "e1b576", .105)
    for z in (5.04, 6.65):
        block(mid, z, W, .26, .16, "f5ede0", .12)
    if m.detail:
        for s in (1, 6, 11, 15, 17, 22.23, 27.2, 32.61, 37, 41.1, 44.7):
            block(s, 4.81, .4, .4, .12, iron, .19)
            block(s, 4.75, .29, .22, .06, "fff1d1", .24)
        for j in range(1, 36):
            pane(j*W/36, 5.23, .022, 1.39, "d0a365", .22)

    # Three broad infills on each flank between slender surviving steel lights.
    for side in (-1, 1):
        for j, (offset, width) in enumerate(((20.78, 1.45), (17.32, 2.68),
                                              (13.18, 2.68), (9.04, 2.68),
                                              (5.04, 2.39), (1.63, 1.12))):
            s = mid + side*offset
            for level,z in enumerate((7.18, 11.39)):
                h = 3.16 if level == 0 else 3.39
                pane(s,z,width,h,iron,.045)
                if 1 <= j <= 3:
                    pane(s,z+.06,width-.1,h-.1,brick("88684e" if level else "99795c"),.075)
                    if m.detail:
                        for k in range(1,6):
                            pane(s,z+k*h/6,width-.14,.031,"745942",.105)
                else:
                    pane(s,z+.07,width-.14,h-.14,room_window("54616a",*front.pt(s,z)),.084)
                    if m.detail:
                        for k in range(1, 5):
                            pane(s,z+k*h/5,width,.055,iron,.13)
                        for k in (-1,1) if width > 2 else (0,):
                            pane(s+k*width/6,z,.052,h,iron,.13)
                        if j == 0 and level:
                            block(s,z+h-.72,width,.56,.085,iron,.29)
                block(s,z-.065,width+.13,.19,.095,iron,.08)
        for offset in (15.29, 11.16, 7.03):
            pane(mid+side*offset,10.47,.115,.78,iron)
    pane(mid, 11.21, W, .105, iron)
    # Projecting stack of blank sign cases beside the western entrance.
    for i in range(5):
        block(40.48, 6.93+i*1.12, .33, 1.64, 1.09, iron, .94)
        block(40.48, 7.04+i*1.12, .38, 1.53, .88, "efe7d7", .94)
        block(40.48, 6.95+i*1.12, .36, 1.56, .08, "a24637", .94)

    # High pale parapet, stepped at the ends and at the paired lift enclosures.
    pane(mid,14.79,W,.51,buff)
    for a,b,h in [(0,4.15,17.45),(4.15,18.57,16.31),(18.57,27.72,19.53),
                  (27.72,W-4.15,16.31),(W-4.15,W,17.45)]:
        block((a+b)/2,15.3,b-a,.35,h-15.41,buff,-.175)
        block((a+b)/2,h-.11,b-a,.47,.11,coping,-.17)
    for x in (E-.115,E-W+.115):
        m.box(x,-.06,15.3,.23,D-.58,.39,honey,top=coping)
    m.box(E-mid,-F+.115,15.3,W,.23,.39,honey,top=coping)
    for x,w,h,tint in ((-2.97,3.76,19.53,"dedacf"),(1.605,5.39,18.76,"625e5c")):
        m.box(x,9.4975,15.3,w,9.17,h-15.3,brick("b48a67"),top=tint)
        if m.detail:
            for y in (5.03,13.96):
                m.box(x,y,h-.07,w,.14,.12 if h<19 else .065,coping)
            for u in (-.65,.65):
                m.box(x+u,4.86,16.5,.94,.13,1.13,iron)
                for k in range(5):
                    m.box(x+u,4.76,16.59+k*.2,.87,.09,.05,metal("817872"))
    m.box(1.86,3.73,15.3,2.89,1.98,.26,"88847e")
    for x in (1.25,2.46):
        m.box(x,3.73,15.56,1.08,1.32,.58,coping)
        m.column(x,3.73,16.14,.4,.08,iron,10)
    if m.detail:
        for j in range(1, 15):
            x = E-j*W/15
            length = 18.8 if abs(x)<5 else 28.16
            m.box(x,-14+length/2,15.302,.037,length,.018,"bdbbb3")
        for x in (-18,-13,14,19):
            m.column(x,-13.5,15.3,.115,.68,iron,8)
            m.column(x,-13.5,15.98,.18,.095,coping,8)
    # Rear industrial openings are inferred, with solid party walls.
    for j in range(10):
        s = W*(j+.5)/10
        for z in (7.3,11.52):
            rear.panel(s,z,2.52,2.79,iron)
            rear.panel(s,z+.09,2.34,2.61,room_window("556064", *rear.pt(s,z)),.08)
            if m.detail:
                rear.panel(s,z,.082,2.79,iron,.13)
                rear.panel(s,z+1.8,2.52,.09,iron,.13)
                rear.box(s,z-.1,2.72,.23,.12,coping,.1)
