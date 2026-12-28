"""Wythe at North Seventh. Local X runs down Seventh toward Wythe."""
from art import brick, glass, metal, room_window, standing_seam

PLACE = dict(name="168–170 Wythe Avenue", at=[-73.96078623, 40.71954829],
             angle=-39.245, group="building", view=[1, 1, 4.3, 20.05, 60, -94],
             detail=52, replace=[[0, 0, 3, 3]])

cream, lime, trim = "eddcc1", "91a34c", "fff1d6"
iron, zinc = metal("35353b"), metal("88847c")
rust, roof = standing_seam("884d39"), "a49c93"
X, Y = 15.084, 7.599


def sash(w, s, z, width=1, green=False):
    shade = "524238" if green else "63574c"
    w.panel(s, z-.08, width+.18, 1.83, shade)
    sample = z+.2 if w.cs > -.5 or s > 10 else z
    w.panel(s, z, width, 1.65, room_window("485962", *w.pt(s, sample)), .065)
    if w.model.detail:
        w.box(s, z-.12, width+.31, .19, .11, trim, .07)
        w.panel(s, z+.78, width, .07, trim, .09)
        w.panel(s, z+1.65, width+.24, .12, trim, .085)
        for side in (-1, 1):
            w.panel(s+side*(width+.08)/2, z, .07, 1.65, trim, .079)


def shop(w, s, width, count, base):
    w.panel(s, .12, width+.2, 2.52, base)
    for i in range(count):
        p = s + width*((i+.5)/count-.5)
        w.panel(p, .65, width/count-.085, 1.85, glass("465157"), .068)
        if w.model.detail:
            w.panel(p, 2.04, width/count, .057, base, .093)
            w.panel(p, .23, width/count-.17, .33, "cbbda5", .067)
    w.box(s, 2.79, width+.7, .18, .52, "d3bea2", .09)
    w.box(s, 2.90, width+.56, .06, .31, "ead8bb", .203)
    a, b = s-width/2-.4, s+width/2+.4
    navy = "282941"
    w.model.quad(w.pt(a, 2.52, .78), w.pt(b, 2.52, .78),
                 w.pt(b, 2.82, .06), w.pt(a, 2.82, .06), navy)
    w.panel(s, 2.35, width+.8, .17, navy, .78)
    if w.model.detail:
        for p in (a+.08, b-.08):
            w.model.beam(w.pt(p, 1.95), w.pt(p, 2.5, .76), .033, iron, 4)
        for i in range(3):
            p = s+width*(i-1)*.41
            w.box(p, 3.29, .055, .42, .06, iron, .22)
            w.model.column(*w.pt(p, 3.22, .41), .137, .12, zinc, 6, .045)


def escape(m, w):
    for p, z in [(5.8, 6.36), (8.18, 3.5)]:
        w.box(p, z, 2.14, .97, .11, iron, .5)
        w.box(p, z+.97, 2.14, .055, .055, iron, .97)
        for j in range(13 if m.detail else 4):
            w.box(p-1.04+2.08*j/(12 if m.detail else 3), z, .04, .044, 1, iron, .97)
        for end in (p-1.04, p+1.04):
            w.box(end, z+.97, .04, .96, .05, iron, .48)
            m.beam(w.pt(end, z-.62), w.pt(end, z, .92), .04, iron, 4)
    for d in (.22, .88):
        m.beam(w.pt(6.01, 6.4, d), w.pt(7.66, 3.54, d), .067, iron, 4)
    if m.detail:
        for j in range(13):
            w.box(6.01+j*.127, 6.37-j*.22, .185, .67, .048, iron, .55)
        for p in (8.58, 9.13):
            w.box(p, 2.94, .054, .06, 4.63, iron, 1)
        for j in range(16):
            w.box(8.85, 3+j*.288, .55, .05, .043, iron, 1)


def build(m):
    front = m.wall((X, -Y), (X, Y))
    seventh = m.wall((X, Y), (-X, Y))
    # Keep the narrow low return behind the end of the green street wall.
    m.prism([(-X,-Y), (X,-Y), (X,-6), (5.48,-6), (5.48,0), (-X,0)],
            0, 4.8, brick("986d58"), "857f77")
    m.prism([(-X,0), (5.48,0), (5.48,Y), (-X,Y)], 0, 8.3, rust, "c6c0b6")
    m.prism([(5.48,-6), (X,-6), (X,Y), (5.48,Y)], 0, 9.12, cream, roof)
    m.box(X-.19, -6.8, 4.8, .38, 1.6, 4.32, lime)
    front.panel(3.72, 3.28, 7.44, 5.84, lime, .024)
    front.panel(7.6, 0, 15.19, 3.31, "f1e5d4")
    for z in (3.3, 6.1, 8.86):
        front.box(3.72, z, 7.44, .16, .105, trim, .073)
    front.box(11.31, 8.88, 7.75, .16, .24, "bc9b70", .065)
    seventh.box(4.8, 8.88, 9.6, .16, .24, "bc9b70", .06)
    for z in (3.84, 6.62):
        for i, p in enumerate((1.42, 3.68, 5.8, 8.56, 11.14, 13.57)):
            sash(front, p, z, .95, i<3)
        sash(seventh, 6.56, z)
    for s in (4.38, 5.21):
        sash(seventh, s, 6.62, .69)
    for p in (3.3, 8.35):
        seventh.panel(p, 3.85, 2.08 if p>7 else 4.15, 2.33, "c88154")
    shop(front, 3.66, 5.25, 8, trim)
    shop(front, 11.82, 4.7, 4, trim)
    shop(seventh, 2, 3.02, 4, trim)
    front.panel(8.12, .01, 1.29, 2.77, "8a8075")
    front.panel(8.12, .07, 1.13, 2.37, trim, .075)
    front.panel(8.42, 1.45, .21, .8, glass("47464a"), .1)
    escape(m, front)

    # The old corrugated false gable stands proud of the flat membrane.
    for a, b in [(16,20), (20,24)]:
        m.tri(seventh.pt(a,8.29), seventh.pt(b,8.29), seventh.pt(20,9.92), rust)
        m.beam(seventh.pt(a if a==16 else b,8.31), seventh.pt(20,9.92), .082, iron, 4)
    seventh.box(19.91, 8.21, 20.35, .18, .1, iron)
    if m.detail:
        for j in range(49):
            p = 9.8+j*.418
            seventh.panel(p, .08, .38, 8.1, ("965737","814936","79412f","9d6549","784539")[j%5], .02)
        seventh.box(19.85, 6.71, 20.3, .1, .065, zinc, .1)
    for s in (11.23, 13.42, 15.68, 18.85, 22.22, 28.53):
        sash(seventh, s, 4.73, .78)
    seventh.panel(11.1, 0, 1.86, 3.12, "302725", .07)
    seventh.panel(11.1, .08, 1.55, 2.58, "5a3930", .102)
    seventh.box(11.1, 2.97, 2.16, .75, .12, iron, .36)
    for i in range(8):
        s = 20.61+i*1.15
        seventh.panel(s, .1, 1.11, 3.14, "b8a58a", .066)
        seventh.panel(s, 1.43, .91, 1.64, glass("445452"), .098)
        if m.detail:
            for dx in (-.49, .49):
                m.beam(seventh.pt(s-dx,.18,.13), seventh.pt(s+dx,1.34,.13), .065, "dfcdb1", 4)
    seventh.box(24.63, 3.24, 9.38, .29, .14, "766354", .12)

    # Low service court roof, raised lights and the separate upper curb.
    for x in (-9.7, -3.9, 1.54):
        m.box(x,-3.8,4.8, 3.4,4,.28, iron)
        m.box(x,-3.8,5.08, 3.08,3.66,.12, glass("778790"))
        if m.detail:
            for dx in (-.77,0,.77):
                m.box(x+dx,-3.8,5.2,.07,3.66,.055,zinc)
    m.box(-4.3,3.91,8.3, 3.8,5.8,.32, "8b8176")
    m.box(-4.3,3.91,8.62, 3.51,5.52,.08, "d4cec1")
    for y in (2.84,5.02):
        m.box(-4.3,y,8.7, 2.45,1.94,.47,zinc)
        m.column(-4.3,y,9.17,.66,.08,iron,10)
    m.box(6.03,6.32,9.12, 1.03,1.86,.91, "bba48c")
    m.box(6.03,6.32,10.03, 1.13,1.96,.13,zinc)
    m.box(10.28,.07,9.12,9.6,.19,.21,"73675b")
    for x in (5.57,14.98):
        m.box(x,.8,9.12,.18,13.59,.18,cream)
    if m.detail:
        for y in (-4.25,3.8):
            m.column(7.71,y,9.12,.21,.47,zinc,8)
            m.column(7.71,y,9.59,.3,.09,iron,8)
    rear = m.wall((-X,0),(5.48,0))
    for s in (2.2,5,8.5,11.6,15.7,18.5):
        rear.panel(s,5.57,.81,1.47,room_window("504946", *rear.pt(s,5.57)))
