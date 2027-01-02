"""51 Mercer, existing conditions in the September 2026 hearing photos."""
from art import brick, metal, glass, window

PLACE = dict(name="51 Mercer Street", group="building",
             at=[-74.00125897, 40.721857], angle=57.221492,
             replace=[[0, 0, 1.6, 1.6]], view=[0, -14.3, 5, 21.52, 31, -71],
             frame=380)

F = -14.561
B = 14.561
buff = brick("cb875f")
iron = metal("29292b")
sash = metal("534f4a")
stone = "ddc4a0"
tar = "746e68"


def edge(y, right):
    return (4.08455 if right else -4.09212) + (y-F)*.0067/(B-F)


def build(m):
    box = m.box

    def front(x, z, width, height, color, start, end):
        assert width > 0 and height > 0 and end > start
        box(x, F+(start+end)/2, z, width, end-start, height, color)

    def strip(y):
        return [(edge(y, side), y) for side in (False, True)]

    # Two continuous party lines with the survey's dogleg in the roof break.
    a, b = -1.34, -.43
    jog = [(-2.30, a), (-2.30, b)]
    m.prism(strip(F+.32)+[(edge(a, True), a)]+jog+[(edge(b, False), b)],
            0, 10.22, brick("a36751"), tar)
    m.prism([(edge(b, False), b)]+jog[::-1]+[(edge(a, True), a)]+strip(B)[::-1],
            0, 7.8, brick("99614d"), "89837b")

    # Full-depth reveals cut out of the street skin.
    def field(left, right, low, high):
        ring = [(left, F), (right, F), (right, F+.32), (left, F+.32)]
        m.prism(ring, low, high, buff)

    L, R = edge(F, False), edge(F, True)
    field(L, -3.48, 0, 4.45)
    field(-3.48, -1.28, 3.6, 4.45)
    field(-2.29, -1.28, 0, .57)
    field(-1.28, -.10, 0, 4.45)
    field(3.70, R, 0, 4.45)
    field(L, R, 4.45, 6.46)
    field(L, -3.12, 6.46, 8.08)
    field(-1.16, .86, 6.46, 8.08)
    field(2.82, R, 6.46, 8.08)
    field(L, R, 8.08, 10.35)

    # Two paired double-hungs, one occupied apartment bay.
    for i, x in enumerate((-2.14, 1.84)):
        front(x, 6.46, 1.96, 1.62, sash, .105, .32)
        for dx in (-.465, .465):
            front(x+dx, 6.56, .816, 1.42,
                  window("a7aca1") if i else glass("708080"), .071, .105)
            front(x+dx, 7.21, .816, .075, iron, .035, .071)
            if m.detail:
                for n in range(8):
                    front(x+dx, 7.52+n*.055, .79, .022, "beb9a5", .047, .071)
        front(x, 6.36, 2.11, .10, "e5ac7d", -.12, .04)
        front(x, 8.08, 2.1, .19, "d89969", -.035, 0)
        if m.detail:
            for n in range(15):
                front(x-.98+n*.14, 8.09, .091, .17, "f1bc8b", -.06, -.035)
            for dx in (-.91, 0, .91):
                front(x+dx, 6.47, .058, 1.60, "847868", .012, .105)

    # Private panel door, frosted sidelight, paired dark transoms.
    front(-2.38, 0, 2.2, 3.6, iron, .13, .32)
    front(-1.82, .66, .84, 1.95, glass("839292"), .10, .13)
    for x in (-2.912, -1.848):
        front(x, 2.75, .94, .34, glass("384345"), .09, .13)
        front(x, 3.18, .94, .33, sash, .10, .13)
    front(-2.38, 3.60, 2.32, .14, "e4a06c", -.06, .02)
    if m.detail:
        for z, h in ((.19, .69), (1.04, 1.43)):
            front(-2.90, z, .84, h, "484042", .09, .13)
            front(-2.90, z+.05, .74, h-.1, "322b2a", .068, .09)
        front(-2.54, .98, .05, .28, metal("c29d69"), .02, .13)
        front(-3.67, 1.21, .13, .27, sash, -.05, 0)
        for x in (-1.06, -.42):
            front(x, .29, .27, .23, iron, -.023, 0)

    # Fixed wicket at left of a three-light sectional overhead door.
    front(1.80, 0, 3.80, 4.45, iron, .205, .32)
    for i, x in enumerate((.48, 1.41, 2.29, 3.17)):
        for j in range(7):
            tint = ("526268", "41535a", "667479", "52646c")[i]
            front(x, .13+j*.61, .79, .53, glass(tint), .16, .205)
    front(.955, 0, .107, 4.45, iron, .07, .205)
    for x in (-.063, 3.663):
        front(x, 0, .109, 4.45, iron, -.052, .205)
        box(x, F-.06, 0, .215, .24, .46, iron)
        m.column(x, F-.205, 0, .178, .43, sash, 10, upper=.065)
    front(1.8, 4.36, 3.62, .09, iron, -.04, .205)
    if m.detail:
        for j in range(6):
            front(2.285, .672+j*.61, 2.54, .049, iron, .114, .205)
        front(.81, .88, .052, .41, sash, .074, .16)
        front(-.48, 3.25, .05, .54, iron, -.45, 0)
        front(-.48, 3.76, .08, .06, iron, -.57, 0)

    # Recessed-looking sawtooth belt and raised center parapet.
    front(0, 9.84, 7.91, .16, "784635", -.028, 0)
    front(0, 10, 8.03, .083, "ecb98c", -.105, 0)
    if m.detail:
        for i in range(55):
            x = (i-27)*.142
            m.prism([(x-.064, F-.028), (x, F-.116), (x+.064, F-.028)],
                    9.84, 10, "d99465")
    front(0, 10.35, 8.17, .075, stone, -.077, .32)
    front(0, 10.425, 2.08, .255, buff, 0, .32)
    front(0, 10.68, 2.21, .085, stone, -.063, .35)

    for side in (-1, 1):
        box(side*3.96, -7.79, 10.22, .22, 12.90, .28, "af9079")
        box(side*3.96, 7.06, 7.8, .22, 14.96, .31, "a38672")
    box(.80, -1.45, 10.22, 6.1, .22, .28, "af9079")
    box(-3.10, -.55, 10.22, 1.5, .22, .28, "af9079")
    box(-2.36, -1, 10.22, .22, .90, .28, "af9079")
    box(0, 14.44, 7.8, 7.7, .23, .31, "a38672")

    # Low rear service cluster and circular roof light.
    n = 24 if m.detail else 12
    m.column(0, 9.6, 7.8, 1.44, .24, metal("b7b4aa"), n)
    m.column(0, 9.6, 8.04, 1.30, .19, glass("79939e"), n, upper=1.12)
    for x, y, z in ((2.35, 3, 7.8), (2.35, 5.1, 7.8), (-2.62, -4, 10.22)):
        box(x, y, z, 1.25, 1.56, .14, iron)
        box(x, y, z+.14, 1.13, 1.44, .53, metal("bab7ab"))
        m.column(x, y, z+.67, .43, .055 if m.detail else .082, iron, n)
        if m.detail:
            for i in range(-3, 4):
                box(x+i*.10, y, z+.725, .034, .56, .027, sash)
    if m.detail:
        for x in (-.86, .86):
            box(x, -7.5, 10.22, .045, 10.4, .024, "938981")
        for y in (2, 6, 12):
            m.column(-3.25, y, 7.8, .103, .65, sash, 8)
            m.column(-3.25, y, 8.45, .16, .065, metal("cfccc1"), 8)
