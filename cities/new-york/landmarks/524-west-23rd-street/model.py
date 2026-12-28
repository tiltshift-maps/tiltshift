"""West 23rd Street storage warehouse. Positive local Y faces the street."""
from art import brick, glass, metal, room_window, warm

PLACE = dict(name="Manhattan Mini Storage – West 23rd Street",
             at=[-74.00560729, 40.74799513], angle=-28.966,
             group="building", view=[0, 2, 24, 19.0, 44, -132],
             replace=[[0, 0, 3, 3]],
             buildingCut=[[(-22.48, -12.91), (-21.94, -12.91),
                           (-21.94, 13.71), (-22.48, 13.71)]])

W, STEP, E = -22.486, -14.91, 21.497
F, R, BACK = 14.435, -12.918, -15.546
BLOCK = [(STEP, R), (-2.91, R), (-2.91, BACK), (E, BACK), (E, F), (STEP, F)]
BUFF, SHADE = brick("af7750"), brick("906044")
STONE, TRIM = "d7ba90", "b69673"
IRON, ZINC = metal("36383d"), metal("838487")
ROOF = "545256"


def build(m):
    # Cut the two truck wells into the ground storey.
    street = m.wall((E, F), (W, F))
    base = BLOCK[:-1] + [(W, F), (W, R)]
    bays = [2.95, 8.35]
    for s in reversed(bays):
        x = E-s
        base[5:5] = [(x+2.18,F), (x+2.18,F-3), (x-2.18,F-3), (x-2.18,F)]
    m.prism(base, 0, 5.72, BUFF, cap=False)
    m.prism(BLOCK, 5.72, 44.9, BUFF, ROOF)
    m.box((W+STEP)/2, (F+R)/2, 5.72, STEP-W, F-R, 7.28, SHADE,
          top=ROOF, bottom=False)
    # West party flashing closes the exposed edge of the higher survey roof.
    m.box(W+.06, .4, 13, .12, 26.62, 2.3, SHADE)
    for s in bays:
        street.box(s, 4.51, 4.4, 3.04, 1.22, IRON, -1.48)
        street.box(s, .02, 4.36, 3, .09, "777478", -1.5)
        street.panel(s, .08, 4.36, 4.48, "24252b", -2.95)
        for side in (-1, 1):
            street.box(s+side*2.15, 0, .23, .28, 4.61, IRON, .04)
            street.box(s+side*2.12, 0, .26, .35, 1.85, "efae27", .09)
            if m.detail:
                street.box(s+side*2.1, .12, .2, 2.85, .42, "e5a32c", -1.46)
        if m.detail:
            street.box(s, 4.39, 2.6, .18, .08, "fff1cd", -1.8)
    street.box(22, 5.52, 43.98, .28, .57, STONE, .08)
    street.box(22, 6.07, 43.98, .48, .13, TRIM, .1)
    street.panel(27.7, 0, 6.35, 5.5, "a59991")
    for s,w,h in [(13.4,1.6,5),(19.7,6.4,2.55),(27.7,3.35,2.95),
                  (33.5,4.8,2.55),(40,6,2.55)]:
        street.box(s, 0, w, .22, h, IRON, .05)
        if s != 27.7:
            street.panel(s, .17 if s==13.4 else 1.06, w-.24, 1.32,
                         room_window("41505a", *street.pt(s,1)), .19)
        if s != 13.4:
            street.panel(s, 3, 2.82 if s==27.7 else 1.92, 1.96, IRON, .08)
            street.panel(s, 3.15, 2.57 if s==27.7 else 1.65, 1.66, glass("606363"), .13)
            street.panel(s, 3, .11, 1.94, IRON, .17)
        if m.detail:
            street.box(s,h-.04,w+.22,.54,.12,IRON,.22)
            for i in range(1,int(w)):
                street.panel(s-w/2+w*i/int(w),1,.09,1.5,IRON,.24)

    def opening(wall, s, z, width, height):
        wall.panel(s,z,width,height,room_window("423d3c", *wall.pt(s,z)),.066)
        if m.detail:
            wall.panel(s,z+height*.69,width,.075,IRON,.102)
            wall.box(s,z-.11,width+.18,.24,.12,TRIM,.085)
            wall.box(s,z+height,width+.14,.19,.105,SHADE,.065)
            for side in (-1,1):
                wall.panel(s+side*(width/2-.048),z,.095,height,IRON,.107)

    # Continuous two-storey recessed groups, then a sparse warehouse shaft.
    for i in range(7):
        c = 3.035+6.07*i if i<6 else 40.2
        offsets = [-1.55,0,1.55] if i<6 else [-2.46,-.82,.82,2.46]
        for d in offsets:
            for z in (6.27,9.86):
                opening(street,c+d,z,1.19,2.62)
            if i<6:
                for z in (36.62,40.39):
                    opening(street,c+d,z,1.15,2.72)
        for d in offsets[:-1]:
            s = c+d+(.775 if i<6 else .82)
            street.box(s,6.2,.34,.38,6.46,BUFF,.1)
            if i<6:
                street.box(s,36.27,.36,.47,7.56,BUFF,.13)
                street.box(s,39.68,.42,.52,.32,STONE,.17)
            else:
                m.quad(street.pt(s,12.36,.41),street.pt(s+.38,12.74,.41),
                       street.pt(s,13.12,.41),street.pt(s-.38,12.74,.41),STONE)
        if i==6:
            break
        for j in range(5):
            for d in ([-.87,.87] if j==0 and i in (1,4) else [0]):
                if i in (1,2) and j>=1:
                    continue
                opening(street,c+d,14.15+j*4.45,1.27,2.6)
        for d in (-2.43,2.43):
            street.box(c+d,36.13,.31,.38,8.54,SHADE,.1)
            street.box(c+d,39.52,.39,.54,.54,STONE,.16)
            street.box(c+d,44.61,.44,.52,.27,TRIM,.14)
    street.box(18.2,35.97,36.4,.18,.22,TRIM,.06)
    street.box(18.2,43.73,36.4,.26,.21,STONE,.09)

    # Blank poster panels and the perpendicular blade over the loading entrance.
    street.box(12.16,18,11.28,1.05,17.75,IRON,.63)
    street.panel(12.16,18.56,10.92,16.95,"dad6c9",1.2)
    street.box(11.46,7.2,.4,3.85,6.85,IRON,2.05)
    m.box(E-11.46,F+2.05,9.33,.47,3.67,4.57,"e5a331")
    west = m.wall((STEP,F),(STEP,R))
    west.box(13.72,29.2,26.3,.35,14.62,IRON,.24)
    west.panel(13.72,29.46,25.82,14.12,"d6d1c4",.46)
    if m.detail:
        for s in (7.5,10.6,13.7,16.8):
            street.box(s,35.38,.11,2.45,.12,IRON,1.14)
            street.box(s,35.28,.58,.36,.24,ZINC,2.41)
            street.box(s,17.61,.2,1.26,.39,IRON,.57)
        for z in (7.7,13.55):
            m.beam(street.pt(9,z+1.18),street.pt(11.46,z,3.84),.055,IRON)
    for s in (1,5.6,11.3,16,23.3,31,37.1,43):
        street.panel(s,4.96,.34,.11,warm("ffe7b6"),.47)
        if m.detail:
            street.box(s,5,.42,.42,.23,IRON,.24)

    # Quiet service elevations with sparse openings on the two rear planes.
    for a,b,n in [((STEP,R),(-2.91,R),2), ((-2.91,BACK),(E,BACK),4)]:
        rear = m.wall(a,b)
        for i in range(n):
            for z in (7,10.4,14.15,18.6,23.05,27.5,31.95,36.62,40.39):
                opening(rear,(i+.5)*rear.length/n,z,1.41,2.18)

    def rim(ring,z,h):
        for wall in m.walls(ring):
            wall.box(wall.length/2,z,wall.length,.26,h,SHADE,-.13,STONE)
    rim(BLOCK,44.9,.75)
    for a,b in [((STEP,F),(W,F)),((W,R),(STEP,R))]:
        wall=m.wall(a,b)
        wall.box(wall.length/2,13,wall.length,.32,.52,BUFF,-.12,STONE)
    # CityGML rooftop rectangles registered to the footprint's front right corner.
    for x,y,w,d,h in [(1.1,4.1,7.86,7.5,56.7),(1.1,9.82,5.17,3.94,51.2),
                      (16.32,2.72,4.55,8.66,48.7)]:
        m.box(x,y,44.9,w,d,h-44.9,SHADE,top=ROOF,bottom=False)
        for sign in (-1,1):
            m.box(x,y+sign*(d-.24)/2,h,w,.24,.8,TRIM,top=STONE)
            m.box(x+sign*(w-.24)/2,y,h,.24,d-.48,.8,TRIM,top=STONE)
        if m.detail:
            vent=m.wall((x-w/2,y-d/2),(x+w/2,y-d/2))
            vent.panel(w/2,h-2.78,w*.46,1.92,IRON)
            for j in range(6):
                vent.panel(w/2,h-2.67+j*.31,w*.46,.09,ZINC,.09)
    for y in (-5.5,1.2,7.3):
        m.box(-18.9,y,13,2.13,2.54,.85,ZINC)
        m.column(-18.9,y,13.85,.76,.12,IRON,10)
    for x,y in [(-6,-2),(19,-13)]:
        m.beam((x-3,y+1,45),(x+2,y+1,47.4),.13,IRON)
        m.beam((x+2,y+1,47.4),(x+2,y+5,45),.13,IRON)
        m.beam((x+2,y+1,45),(x+2,y+1,47.4),.13,IRON)
