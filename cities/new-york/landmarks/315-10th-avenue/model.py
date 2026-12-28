"""315 Tenth Avenue, with local +X toward the avenue."""
from art import brick, glass, metal, room_window, window

PLACE = dict(name="315 Tenth Avenue", at=[-74.00202564, 40.75110455],
             angle=-29.23, group="building", replace=[[0, 0, 2, 2]],
             view=[5, 0, 10, 20.63, 49, -74])

# The two rear chamfers have different runs. Keep the shared endpoints.
PLAN = [(9.250, -3.839), (9.251, 3.837), (-6.419, 3.835),
        (-7.395, 2.672), (-10.122, 2.671), (-10.122, -.834),
        (-10.122, -2.636), (-7.355, -2.636), (-6.471, -3.841),
        (-3.692, -3.841)]
IRON = metal("332f30")
STONE = "d7bda1"
COPPER = metal("697e71")


def sash(m, wall, s, z, w, street):
    tint = room_window("42515a", *wall.pt(s, z+.9))
    wall.panel(s, z-.07, w+.16, 2.09, "412e29", .025)
    wall.panel(s, z, w, 1.94, tint, .06)
    if street or m.detail:
        wall.box(s, z+2, w+.33, .15, .26, STONE, .04)
        wall.box(s, z-.13, w+.27, .23, .13, "c9aa90", .075)
    if m.detail:
        wall.panel(s, z+.94, w+.05, .075, IRON, .095)
        wall.panel(s, z+1.86, w, .08, "736157", .095)
        for side in (-1, 1):
            wall.panel(s+side*(w/2+.02), z, .055, 1.94, IRON, .09)


def escape(m, wall, level, z):
    c = wall.length/2
    def post(a, b, r=.025):
        m.beam(wall.pt(*a), wall.pt(*b), r, IRON, 4)

    wall.box(c, z-.1, 3.68, 1.06, .1, IRON, .56)
    for h in (.15, .99):
        wall.box(c, z+h, 3.7, .055, .055, IRON, 1.065)
    for side in (-1, 1):
        s = c+side*1.81
        wall.box(s, z, .06, .06, 1, IRON, 1.065)
        wall.box(s, z+.99, .05, 1.06, .05, IRON, .54)
        post((s, z-.82, 0), (s, z-.09, .95), .048)
        if m.detail:
            for j in range(1, 5):
                post((s, z, j*.21), (s, z+1, j*.21))
    if m.detail:
        for j in range(-10, 11):
            s = c+j*.164
            post((s, z+.16, 1.065), (s, z+.99, 1.065), .019)
    if level:
        # Inclined stair with a second rail above its outer stringer.
        for d in (.36, .94):
            post((c-1.38, z-3.15, d), (c+1.38, z, d), .061)
        post((c-1.38, z-2.32, .94), (c+1.38, z+.83, .94), .035)
        if m.detail:
            for j in range(1, 13):
                wall.box(c-1.38+j*2.76/13, z-3.15+j*3.15/13,
                         .22, .61, .045, IRON, .65)
    elif m.detail:
        for s in (c-.32, c+.32):
            wall.box(s, z-1.35, .05, .05, 2.3, IRON, 1.14)
        for j in range(7):
            wall.box(c, z-1.29+j*.34, .65, .05, .04, IRON, 1.14)


def shop(m, f):
    f.panel(3.84, 0, 7.58, 3.86, "362826")
    # Two shop windows and a separate central apartment entry.
    for s, width, sill in [(1.64, 2.52, .48), (3.84, 1.18, .08), (6.04, 2.52, .48)]:
        f.panel(s, sill, width, 3.05-sill, glass("463932"), .08)
        if width > 2:
            for i in (-1, 0, 1):
                f.panel(s+i*.83, sill+.06, .75, 1.83,
                        window("805538") if (s < 2 and i == 0) else glass("56453b"), .115)
        else:
            f.panel(s, .1, 1.13, 2.36, "191c1d", .12)
            f.panel(s, .68, .88, 1.58, glass("62605a"), .15)
            f.box(s+.39, .95, .045, .07, .36, "bd9659", .19)
        f.box(s, 2.42, width, .12, .1, IRON, .11)
        if m.detail:
            for j in range(-2, 3):
                f.panel(s+j*width/5, 2.52, .038, .53, IRON, .15)
    for s in (.18, 3.06, 4.62, 7.5):
        f.box(s, 0, .31, .28, 3.68, brick("9e5037"), .05)
        f.box(s, 0, .33, .32, .34, "69524a", .07)
    for s in (1.62, 6.06):
        f.box(s, 3, 2.89, .81, .42, IRON, .41)
        f.box(s, 2.96, 2.91, .065, .055, "a48660", .81)
    f.box(3.84, 3.73, 7.66, .35, .19, STONE, .105)
    f.box(3.84, 0, 1.28, .44, .1, "81726a", .23)
    f.box(5.85, 3.76, .085, 1.72, .07, IRON, .86)
    f.box(5.85, 2.67, .11, 1.04, 1, IRON, 1.16)
    if m.detail:
        for z in (2.72, 3.6):
            f.box(5.85, z, .125, .98, .025, "aa8758", 1.16)


def build(m):
    m.prism(PLAN, 0, 17.53, brick("a34f38"), cap="d4cec2")
    f = m.wall(*PLAN[:2])
    back = m.wall(PLAN[4], PLAN[6])
    shop(m, f)
    for level in range(4):
        z = 4.58+level*3.15
        f.box(3.84, z+2.03, 7.67, .08, .14, STONE, .02)
        f.box(3.84, z-.12, 7.67, .09, .09, "ba9278", .02)
        for s in (.98, 2.95, 4.73, 6.7):
            sash(m, f, s, z, .96, True)
        for s in (.85, 2.65, 4.45):
            sash(m, back, s, z, .9, False)
        for i in (2, 7):
            sash(m, m.wall(PLAN[i], PLAN[i+1]), .75, z, .68, False)
        escape(m, f, level, z-.19)
    for s in (1.35, 3.96):
        back.panel(s, .35, 1.85, 2.74, glass("50453b"))
    for z, d, h, paint in [(16.44,.28,.12,IRON), (16.56,.32,.8,COPPER),
                            (17.36,.52,.17,metal("53695f"))]:
        f.box(3.835, z, 7.66, d, h, paint, d/2-.025)
    if m.detail:
        for j in range(17):
            f.box(.155+j*.46, 16.84, .12, .17, .5, "879487", .34)
        for s, z in ((.98, 7.73), (6.7, 10.88)):
            f.box(s, z, .72, .44, .39, "ada79c", .23)
            f.panel(s, z+.06, .59, .25, "574f46", .48)

    # Low inward parapets around the white roof and its narrow tail.
    for a,b in zip(PLAN, PLAN[1:]+PLAN[:1]):
        wall = m.wall(a,b)
        wall.box(wall.length/2, 17.53, wall.length, .16, .28, "b6a99c", -.08)
    m.box(.65, -.55, 17.53, 3.62, 3.16, 1.97, brick("815341"))
    m.box(.65, -.55, 19.5, 3.79, 3.32, .16, "605953")
    m.box(-1.18, -.6, 17.54, .09, 1, 1.75, IRON)
    for x,y in ((.1,-1.25),(1.46,.12)):
        m.box(x, y, 19.66, .89, .81, .32, "bdb9af")
        m.column(x, y, 19.98, .31, .06, IRON, 10)
    for x in (-4.1, -3.3, -2.5):
        m.box(x, 0, 17.53, .38, 6.12, .21, "b9af9f")
    for x,y in ((6.45,-3.39), (3.25,3.37), (-5.72,-3.34)):
        m.box(x, y, 17.53, 1.04, .57, 1.06, brick("93604e"))
        m.box(x, y, 18.59, 1.12, .65, .12, "b3a393")
    if m.detail:
        for y in (-2.35, 2.35):
            m.box(4.85, y, 17.53, 6.8, .085, .095, "988e80")
        for x in (3.6, 4.1, 7.3):
            m.column(x, 1.11, 17.53, .115, .52, IRON, 8)
