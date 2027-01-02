"""The small brownstone immediately east of the main Leo House entrance."""
from art import brick, glass, metal, room_window

PLACE = dict(name="Leo House · 330 West 23rd Street", group="building",
             at=[-73.99976983, 40.74559692], angle=-28.306076,
             view=[0, 6.7, 9.1, 20.64, 60, -160], frame=354,
             replace=[[0, 0, 1.6, 1.6]])

PLAN = [(-3.753, -8), (-1.372, -8), (-.139, -9.24), (2.25, -9.24),
        (3.66, -8.246), (3.661, 8.66), (-3.751, 8.66)]
STONE = "b58b79"
SILL = "dfc3a6"
IRON = metal("393337")
SASH = "ecdbbf"
ROWS = [(.42, 1.96), (3.15, 3.23), (7.53, 2.58), (11.36, 2.13), (14.78, 1.34)]


def street(m, wall):
    # Outer skin stands forward of the sash plane. Leave real reveals on
    # either side of the windows and a deeper recess for the service door.
    bays = (1.29, 3.72, 6.12)
    length = wall.length
    def skin(left, right, base, top):
        assert right > left and top > base
        wall.box((left+right)/2, base, right-left, .24, top-base, STONE, -.12)

    last = 0
    for row, (z, height) in enumerate(ROWS):
        if row:
            skin(0, length, last, z-.07)
        prev = 0
        for i, s in enumerate(bays):
            door = not row and i == 2
            arch = row == 1 and i == 2
            w = 1.51 if door or arch else (1.36 if row < 2 else 1.28)
            left, right = s-w/2, s+w/2
            skin(prev, left, last if not row else z-.07, z+height+.07)
            prev = right
            if door:
                wall.panel(s, .04, w, 2.41, "342a29", -.208)
                wall.panel(s, .08, 1.22, 2.29, "55423a", -.167)
                wall.box(s, 0, w, .41, .08, "968277", -.04)
                if m.detail:
                    for x in (s-.28, s+.28):
                        for h in (.24, 1.19):
                            wall.panel(x, h, .44, .78, "453328", -.124)
                    wall.box(s-.46, .93, .08, .17, .27, metal("c19b62"), -.09)
                continue
            if row == 0:
                skin(left, right, 0, z-.07)
            pane = room_window(("506471", "687984", "425765")[(i+row)%3], *wall.pt(s,z))
            assert w > .24 and height > w/2+.24
            if arch:
                # Broad round-headed inset around the smaller fanlight.
                wall.panel(s, z-.07, w, height+.14, STONE, -.175)
                wall.arch(s, z-.04, 2.05, height+.53, "906e60", .035)
                wall.arch(s, z, 1.89, height+.39, "b28773", .078)
                wall.arch(s, z+.12, 1.38, height-.12, SASH, .115)
                wall.arch(s, z+.22, 1.21, height-.3, pane, .155)
                wall.box(s, z+.1, 1.46, .35, .13, SILL, .05)
                if m.detail:
                    wall.panel(s, z+.22, .07, height-.31, SASH, .195)
                    wall.panel(s, z+height-.73, 1.23, .08, SASH, .2)
                    wall.panel(s, z+1.12, 1.23, .07, SASH, .2)
                continue
            wall.panel(s, z-.07, w, height+.14, "493832", -.204)
            wall.panel(s, z, w-.06, height, SASH, -.15)
            wall.panel(s, z+.085, w-.22, height-.17, pane, -.104)
            wall.box(s, z-.105, w+.17, .45, .145, SILL, -.012)
            if m.detail:
                wall.panel(s, z+height*.51, w-.18, .075, SASH, -.055)
                wall.box(s, z-.17, w+.08, .32, .065, "966f59", -.02)
            if row == 0:
                for j in range(1, 9 if m.detail else 5):
                    t = s+w*(j/(9 if m.detail else 5)-.5)
                    wall.box(t, z, .045, .065, height+.22, IRON, .085)
                for h in (.23, height-.1):
                    wall.box(s, z+h, w+.21, .17, .065, IRON, .055)
        skin(prev, length, last if not row else z-.07, z+height+.07)
        last = z+height+.07
    skin(0, length, last, 17.45)
    for z, h, depth, paint in [(17.36,.14,.18,"654e42"), (17.5,.57,.23,"503c33"),
                               (18.07,.15,.41,IRON), (18.22,.18,.57,"463b39")]:
        wall.box(length/2, z, length-.02, depth+.1, h, paint, (depth-.1)/2)
    for t in (.22, 1.95, 2.41, 4.99, 5.45, 7.18):
        wall.box(t, 17.28, .19, .43, .79, IRON, .18)
        if m.detail:
            wall.box(t, 17.89, .29, .49, .14, "806555", .21)
            wall.box(t, 17.39, .245, .4, .13, "725546", .12)
    if m.detail:
        for j in range(5):
            wall.panel(2.9+j*.4, 17.64, .24, .24, "856c56", .27)


def build(m):
    body = PLAN[:5]+[(3.661,8.42), (-3.751,8.42)]
    m.prism(body, 0, 17.38, brick("946457"), "98847a")
    street(m, m.wall(PLAN[5], PLAN[6]))
    for i,(a,b) in enumerate(zip(PLAN, PLAN[1:]+PLAN[:1])):
        if i == 5:
            continue
        wall = m.wall(a,b)
        wall.box(wall.length/2, 17.38, wall.length, .18, .76, "946f60", -.09)
        wall.box(wall.length/2, 18.14, wall.length, .21, .09, "d2bda4", -.105)
        if i >= 4:
            continue
        for z,h in ROWS:
            s = wall.length/2
            w = min(1.24,wall.length-.44)
            assert w > .28
            h = min(h,2.13)
            wall.panel(s,z,w,h,"d1b89f")
            wall.panel(s,z+.08,w-.16,h-.16,room_window("51616b",*wall.pt(s,z)),.08)
            if m.detail:
                wall.box(s,z-.09,w+.14,.21,.12,SILL,.05)
                wall.panel(s,z+h/2,w-.1,.065,SASH,.12)

    # Registered CityGML high plane, with its return along the hotel wall.
    high = [(-3.74,-2.33), (-2.31,-2.34), (-2.33,-.72), (1.31,-.75),
            (1.29,2.58), (-2.07,2.62), (-2.03,5.19), (-3.74,5.2)]
    m.prism(high,17.38,22.15,"c5ae93","e2d5bf")
    m.prism(high,22.15,22.23,"e4dac7","dcd3c3")
    m.box(-.39,.94,22.23,3.05,2.91,.12,metal("625e57"))
    m.box(-.39,.94,22.35,2.92,2.8,.145 if not m.detail else .105,glass("48555a"))
    if m.detail:
        for x in (-1.15,-.39,.37):
            m.box(x,.94,22.455,.055,2.81,.045,"aaa697")
        for y in (.21,1.67):
            m.box(-.39,y,22.455,2.93,.05,.04,"969489")
    m.box(-2.67,6.41,17.38,1.15,1.16,2.08,"ded0bb")
    for j in range(4):
        m.box(-2.67,6.99,18.73+j*.14,.81,.08,.075,IRON)
    for x,y,w,d,h in [(-1.83,-4.7,1.46,1.73,.86),(.31,-6.34,1.33,1.29,.64),
                       (2.48,4.1,.72,1.16,.84),(2.42,-3.95,.88,1.18,.73)]:
        m.box(x,y,17.38,w,d,h,metal("c4bcb0"),top="dfdace")
        if m.detail:
            m.column(x,y,17.38+h,w*.32,.09,IRON,10)
