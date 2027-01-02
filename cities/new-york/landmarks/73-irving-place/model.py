"""Irving Place at East 19th. Local +Y runs up Irving toward the park."""
from art import brick, metal, glass, room_window

W, E = -3.82536, 3.82616
S, step, N = -13.8005, -5.7, 13.8005
PLACE = dict(name="73–77 Irving Place", at=[-73.98682765, 40.7369389],
             angle=-29.06048, group="building", view=[1, 3, 8.8, 20.2, 55, -108],
             detail=58, replace=[[0, 0, 2, 2]])

# Command 235 projects across the survey line. Follow its three wall runs
# and return to W at both ends, retaining the full East 19th frontage.
toe = [(W, S), (W, -6.0271), (-3.309, -6.0254), (-3.3059, step)]
upper = [toe[-1], (-3.2429, .8039), (-3.2556, 5.5875),
         (-3.2746, 13.0846), (W, 13.0807), (W, N)]

iron = metal("302e34")
lip = metal("504b4b")
red = brick("b8584c")
stone = "ca7966"
slate = "43454a"
zinc = metal("aba9a0")


def openings(m, wall, bays, back=False):
    for floor, (z, h) in enumerate(((8.12, 2.52), (11.92, 2.16), (15.23, 1.72))):
        for i, (s, width) in enumerate(bays):
            if wall.length > 10 and i == 1 and floor == 2:
                continue
            pane = room_window(("52606a", "4b5059", "626669")[(i+floor) % 3], *wall.pt(s, z))
            wall.panel(s, z, width, h, iron, .025)
            wall.panel(s, z+.06, width-.16, h-.14, pane, .053)
            wall.box(s, z-.09, width+.21, .21, .105, stone, .068)
            if not m.detail:
                continue
            wall.panel(s, z+h*.48, width, .07, iron, .081)
            if width > 1.23 or floor == 0:
                wall.panel(s, z, .063, h, iron, .082)
            # Shallow segmental brick heads and inset sash arches.
            def arc(j, height, out):
                t = j / 3 - 1
                return wall.pt(s+t*width*.5, z+h+height+.135*(1-t*t), out)
            for j in range(6):
                m.quad(arc(j, 0, .03), arc(j+1, 0, .03),
                       arc(j+1, .18, .03), arc(j, .18, .03), stone)
                m.quad(wall.pt(s+width*(j-3)/6, z+h-.08, .054),
                       wall.pt(s+width*(j-2)/6, z+h-.08, .054),
                       arc(j+1, -.045, .054), arc(j, -.045, .054), pane)
            for side in (-1, 1):
                wall.box(s+side*(width/2+.045), z, .09, .09, h, "a74a42", .045)
            if not back and wall.length < 9 and i == 1 and floor < 2:
                wall.box(s, z, .64, .47, .37, "cec9ba", .27)
                wall.panel(s, z+.055, .53, .26, slate, .52)


def crown(m, wall, count):
    L = wall.length
    for z, d, h, paint in [(17.31,.13,.16,lip),(17.47,.21,.47,iron),
                            (17.94,.4,.14,lip),(18.08,.5,.12,iron)]:
        wall.box(L/2, z, L, d, h, paint, d/2)
    for i in range(count):
        s = .29+(L-.58)*i/(count-1)
        wall.box(s, 17.11, .18, .29, .83, iron, .15)
        if m.detail:
            wall.box(s, 17.64, .23, .42, .29, lip, .215)
            wall.box(s, 17.03, .12, .19, .095, lip, .1)
    if m.detail:
        for i in range(round(L/.34)):
            wall.box((i+.5)*L/round(L/.34), 17.82, .12, .11, .12, lip, .26)


def canopy(m, wall, a, b, z, d, fabric, left=0, right=0):
    p = wall.pt
    m.quad(p(a-left,z,d), p(b+right,z,d), p(b,z+.53), p(a,z+.53), fabric)
    wall.box((a+b+right-left)/2,z-.26,b-a+left+right,.055,.27,fabric,d)
    for s,t in [(a,a-left),(b,b+right)]:
        if s == t:
            m.tri(p(s,z+.53),p(s,z,d),p(s,z),fabric)
            m.tri(p(s,z),p(s,z,d),p(s,z+.53),fabric)
    if m.detail:
        wall.panel((a+b+right-left)/2,z-.235,b-a+left+right,.03,"b39876",d+.039)


def shop(m, wall, a, b, n, doors, upper=False):
    z, h = (4.25, 2.46) if upper else (.48, 2.68)
    span = (b-a)/n
    wall.panel((a+b)/2, z-.46, b-a, h+.99, iron, .032)
    for j in range(n):
        s = a+(j+.5)*span
        base = .095 if j in doors else z
        pane = room_window("43565b" if upper else "38464a", *wall.pt(s, base))
        wall.panel(s,base,span-.17,z+h-base,pane,.073)
        wall.box(s-span/2+.074,base,.144,.16,z+h-base,lip,.09)
        if m.detail:
            wall.panel(s,z+h-.52,span-.15,.074,iron,.102)
            if j in doors:
                wall.box(s+.3*span,.94,.04,.07,.55,"d2af6d",.149)
                wall.panel(s,.11,span-.18,.24,lip,.105)
            else:
                wall.panel(s,base,.055,h-.52,iron,.106)
                wall.box(s,base-.098,span-.13,.21,.095,lip,.106)
    wall.box((a+b)/2,z+h,b-a,.22,.24,iron,.113)


def build(m):
    def block(west, z, top, paint, roof):
        ring = [(E, west[0][1]), (E, N)] + west[::-1]
        m.prism(ring, z, top, paint, cap=roof)

    block(toe[:-1]+upper, 0, 7.4, brick("8b5346"), "ada9a3")
    block(upper, 7.4, 18.2, red, "d8d5c9")
    avenue = m.wall((E,S),(E,N))
    long = m.wall((E,step),(E,N))
    short = m.wall((E,N),(W,N))
    openings(m,long,[(1.55,1.04),(4.66,1.01),(7.59,1.62),(10.91,1.12),(17.9,1.16)])
    openings(m,short,[(1.35,1.16),(3.83,1.16),(6.31,1.16)])
    openings(m,m.wall((W,step),(E,step)),[(3.2,.94),(4.78,1),(6.36,1)],True)
    crown(m,long,9)
    crown(m,short,4)
    m.box(E+.235,N+.235,17.94,.47,.47,.26,iron)

    for w in (avenue,short):
        L = w.length
        for z,d,h,col in [(3.68,.34,.17,lip),(3.85,.24,.17,iron),(7.06,.2,.2,lip),
                          (7.26,.24,.14,iron)]:
            w.box(L/2,z,L,d,h,col,d/2)
    shop(m,avenue,0,3.88,3,[1])
    shop(m,avenue,3.88,16.8,8,[2,3])
    shop(m,avenue,16.8,27.6,7,[4])
    shop(m,short,0,7.65,5,[4])
    shop(m,short,0,7.65,4,[],True)
    shop(m,avenue,0,16.8,10,[],True)
    shop(m,avenue,16.8,27.6,6,[],True)
    canopy(m,avenue,.06,3.78,3.11,.79,"b1a897")
    canopy(m,avenue,3.94,16.74,3.11,1.02,"255844")
    canopy(m,avenue,16.84,27.6,3.11,1.02,"69453e",right=1.02)
    canopy(m,short,0,6.46,3.11,1.02,"69453e",left=1.02)
    for i in range(5):
        canopy(m,avenue,13.6+i*2.8,16.34+i*2.8,6.31,.73,"555454")
    for s,z,d,h in [(4.9,4.42,.72,1.25),(6.26,4.27,.61,1.06)]:
        short.box(s,z,1.04,d,h,"cec9b9",d/2+.12)
        short.panel(s,z+.12,.82,h-.24,slate,d+.13)
        if m.detail:
            for j in range(6):
                short.panel(s,z+.16+j*.12,.83,.028,zinc,d+.15)
    if m.detail:
        for s in (5.1,9.96,14.83):
            avenue.box(s,.18,2.54,.44,.54,"493733",.58)
            for j in range(7):
                avenue.box(s+(j-3)*.34,.72,.37,.41,.25+.09*(j%3),
                           ("537340","728949","45623a")[j%3],.58)

    # Roof coping, chimney row, vent cowls and paired restaurant exhaust runs.
    # Mitre the coping around both ends of the fitted party wall.
    for west, inside, z in [
        (toe, [(W+.16, S+.16), (W+.16, -6.187), (-3.15, -6.185),
               (-3.147, step-.16)], 7.4),
        (upper, [(-3.144, step+.16), (-3.083, .804), (-3.096, 5.588),
                 (-3.115, 13.245), (W+.16, 13.241), (W+.16, N-.16)], 18.2)
    ]:
        outer = [(E, west[0][1]), (E, west[-1][1])] + west[::-1]
        inner = inside + [(E-.16, inside[-1][1]), (E-.16, inside[0][1])]
        for ring in (outer, inner):
            m.sides(ring, z, ring, z+.16, "c1b9ab")
        m.cap(outer, z+.16, "c1b9ab", holes=[inner])
    for y in (-2.9,3.8,7.5,10.95):
        m.box(2.99,y,18.2,.65,1.32,.67,brick("924d40"))
        m.box(2.99,y,18.87,.76,1.44,.1,"d0bba7")
        for off in (-.39,.39):
            m.column(2.99,y+off,18.97,.133,.22,slate,6)
    for x,y in [(-2.60,4.12),(-.25,2.44),(.99,6.31),(-1.68,-9.74)]:
        z = 7.4 if y < step else 18.2
        m.box(x,y,z,.87,.98,.39,zinc)
        m.column(x,y,z+.39,.35,.14,slate,8)
        m.column(x,y,z+.53,.31,.1,zinc,8)
    for x,y in [(-2.86,.38),(-1.87,-1.55)]:
        m.box(x,step-.29,7.4,.51,.51,11.46,zinc)
        m.beam((x,step-.29,18.6),(1.2,y,18.6),.36,zinc,4)
        m.column(1.2,y,18.2,.34,1.25,slate,8)
        m.column(1.2,y,19.45,.45,.16,zinc,8)
