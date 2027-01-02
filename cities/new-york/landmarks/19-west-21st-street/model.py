"""Spero Building, looking across West 21st at the canted show windows."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Spero Building", at=[-73.99176886, 40.74102816], angle=-29,
             group="building", replace=[[0, 0, 3, 3]],
             view=[0, -12, 18, 19.34, 21, 67], frame=365)

buff = brick("d5c3ab")
stone = ashlar("eddfc8")
edge = "fff0d8"
iron = metal("45716c")
dark = metal("31464a")
roof = "c8c0af"
piers = [-15.35, -11.1, -3.7, 3.7, 11.1, 15.35]
rows = [-13.22] + [b + d for b in (-7.4, 0, 7.4) for d in (-2.08, 0, 2.08)] + [13.22]


def build(m):
    # Recess the sash plane behind the six piers, leaving the party edges full.
    m.box(.015, .19, 0, 32.07, 26.64, 46.6, buff, top=roof)
    f = m.wall((0, -13.13), (16, -13.13))
    box = f.box
    panel = f.panel

    def bow(x, z, span, rise, thickness, projection, color):
        # Segmental lintel with a deep soffit.
        steps = 8 if m.detail else 4
        def pt(i, up=0, out=projection):
            u = 2*i/steps - 1
            return f.pt(x + u*span/2, z + rise*(1-u*u) + up, out)
        for i in range(steps):
            a, b = i, i+1
            m.quad(pt(a), pt(b), pt(b, thickness), pt(a, thickness), color)
            m.quad(pt(a, 0, 0), pt(b, 0, 0), pt(b), pt(a), "bba88f")
            m.quad(pt(a, thickness), pt(b, thickness), pt(b, thickness, 0),
                   pt(a, thickness, 0), edge)

    for x in piers:
        box(x, 0, 1.34, .42, 38, buff, .17)
        box(x, 0, 1.32, .55, .74, "887d73", .215)
        box(x, .74, 1.32, .5, 9.38, stone, .21)
        box(x, 10.12, 1.34, .66, .36, edge, .28)
        box(x, 37.4, 1.26, .74, 9.38, stone, .34)
        box(x, 36.98, 1.04, .91, .42, edge, .395)
        bow(x, 46.57, 1.32, .67, .44, .83, stone)
        if m.detail:
            for dx in (-.39, 0, .39):
                box(x+dx, 5.7, .065, .13, 4.21, edge, .48)
                m.beam(f.pt(x+dx, 10.43, .47), f.pt(x+dx*.48, 11.02-abs(dx)*.47, .42),
                       .145, stone, 6, .055)
                m.beam(f.pt(x+dx, 37.06, .61), f.pt(x+dx*.43, 36.49+abs(dx)*.34, .47),
                       .16, stone, 6, .07)
            box(x, 46.17, .61, .42, .39, edge, .72)

    for x in (-13.22, 13.22):
        # Freight door at west, glazed lobby at east.
        panel(x, .04, 2.78, 9.54, iron)
        panel(x, .08, 2.32, 3.35, glass("564f49") if x > 0 else dark, .078)
        box(x, 3.44, 2.8, .56, .4, "a99988", .23)
        box(x, 4.25, 3.44, .84, 1.12, stone, .48)
        panel(x, 4.39, 3.11, .83, "cfbfa5", .93)
        panel(x, 5.65, 2.4, 3.4, glass("537075"), .073)
        if m.detail:
            box(x, .05, .09, .19, 3.37, "978574", .11)
            for dx in (-1.29, 1.29):
                box(x+dx, 0, .24, .38, 3.43, "928276", .145)
                box(x+dx, 3.84, .4, .72, .41, edge, .425)
            for i in range(4):
                panel(x, 8+i*.24, 2.36, .11, dark, .105)
        bow(x, 12.86, 2.86, .23, .29, .49, stone)

    for x in (-7.4, 0, 7.4):
        ring = [(x-3, -13.09), (x-1.84, -14.07), (x+1.84, -14.07), (x+3, -13.09)]
        m.prism(ring, 0, 9.61, iron)
        m.prism([(u, v-.045) for u, v in ring], 4.53, 5.55, stone, bottom=True)
        m.prism([(u, v-.12) for u, v in ring], 9.41, 9.73, dark, bottom=True)
        for j, (a,b) in enumerate(zip(ring, ring[1:])):
            w = m.wall(a,b)
            mid = w.length/2
            assert w.length > .26
            for z,h in ((.29,4.15), (5.7,3.59)):
                w.panel(mid,z,w.length-.17,h,room_window("416166",*w.pt(mid,z)),.032)
                if m.detail:
                    w.box(mid,z+h-.83,w.length-.12,.13,.1,iron,.05)
                    if j == 1:
                        for dx in (-.65,.65):
                            w.box(mid+dx,z,.085,.14,h,iron,.055)
            if j == 1 and x >= 0:
                w.box(mid,.04,2.01,.23,3.31,"b1a697",.09)
                w.panel(mid,.06,1.7,2.98,glass("394949"),.24)
                w.box(mid,.07,.075,.16,2.96,iron,.235)
        bow(x, 12.75, 6.06, .4, .44, .65, stone)
        for i in range(7):
            box(x, 13.78+i*3.55, 6.06, .22, .18, stone, .08)

    for i,x in enumerate(rows):
        end = i in (0,10)
        for level,z in enumerate([9.88]+[14.08+3.55*k for k in range(7)]+[38.59,42.41]):
            height = 2.89 if not level else 2.6 if level < 8 else 3.08
            width = 2.01 if end else 1.81 if not level else 1.66
            panel(x,z,width+.18,height+.15,dark,.03)
            panel(x,z+.1,width,height-.06,
                  room_window(("63828a","526a72","81999a")[(level+i*2)%3],*f.pt(x,z)),.068)
            if m.detail:
                panel(x,z+height*.51,width,.096,iron,.104)
                box(x,z-.105,width+.22,.26,.13,"beae96",.106)
                for dx in (-.25,.25):
                    panel(x+width*dx,z+height*.53,.042,height*.49,iron,.11)
                if (i*7+level*3)%13 == 1:
                    box(x+.24,z+1,.72,.56,.47,"c7c2b7",.25)
                    panel(x+.24,z+1.08,.58,.29,"706f67",.55)
            if end and 0 < level < 8 and m.detail:
                bow(x,z+2.66,2.22,.22,.18,.22,buff)
        span = 2.85 if end else 2.06
        bow(x,37.77,span,.37,.37,.63,stone)
        bow(x,45.43,span,.46,.35,.66,stone)
        box(x,41.75,span-.13,.24,.57,iron,.105)
        box(x,46.14,span,.79,.46,stone,.35)
        if m.detail:
            for dx in (-.6,-.2,.2,.6):
                box(x+dx,46.08,.22,.41,.26,edge,.635)
            panel(x,41.86,1.31,.32,dark,.25)
        if i in (1,2,4,5,7,8):
            u = x+1.04
            box(u,38.24,.37,.71,8.61,stone,.32)
            box(u,37.09,.23,.55,1.15,iron,.28)
            if m.detail:
                box(u,46.02,.49,.52,.61,edge,.65)
                m.beam(f.pt(u,36.77,.16),f.pt(u,38.1,.68),.14,iron)

    rear = m.wall((0,13.51),(-16,13.51))
    for k in range(11):
        z = 5.95+3.65*k
        for i in range(10):
            x = (i-4.5)*3.01
            rear.panel(x,z,1.74,2.47,room_window("56686b",*rear.pt(x,z)))
            if m.detail:
                rear.panel(x,z+1.22,1.74,.1,dark,.075)
                rear.box(x,z-.14,1.95,.21,.16,"ac9682",.084)
    rooftop(m)


def rooftop(m):
    for x,y,w,d,h in [(-13.44,-10.63,5.16,5.72,50), (13.36,-10.61,5.38,5.8,49.6),
                      (-7.73,10.06,9.65,6.86,51.8), (13.34,9.86,5.42,7.28,50.5),
                      (-14.8,-.5,2.44,10.28,49), (14.65,-.21,2.8,9.92,48.9)]:
        m.box(x,y,46.6,w,d,h-46.6,brick("bfa88f"),top="b3aa9d")
        if m.detail:
            m.box(x,y,h,w-.22,d-.22,.085,"d3cbb9")
            for i in range(4):
                m.wall((x,y-d/2),(x+1,y-d/2)).panel(0,47.23+.19*i,1.51,.12,dark)
    for y in (-3.25,2.4):
        m.box(0,y,46.6,4.64,3.21,.31,"908677")
        m.box(0,y,46.91,4.36,2.95,.23,glass("98aeae"))
        if m.detail:
            for x in (-1.5,-.75,0,.75,1.5):
                m.box(x,y,46.92,.083,3.09,.29,"ece0ca")
    m.box(0,13.36,46.6,10.27,.3,.43,stone)
    x,y = -7.67,10
    m.column(x,y,51.8,2.15,.32,dark,16)
    m.column(x,y,52.12,1.96,3.49,"996e4b",16)
    m.column(x,y,55.61,2.07,1.03,metal("756958"),16,upper=.12)
    if m.detail:
        for i in range(5):
            m.column(x,y,52.31+i*.75,2,.089,dark,16)
