"""Through loft. Local +Y runs from Broadway to Crosby."""
from math import pi, sin, cos
from art import brick, glass, metal, room_window

PLACE = dict(name="540 Broadway · 78 Crosby Street",
             at=[-73.99807284, 40.72319842], angle=-122.50233,
             group="building", view=[0, -30, 13, 20.42, 43, 115], frame=320,
             replace=[[0, 0, 1, 1]])

PLAN = [(-3.9463, -30.555), (3.9337, -30.5549), (3.9403, .692),
        (3.944, 18.112), (3.9468, 30.5559), (-3.9332, 30.5559),
        (-3.9391, 3.6463), (-3.9412, -6.4189)]
STONE = "c6bdb1"
LIGHT = "e2d7c5"
IRON = metal("494345")
SASH = metal("302e33")
BRONZE = metal("736051")
FLOORS = [(6.12, 3.36, .69), (10.59, 3.05, .51),
          (14.69, 2.72, .33), (18.34, 2.32, .23)]


def trim(w, x, z, width, height, depth, color):
    # Omit hidden backs. Thin sash bars read as flat inlays.
    w.panel(x, z, width, height, color, depth)
    if depth <= .13 or width <= .11 or (not w.model.detail and depth <= .19):
        return
    left, right = x-width/2, x+width/2
    rim = [(left,z), (right,z), (right,z+height), (left,z+height)]
    for a, b in zip(rim, rim[1:]+rim[:1]):
        w.model.quad(w.pt(*a), w.pt(*b), w.pt(*b, depth), w.pt(*a, depth), color)


def arch(m, w, x, z, h, rise, level, pane):
    """Elliptical archivolt, progressively flatter towards the cornice."""
    count = 8 if m.detail else 4
    spring = z+h-rise

    def arc(r, d):
        return [w.pt(x-r*cos(pi*i/count), spring+(rise+r-.65)*sin(pi*i/count), d)
                for i in range(count+1)]

    def strip(a, b, paint):
        for i in range(len(a)-1):
            m.quad(a[i], a[i+1], b[i+1], b[i], paint)

    # Continuous glass, including the head. Give the reveal a dark inner lip.
    line = arc(.65, .065)
    w.panel(x, z, 1.30, h-rise, pane, .065)
    for a, b in zip(line, line[1:]):
        m.tri(w.pt(x, spring, .065), b, a, pane)
    for r, outer, d, paint in [(.65, .744, .105, SASH),
                                (.744, .91, .151, "9e9185"),
                                (.91, 1.09, .23, LIGHT)]:
        inner = arc(r, d)
        edge = arc(outer, d)
        strip(inner, edge, paint)
        strip(arc(r, {.65: .065, .744: .105, .91: .151}[r]), inner, paint)
        if outer > 1:
            strip(edge, arc(outer, .033), paint)
        if r < .9:
            for side in (-1, 1):
                trim(w, x+side*(r+outer)/2, z, outer-r, h-rise, d, paint)
    for t in ([.36, .67] if level < 3 else [.52]):
        trim(w, x, z+t*h, 1.32, .074, .112, SASH)
    # Flared projecting keystone.
    m.prism([w.xy(x-.115, .32), w.xy(x+.115, .32),
             w.xy(x+.115), w.xy(x-.115)], z+h+.025, z+h+.6, STONE,
            roof=[w.xy(x-.205, .38), w.xy(x+.205, .38),
                  w.xy(x+.205), w.xy(x-.205)])
    if m.detail:
        trim(w, x, z+h+.18, .095, .31, .396, LIGHT)
        for side in (-1, 1):
            trim(w, x+side*.84, z+.08, .05, h-rise-.08, .185, LIGHT)


def broadway(m, w):
    c = 3.94
    trim(w, c, 0, 7.87, 5.98, .041, IRON)
    trim(w, c, 5.68, 7.87, .18, .31, BRONZE)
    trim(w, c, 5.86, 7.87, .12, .42, IRON)
    for x in (.23, 1.82, 6.06, 7.65):
        trim(w, x, 0, .29, 4.54, .22, IRON)
        if m.detail:
            trim(w, x, .07, .4, .38, .28, BRONZE)
            trim(w, x, 4.34, .4, .17, .28, BRONZE)
    for x, width, sill in [(1.02, 1.24, .09), (c, 3.94, .65), (6.86, 1.24, .09)]:
        trim(w, x, sill, width, 3.26-sill, .093, glass("53717a" if x == c else "283744"))
        trim(w, x, 3.26, width+.052, .14, .175, BRONZE)
        trim(w, x, 3.5, width, .95, .085, SASH)
        if m.detail:
            trim(w, x, sill-.08, width+.04, .08, .18, BRONZE)
            if x != c:
                trim(w, x, 2.4, width, .1, .13, SASH)
                trim(w, x+.45, .96, .05, .62, .16, "c2ac89")
    trim(w, c, 4.6, 7.61, .96, .126, IRON)
    trim(w, c, 5.98, 7.875, 15.35, .033, STONE)
    for i, (z, h, rise) in enumerate(FLOORS):
        trim(w, c, z-.14, 7.25, .14, .249, LIGHT)
        for j, x in enumerate((1.68, c, 6.20)):
            pane = room_window(("647e90", "526678", "74909e")[(i+j)%3], *w.pt(x, z+.3))
            arch(m, w, x, z, h, rise, i, pane)
        for x in (.55, 2.81, 5.07, 7.33):
            height = h-rise
            trim(w, x, z, .397, height-.23, .19, STONE)
            trim(w, x, z+height-.23, .48, .23, .27, LIGHT)
            if m.detail:
                trim(w, x, z, .47, .19, .274, LIGHT)
                trim(w, x, z+.19, .11, height-.42, .215, LIGHT)
                trim(w, x, z+height-.08, .53, .08, .3, "b5a592")
    for x in (.176, 7.704):
        n = 41 if m.detail else 1
        for i in range(n):
            trim(w, x, 6+i*15.3/n, .34, 15.3/n-.029, .21, "b9ac9b")

    # Modillion cornice and raised segmental crown over the middle bay.
    for z, h, d, paint in [(21.33, .13, .35, BRONZE), (21.46, .55, .27, IRON),
                            (22.01, .14, .41, BRONZE), (22.15, .46, .32, IRON),
                            (22.61, .2, .67, IRON), (22.81, .13, .76, BRONZE)]:
        trim(w, c, z, 7.87, h, d, paint)
    for x in (.22, 2.7, 5.18, 7.66):
        trim(w, x, 21.19, .33, 1.42, .56, IRON)
        trim(w, x, 22.32, .42, .29, .615, BRONZE)
    if m.detail:
        for j in range(3):
            for k in range(1, 6):
                x = .22+2.48*(j+k/6)
                trim(w, x, 22.26, .19, .35, .57, BRONZE)
                trim(w, x, 21.56, .32, .33, .31, metal("655957"))
    n = 14 if m.detail else 8
    for i in range(n):
        a, b = (2*t/n-1 for t in (i, i+1))
        def p(u, d, base=False):
            return w.pt(c+1.56*u, 22.94 if base else 23.61-.66*u*u, d)
        m.quad(p(a,.61,True), p(b,.61,True), p(b,.61), p(a,.61), IRON)
        m.quad(p(a,.61), p(b,.61), p(b,0), p(a,0), BRONZE)
        m.quad(p(b,0,True), p(a,0,True), p(a,0), p(b,0), IRON)


def crosby(m, w):
    trim(w, 3.94, 0, 7.87, 5.7, .04, IRON)
    for x in (.34, 2.45, 4.56, 5.73, 7.54):
        trim(w, x, 0, .32, 5.45, .19, metal("5a5553"))
        if m.detail:
            for dx in (-.09, 0, .09):
                trim(w, x+dx, .63, .04, 4.51, .23, BRONZE)
    for x, width, sill in [(1.4,1.68,1.22),(3.51,1.7,.47),(5.14,.74,1.1),(6.64,1.39,.08)]:
        trim(w, x, sill, width, 3.62-sill, .08, glass("465865"))
        trim(w, x, 3.77, width, 1.46, .094, glass("374750"))
        if m.detail:
            trim(w, x, 4.55, width, .07, .135, SASH)
    for i in range(3):
        trim(w, 3.51, i*.15, 2.02, .15, .82-i*.23, "94897e")
    trim(w, 3.94, 5.47, 7.87, .28, .34, BRONZE)
    trim(w, 3.94, 5.75, 7.87, 16.75, .03, brick("988578"))
    for i, (z, h, _) in enumerate(FLOORS):
        for x in (1.43, 3.94, 6.45):
            trim(w, x, z, 1.55, h, .065, SASH)
            w.panel(x, z+.09, 1.39, h-.18, room_window("637b83", *w.pt(x,z)), .09)
            trim(w, x, z+h/2, 1.46, .09, .125, SASH)
            for level in (z-.13, z+h):
                trim(w, x, level, 1.73, .13, .17, "b1a497")
            if m.detail:
                for dx in (-.35,0,.35):
                    w.panel(x+dx, z+.09, .034, h-.18, SASH, .111)
                for k in (1,2,4,5):
                    w.panel(x, z+k*h/6, 1.4, .036, SASH, .112)
    trim(w, 3.94, 22.5, 7.87, .44, .39, IRON)
    if m.detail:
        for i in range(18):
            trim(w, .37+i*.42, 22.24, .22, .26, .22, BRONZE)


def build(m):
    m.prism(PLAN, 0, 22.94, brick("957566"), cap="938e85")
    broadway(m, m.wall(PLAN[0], PLAN[1]))
    crosby(m, m.wall(PLAN[4], PLAN[5]))
    for x in (-3.82, 3.82):
        m.box(x, 0, 22.94, .19, 61.1, .34, "b3a799")
    # Small pitched roof light and low service curb in the shadowed strip.
    m.box(0, 7, 22.94, 2.8, 4.6, .29, IRON)
    for s in (-1, 1):
        m.quad((s*1.4,4.7,23.23), (s*1.4,9.3,23.23),
               (0,9.3,23.84), (0,4.7,23.84), glass("748890"))
        y = 7+s*2.3
        m.tri((-1.4,y,23.23), (1.4,y,23.23), (0,y,23.84), IRON)
    if m.detail:
        for y in (4.74,5.86,7,8.14,9.26):
            for x in (-1.4,1.4):
                m.quad((x,y-.04,23.26), (x,y+.04,23.26),
                       (0,y+.04,23.84), (0,y-.04,23.84), IRON)
    m.box(-1.9, -8, 22.94, 2.7, 3.5, 1.23, "826e62", top="b1aba0")
    m.box(1.8, -6, 22.94, 1.42, 2.3, .72, "b3aca0")
    if m.detail:
        for y in (-6.55,-5.45):
            m.column(1.8, y, 23.66, .45, .09, IRON, 10)
