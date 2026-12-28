"""Park front of the former Bigelow house after the apartment conversion."""
from art import brick, glass, metal, room_window

PLACE = dict(name="21 Gramercy Park South", group="building",
             at=[-73.985999939, 40.737344364], angle=-28.567,
             replace=[[0, 0, 2, 2]], view=[.55, 10, 11, 20.31, 57, -163])

# Command 68, rotated to put the park at +Y. Retain shared survey vertices.
PLAN = [(4.4679, 12.6113), (-3.3633, 12.6172), (-3.3717, 1.6535),
        (-3.399, -1.5637), (-3.4085, -14.0937), (4.5075, -14.1247)]
HEAD = [(-.3239, 1.6761), PLAN[2], PLAN[3], (-.3513, -1.5411)]
IRON = metal("292a30")
BUFF = brick("c99971")
SILL = "ddaf87"


def build(m):
    m.prism(PLAN, -.22, 17.57, brick("ac785b"), "cecac0")
    front = m.wall(*PLAN[:2])
    front.panel(3.915, 0, 7.83, 17.57, BUFF, .028)
    rear = m.wall(*PLAN[4:])
    # Low coping enclosing the white roof, with a break for the elevator house.
    for a, b in zip(PLAN, PLAN[1:] + PLAN[:1]):
        if a == PLAN[2]:
            continue
        wall = m.wall(a, b)
        mid = wall.length / 2
        wall.box(mid, 17.57, wall.length, .23, .46, BUFF, -.115)
        wall.box(mid, 18.03, wall.length, .29, .07, metal("817972"), -.11)
    front.box(3.915, 17.04, 7.82, .12, .085, SILL, .05)
    m.prism(HEAD, 17.57, 21.87, brick("a0806c"))
    m.prism(HEAD, 21.87, 22, metal("777571"), "dedbd1")
    service = m.wall(HEAD[3], HEAD[0])
    service.panel(1.04, 17.59, 1, 2.08, metal("666361"))
    service.panel(2.32, 19.91, .93, .77, IRON)
    for y in (-9.6, 6.8):
        m.box(3.92, y, 17.57, .67, 1.02, 1.12, BUFF)
        m.box(3.92, y, 18.69, .77, 1.13, .11, "87817a")
    if m.detail:
        for i in range(6):
            service.panel(2.32, 19.94 + .12*i, .93, .04, "aca498", .07)
        for y in (-6, -4.8, 3.7):
            m.column(.65, y, 17.57, .15, .53, metal("999993"), 8)
            m.column(.65, y, 18.10, .24, .09, IRON, 8)

    def sash(wall, s, z, width, height, twin=True):
        tint = room_window("53758b", *wall.pt(s, z))
        wall.panel(s, z-.07, width+.15, height+.15, IRON, .064)
        wall.panel(s, z, width, height, tint, .089)
        if twin:
            wall.panel(s, z, .101, height, IRON, .126)
        wall.panel(s, z+height*.42, width, .075, IRON, .12)
        if m.detail:
            for fraction in (.14, .28, .57, .72, .87):
                wall.panel(s, z+height*fraction, width, .032, IRON, .114)
            wall.box(s, z-.125, width+.21, .22, .085, SILL, .075)

    # Two ranks of paired steel sash with a short grille below each sill.
    for i in range(5):
        z = 3.67 + 2.81*i
        for j, s in enumerate((2.08, 5.75)):
            sash(front, s, z, 1.83, 1.53)
            if i:
                front.panel(s, z-.57, 1.05, .43, "664c40", .069)
                if m.detail:
                    for k in range(5):
                        front.panel(s, z-.535+.077*k, 1, .029, "423332", .105)
            offset = ((0, 0), (-1, 0), (1, -1), (-1, 0), (1, 1))[i][j]
            if offset:
                x = s + .46*offset
                front.box(x, z+.015, .69, .48, .49, metal("c9c7b9"), .33)
                front.panel(x, z+.07, .56, .39, "555758", .587)
                if m.detail:
                    for k in range(5):
                        front.panel(x, z+.10+.071*k, .56, .022, "92948e", .615)
    front.box(3.915, 3.49, 7.83, .19, .10, SILL, .075)
    sash(front, 1.85, .64, 1.8, 1.65)
    sash(front, 4.9, .64, .86, 1.65, False)
    for i in range(6):
        for s, width in ((1.36, 1.49), (3.96, .8), (6.51, 1.49)):
            sash(rear, s, .71+2.81*i, width, 1.49, width > 1)

    # Right-hand flush entry with a glass upper light and panelled lower leaf.
    front.box(6.78, 0, 1.19, .13, 2.51, IRON, .087)
    front.panel(6.78, 1.18, .82, 1.09, glass("364856"), .18)
    front.panel(6.78, .18, .82, .79, "514442", .18)
    front.panel(6.78, .24, .72, .67, "262324", .205)
    front.box(6.37, .86, .06, .11, .37, metal("d2a364"), .22)
    front.box(6.78, 0, 1.49, .55, .105, "ae9987", .28)
    for s in (5.93, 7.61):
        front.box(s, 2.05, .13, .19, .35, "f7e7ca", .14)
    front.panel(5.98, 1.18, .19, .49, metal("807c77"), .09)
    front.box(3, 0, 5.94, 1.83, .26, "ad9a83", .94)
    front.box(3, .255, 5.97, .21, .085, "d8c7ac", 1.78)
    for rail in (m.wall(front.xy(.06, 1.78), front.xy(5.94, 1.78)),
                 m.wall(front.xy(5.94, 1.78), front.xy(5.94, .1))):
        for z in (.4, 1.1, 1.24):
            rail.box(rail.length/2, z, rail.length, .055, .045, IRON)
        count = round(rail.length / (.155 if m.detail else .31))
        for i in range(count+1):
            w = .066 if i % 9 == 0 else .034
            rail.box(rail.length*i/count, .29, w, w, 1.01, IRON)
