"""Edwards House, looking across Broadway at the skew end of the lot."""
from art import brick, metal, room_window, glass, along

S = (12.50314, -11.28349)
N = (14.03088, -3.40383)
J = (-4.48286, 6.92512)
R = (-11.40642, 10.78787)
L = (-15.05877, 4.09364)
outline = [S, N, J, R, L]

PLACE = dict(name="859 Broadway (Edwards House)", at=[-73.99053424, 40.73742058],
             angle=0, group="building", view=[13.1, -7.3, 7.6, 21.05, 62, -75],
             frame=320, detail=52, replace=[[0, 0, 2, 2]])

iron = metal("363538")
edge = metal("535055")
black = "22232a"
stone = "926352"


def build(m):
    f = m.wall(S, N)
    c = f.length / 2
    # Carry the side returns to the glass line, leaving a deep double entry.
    base = [along(S, L, .033), along(N, J, .049), J, R, L]
    m.prism(base, 0, 3.65, brick("805448"), cap=False)
    m.prism(outline, 3.65, 13.1, brick("945749"), cap="665e58", bottom=True)
    # Surveyed dogleg in the lower roof against the north court.
    a, b = along(R, J, .60), along(R, J, .945)
    notch = [(-6.99, 2.98), (-8.68, 3.98), (-7.68, 5.73), (-8.37, 6.10)]
    m.prism([S, N, J, b, *notch, a, R, L], 13.1, 15.4,
            brick("955c4b"), cap="514f50")

    def trim(x, z, w, h, depth, color=iron, back=-.025):
        f.box(x, z, w, depth, h, color, back + depth/2)

    # Two display cases with splayed inner corners.
    for x, sign in [(2.98, 1), (6.78, -1)]:
        u, v = x - sign*.77, x + sign*.77
        path = [f.xy(u, -1.1), f.xy(u), f.xy(v, 0),
                f.xy(v+sign*.32, -.31), f.xy(v+sign*.32, -1.1)]
        if sign < 0:
            path.reverse()
        m.prism(path, 0, .52, iron, cap=edge)
        m.prism(path, .52, 3.65, glass("536471"), cap=False)
        for p in path[1:-1] if m.detail else path[1:3]:
            m.box(*p, .49, .085, .085, 3.17, iron, f.angle)
        if m.detail:
            trim(x, .46, 1.61, .07, .135, edge)
            trim(x, 3.53, 1.61, .11, .105)
            f.panel(x, .10, 1.32, .31, black, .026)
            f.panel(x, .14, 1.22, .23, edge, .05)

    # Follow the oblique demising walls all the way to the door recess.
    m.prism([S, f.xy(.52), f.xy(.52, -1.1), base[0]], 0, 3.65, iron, cap=False)
    m.prism([f.xy(7.64), N, base[1], f.xy(7.64, -1.1)], 0, 3.65, iron, cap=False)
    for x in (.28, 7.77):
        trim(x, .45, .45, 3.2, .125)
        if m.detail:
            for z, h in ((.62, 1.66), (2.46, .99)):
                f.panel(x, z, .34, h, edge, .13)
                f.panel(x, z+.06, .26, h-.12, iron, .155)
        trim(x, 0, .49, .45, .21, edge)
    for x, w in [(1.34, 1.52), (4.88, 1.58)]:
        trim(x, 0, w, 3.65, .34, black, -1.12)
        f.panel(x, 2.7, w-.14, .83, glass("475660"), -.75)
        for side in (-1, 1):
            d = x+side*w*.245
            f.panel(d, .17, w*.43, 2.43, room_window("425463", *f.pt(x, .17)), -.74)
            if m.detail:
                trim(x+side*.105, 1, .042, .62, .12, edge, -.76)
    f.panel(c, 3.65, 8, 6.13, iron, .035)
    trim(c, 3.65, 7.99, 1.82, .36)
    f.panel(c, 3.91, 7.42, 1.31, "eee4d2", .37)
    for z in (3.65, 5.32):
        trim(c, z, 8.02, .115, .47, edge)
    # The iron show front has four tall lights, each three panes across.
    for j in range(4):
        x = c + (j-1.5)*1.86
        pane = room_window("849499", *f.pt(x, 5.58))
        f.panel(x, 5.58, 1.61, 3.53, pane, .072)
        if not m.detail:
            f.panel(x, 8.30, 1.63, .10, iron, .12)
            continue
        for z in (6.92, 8.30):
            trim(x, z, 1.66, .087, .17)
        for dx in (-.27, .27):
            trim(x+dx, 5.57, .046, 3.55, .135)
        for dx in (-.82, .82):
            trim(x+dx, 5.54, .06, 3.61, .156, edge)
        for z in (5.51, 9.12):
            trim(x, z, 1.68, .06, .18, edge)
    for i in range(5):
        x = c+(i-2)*1.86
        trim(x, 5.48, .172, 3.81, .235)
        if m.detail:
            trim(x, 5.53, .078, 3.62, .28, edge)
    trim(c, 9.24, 8, .44, .22)
    for i in (-1, 0, 1) if m.detail else ():
        x = c+i*2.57
        f.panel(x, 9.32, 2.43, .27, edge, .23)
        f.panel(x, 9.37, 2.32, .18, iron, .26)
    trim(c, 9.68, 8.015, .14, .38, edge)

    f.panel(c, 9.82, 8, 5.48, brick("c3765c"), .03)
    for x in (c-2.54, c, c+2.54):
        trim(x, 10, 1.51, 2.91, .135, black)
        f.panel(x, 10.12, 1.32, 2.67, room_window("526473", *f.pt(x, 10.12)), .139)
        trim(x, 11.36, 1.38, .09, .208)
        trim(x, 9.93, 1.66, .135, .32, stone)
        if not m.detail:
            trim(x, 12.91, 2.05, .375, .425, stone)
            continue
        for dx in (-.69, .69):
            trim(x+dx, 10.09, .077, 2.76, .18, iron)
        trim(x, 12.75, 1.4, .07, .19)
        trim(x, 10.06, 1.52, .06, .23)
        for z, width, d, h, tone in [(12.91,1.72,.24,.16,stone),
                                     (13.07,1.93,.35,.115,"69443b"),
                                     (13.185,2.05,.425,.10,"ae7960")]:
            trim(x, z, width, h, d, tone)

    # Paired interior consoles and smaller modillions beneath a stepped crown.
    trim(c, 14.2, 7.99, .91, .21)
    trim(c, 14.12, 8, .13, .38, edge)
    for x in (.28, 2.02, 2.94, c*2-2.94, c*2-2.02, c*2-.28):
        if not m.detail:
            trim(x, 14.14, .26, .91, .63)
            continue
        for z, width, h, d in [(13.94,.15,.26,.34),(14.2,.21,.38,.48),
                               (14.58,.27,.35,.63),(14.93,.32,.12,.73)]:
            trim(x, z, width, h, d)
        trim(x, 14.32, .11, .21, .53, edge)
        for dx in (-.08, 0, .08):
            trim(x+dx, 14.62, .041, .25, .68, edge)
        trim(x, 13.86, .095, .1, .23)
    for i in (1,2,3,5,7,8,9,11,13,14,15) if m.detail else ():
        trim(c+(i-8)*.46, 14.81, .17, .19, .51, edge)
    trim(c, 15.05, 8, .20, .79)
    trim(c, 15.25, 8.02, .15, .86, edge)
    # Low coping, hatch, vents and a compact plant cluster toward the rear.
    axis = m.wall(L, S)
    for p, q in [(L,S), (N,b), (a,R), (R,L)]:
        wall = m.wall(p,q)
        wall.box(wall.length/2, 15.4, wall.length, .16, .22, "95877e", -.08)
    def unit(s, offset, w, d, h, tint):
        x,y = axis.xy(s, -offset)
        if not m.detail:
            m.box(x,y,15.4,w,d,h+.09,tint,axis.angle,top="a49d94")
            return
        m.box(x,y,15.4,w,d,h,tint,axis.angle,top=False)
        m.box(x,y,15.4+h,w+.08,d+.08,.09,"a49d94",axis.angle)
    unit(4.2, 2.05, 2.25, 1.32, .83, metal("85817c"))
    unit(7.05, 1.54, 1.56, 1.08, .44, "726963")
    unit(17.4, 1.4, 1.45, 1.25, .19, "756866")
    unit(21.2, 5.7, 1.07, .96, .38, "766d67")
    for s in (3.7, 4.7):
        m.column(*axis.xy(s,-2.05),16.32,.39,.04 if m.detail else .08,metal("494849"),10 if m.detail else 6)
        if m.detail:
            for k in (-2,-1,0,1,2):
                m.box(*axis.xy(s,-2.05+k*.12),16.36,.51,.035,.04,edge,axis.angle)
    if m.detail:
        for s in (9.3, 12.9, 25.2):
            m.column(*axis.xy(s,-.6),15.4,.12,.44,iron,8)
