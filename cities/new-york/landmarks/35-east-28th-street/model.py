"""Small commercial loft between the Parkwood and the east light court."""
from art import brick, glass, metal, room_window, warm

PLACE = dict(name="35 East 28th Street", at=[-73.98470921, 40.74384554],
             angle=-28.92335, group="building", replace=[[0, 0, 2, 2]],
             view=[0, -14, 5.75, 21.21, 36, 28], frame=320, detail=48)

front = -14.506
cream, stone, chalk = brick("d9cebb"), "c4b59e", "f3e6cf"
iron, zinc, tin = metal("32343a"), metal("93999b"), metal("c2c5be")
felt, buff = "686667", brick("b5987f")


def build(m):
    # Breaks on the eastern lot line correspond to the open side court.
    east = [(3.17453, front), (3.17519, -4.08452), (3.17569, 2.11522),
            (3.17619, 8.63518), (3.17643, 12.70945), (3.17654, 14.50571)]
    west = [(-3.17443, 14.50572), (-3.17450, 13.36362),
            (-3.17467, 11.44087), (-3.17643, front)]
    m.prism(east + west, 0, 4.32, buff, felt)
    back = -.89
    m.prism(east[:2] + [(3.17545, back), (-3.17551, back), west[-1]],
            4.32, 11.65, cream, felt)

    def face(x, z, w, h, paint, out):
        assert min(w, h, out) > 0
        y = front - out
        m.quad((x-w/2,y,z), (x+w/2,y,z), (x+w/2,y,z+h), (x-w/2,y,z+h), paint)

    def slab(x, z, w, h, paint, projection, inset=.02):
        assert min(w, h, projection+inset) > 0
        m.box(x, front+(inset-projection)/2, z, w, projection+inset, h, paint)

    # Stainless cheeks, two-leaf shop entrance and independent stair door.
    slab(0, 0, 6.28, 3.02, zinc, .07)
    face(-.61, .04, 3.98, 2.85, iron, .102)
    for x, width, sill, tint in [(-1.89, 1.29, .22, "637c80"),
                                  (-.74, .83, .12, "52676a"),
                                  (.17, .83, .12, "445962"),
                                  (.98, .63, .22, "789296")]:
        face(x, sill, width, 2.53-sill, glass(tint), .143)
        face(x, 2.61, width, .21, glass("94a6a1"), .143)
        if m.detail:
            face(x, sill, width, .09, tin, .17)
    slab(2.02, .02, 1.13, 2.91, iron, .11)
    face(2.02, .06, 1.01, 2.47, "b1b2a9", .15)
    face(2.02, 2.63, 1.0, .23, glass("7e9093"), .16)
    for x in (1.72, 2.02, 2.32):
        face(x, 1.36, .21, 1.05, glass("44505a"), .19)
        if m.detail:
            for z, h in ((.17, .68), (.94, .32)):
                face(x, z, .21, h, "888986", .19)
    if m.detail:
        for x in (-.39, -.18, 1.57):
            slab(x, .9, .048, .49, tin, .245, -.065)
        face(-1.89, .48, 1.18, .58, "604c3c", .195)
        face(-1.89, 1.12, 1.18, .07, "e3b16a", .195)
        for x in (-2.58, -1.20, -.285, .625, 1.35):
            slab(x, .05, .043, 2.8, tin, .175, -.052)

    # Ribbed dark surround and the projecting fabric valance.
    slab(0, 3.02, 6.19, 1.288, iron, .12)
    if m.detail:
        for j in range(4):
            slab(0, 4.02+j*.077, 5.82+j*.095, .04, metal("646062"), .17)
    slab(0, 2.76, 6.16, 1.05, "a23950", 1.05, -.09)
    slab(0, 2.72, 6.18, .04, "642636", 1.06, -.12)
    m.box(0, front-.59, 2.69, 5.84, .78, .03, warm("ffda9d"), top=False)
    slab(-2.84, 4.39, .38, 2.85, iron, .93)
    if m.detail:
        for x in (-3.043, -2.637):
            m.box(x, front-.48, 4.5, .026, .74, 2.61, "a54458")
        face(-2.84, 4.5, .29, 2.6, "a54458", .963)

    # Deep steel loft sashes with narrow sidelights and paired middle lights.
    for row, z in enumerate((4.48, 7.93)):
        slab(0, z-.16, 5.45, .16, stone, .23)
        slab(0, z, 5.24, 2.79, iron, .083)
        for i, (x, w) in enumerate(((-2.02, .96), (-.75, 1.4),
                                    (.75, 1.4), (2.02, .96))):
            tint = room_window(("65818d","506b79","597480","748995")[i-row], x, front, z)
            face(x, z+.10, w, 1.89, tint, .12)
            face(x, z+2.08, w, .6, tint, .12)
            if m.detail:
                face(x, z+2.09, w, .10, zinc, .153)
                face(x, z+.11, w, (.33,.15,.47,.24)[i-row], glass("405865"), .154)
        for x in (-2.57,-1.495,0,1.495,2.57):
            slab(x, z+.01, .083, 2.76, iron, .178, -.05)
        slab(0, z+2.79, 5.49, .15, chalk, .197)
        if m.detail:
            for x in (-2.68, 2.68):
                slab(x, z+.04, .09, 2.71, stone, .104)
                slab(x, z+2.62, .24, .18, chalk, .214)
            slab(0, z+2.99, 5.65, .062, stone, .14)
    # Stepped central tablet with projecting capstones.
    for x, w, h in ((-2.72,.91,.57),(-1.88,.77,.38),(0,2.99,.69),
                    (1.88,.77,.38),(2.72,.91,.57)):
        m.box(x, front+.12, 11.65, w, .34, h, cream, top=False, bottom=False)
        m.box(x, front+.12, 11.65+h, w, .48, .106, chalk, bottom=False)
    slab(0, 12.446, .66, .23, stone, .115, .36)
    slab(0, 12.676, .78, .10, chalk, .17, .41)
    slab(0, 11.12, .88, .87, stone, .143)
    if m.detail:
        slab(0, 11.245, .63, .62, chalk, .192)
        slab(0, 11.32, .47, .47, "b3a58f", .228)
        for x in (-1.24, 1.24):
            slab(x, 11.17, 1.38, .08, chalk, .106)

    # Rear loft lights overlook the shop extension.
    rear = m.wall((3.175, back), (-3.175, back))
    for z in (5.17, 8.63):
        for s in (1.07, 3.175, 5.28):
            rear.panel(s, z, 1.37, 2.15, iron, .046)
            rear.panel(s, z+.09, 1.19, 1.96,
                       room_window("617581", *rear.pt(s, z+1.07)), .084)
            if m.detail:
                rear.panel(s, z+1.25, 1.2, .082, iron, .123)
                rear.box(s, z-.1, 1.55, .26, .1, stone, .09)

    for z, start, end in ((4.32, back, 14.5), (11.65, front+.37, back)):
        for x in (-3.08, 3.08):
            m.box(x, (start+end)/2, z, .18, end-start, .29, buff, top=zinc, bottom=False)
        m.box(0, end-.09, z, 5.98, .18, .29, buff, top=zinc, bottom=False)
    for x, y, z, w, d in ((1.47,-3,11.65,1.55,1.88), (-1.61,2.23,4.32,1.31,2.2)):
        m.box(x, y, z, w, d, .19, iron, bottom=False)
        m.box(x, y, z+.19, w-.16, d-.16, .67, zinc, bottom=False, top=tin)
        m.column(x, y, z+.86, .42, .08, iron, 12)
        if m.detail:
            for j in range(-3,4):
                m.box(x+j*.095, y, z+.94, .038, .72-abs(j)*.065, .032, zinc, bottom=False)
