"""244 Tenth Avenue. X follows the storefront toward West 24th."""
from art import brick, glass, metal, room_window

PLAN = [(-3.773, -7.9537), (3.775, -7.9536),
        (3.773, 7.9544), (-3.7749, 7.9544)]
PLACE = dict(name="244 Tenth Avenue", at=[-74.00333295, 40.7484243],
             angle=-118.98054, group="building", view=[0, -5, 8.9, 20.72, 54, 91], frame=320,
             replace=[[0, 0, 2, 2]], detail=58)

IRON = metal("313038")
TRIM = "643f32"
EDGE = "94634a"
FACE = -7.954


def build(m):
    b = m.box
    m.prism(PLAN, 0, 15.6, brick("b45940"), cap="877f79")
    for side in (-1, 1):
        y = -FACE * side

        def strip(x, z, width, depth, height, color, out=0):
            b(x, y+side*out, z, width, depth, height, color)

        for floor in range(4):
            z = 4.01 + 2.87*floor
            for bay, x in enumerate((-2.46, 0, 2.46)):
                pane = room_window(("435967", "536976", "405467")[(floor+bay)%3], x, y, z)
                strip(x, z, 1.12, .10, 1.98, "44342e")
                strip(x, z+.09, .94, .05, 1.79, pane, .065)
                strip(x, z-.095, 1.26, .25, .12, TRIM, .055)
                if m.detail:
                    strip(x, z+.95, 1, .07, .06, IRON, .10)
                    for dx in (-.50, .50):
                        strip(x+dx, z+.04, .055, .08, 1.86, IRON, .07)
                if side < 0:
                    strip(x, z+1.98, 1.39, .28, .18, TRIM, .08)
                    if m.detail:
                        strip(x, z+2.16, 1.54, .37, .075, EDGE, .125)
                        strip(x, z+1.91, 1.23, .22, .07, "80503b", .06)
        if side > 0:
            strip(-2.35, .04, 1.24, .12, 2.52, IRON)
            for x in (0, 2.45):
                strip(x, 1, 1.17, .12, 1.58, glass("455463"))
    # Bracketed entablature with five sunken panels.
    b(0, FACE-.09, 14.99, 7.52, .28, 1.04, "50382f")
    b(0, FACE-.17, 14.89, 7.54, .43, .14, TRIM)
    b(0, FACE-.24, 16.03, 7.54, .61, .14, "402f2c")
    for i in range(6):
        x = -3.5 + i*1.4
        b(x, FACE-.30, 15.0, .21, .23, 1, TRIM)
        if m.detail:
            b(x, FACE-.32, 15.78, .32, .36, .22, EDGE)
            if i < 5:
                b(x+.7, FACE-.25, 15.18, 1.04, .10, .13, EDGE)
                for j in range(6):
                    b(x+.27+j*.17, FACE-.26, 15.70, .09, .15, .15, TRIM)
    shop(m)
    escape(m)
    roof(m)


def shop(m):
    b = m.box

    def front(x, z, w, h, paint, depth=.16, out=.06):
        b(x, FACE-out, z, w, depth, h, paint)

    stone = "ac9281"
    front(0, 0, 7.53, 3.5, stone)
    front(-2.73, .05, 1.19, 2.91, IRON, .09, .17)
    front(-2.73, .4, .89, 1.83, glass("364449"), .06, .23)
    front(-2.73, 2.45, .96, .38, glass("536068"), .06, .23)
    front(.96, .02, 5.42, 3.01, IRON, .08, .17)
    for x in (-.76, 1.07, 2.84):
        door = x > 2
        offset = .22 if door else .39
        if not door:
            front(x, .04, 1.83, .34, stone, .31, .325)
        front(x, .38, 1.57 if door else 1.73, 2.53, glass("335058"),
              .08 if door else .4, offset)
        if m.detail:
            front(x, 2.38, 1.64 if door else 1.78, .065, IRON, .08,
                  .27 if door else .6)
    for x in (-1.67, .155, 1.98):
        front(x, .36, .10, 2.66, IRON, .49, .395)
    front(.96, 3.02, 5.52, .49, "553f36", .36, .245)
    for x in (-1.76, 3.66):
        front(x, 2.98, .065, .085, IRON, .98, .57)
    # Unlettered ochre awning, with a folded valance.
    for z, out, h, d, color in [(3.0, .69, .14, .95, "b36c38"),
                               (2.76, 1.13, .24, .07, "9b542c")]:
        front(.96, z, 5.55, h, color, d, out)
    if m.detail:
        front(.96, 2.72, 5.55, .04, "f1ce91", .08, 1.13)
        for x in (-2.38, 2.34):
            front(x, .91, .055, .47, "c2a576", .1, .29)


def escape(m):
    b = m.box
    y = FACE-1.03

    def rod(a, c, radius=.025):
        m.wire(a, c, radius, "292931")

    for i in range(4):
        z = 3.61 + 2.87*i
        w = (2.22, 3.06, 3.06, 2.48)[i]
        b(0, FACE-.51, z-.105, w, 1.07, .105, IRON)
        n = 16 if m.detail else 4
        for j in range(n+1):
            x = w*(j/n-.5)
            rod((x, y, z), (x, y, z+.93), .018 if j%4 else .034)
        rod((-w/2, y, z+.93), (w/2, y, z+.93), .038)
        for x in (-w/2, w/2):
            rod((x, FACE, z+.93), (x, y, z+.93), .034)
            rod((x, FACE, z-.72), (x, y, z-.06), .04)
            if m.detail:
                for j in range(1, 6):
                    rod((x, y+j*.17, z), (x, y+j*.17, z+.93), .016)
        if i == 3:
            continue
        for d in (.32, .89):
            rod((.93, FACE-d, z), (-.93, FACE-d, z+2.87), .065)
        if m.detail:
            for j in range(1, 13):
                b(.93-1.86*j/13, FACE-.605, z+2.87*j/13, .22, .61, .05, IRON)
        else:
            for j in range(1, 8):
                x, h = .93-1.86*j/8, z+2.87*j/8
                rod((x, FACE-.32, h), (x, FACE-.89, h), .056)


def roof(m):
    b = m.box
    for x in (-3.67, 3.67):
        b(x, 0, 15.6, .19, 15.87, .43, "a8907e")
    b(0, 7.85, 15.6, 7.15, .18, .43, "a8907e")
    # Raised survey tier along the 24th Street side.
    b(1.59, -.10, 15.6, 4.33, 6.24, 2.72, brick("91614e"))
    b(1.59, -.10, 18.32, 4.35, 6.38, .18, "b6ada0")
    b(-.58, -1.54, 15.6, .10, 1.09, 2.11, IRON)
    for x, y in [(-2.45, 5.87), (-1.09, 5.87), (2.55, 5.12)]:
        b(x, y, 15.6, 1.15, 1.22, .77, metal("aca799"))
        if m.detail:
            m.column(x, y, 16.37, .42, .07, IRON, 10)
            m.column(x, y, 16.44, .15, .035, "948d80", 8)
    if m.detail:
        for x in (-2.55, -2.11, -1.67):
            m.column(x, 3.78, 15.6, .12, .72, metal("83786d"), 8)
