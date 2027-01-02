"""515 Fulton Street, between the Offerman Building and 517."""
from art import glass, metal, window

PLACE = dict(name="515 Fulton Street", at=[-73.98468572, 40.69063656],
             angle=0, group="building", replace=[[0, 0, 2, 2]],
             view=[-4.48, -10.3, 6.9, 21.1, 46, 14], frame=320, detail=52)

# From the west shop jamb, counterclockwise. The rear turns toward Duffield.
PLAN = [(-7.46, -8.46), (-1.51, -12.15), (4.69, -.13),
        (5, 12.47), (-.07, 12.71), (-.47, 5.61)]
DECK = [(-7.18, -8.38), (-1.59, -11.85), (4.48, -.07),
        (4.78, 12.27), (.13, 12.49), (-.26, 5.55)]
STONE = "d8c9b7"
ALLOY = metal("c6c9c3")
EDGE = metal("68635f")
SLATE = metal("333945")


def build(m):
    f = m.wall(*PLAN[:2])
    c = f.length / 2
    # Recess just the entrance, leaving true glass returns on both sides.
    recess = [f.xy(c-1), f.xy(c-1, -.54), f.xy(c+1, -.54), f.xy(c+1)]
    m.prism([PLAN[0], *recess, *PLAN[1:]], 0, 3.72, "a49d94", False)
    m.prism(PLAN, 3.72, 15.21, STONE, "746965", bottom=True)
    shop(m, f, c)

    # Windowless four-storey screen with raised edges and two string courses.
    for side in (-1, 1):
        f.box(c+side*(c-.12), 3.72, .21, .1, 11.49, "e6d8c7", .05)
    for z, h, d in [(7.98, .38, .21), (11.73, .105, .14)]:
        f.box(c, z, f.length-.06, d, h, "c5b6a6", d/2)
        if m.detail:
            f.box(c, z+h, f.length-.04, d+.04, .065, "eee2cf", d/2+.02)
    f.box(c, 4.02, 6.58, .14, 1.48, SLATE, .07)
    f.box(c, 5.71, 5.52, .4, 2.04, metal("24252c"), .2)
    f.panel(c, 5.81, 5.32, 1.84, "b88c80", .43)
    if m.detail:
        for side in (-1, 1):
            f.box(c+side*2.19, 5.52, .18, .23, .19, EDGE, .14)
        f.box(c, 3.72, 6.92, .18, .09, ALLOY, .09)
    roof(m, f, c)


def shop(m, f, c):
    # One occupied display out of four glazed modules in both meshes.
    for side, pane in [(-1, window("597679")), (1, glass("46616a"))]:
        s = c+side*2.08
        f.panel(s, .17, 2.06, 3.49, pane, .04)
        f.box(s, .025, 2.14, .13, .14, ALLOY, .065)
        f.box(c+side*3.29, 0, .27, .14, 3.71, ALLOY, .07)
        f.box(c+side*1.03, .17, .075, .12, 3.54, ALLOY, .06)
        r = m.wall(f.xy(c+side, 0), f.xy(c+side, -.54))
        r.panel(.27, .18, .52, 3.45, glass("749090"), -side*.035)
        door = c+side*.48
        f.panel(door, .12, .87, 2.91, glass("304750"), -.50)
        f.box(c+side*.95, .02, .08, .14, 3.69, ALLOY, -.47)
        if m.detail:
            f.box(door, .03, .86, .09, .09, ALLOY, -.47)
            grip = c+side*.135
            for h in (.84, 1.74):
                f.box(grip, h, .044, .16, .045, EDGE, -.42)
            f.box(grip, .82, .048, .05, .99, ALLOY, -.33)
            f.panel(s, 3.4, 2.04, .21, glass("39494c"), .065)
            f.box(s, 3.65, 2.09, .11, .06, EDGE, .055)
    f.box(c, 0, .084, .13, 3.04, ALLOY, -.475)
    f.box(c, 3.04, 1.8, .16, .105, ALLOY, -.46)
    f.panel(c, 3.15, 1.79, .54, glass("26383e"), -.505)
    f.box(c, 0, 1.99, .54, .025, "c5baac", -.27)


def roof(m, f, c):
    for i, a in enumerate(PLAN):
        j = (i+1) % len(PLAN)
        rim = [a, PLAN[j], DECK[j], DECK[i]]
        m.prism(rim, 15.21, 15.62, "a49384", False)
        m.prism(rim, 15.62, 15.72, EDGE, "aea89e")

    # Translucent curb and parallel plant enclosure on the angled roof.
    f.box(c, 15.21, 4.24, 2.64, .29, EDGE, -4.65)
    f.box(c, 15.5, 4, 2.4, .14, glass("b5bfbd"), -4.65)
    if m.detail:
        for k in range(-2, 3):
            f.box(c+k*.72, 15.64, .065, 2.4, .055, ALLOY, -4.65)
    f.box(c+.13, 15.21, 4.41, 3.47, .25, EDGE, -10.6)
    f.box(c+.13, 15.46, 4.13, 3.29, .96, "b3aaa0", -10.6)
    f.box(c+.13, 16.42, 4.26, 3.4, .11, ALLOY, -10.6)
    if m.detail:
        for i in range(4):
            f.box(c+.13, 15.64+i*.16, 2.46, .09, .08, EDGE, -8.93)
    m.box(2.36, 10.06, 15.21, 3.6, 1.72, .34, "908982")
    m.box(2.36, 10.06, 15.55, 3.43, 1.53, .46, ALLOY)
    for x in (1.55, 3.17):
        m.column(x, 10.06, 16.01, .45, .1, EDGE, 12 if m.detail else 6)
        if m.detail:
            m.column(x, 10.06, 16.11, .17, .05, ALLOY)
