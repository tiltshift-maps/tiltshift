"""Fulton, Pearl and Willoughby. Wall distances run counterclockwise."""
from art import brick, glass, metal, room_window

PLACE = dict(name="423 Fulton Street", group="building",
             at=[-73.98807571, 40.69204595], angle=0,
             replace=[[0, 0, 2, 2]], view=[-2, -2, 8, 20.03, 45, 69], frame=320)

PLAN = [(-4.636, -15.784), (.557, -18.737), (4.053, -5.265),
        (4.981, 15.612), (-3.225, 15.978)]
IRON = metal("293039")
STONE = "d3b996"
OCHRE = "af8867"
WOOD = "744b39"


def crown(w, n, pitch):
    # Projecting fluted pier heads interrupt a polychrome tile course.
    for i in range(n+1):
        x = min(w.length-.47, max(.47, pitch*i))
        w.box(x, 13.58, .86, .31, 2.11, OCHRE, .045)
        w.box(x, 13.38, .49, .46, 2.67, STONE, .08)
        w.box(x, 14.36, .44, .18, .36, "486e66", .33)
        if w.model.detail:
            for d in (-.33, .33):
                w.box(x+d, 13.77, .095, .19, 1.8, STONE, .18)
            for z in (14.25, 14.75, 15.18, 15.62):
                w.panel(x, z, .45, .055, "765c49", .33)
            w.box(x, 13.19, .19, .22, .31, "e7c789", .18)
            w.box(x, 16.05, .35, .36, .11, "eed8ae", .08)
    mid = w.length/2
    w.box(mid, 13.9, w.length-.08, .24, 1.45, STONE, -.01)
    w.panel(mid, 14.82, w.length-.2, .31, "925641", .13)
    w.box(mid, 15.13, w.length-.09, .29, .26, "e1cda9", .012)
    if w.model.detail:
        w.panel(mid, 14.7, w.length-.2, .12, "e5bd76", .14)
        for i in range(n):
            for j in range(1, 8):
                s = pitch*(i+j/8)
                w.model.quad(w.pt(s-.25, 14.98, .15), w.pt(s, 14.84, .15),
                             w.pt(s+.25, 14.98, .15), w.pt(s, 15.12, .15), "557d73")


def offices(w, count, side):
    pitch = w.length/count
    crown(w, count, pitch)
    for i in range(count):
        x = (i+.5)*pitch
        width = pitch-(1.86 if side == 'south' else 1.28)
        assert width > 2
        if i and w.model.detail:
            w.box(i*pitch, 4.28, .68, .16, 9.46, brick("b88258"), .018)
        for j, z in enumerate((4.4, 7.7, 11)):
            h = 2.77
            tint = ("67828b", "91a5aa", "778f97")[(i+j)%3]
            pane = room_window(tint, *w.pt(x, z))
            w.box(x, z, width, .09, h, IRON, .013)
            w.panel(x, z+.11, width-.22, h-.22, pane, .082)
            parts = 3 if side == 'south' else 4
            for k in range(1, parts):
                w.panel(x+width*(k/parts-.5), z+.09, .082, h-.18, IRON, .108)
            w.panel(x, z+.8, width-.15, .08, IRON, .115)
            if w.model.detail:
                w.box(x, z-.07, width+.08, .21, .1, "82614c", .052)
                for k in range(parts):
                    if parts == 3 or k in (0,3):
                        w.panel(x+width*((k+.5)/parts-.5), z+1.87,
                                width/parts-.09, .074, IRON, .12)
            if side == 'west' and i < 4 and j == 0:
                w.box(x, z+1.24, width, .12, 1.52, "d5cabb", .135)
            if (j == 0 and side != 'north') or (j == 1 and
                    (side == 'south' or (side == 'west' and i == 4))):
                u = x+(.34*width if i%2 else -.3*width)
                w.box(u, z+.08, .68, .52, .52, metal("b5b2a1"), .24)
                if w.model.detail:
                    w.panel(u, z+.15, .55, .37, IRON, .52)
    if side != 'north':
        x = w.length-pitch/2
        for z, paint in [(7.17, "eee4d3"), (10.46, "324560")]:
            w.box(x, z, pitch-.41, .35, .51, paint, .164)
        if side == 'west':
            w.box(x, 5.18, pitch-1.2, .14, 1.88, "a74343", .17)
            w.box(x, 7.74, pitch-1.2, .14, 2.68, "cfbcb2", .17)
        else:
            w.box(w.length-.43, 6.3, .22, 1.32, 2.86, "31465b", .63)


def shops(w, side):
    north = side == 'north'
    south = side == 'south'
    span = w.length if north else (0 if south else 13.1)
    if span:
        w.box(span/2, .01, span, .15, 4.15, "48403a", .005)
        for i in range(2 if north else 3):
            pitch = span/(2 if north else 3)
            x = pitch*(i+.5)
            w.panel(x, .53, pitch-.34, 2.45, room_window("597976", *w.pt(x, 1)), .11)
            for d in (-1, 0, 1):
                w.panel(x+d*pitch/4, .53, .08, 2.45, IRON, .14)
        # Folded green canopy and hanging valance
        a,b = .04, span-.05
        w.model.quad(w.pt(a,3.06,1.04), w.pt(b,3.06,1.04),
                     w.pt(b,3.91,.06), w.pt(a,3.91,.06), "246053")
        w.box(span/2, 2.7, span-.09, .09, .37, "1e5148", 1)
        for s in (a,b):
            w.model.tri(w.pt(s,3.06,.06), w.pt(s,3.06,1.04),
                        w.pt(s,3.91,.06), "285847")
    if north:
        return
    if not south:
        w.box(14.44, .02, 2.62, .18, 4.12, IRON, .018)
        w.panel(14.44, .04, 1.97, 2.97, glass("26383a"), .14)
        for s in (13.34, 15.54):
            w.box(s, .08, .23, .36, 3.36, STONE, .1)
        w.box(14.44, 3, 2.52, .36, .6, "efe2cc", .16)
        if w.model.detail:
            for i in range(-3,4):
                w.box(14.44+i*.22, 2.71+abs(i)*.06, .12, .23, .56, STONE, .28)
    start = 0 if south else 15.81
    length = w.length-start
    x = start+length/2
    w.box(x, .01, length, .18, 4.17, WOOD, .015)
    if w.model.detail:
        for i in range(14):
            w.panel(x, .12+.29*i, length-.05, .105, "90634b", .125)
    run = length if south else 10.8
    w.box(w.length-run/2, 2.8, run, .44, .62, IRON, .205)
    for c,width,z in ([(1.1,1.65,.04),(3.18,2.37,.6)] if south else
                      [(23.25,2.85,.35),(28.03,3.26,.04)]):
        assert c+width/2 < w.length and c-width/2 > start
        w.box(c, .015, width+.28, .28, 2.77, IRON, .09)
        w.panel(c, z, width, 2.71-z, room_window("42616a", *w.pt(c, z)), .25)
        w.panel(c, z, .085, 2.71-z, IRON, .28)
        w.panel(c, 1.95, width, .086, IRON, .29)


def escape(w):
    x = w.length*.75

    def rod(s, z, t, top, out):
        w.model.beam(w.pt(x+s,z,out), w.pt(x+t,top,out), .045, IRON, 4)

    for i,z in enumerate((4.32, 7.62, 10.92)):
        w.box(x, z, 5.04, 1.4, .16, IRON, .65)
        w.box(x, z+1.08, 5.04, .09, .086, IRON, 1.3)
        n = 20 if w.model.detail else 4
        for j in range(n+1):
            w.box(x-2.47+4.94*j/n, z+.16, .063, .065, .92, IRON, 1.3)
        for d in (-2.47,2.47):
            w.box(x+d, z+1.08, .08, 1.26, .086, IRON, .63)
            w.box(x+d, z+.16, .08, .08, .92, IRON, .14)
        if i:
            for out in (.49, 1.05):
                rod(1.44, z-3.18, -1.44, z+.08, out)
                if w.model.detail:
                    rod(1.44, z-2.4, -1.44, z+.86, out)
            if w.model.detail:
                for k in range(1,13):
                    w.box(x+1.44-.222*k, z-3.18+.25*k, .25, .64, .063, IRON, .77)
                for d,h in ((1.44,-3.18),(-1.44,.08)):
                    for out in (.49, 1.05):
                        rod(d,z+h,d,z+h+.8,out)
    if w.model.detail:
        for d in (1.84,2.42):
            rod(d,11,d,16,.48)
            w.box(x+d,15.24,.07,.6,.08,IRON,.2)
        for j in range(14):
            w.box(x+2.13,11.3+.35*j,.58,.075,.06,IRON,.48)


def build(m):
    m.prism(PLAN, 0, 14.83, brick("bf8d62"), "42454a")
    front, bend, party, rear, pearl = m.walls(PLAN)
    for w, n, side in [(front,1,'south'), (pearl,6,'west'), (rear,2,'north')]:
        offices(w, n, side)
        shops(w, side)
    escape(pearl)
    bend.box(bend.length/2,14.8,bend.length,.17,.59,"886b58",-.1)
    # Survey upper tier translated back with its east edge on the party line.
    for a,b in ((0,1.33),(10.44,party.length)):
        party.box((a+b)/2,14.8,b-a,.17,.59,"886b58",-.1)
    def edge(y):
        return 4.053+(y+5.265)*.928/20.877
    pent = [(.095,.86),(1.78,.8),(1.595,-3.76),(edge(-3.88),-3.88),
            (edge(5.05),5.05),(.282,5.24)]
    m.prism(pent,14.83,19.4,brick("86654f"),"57565a")
    for w in m.walls(pent):
        w.box(w.length/2,19.19,w.length-.04,.19,.18,"a39a87",-.10)
    m.box(2.45,2.87,19.4,1.7,1.36,.15,"94948d")
    if m.detail:
        vent = m.wall(pent[-1],pent[0])
        vent.box(2,15.7,1.56,.15,1.5,IRON,.05)
        for j in range(7):
            vent.panel(2,15.8+.19*j,1.51,.085,"898989",.15)
        m.column(-2,-9,14.83,.049,3.05,IRON,6)
        m.box(-2,-9,17.82,2.12,.052,.055,IRON)
        for j in range(6):
            m.box(-2.9+j*.35,-9,17.82,.04,.46+j*.13,.04,IRON)
