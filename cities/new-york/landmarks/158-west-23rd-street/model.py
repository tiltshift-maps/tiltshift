from art import brick, metal, glass, room_window

PLACE = dict(name="158 West 23rd Street", group="building",
             at=[-73.99506594, 40.74356026], angle=-28.980239,
             replace=[[0, 0, 2, 3]], view=[0, 12, 12.7, 20.17, 56, -158])

stone, shadow, chalk = "d2bd9e", "947e6c", "edddbf"
iron, wood = metal("302f35"), "9a5533"
plan = [(-3.1881, -13.8447), (3.1869, -13.8447), (3.187, -12.5972),
        (3.1888, 13.8447), (-3.1863, 13.8447)]


def build(m):
    m.prism(plan, 0, 24.32, brick("ab7964"), cap="c7c5b9")
    f = m.wall(plan[3], plan[4])
    back = m.wall(plan[0], plan[1])
    mid = f.length / 2

    def relief(x, z, w, h, depth, color):
        assert min(w, h, depth) > 0
        f.box(mid+x, z, w, depth, h, color, depth/2)

    def light(wall, x, z, width, height, color, frame, border):
        assert min(width, height) > 2*border > 0
        wall.panel(x, z, width, height, frame, .055)
        wall.panel(x, z+border, width-2*border, height-2*border,
                   room_window(color, *wall.pt(x, z)), .09)

    f.panel(mid, 0, 6.37, 7.47, "827d79", .018)
    f.panel(mid, 7.47, 6.37, 16.85, brick("c3ab91"), .018)
    # Paired doors and independent side lights below three transoms.
    for x in (-1.94, -.54, .54, 1.94):
        light(f, mid+x, .16, 1.28 if abs(x)>1 else 1.06, 2.64,
              "45535a", wood, .115)
        if m.detail:
            relief(x, .14, .96, .25, .125, wood)
            if abs(x)<1:
                relief(x*.32, 1, .045, .65, .17, stone)
    for x, w in [(-1.94, 1.28), (0, 2.15), (1.94, 1.28)]:
        light(f, mid+x, 2.82, w, .71, "526471", wood, .08)
        light(f, mid+x, 4.45, w, 2.25, "61727c", wood, .105)
        if m.detail:
            relief(x, 6.05, w, .075, .12, wood)
        if x:
            a, b = mid+x-.66, mid+x+.66
            m.quad(f.pt(a, 2.81, .63), f.pt(b, 2.81, .63),
                   f.pt(b, 3.54), f.pt(a, 3.54), "79aaa9")
            f.box(mid+x, 2.71, 1.32, .06, .11, "487678", .61)
    relief(0, 3.56, 5.28, .74, .12, "504b47")
    relief(0, 4.30, 5.4, .12, .22, chalk)
    relief(0, 6.72, 6.30, .61, .18, stone)
    relief(0, 7.33, 6.36, .14, .32, chalk)
    relief(0, 6.78, .49, .49, .25, shadow)
    # Continuous loft lights separated by black stiles.
    for i in range(5):
        z = 7.57 + i*3.37
        for j in range(4):
            x = (j-1.5)*1.23
            light(f, mid+x, z, 1.23, 2.52, ("59758a", "7591a0", "486275")[(j+i*i)%3], iron, .092)
            if m.detail and 0<i<4:
                relief(x, z-.61, .81, .25, .085, "ceb498")
            if m.detail:
                relief(x-.581, z+.02, .054, 2.48, .123, iron)
        relief(0, z-.10, 5, .10, .17, stone)
        if m.detail and i in (1, 2, 3):
            for x in (-1.23, 0, 1.23):
                relief(x, z-.31, .17, .21, .19, shadow)
        for j in range(3):
            s = mid+(j-1)*1.84
            light(back, s, z+.32, 1.23, 1.93, "587281", iron, .095)
            if m.detail:
                back.box(s, z+.22, 1.42, .19, .1, stone, .095)
                back.panel(s, z+1.38, 1.1, .061, iron, .122)

    # Corner shafts rise past the blind battlements.
    for sign in (-1, 1):
        x = sign*2.83
        relief(x, 0, .61, 4.35, .105, "a29a8e")
        relief(x, 4.35, .42, 2.37, .235, stone)
        relief(x, 7.88, .43, 12.27, .105, brick("b79e81"))
        relief(x, 20.15, .59, .77, .245, stone)
        relief(x, 20.92, .46, 4.65, .21, stone)
        relief(x, 25.57, .65, .24, .33, chalk)
        if m.detail:
            for dx in (-.18, .18):
                relief(x+dx, 20.95, .08, 4.57, .26, chalk)
            f.arch(mid+x, 24.46, .27, .92, shadow, .244)
            relief(x, 20.29, .33, .48, .30, chalk)
            relief(x, 4.16, .26, .19, .26, shadow)
    for z, h, d, c in [(20.28,.19,.135,stone),(20.8,.14,.22,chalk),
                        (23.62,.18,.19,stone),(23.8,.34,.125,shadow),
                        (24.14,.18,.32,chalk)]:
        relief(0, z, 5.04, h, d, c)
    m.box(0, 13.68, 24.32, 6.32, .33, .51, stone)
    for i in range(-2, 3):
        x = 1.08*i
        m.box(x, 13.68, 24.83, .74, .33, .44, stone)
        if m.detail:
            for dx in (-.16, .16):
                f.arch(mid+x+dx, 24.45, .21, .69, shadow, .04)
            m.box(x, 13.68, 25.27, .79, .41, .075, chalk)
    relief(0, 24.36, .65, .9, .18, stone)
    relief(0, 24.56, .39, .51, .24, shadow)

    # Light roof, low coping, service enclosure and a run of mechanical curbs.
    for x in (-3.06, 3.06):
        m.box(x, 0, 24.32, .21, 27.2, .43, stone)
    m.box(0, -13.71, 24.32, 6.32, .22, .43, stone)
    m.box(1.59, -9.9, 24.32, 2.56, 5.53, 2.54, brick("a36851"), top="eee7d8")
    for x, y, w, d, h in [(-1,-6,2.2,2.3,1.12), (-1.35,-2.7,1.2,2,.68),
                          (.02,1.15,2.22,2.45,.87), (1.6,6.4,1,3,.55)]:
        m.box(x, y, 24.32, w, d, h, metal("777a78"), top="959b97")
        if m.detail:
            m.column(x, y, 24.32+h, w*.32, .12, iron, 12)
            for i in range(4):
                m.box(x, y+d/2, 24.42+i*.1, w*.8, .1, .044, iron)
