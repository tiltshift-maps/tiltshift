"""465 Fulton Street. Distances along the shopfront start at the west jamb."""
from art import brick, glass, metal, room_window

PLACE = dict(name="465 Fulton Street", at=[-73.98653988, 40.69135571],
             angle=0, group="building", view=[-3.2, -6, 7.4, 20.5, 58, 20],
             detail=54, replace=[[0, 0, 2, 2]])


def build(m):
    a, b = (-6.61739, -6.48011), (-1.34146, -9.18994)
    c, d, e = (5.66147, 4.46411), (5.76181, 7.16353), (1.50227, 9.35130)
    f = m.wall(a, b)
    mid = f.length / 2
    stone = "e7e3d8"
    white = brick("dedfda")
    iron = metal("514542")
    zinc = metal("a8b0ae")
    trim = "f2eee3"
    dark = "323239"

    def box(x, y, z, w, depth, h, paint):
        assert min(w, depth, h) > 0
        f.box(x, z, w, depth, h, paint, -y)

    # Full envelope, recessed entry and the shorter pentagonal rear section.
    notch = [f.xy(x, -y) for x, y in ((2, 0), (2, .78), (3.93, .78), (3.93, 0))]
    m.prism([a, *notch, b, c, d, e], 0, 3.08, stone, cap=False)
    m.prism([a, b, c, d, e], 3.08, 11.2, brick("b49b85"), cap=False, bottom=True)
    l, r = m.wall(a, e).xy(10.91), m.wall(b, c).xy(10.91)
    m.cap([l, r, c, d, e], 11.2, "938e86")
    m.prism([a, b, r, l], 11.2, 13.7, brick("b8a290"), cap="cdcac0")
    f.panel(mid, 6.99, 5.93, 6.71, white, .024)

    # Aluminum-framed display lights wrap into the vestibule.
    for x in (1.18, 4.75):
        f.panel(x, .08, 1.64, 2.99, zinc, .032)
        f.panel(x, .16, 1.49, 2.13, room_window("49606a", *f.pt(x, .56)), .056)
        f.panel(x, 2.36, 1.49, .65, glass("71838a"), .056)
        if m.detail:
            box(x, -.075, .06, 1.63, .16, .1, "828788")
            box(x, -.04, 2.29, 1.62, .1, .07, trim)
    for u, v in zip(notch[::2], notch[1::2]):
        wall = m.wall(u, v)
        wall.panel(.39, .14, .69, 2.14, glass("374650"))
        wall.panel(.39, 2.36, .69, .64, glass("65757b"))
    entry = m.wall(notch[1], notch[2])
    entry.panel(.965, .04, 1.91, 3, zinc)
    entry.panel(.965, 2.36, 1.74, .61, glass("46545b"), .06)
    for x in (.53, 1.4):
        entry.panel(x, .2, .78, 2.04, glass("3c4e55"), .06)
        if m.detail:
            entry.box(.965 + (.09 if x > 1 else -.09), .91, .035, .105, .39, trim, .09)
    box(mid, .37, 0, 1.93, .83, .045, "bab4a8")
    box(mid, -.142, 3.08, 5.91, .32, .94, metal("25252d"))
    box(mid, -.038, 4.02, 5.91, .1, 3.27, "949b9f")
    if m.detail:
        for i in range(6):
            for j, (z, h) in enumerate(((4.02, .43), (4.45, .95), (5.4, .95), (6.35, .94))):
                f.panel(mid + (i-2.5)*.985, z+.018, .949, h-.036,
                        ("c6cbcd", "cdd1d2", "c9ced1")[(i+j*2) % 3], .113)
        box(mid, -.19, 3.99, 5.88, .39, .03, iron)
    else:
        f.panel(mid, 4.02, 5.91, 3.27, "c9ced1", .113)

    # Broad four-light opening with a pale boarded lower sash at the left.
    f.panel(mid, 7.29, 5.09, 1.97, "807c72", .05)
    for i in range(4):
        x = mid + (i-1.5)*1.235
        pane = room_window("50616d", *f.pt(x, 7.56))
        f.panel(x, 7.36, 1.115, 1.81, pane, .08)
        if i == 0:
            f.panel(x, 7.37, 1.11, 1.18, "bec5c9", .099)
        box(x, -.066, 8.55 if not i else 8.2, 1.12, .16, .06, dark)
    for i in range(5):
        box(mid + (i-2)*1.235, -.054, 7.29, .12, .17, 1.97, stone)
    box(mid, -.087, 9.26, 5.34, .24, .14, trim)
    if m.detail:
        box(mid, -.054, 9.4, 5.21, .17, .08, stone)
        box(mid, -.065, 7.24, 5.16, .24, .05, trim)

    for x in (mid-1.95, mid, mid+1.95):
        f.arch(x, 10.02, 1.04, 1.84, "a49d91", .055)
        f.arch(x, 10.08, .93, 1.68, trim, .079)
        f.arch(x, 10.15, .8, 1.53, room_window("505c67", *f.pt(x, 10.15)), .102)
        box(x, -.066, 10.78, .82, .16, .065, dark)
        box(x, -.072, 9.96, 1.08, .21, .085, stone)

    # Swept metal crown. Each profile follows the same shallow segmental rise.
    def rise(x):
        return 13.36 - .59*((x-mid)/mid)**2

    def sweep(z, h, inside, outside, paint):
        n = 20 if m.detail else 10
        prev = None
        for i in range(n+1):
            x = .025 + (f.length-.05)*i/n
            base = rise(x)+z
            section = [f.pt(x, base+dz, out) for dz, out in
                       ((0, outside), (h, outside), (h, inside), (0, inside))]
            if prev:
                for j in range(4):
                    k = (j+1) % 4
                    m.quad(prev[j], section[j], section[k], prev[k], paint)
            else:
                m.quad(*section, paint)
            prev = section
        m.quad(*reversed(prev), paint)

    sweep(-.53, .53, -.02, .15, iron)
    sweep(0, .19, -.03, .58, dark)
    sweep(.19, .15, -.04, .63, metal("765c50"))
    if m.detail:
        sweep(-.56, .065, .015, .185, "70594d")
        sweep(.065, .05, .56, .62, "8e7865")
    for i in range(11):
        x = mid + (i-5)*.552
        box(x, -.296, rise(x)-.45, .097, .32, .48, iron)
        if m.detail:
            box(x, -.345, rise(x)-.16, .136, .435, .11, "65534a")

    # Low perimeter flashing, small vents and hatch on the white membrane.
    for x in (.095, 5.83):
        box(x, 5.53, 13.7, .16, 10.72, .16, "bab4aa")
        box(x, 13.1, 11.2, .16, 4.36, .17, "827770")
    box(mid, 10.8, 13.7, 5.56, .17, .12, "b6b2a7")
    box(2.39, 17.66, 11.2, 4.74, .18, .17, "827770")
    box(3.83, 8.57, 13.7, 1.09, 1.43, .18, zinc)
    if m.detail:
        box(3.83, 8.57, 13.88, .94, 1.28, .05, "e1ded4")
    for x, y in ((.64, 6.9), (1.36, 8.69), (2.17, 8.3), (4.98, 2.71)):
        m.column(*f.xy(x, -y), 13.7, .109, .33, iron, 8)
        m.column(*f.xy(x, -y), 14.03, .15, .055, zinc, 8)
    rear = m.wall(d, e)
    for z in (5.01, 8.18):
        for x in (1.24, 3.54):
            rear.panel(x, z, .88, 1.57, room_window("4d5658", *rear.pt(x, z+.2)))
            if m.detail:
                rear.box(x, z-.09, 1.06, .18, .09, "948676")
                rear.panel(x, z+.78, .88, .06, iron, .062)
