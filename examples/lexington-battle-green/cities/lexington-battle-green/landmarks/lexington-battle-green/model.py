"""Lexington Battle Green, Massachusetts. The Minuteman statue on its fieldstone fountain, the
1799 obelisk, the tall flagpole, the inscribed boulder and the trees round the common.

Plan positions come from the state's 2025 aerial and heights from 2021 federal lidar. The ground
is drawn flat. Metres, with +X east, +Y north and the origin in the west of the common.
"""
from math import atan2, cos, hypot, pi, radians, sin, tau
from art import circle, glow, leaf, metal, rectangle, washed, water

BRONZE = "b2dcc6"
LIGHT = "cdebdc"
SHADE = "9bcab3"
HAIR = "7fb09b"
HOLLOW = "527f6e"
ROCKS = ["cbbfa9", "b3aa9b", "d6c8ad", "bfb09a", "a8a199"]
CROWN = "8b8685"
TROUGH = "dccfb8"
BED = "6b5a48"
FLOWERS = [leaf("6f9a55"), "cf3d3a", leaf("7fa862"), "efece2", leaf("5f8c4a")]
GRANITE = "d6d4ce"
SHAFT = washed("d6d4ce")
GRANITE_DARK = "a5a39d"
TABLET = "eeebe2"
KERB = "cbc6bb"
PATH = "a8a7a4"
IRON = "35383a"
MAST = "eef0f0"
TIMBER = "4f4a44"
GOLD = metal("d8b04a")
RED, WHITE, BLUE = "b83240", "f3f1ec", "30406e"

STATUE = 105.2, -58.4
RING = 104, -56
OBELISK = 6.95, 8.7
FLAG = 60, -11.9
SQUARE = radians(-28)

PLACE = dict(name="Lexington Battle Green", at=[-71.231389, 42.449444], angle=0,
             group="attraction", view=[102, -55, 4, 20.7, 67, 318], detail=170, anchor=[60, -11.9, 32],
             # Nothing on the map is replaced. These are the feet of the statue and the obelisk.
             replace=[[(103.2, -60.4), (107.2, -60.4), (107.2, -56.4), (103.2, -56.4)],
                      [(5.7, 7.4), (8.2, 7.4), (8.2, 9.9), (5.7, 9.9)]],
             # Inside the walks that run along the three streets.
             lot=dict(ground=[(-37.5, 12.5), (-20, 4.6), (-5, -2.6), (3, -5.2), (20, -13.5), (40, -25.5), (56, -35), (76, -45.2), (90, -53), (98, -60.5), (104, -63),
                              (109.5, -61.5), (111.5, -56.5), (109, -51), (103, -46.5), (97.2, -39.5), (93.3, -23), (89.2, -5), (84.8, 12), (80, 29), (76.5, 45), (73, 54),
                              (69, 63), (62, 68), (54, 66), (40, 60), (20, 52.5), (0, 45), (-20, 38), (-28, 34.5), (-34, 29.5), (-38, 23), (-39.5, 17)]))


def pick(*key):
    n = 7
    for k in key:
        n = (n*7919+int(k*10)*104729+1017) % 1000003
    return n//7


def strip(m, points, wide, tint, z=.1):
    """A flat path with mitred bends."""
    left, right = [], []
    for i, (x, y) in enumerate(points):
        a, b = points[max(i-1, 0)], points[min(i+1, len(points)-1)]
        d = hypot(b[0]-a[0], b[1]-a[1])
        nx, ny = -(b[1]-a[1])/d*wide/2, (b[0]-a[0])/d*wide/2
        left.append((x+nx, y+ny))
        right.append((x-nx, y-ny))
    m.prism(right+left[::-1], 0, z, tint)


def rock(m, x, y, z, r, key, squash=.75, tint=None):
    k = pick(x, y, z, key)
    n, rows = (7, 4) if m.detail else (5, 3)
    m.ellipsoid(x, y, z, r*(1+k % 5*.06), r*(.8+k % 7*.04), r*squash, tint or ROCKS[k % len(ROCKS)], n, rows, k % 63/10)


def loft(m, sections, tint, n, ref=(1, 0, 0), arc=None, fold=0.):
    """Skin over elliptical rings, each (x, y, z, r1, r2) with r1 along `ref`. `arc` leaves a gap, as in an open coat,
    and `fold` pleats the skin more towards its last ring."""
    rings = []
    for i, s in enumerate(sections):
        p, q = sections[max(i-1, 0)], sections[min(i+1, len(sections)-1)]
        axis = [q[k]-p[k] for k in range(3)]
        size = hypot(*axis)
        axis = [v/size for v in axis]
        dot = sum(a*b for a, b in zip(axis, ref))
        u = [b-dot*a for a, b in zip(axis, ref)]
        size = hypot(*u)
        u = [v/size for v in u]
        v = [axis[1]*u[2]-axis[2]*u[1], axis[2]*u[0]-axis[0]*u[2], axis[0]*u[1]-axis[1]*u[0]]
        turns = [tau*(j+.5)/n for j in range(n)] if arc is None else [arc+(tau-2*arc)*j/n for j in range(n+1)]
        wave = [1+fold*(i+1)/len(sections)*(pick(j, 9) % 5-2)/2 for j in range(len(turns))]
        rings.append([tuple(s[k]+w*(s[3]*cos(t)*u[k]+s[4]*sin(t)*v[k]) for k in range(3)) for t, w in zip(turns, wave)])
    for a, b in zip(rings, rings[1:]):
        for j in range(n):
            k = (j+1) % len(a)
            m.quad(a[j], a[k], b[k], b[j], tint)
            if arc is not None:
                m.quad(b[j], b[k], a[k], a[j], tint)
    if arc is None:
        for j in range(1, n-1):
            m.tri(rings[0][0], rings[0][j+1], rings[0][j], tint)
            m.tri(rings[-1][0], rings[-1][j], rings[-1][j+1], tint)


# The head from chin to crown: height, then how far forward the skin lies at the middle, the side of
# the nose, the eye and the cheekbone, then the half width and the depth behind.
HEAD = [(2.058, .034, .034, .03, .02, .034, .0), (2.07, .09, .088, .074, .046, .054, .02), (2.098, .094, .092, .08, .058, .069, .05), (2.124, .104, .1, .083, .062, .073, .065),
        (2.137, .098, .094, .082, .063, .074, .075), (2.146, .105, .1, .084, .064, .075, .08), (2.166, .104, .098, .086, .069, .076, .085), (2.174, .127, .111, .088, .072, .077, .087),
        (2.193, .125, .102, .092, .077, .079, .09), (2.216, .115, .097, .087, .076, .08, .093), (2.236, .106, .092, .079, .069, .081, .095), (2.252, .109, .107, .101, .083, .081, .095),
        (2.288, .106, .104, .097, .08, .083, .093), (2.33, .091, .089, .081, .063, .075, .083), (2.368, .05, .048, .042, .03, .05, .05), (2.388, .012, .012, .01, .008, .012, .012)]


def figure(m, x, y, z, front):
    """The minuteman, 2.4 m tall: weight on the right leg, left foot raised, head turned over the
    musket that he holds low across him. Points are (forward, left, up) from between his feet."""
    fine = m.detail
    c, s = cos(front), sin(front)
    n = 12 if fine else 5

    def at(f, l, h):
        return x+f*c-l*s, y+f*s+l*c, z+h

    def skin(sections, tint=BRONZE, k=n, arc=None, ref=(c, s, 0), fold=0.):
        loft(m, [(*at(*p[:3]), p[3], p[4] if len(p) > 4 else p[3]) for p in (sections if fine or len(sections) < 5 else sections[:-1:2]+sections[-1:])], tint, k, ref, arc, fold if fine else 0)

    def ball(p, rx, ry, rz, tint=BRONZE, turn=0, k=8, rows=5):
        m.ellipsoid(*at(*p), rx, ry, rz, tint, k if fine else 5, rows if fine else 3, front+turn)

    # Breeches, gaiters bound below the knee, and shoes.
    skin([(0, -.13, 1.32, .16, .14), (.02, -.14, 1.12, .165, .14), (.04, -.155, .9, .13, .115), (.055, -.16, .74, .11, .1), (.05, -.16, .69, .118, .11)])
    skin([(.05, -.16, .7, .1, .095), (.03, -.165, .62, .1, .092), (0, -.17, .47, .115, .1), (-.015, -.17, .28, .08, .074), (-.02, -.17, .12, .066, .062), (-.01, -.17, .04, .085, .068)], SHADE)
    skin([(0, .13, 1.32, .16, .14), (.12, .155, 1.22, .165, .145), (.26, .19, 1.11, .135, .125), (.37, .22, 1.02, .115, .11), (.385, .222, .95, .12, .11)])
    skin([(.38, .222, .97, .1, .095), (.36, .225, .88, .1, .092), (.32, .23, .74, .115, .098), (.295, .235, .58, .08, .074), (.28, .24, .43, .066, .062), (.29, .24, .36, .085, .068)], SHADE)
    for f, l, h in ((.05, -.175, .045), (.35, .25, .365)):
        ball((f, l, h), .2, .078, .068)
        if fine:
            m.box(*at(f, l, h-.045), .4, .15, .03, HAIR, front+.05)
    if fine:
        for p, r in (((.052, -.16, .665), .121), ((.02, -.167, .57), .117), ((-.008, -.17, .37), .102), ((-.018, -.17, .2), .079),
                     ((.383, .222, .925), .122), ((.345, .227, .83), .117), ((.31, .232, .66), .104), ((.287, .238, .5), .079)):
            skin([(*p, r, r*.93), (p[0], p[1], p[2]-.022, r, r*.93)], HAIR, 8)
    # Waistcoat with its buttons, under a coat that hangs open.
    skin([(0, 0, 1.2, .165, .235), (0, 0, 1.36, .165, .24), (.01, 0, 1.48, .155, .22), (.015, 0, 1.62, .175, .25), (.02, 0, 1.78, .19, .285), (.01, 0, 1.9, .155, .26), (0, 0, 1.95, .09, .14)], SHADE)
    skin([(0, 0, 1.97, .12, .16), (0, 0, 1.92, .165, .27), (0, 0, 1.84, .205, .325), (.005, 0, 1.74, .22, .315), (0, 0, 1.6, .205, .28), (0, 0, 1.45, .19, .26), (-.01, 0, 1.3, .21, .295), (-.015, 0, 1.14, .235, .335)], arc=.45, k=18 if fine else 5, fold=.09)
    if fine:
        for h, f in ((1.4, .172), (1.5, .176), (1.6, .19), (1.7, .204), (1.8, .208)):
            ball((f, 0, h), .012, .016, .016, LIGHT, k=5, rows=3)
        # Turned-back coat edges.
        for side in (-1, 1):
            edge = [(.2, .15, 1.13), (.182, .13, 1.3), (.176, .115, 1.45), (.19, .125, 1.6), (.203, .14, 1.74), (.19, .145, 1.84), (.152, .12, 1.92), (.11, .07, 1.98)]
            for (f, l, h), (f2, l2, h2) in zip(edge, edge[1:]):
                m.beam(at(f, side*l, h), at(f2, side*l2, h2), .017, LIGHT, 5)
        # Strap over the left shoulder to the horn at his right hip.
        strap = [(.04, .15, 1.985), (.19, .12, 1.86), (.232, 0, 1.72), (.205, -.125, 1.57), (.155, -.215, 1.45), (.08, -.3, 1.33)]
        for a, b in zip(strap, strap[1:]):
            m.beam(at(*a), at(*b), .022, HAIR, 4)
        skin([(-.2, -.3, 1.36, .015), (-.12, -.35, 1.25, .035), (0, -.365, 1.21, .052), (.1, -.35, 1.25, .055)], HAIR, 7, ref=(0, 0, 1))
    # Full sleeves rolled above the elbow, bare forearms.
    for sleeve, arm in (([(0, -.17, 1.9, .08, .06), (-.005, -.27, 1.86, .108, .09), (-.03, -.335, 1.76, .112, .102), (-.06, -.385, 1.66, .106, .1), (-.085, -.42, 1.57, .12, .114)],
                         [(-.085, -.43, 1.52, .078), (-.02, -.385, 1.43, .08), (.08, -.28, 1.32, .06), (.15, -.2, 1.25, .044)]),
                        ([(0, .17, 1.9, .08, .06), (.01, .27, 1.86, .108, .09), (.04, .345, 1.76, .112, .102), (.075, .405, 1.67, .106, .1), (.1, .44, 1.59, .12, .114)],
                         [(.11, .455, 1.54, .078), (.2, .435, 1.48, .08), (.36, .37, 1.42, .06), (.47, .32, 1.4, .044)])):
        skin(sleeve, fold=.1)
        f, l, h = sleeve[-1][:3]
        skin([(f, l, h+.02, .128, .122), (f+.004, l*1.01, h-.02, .136, .13), (f+.012, l*1.01, h-.06, .118, .112)], LIGHT, 11 if fine else 5)
        skin(arm, k=9 if fine else 4)
    # Neck and open collar.
    skin([(0, 0, 1.92, .085, .085), (.015, .005, 2.03, .066, .066), (.025, .015, 2.17, .07, .066)], k=9 if fine else 5)
    if fine:
        skin([(-.005, 0, 1.955, .13, .15), (-.01, 0, 2.03, .098, .1)], LIGHT, 10, .75)
        for side in (-1, 1):
            throat = at(.05, side*.07, 2.0), at(.05, 0, 2.0), at(.224, 0, 1.75), at(.196, side*.055, 1.87)
            m.quad(*throat, BRONZE)
            m.quad(*throat[::-1], BRONZE)
            p = at(.05, side*.085, 2.045), at(.226, side*.05, 1.82), at(.165, side*.165, 1.9)
            m.tri(*p, LIGHT)
            m.tri(*p[::-1], LIGHT)
    # Head, looking along the musket.
    look = .75
    cl, sl = cos(look), sin(look)

    def face(f, l, h):
        f, l = 1.24*f, 1.17*l
        return .02+f*cl-l*sl, .01+f*sl+l*cl, 2.09+(h-2.065)*.94

    def lump(p, rx, ry, rz, tint=BRONZE, k=7, rows=4, turn=0):
        ball(face(*p), rx, ry, rz, tint, look+turn, k, rows)
    ahead = cos(front+look), sin(front+look), 0
    if fine:
        rows = []
        for h, f0, f1, f2, f3, half, back in HEAD:
            side = [(f1, min(.014, half*.3)), (f2, min(.034, half*.6)), (f3, min(.057, half*.85)), (.012, half), (-.55*back, half*.86), (-back, half*.36)]
            rows.append([at(*face(f, l, h)) for f, l in [(f0, 0)]+side+[(f, -l) for f, l in side[::-1]]])
        for i, (a, b) in enumerate(zip(rows, rows[1:])):
            for j in range(13):
                k, far = (j+1) % 13, min(j, 12-j)
                # Darker metal under the brows and the nose and along the mouth.
                dark = i == 10 and far in (1, 2) or i == 6 and far == 0 or i == 4 and far < 2
                m.quad(a[j], a[k], b[k], b[j], (HOLLOW if i == 10 else HAIR) if dark else BRONZE)
        for side in (-1, 1):
            lump((.082, side*.034, 2.233), .012, .014, .008, SHADE, 6, 3)
            lump((.092, side*.036, 2.256), .012, .026, .0065, HAIR, 6, 3)
            lump((-.002, side*.084, 2.2), .022, .015, .036)
        # Thick hair combed back in waves, over the ears and down to the nape, with one loose lock in front.
        lump((-.022, 0, 2.282), .098, .09, .112, HAIR, 8, 5)
        lump((-.066, 0, 2.18), .05, .07, .085, HAIR, 8, 5)
        locks = []
        for i in range(-4, 5):
            a, wave = i*.33, .06*(i % 2)
            locks.append([(.106*cos(a)*cos(q)-.012, .1*sin(a)*(1+.1*sin(q*2)), 2.262+.138*cos(a)*sin(q)) for q in (.72+wave, 1.15-wave, 1.6, 2.1+wave, 2.7-wave, 3.4)])
        for side in (-1, 1):
            for up, out in ((.05, .088), (.022, .096), (-.004, .092)):
                locks.append([(.058+up*.3, side*.08, 2.3+up), (.02, side*out, 2.278+up), (-.035, side*(out+.002), 2.24+up), (-.082, side*.066, 2.175+up), (-.105, side*.026, 2.11+up)])
        locks.append([(.03, .02, 2.392), (.08, .014, 2.38), (.099, -.008, 2.347), (.106, -.034, 2.31)])
        for i, lock in enumerate(locks):
            loft(m, [(*at(*face(*a)), w, w) for a, w in zip(lock, (.016, .027, .03, .03, .026, .012) if len(lock) > 5 else (.017, .029, .031, .029, .012) if len(lock) > 4 else (.02, .028, .024, .007))], (SHADE, BRONZE, HAIR)[i % 3], 5, (0, 0, 1))
    else:
        skin([(*face(.03, 0, 2.07), .06, .045), (*face(.01, 0, 2.21), .114, .09), (*face(0, 0, 2.28), .119, .094), (*face(-.01, 0, 2.385), .05, .04)], ref=ahead)
        lump((-.03, 0, 2.29), .11, .1, .11, HAIR)
    skin([(*face(-.075, 0, 2.17), .05), (*face(-.08, 0, 2.1), .032), (*face(-.08, 0, 2.04), .037), (*face(-.078, 0, 1.96), .014)], HAIR, 7 if fine else 4)
    # Musket, from the butt at his right hip out past his left side.
    d = (.57, .757, .318)
    butt = (-.1, -.55, 1.055)

    def gun(t, up=0., side=0.):
        return tuple(b+t*k+up*q+side*w for b, k, q, w in zip(butt, d, (-.19, -.253, .949), (.799, -.602, 0)))
    skin([(*gun(0, -.05), .095, .03), (*gun(.04, -.045), .09, .034), (*gun(.27, -.012), .052, .03), (*gun(.4), .034, .028), (*gun(.52), .046, .034), (*gun(.72), .044, .034), (*gun(.95), .034, .028), (*gun(1.72), .022, .022)],
         HAIR, 8 if fine else 4, ref=(0, 0, 1))
    m.beam(at(*gun(.56, .034)), at(*gun(2, .02)), .02, SHADE, 7 if fine else 4, .018)
    if fine:
        for t in (1.02, 1.35, 1.7):
            m.beam(at(*gun(t, .008)), at(*gun(t+.035, .008)), .036, LIGHT, 7)
        m.beam(at(*gun(1.7, -.018)), at(*gun(1.97, -.014)), .006, LIGHT, 4)
        # Lock, cock and trigger guard.
        m.beam(at(*gun(.5, .015, .03)), at(*gun(.7, .015, .036)), .024, LIGHT, 5)
        m.beam(at(*gun(.55, .02, .045)), at(*gun(.53, .085, .045)), .012, LIGHT, 5)
        m.beam(at(*gun(.53, .085, .045)), at(*gun(.58, .095, .045)), .012, LIGHT, 5)
        m.beam(at(*gun(.62, .03, .045)), at(*gun(.63, .08, .045)), .01, LIGHT, 5)
        for a, b in (((.43, -.035), (.47, -.085)), ((.47, -.085), (.56, -.085)), ((.56, -.085), (.6, -.04))):
            m.beam(at(*gun(*a)), at(*gun(*b)), .007, LIGHT, 4)
        # Hands: fingers wrapped round the wrist of the stock and the fore-end.
        for t, side in ((.4, 1), (1.1, -1)):
            m.beam(at(*gun(t-.05, 0, side*.035)), at(*gun(t+.06, 0, side*.035)), .04, BRONZE, 7, .036)
            for i in range(4):
                a = t-.045+i*.032
                path = [gun(a, .02, side*.055), gun(a, .052, side*.02), gun(a, .045, -side*.028)] if side < 0 else [gun(a, -.01, side*.06), gun(a, -.048, side*.02), gun(a, -.035, -side*.032)]
                for p, q in zip(path, path[1:]):
                    m.beam(at(*p), at(*q), .016, BRONZE, 5)
            m.beam(at(*gun(t+.02, .02*side, side*.05)), at(*gun(t+.085, .05, side*.005)), .017, BRONZE, 5)


def statue(m):
    x, y = STATUE
    front = radians(-35)
    # Flower bed in a ring of field stones.
    n = 26 if m.detail else 12
    m.prism(circle(*RING, 5.9, 28 if m.detail else 14), 0, .14, KERB)
    m.prism(circle(*RING, 4.5, 24 if m.detail else 12), .05, .42, BED)
    for i in range(n):
        a = tau*i/n
        rock(m, RING[0]+4.4*cos(a), RING[1]+4.4*sin(a), .28, .5 if m.detail else .8, i)
    for i in range(38 if m.detail else 12):
        a, r = i*2.4, 3.9*((i+.5)/(38 if m.detail else 12))**.5
        px, py = RING[0]+r*cos(a), RING[1]+r*sin(a)
        if hypot(px-x, py-y) > 2.2 and hypot(px-x-2.75*cos(front), py-y-2.75*sin(front)) > 1.3:
            s = (.22 if m.detail else .4)+pick(i, 3) % 4*.04
            m.ellipsoid(px, py, .48, s, s, .2, FLOWERS[pick(i, 7) % 5], 5, 3, a)
    # The boulder pile, solid inside so that no gaps show.
    m.lathe(x, y, [(2, 0), (1.55, .9), (1, 1.9), (.7, 2.5)], ROCKS[4], 10 if m.detail else 6)
    for z, r, s, k in ((.4, 1.95, .72, 10), (1.05, 1.5, .62, 8), (1.62, 1.12, .5, 8), (2.02, .9, .34, 8)):
        if not m.detail:
            k = k//2+1
        for i in range(k):
            a = tau*(i+z)/k
            rock(m, x+r*cos(a), y+r*sin(a), z, s, i)
    # He stands on one broad dark slab with a raised step for the left foot.
    k = 9 if m.detail else 6
    rings = [[(x+q*(1+.13*(pick(i, j) % 5-2)/2)*cos(front+tau*i/k), y+q*.86*(1+.13*(pick(i, j, 4) % 5-2)/2)*sin(front+tau*i/k), h)
              for i in range(k)] for j, (q, h) in enumerate(((.92, 2.12), (1.12, 2.45), (1.02, 2.78), (.8, 2.98)))]
    for a, b in zip(rings, rings[1:]):
        for i in range(k):
            m.quad(a[i], a[(i+1) % k], b[(i+1) % k], b[i], CROWN)
    for i in range(1, k-1):
        m.tri(rings[-1][0], rings[-1][i], rings[-1][i+1], CROWN)
    lx, ly = x+.38*cos(front)-.25*sin(front), y+.38*sin(front)+.25*cos(front)
    step = circle(lx, ly, .36, 6, front+.3)
    m.prism(step, 2.9, 3.29, CROWN, roof=[(lx+(px-lx)*.8, ly+(py-ly)*.8) for px, py in step])
    figure(m, x, y, 2.98, front)
    tx, ty = x+2.75*cos(front), y+2.75*sin(front)
    m.lathe(tx, ty, [(.6, 0), (.5, .4), (.95, .62), (1.25, 1.05)], TROUGH, 14 if m.detail else 7)
    m.cap(circle(tx, ty, 1.25, 14 if m.detail else 7), 1.05, TROUGH)
    m.cap(circle(tx, ty, 1.05, 14 if m.detail else 7), 1.08, water("6f8f98"))


def monument(m):
    x, y = OBELISK
    a = SQUARE

    def block(z, h, wide, tint, upper=None):
        m.prism(rectangle(x, y, wide, wide, a), z, z+h, tint, roof=upper and rectangle(x, y, upper, upper, a))
    # Granite kerb, planted plot and iron fence.
    block(0, .12, 6.6, KERB)
    block(.1, .16, 4.7, GRANITE)
    block(.2, .12, 4.3, leaf("6d8f55"))
    block(.25, .75, 1.75, GRANITE)
    block(1, .14, 1.62, GRANITE_DARK)
    block(1.14, 2.22, 1.3, SHAFT)
    block(3.36, .16, 1.9, GRANITE_DARK)
    block(3.52, .1, 1.6, GRANITE_DARK)
    block(3.62, 1.9, 1.35, SHAFT, .42)
    ring = rectangle(x, y, 4.5, 4.5, a)
    if m.detail:
        w = m.wall(ring[0], ring[1])
        # White inscribed tablet on the side that faces Massachusetts Avenue.
        c = rectangle(x, y, 1.3, 1.3, a)
        m.wall(c[0], c[1]).panel(.65, 1.7, .95, 1.5, TABLET, .03)
        for p, q in zip(ring, ring[1:]+ring[:1]):
            for z in (.45, 1.3):
                m.beam((*p, z), (*q, z), .025, IRON, 3)
            for i in range(18):
                t = i/18
                px, py = p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t
                m.beam((px, py, .26), (px, py, 1.75 if not i else 1.48), .05 if not i else .018, IRON, 3)
    else:
        for p, q in zip(ring, ring[1:]+ring[:1]):
            m.beam((*p, 1.3), (*q, 1.3), .04, IRON, 3)
    # The paved approach and its loop.
    strip(m, [(1.6, -4.5), (3.2, .5), (5.4, 6.2)], 1.9, PATH, .08)
    strip(m, [(8.8, 5.6), (12.6, 3.7), (14.4, 1.5), (14.6, -1.6), (13, -4.6), (10.4, -6), (7, -5.8), (4.6, -5)], 1.4, PATH, .08)


def flagpole(m):
    x, y = FLAG
    n = 10 if m.detail else 5
    m.box(x, y, 0, 2.4, 2.4, .12, KERB, radians(42))
    m.column(x, y, .1, .36, 23, MAST, n, upper=.22)
    m.column(x, y, 22.4, .14, 8.6, MAST, n, upper=.06)
    m.ellipsoid(x, y, 31.1, .2, .2, .2, GOLD, 8 if m.detail else 5, 4)
    # Crosstrees with their stays, as on a ship's mast.
    m.column(x, y, 23, .5, .14, MAST, n)
    for i in range(4):
        a = i*pi/2+.5
        p = x+1.25*cos(a), y+1.25*sin(a), 23.1
        m.beam((x, y, 23.1), p, .06, MAST, 4)
        if m.detail:
            m.wire(p, (x, y, 28.6), .012, "c9cdcf")
            m.wire(p, (x, y, 17.5), .012, "c9cdcf")
    # The flag, streaming to the east with a slight ripple.
    a, long, high, base = radians(-18), 3.6, 1.95, 28.6

    def at(s, z):
        w = .16*sin(s*2.2)*s/long
        return x+.1+s*cos(a)-w*sin(a), y+s*sin(a)+w*cos(a), base+z-.12*s
    cuts = 6 if m.detail else 2
    for i in range(cuts):
        s, t = long*i/cuts, long*(i+1)/cuts
        for k in range(13) if m.detail else (0, 6, 12):
            z0, z1 = (high*k/13, high*(k+1)/13) if m.detail else (high*k/18, high*(k+6)/18)
            tint = RED if k % 2 == 0 and (m.detail or k != 6) else WHITE
            if s < long*.4 and z0 >= high*6/13-.01:
                tint = BLUE
            p = at(s, z0), at(t, z0), at(t, z1), at(s, z1)
            m.quad(*p, tint)
            m.quad(*p[::-1], tint)
    # Two tablets and the paving in front of them, added since the aerial was flown.
    for d in (-1, 1) if m.detail else ():
        m.prism(rectangle(x+d*1.05, y-2, 1, .7, 0), 0, .95, GRANITE, roof=rectangle(x+d*1.05, y-1.85, .9, .3, 0))


def bench(m, x, y, a):
    m.box(x, y, 0, 3.4, 1.5, .1, KERB, a)
    if not m.detail:
        m.box(x, y, .1, 1.8, .5, .4, TIMBER, a)
        return
    c, s = cos(a), sin(a)
    for d in (-.18, 0, .18):
        m.box(x-d*s, y+d*c, .5, 1.8, .13, .05, TIMBER, a)
    for h in (.66, .84):
        m.box(x+.3*s, y-.3*c, h, 1.8, .05, .12, TIMBER, a)
    for d in (-.75, .75):
        m.box(x+d*c, y+d*s, .1, .07, .5, .42, IRON, a)
        m.box(x+d*c+.3*s, y+d*s-.3*c, .1, .07, .06, .86, IRON, a)


def stones(m):
    # The boulder that marks the line of the militia, on its paved pad.
    m.box(72, 36.6, 0, 4.6, 4.2, .1, KERB, radians(12))
    strip(m, [(78.5, 32.6), (71.5, 32.2)], 3, PATH, .08)
    a, n = radians(12), 7
    foot = [(72+1.15*cos(t+a)*(1+.1*(i % 2)), 36.6+.62*sin(t+a)) for i, t in enumerate(tau*i/n for i in range(n))]
    m.prism(foot, .08, .95, ROCKS[0], roof=[(72+(px-72)*.72, 36.9+(py-36.6)*.55) for px, py in foot])
    # A plain squared stone near the statue.
    m.box(87, -43.2, 0, 3.5, 3.5, .1, KERB, radians(38))
    m.box(87, -43.2, .1, 1.7, 1, .25, GRANITE_DARK, radians(38))
    m.box(87, -43.2, .35, 1.45, .75, .9, GRANITE, radians(38))
    strip(m, [(88.4, -44.9), (95, -51.5)], 2.6, PATH, .08)
    for x, y, d in ((72.8, 31.2, 5), (83, 13.4, 103), (88.6, -6, 104), (93.6, -25, 104), (55, -33, -28), (76, -43.6, -22)):
        bench(m, x, y, radians(d))


# Crown centres and tops from the lidar, thinned to one tree per crown. The spruce stands by itself.
TREES = [(28.8, 51.6, 24), (21, 49, 20), (36, 52, 18), (-31, 29, 22), (-33, 19, 20), (-22, 23, 17), (77.5, 20, 21), (54, -28.5, 21), (86.5, -13, 19),
         (9.5, 42, 19), (-5.4, 6.8, 18), (50.7, 60, 18), (75, -38.5, 16), (65.5, -33, 16), (0, 18, 15), (9.5, 0, 9), (-16.6, 34.5, 15),
         (45.5, -25, 13), (76, 4, 13), (62.3, 43, 13), (-3.5, 29, 13), (68.5, 53, 12), (70, 40.8, 12), (93, -33, 11), (-13, 4, 11), (27, -13, 10), (84, -49.5, 11)]


def planting(m):
    for i, (x, y, h) in enumerate(TREES):
        m.tree(x, y, 0, h*.86, ("maple", "oak", "maple", "linden")[i % 4])
    m.tree(33.2, -7.6, 0, 17.5, "spruce")


def lights(m):
    x, y = STATUE
    m.light(x+1.3, y-.9, 4, 5, "ffe2b4")
    m.light(x+2.6, y-2.4, 1.6, 7, "ffe2b4")
    m.light(OBELISK[0]-1.8, OBELISK[1]-3, 1.2, 6.5, "ffe9c8")
    for z in (1.5, 26, 30):
        m.light(FLAG[0]+1, FLAG[1]-1, z, 5.5, "fff1d6")
    m.box(FLAG[0]+1.5, FLAG[1]+1.4, .1, .35, .35, .3, glow("fff1d6"), .7)


def build(m):
    statue(m)
    monument(m)
    flagpole(m)
    stones(m)
    planting(m)
    lights(m)
