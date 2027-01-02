"""West 25th Street townhouse. The positive Y elevation faces the street."""
from art import brick, glass, metal, room_window, warm

PLACE = dict(name="450 West 25th Street", group="building",
             at=[-74.00260864, 40.74852706], angle=-28.98,
             replace=[[0, 0, 2, 2]], frame=320, view=[0, 6.5, 11, 20.55, 38, -162])

W, F = 5.593, 9.275
iron = metal("34333a")
cap = metal("62646a")
slate = brick("514e55")
stone = "bcbab3"
deck = "ab9280"


def build(m):
    def box(x, y, z, w, d, h, paint, **kw):
        assert min(w, d, h) > 0
        m.box(x, y, z, w, d, h, paint, **kw)

    # Four survey planes, translated together to the two footprint walls.
    # The parapets account for part of the measured terrace elevations.
    rear, south, north = -7.605, -5.37, 4.56
    box(0, (rear+F)/2, 0, W, F-rear, 17.85, "9a938d", top=deck)
    box(0, (rear-F)/2, 0, W, rear+F, 8.4, stone, top=deck)
    box(0, (north+south)/2, 17.85, W, north-south, 3.65, "99948c", top="dad7cf")
    box(0, 9.205, 17.85, W, .14, .94, slate)
    box(0, 9.29, 18.79, W, .39, .11, iron)
    box(0, -7.53, 17.85, W, .15, .65, stone)
    for x in (-2.72, 2.72):
        box(x, 6.8475, 17.85, .15, 4.575, .94, "847e79")
        box(x, -6.4125, 17.85, .15, 2.085, .65, "847e79")
        box(x, -.405, 21.5, .15, 9.93, .2, cap)
    for y in (north-.08, south+.08):
        box(0, y, 21.5, 5.29, .16, .2, cap)

    # Brick facing and soldier courses. Glass sits behind the raised jambs.
    box(0, F+.016, 0, W, .032, 17.85, slate)
    def opening(x, y, z, w, h, sign, color, transom=0):
        assert w > .16 and h > .16
        box(x, y+sign*.035, z, w, .07, h, iron)
        box(x, y+sign*.085, z+.06, w-.12, .03, h-.12,
            room_window(color, x, y, z))
        if m.detail:
            for side in (-1, 1):
                box(x+side*(w/2-.03), y+sign*.105, z, .06, .07, h, cap)
            box(x, y+sign*.095, z-.075, w+.1, .19, .075, iron)
        if transom:
            assert .1 < transom < h-.1
            box(x, y+sign*.125, z+transom, w-.12, .05, .06, iron)

    for i, (z,h) in enumerate(((.88,3.04),(4.97,2.99),(9.03,1.97),
                                (12.25,1.88),(15.41,1.76))):
        for j,x in enumerate((-1.83,0,1.83)):
            if m.detail:
                for k in range(11):
                    box(x+(k-5)*.095, F+.05, z+h+.025, .082, .036, .21,
                        ("48444a","5d575a","534e52")[k%3])
            if not i and j == 2:
                continue
            opening(x, F+.032, z, .91, h, 1,
                    ("8197a2","708896","97a9ae")[(i+j)%3],
                    2.12 if i<2 else 0)
            if not i and m.detail:
                for k in range(-2,3):
                    box(x+k*.15, F+.209, z, .024, .04, h, iron)
                    for dz in (.31,1.45,2.69):
                        box(x+k*.15+.065, F+.239, z+dz+(k%2)*.15,
                            .15, .03, .026, iron)
                for dz in (.04,h-.08):
                    box(x,F+.17,z+dz,.91,.087,.04,iron)

    # Oak door, transom, paired wall lights and iron areaway.
    box(1.83,F+.087,.36,1.12,.11,3.56,"9d633c")
    box(1.83,F+.158,.44,.94,.032,2.48,"b47749")
    box(1.83,F+.16,3.05,.96,.036,.78,glass("62737b"))
    for x in (1.11,2.55):
        box(x,F+.112,2.69,.19,.16,.38,iron)
        box(x,F+.211,2.73,.15,.045,.3,warm("eee2c7"))
    if m.detail:
        box(1.48,F+.2,1.35,.055,.056,.31,metal("d8a76b"))
        box(1.83,F+.2,.85,.33,.06,.085,metal("d8a76b"))
    for k in range(3):
        box(1.83,F+.185+k*.31,0,1.25,.31,.45-.15*k,"827974")
    for x in (-2.67,1.1,2.64):
        box(x,F+.6775,.98,.05,1.295,.055,iron)
        n = 8 if m.detail else 2
        for k in range(n+1):
            box(x,F+.065+1.24*k/n,0,.04,.04,.98,iron)
    box(-.785,F+1.35,.98,3.77,.05,.055,iron)
    for k in range(1,24 if m.detail else 8):
        box(-2.67+3.77*k/(24 if m.detail else 8),F+1.35,0,.032,.04,.98,iron)

    # Garden elevation. Offset mullions change direction across the double height room.
    for z in (12.25,15.41):
        for x in (-1.83,0,1.83):
            opening(x,rear,z,.92,1.53,-1,"78929c")
    for j in range(3):
        opening((j-1)*1.54,rear,8.4,1.51,2.76,-1,"758893")
    for z,h,split in ((.25,.65,1.24),(.96,1.93,1.24),(2.95,.8,-.57),
                      (3.95,.83,1.24),(4.84,2.14,-.57),(7.04,.56,-.57)):
        for a,b in ((-2.34,split),(split,2.34)):
            box((a+b)/2,-F-.035,z,b-a,.07,h,iron)
            box((a+b)/2,-F-.09,z+.036,b-a-.075,.04,h-.072,
                glass("64818d" if a<0 else "8298a0"))
    for y,sign in ((north,1),(south,-1)):
        for x in (-1.54,0,1.54):
            opening(x,y,17.91,1.52,3.21,sign,"6e8996")
    for z in (13.42,16.57,20.04):
        box(W/2+.032,.5,z,.064,4.8,.59,iron)
        box(W/2+.08,.5,z+.06,.032,4.66,.47,glass("5f7480"))
        if m.detail:
            for y in (-.7,.5,1.7):
                box(W/2+.115,y,z,.04,.05,.59,cap)

    # Compact mechanical group on the flat white roof.
    for y in (-3.65,-2.43,1.86):
        box(-1.75,y,21.5,1.25,.98,.16,"85898a")
        if m.detail:
            m.column(-1.75,y,21.66,.36,.02,iron,12)
            for j in range(-2,3):
                box(-1.75+j*.12,y,21.68,.045,.68,.02,cap)
    box(.53,-.8,21.5,.55,3.38,.2,cap)
    if m.detail:
        for k in range(8):
            box(0,5.07+k*.48,17.85,5.23,.023,.018,"826e5e")
