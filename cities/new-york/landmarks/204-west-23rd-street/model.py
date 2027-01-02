"""Chelsea Savoy, with the local north wall on West 23rd Street."""
from art import brick, metal, room_window, glass, window, ashlar

X, Y = 11.289, 14.702
PLACE = dict(name="Chelsea Savoy Hotel", group="building",
             at=[-73.99609558, 40.74398453], angle=-28.98,
             view=[1, 1, 12, 19.38, 53, -83], frame=420,
             replace=[[0, 0, 4, 4]])

clay = brick("c47e60")
blue = brick("424563")
slate = ashlar("404952")
iron = metal("28343e")
trim = metal("828e94")
green = "155655"
tar = "48474d"


def rooms(m, wall, bays, first=0):
    for floor in range(first, 5):
        z = 5.88 + 3.94*floor
        for i, s in enumerate(bays):
            pane = room_window(("69828c", "536878", "81959a")[(i+floor*2)%3],
                               *wall.pt(s, z))
            wall.panel(s, z, 1.93, 1.91, iron, .071)
            wall.panel(s, z+.16, 1.69, 1.60, pane, .102)
            if m.detail:
                wall.panel(s, z+.16, .075, 1.60, iron, .13)
                wall.panel(s, z+1.32, 1.69, .055, iron, .14)
                wall.box(s, z+1.89, 2.08, .21, .11, iron, .076)
                wall.box(s, z-.08, 2.02, .25, .12, "80635a", .09)
                # A short black grille below one sash
                wall.box(s+.39, z-.32, .91, .22, .45, iron, .095)
                for dz in (-.21, -.09):
                    wall.panel(s+.39, z+dz, .79, .035, trim, .22)


def retail(m, w, a, b, hotel=False, door=False):
    mid = (a+b)/2
    width = b-a
    w.panel(mid, .12, width, 4.48, iron, .063)
    count = 2 if hotel else 3
    pitch = width/count
    for j in range(count):
        c = a+(j+.5)*pitch
        entry = (hotel and j == 0) or (door and j == 1)
        sill = .09 if entry else .62
        material = window("8f7960") if hotel and j else glass("79979e" if not hotel else "556469")
        w.panel(c, sill, pitch-.13, 3.46-sill, material, .093)
        if m.detail:
            w.panel(c, 2.77, pitch-.13, .09, trim, .12)
            if entry:
                w.panel(c, sill, .09, 2.68, trim, .13)
                w.box(c, 1.04, pitch-.11, .11, .08, trim, .16)
            else:
                w.box(c, .53, pitch-.06, .18, .09, slate, .09)
    w.box(mid, 3.53, width, .27, .68, green if hotel else "316957", .16)
    if m.detail:
        for h in (4.30, 4.43, 4.56):
            w.panel(mid, h, width, .035, trim, .10)
        if hotel:
            for s in (a+.22, mid, b-.21):
                w.box(s, 0, .58, .6, .73, "846c53", .36)
                m.ellipsoid(*w.xy(s, .36), 1.29, .32, .32, .65, "496044", 7, 4)


def build(m):
    # Recess in the upper floors terminates on a low roof within the lot.
    base = [(-X,-Y), (X,-Y), (X,Y), (-X,Y)]
    high = base + [(-X,3.06), (-6.60,3.03), (-6.60,-7.55), (-X,-7.49)]
    m.prism(base, 0, 4.84, slate, cap=False)
    m.prism(base, 4.84, 9.8, clay, cap=False)
    m.cap(high[4:][::-1], 9.8, tar)
    m.prism(high, 9.8, 25.34, clay, cap=tar)
    # Thin parapet coping around all returns, including the light well.
    for w in m.walls(high):
        w.box(w.length/2, 25.34, w.length, .18, .18, "a59889", -.09)

    avenue = m.wall(base[1], base[2])
    street = m.wall(base[2], base[3])
    for w, centers, bays in [
        (avenue, [.54, 7.62, 14.70, 21.78, 28.86],
         [1.99, 5.92, 9.31, 13.01, 16.39, 20.09, 23.47, 27.41]),
        (street, [.54, 7.71, 14.88, 22.04], [2.00, 9.44, 13.15, 16.61, 20.36])
    ]:
        for i, s in enumerate(centers):
            width = 1.08 if i in (0, len(centers)-1) else 1.45
            w.panel(s, 4.84, width, 20.48, blue, .032)
            if m.detail:
                w.box(s, 4.93, .46, .25, .37, iron, .14)
                w.panel(s, 4.98, .32, .12, "e5d6b0", .29)
        rooms(m, w, bays)
        for i, (u,v) in enumerate(zip(centers, centers[1:])):
            retail(m, w, u+.77, v-.77, w is street and i==2, i==1)
        w.box(w.length/2, 4.69, w.length, .19, .15, iron, .08)
        corner = centers[-1] if w is avenue else centers[0]
        w.panel(corner, 8.42, 1.03, 10.58, green, .078)
        for z in (8.42, 18.86):
            w.panel(corner, z, 1.03, .14, "b9995e", .11)

    # Blind part of the first brick field and projecting hotel blade.
    for n in range(10):
        street.box(6.08, 5.65+n*1.94, 1.76, .13, .115, "945548", .06)
    for h in (5.48, 8.58):
        street.box(7.68, h, .13, 1.45, .12, iron, .69)
    street.box(7.68, 5.57, .22, 1.16, 3.04, green, .81)
    rooms(m, m.wall(high[5],high[6]), [1.65,5.29,8.93], 1)

    # Low service enclosures along the west returns and scattered vent caps.
    for x,y,b,d,h in [(-7.36,7.47,7.42,4.52,1.54),
                      (-4.46,-12.08,3.18,4.70,1.79)]:
        m.box(x,y,25.34,b,d,h,brick("916253"),top=False,bottom=False)
        m.box(x,y,25.34+h,b+.18,d+.18,.16,"59585b")
    for x,y,b,d in [(-2.28,8.52,2.31,1.59), (-1.27,-9.19,1.95,2.66),
                    (-1.57,-11.65,1.56,1.06)]:
        m.box(x,y,25.34,b,d,.81,trim,bottom=False)
        m.box(x,y,26.15,b+.08,d+.08,.11,"bcb9ac")
        if m.detail:
            m.column(x,y,26.26,.42,.06,iron,10)
    for x,y in [(-8,12),(-5,12),(-1,12),(3,12),(7,12),
                (2,7),(6,7),(1,1),(7,1),(-4,-3),(1,-5),(7,-5),
                (-9,-11),(4,-12),(8,-12)]:
        m.column(x,y,25.34,.19,.47,trim,6)
        m.column(x,y,25.81,.29,.13,"cbc6ba",6)
