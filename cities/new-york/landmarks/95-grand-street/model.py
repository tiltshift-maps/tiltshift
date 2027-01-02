"""95 Grand. Local right points along Grand towards Greene."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window

PLACE = dict(name="95 Grand Street", at=[-74.00204101, 40.72134893],
             angle=147.13, group="building", replace=[[0, 0, 2, 2]],
             frame=320, view=[0, -11, 10.6, 20.98, 34, -151])

PLAN = [(-3.302, -11.161), (3.309, -11.161),
        (3.303, 11.161), (-3.308, 11.161)]
IRON = metal("283936")
LIP = metal("52615b")
SASH = metal("362c2b")
STONE = "b09175"


def loft(m, f, s, z, width, height, arch, lights):
    # Low segmental rise on the single lights, wide basket head on the attic.
    rise = (.92 if lights == 3 else .42) if arch else 0
    spring = z + height - rise
    r = width / 2
    pane = room_window("57717b", *f.pt(s, z))
    f.box(s, z-.13, width+.28, .31, .13, STONE, .11)
    f.panel(s, z, width+.18, spring-z, SASH, .044)
    f.panel(s, z+.07, width, spring-z-.07, pane, .075)
    if arch:
        count = 16 if m.detail else 8
        def edge(i, extra, out):
            a = pi*i/count
            return f.pt(s+(r+extra)*cos(a), spring+(rise+extra)*sin(a), out)
        for i in range(count):
            m.tri(f.pt(s, spring, .075), edge(i, 0, .075), edge(i+1, 0, .075), pane)
            for a, b, depth, paint in [
                    (0, .09, .078, SASH),
                    (.09, .25, .12, "863f31" if i % 2 else "9e4836")]:
                m.quad(edge(i,a,depth), edge(i,b,depth),
                       edge(i+1,b,depth), edge(i+1,a,depth), paint)
            if m.detail:
                m.quad(edge(i,.25,.12), edge(i,.25,0),
                       edge(i+1,.25,0), edge(i+1,.25,.12), "783828")
        f.box(s, z+height+.09, .105, .19, .24, STONE, .07)
    else:
        f.box(s, spring, width+.38, .25, .24, "74372b", .09)
        if m.detail:
            f.box(s, spring+.24, width+.48, .28, .075, "bb6950", .1)
    for j in range(1, lights):
        f.box(s-r+width*j/lights, z, .12, .18, spring-z+rise*.92, SASH, .083)
    f.panel(s, z+(spring-z)*.47, width, .077, SASH, .11)
    if arch and lights == 3:
        f.panel(s, spring-.085, width, .085, SASH, .116)
    if m.detail:
        for side in (-1, 1):
            f.box(s+side*(r+.058), z, .09, .16, spring-z, "593d34", .062)
            f.box(s+side*(r+.17), z, .1, .11, spring-z, "ab523d", .036)
        f.box(s, z-.17, width+.16, .21, .04, "725543", .065)
        if lights == 3:
            f.panel(s, spring-.45, width, .055, SASH, .13)


def shop(m, f):
    f.box(3.305, 0, 6.58, .095, 5.25, IRON, .035)
    for s in (.23, 2.11, 4.53, 6.38):
        f.box(s, 0, .35, .31, 4.69, IRON, .16)
        for z, h, w in [(0,.88,.41),(.88,.09,.44),(4.36,.08,.4),(4.58,.11,.44)]:
            f.box(s,z,w,.4,h,LIP if h < .2 else IRON,.19)
        if m.detail:
            for i in range(-2,3):
                f.box(s+i*.053,1.39,.022,.055,2.94,LIP,.309)
    for s,w in [(1.17,1.46),(3.32,2.0),(5.455,1.43)]:
        f.panel(s,4.04,w,.59,glass("78888a"),.11)
        f.box(s,3.93,w,.19,.11,LIP,.164)
        if s == 3.32:
            f.panel(s,1.13,w,2.8,glass("63828a"),.123)
            f.box(s,1.01,w,.24,.12,LIP,.178)
            for d in (-.5,.5):
                f.panel(s+d,.12,.91,.89,glass("415661"),.122)
        else:
            f.panel(s,2.59,w,1.34,glass("70838a"),.115)
            f.box(s,2.47,w,.22,.12,LIP,.16)
            for d in (-.345,.345):
                f.panel(s+d,.61,.49,1.65,glass("435660"),.112)
                if m.detail:
                    f.panel(s+d,.14,.52,.36,LIP,.12)
                    f.box(s+d*.34,.94,.04,.13,.36,"d4ad72",.138)
    f.box(3.305,4.69,6.59,.37,.45,IRON,.177)
    f.box(3.305,5.14,6.6,.54,.14,LIP,.25)
    if m.detail:
        f.box(3.305,5.28,6.57,.45,.065,STONE,.21)
        f.box(4.53,4.24,.055,1.26,.06,IRON,.89)
        for d in (.57,1.34):
            f.box(4.53,4.08,.045,.045,.16,IRON,d)
        f.box(4.53,3.47,.07,1,.61,"22252a",.95)


def build(m):
    m.prism(PLAN, 0, 21.41, brick("b45942"), cap="908883")
    f = m.wall(*PLAN[:2])
    shop(m, f)
    for i,(z,h) in enumerate([(6,3.16),(10.08,2.92),(13.89,2.7),(17.41,2.69)]):
        loft(m, f, 2.37, z, 3.36, h, i == 3, 3)
        loft(m, f, 5.42, z, 1.02, h, True, 1)
    for z,depth,h in [(20.56,.28,.12),(20.68,.34,.49),(21.17,.53,.13),(21.3,.66,.14)]:
        f.box(3.305,z,6.59,depth,h,IRON if h>.2 else LIP,depth/2-.02)
    if m.detail:
        for i in range(19):
            f.box(.245+i*.34,20.77,.125,.46,.4,IRON,.235)
    # Low, differently weathered rear roof and the transverse stair head.
    m.box(0,5.86,21.41,6.56,10.52,.042,"b4ada1")
    for x in (-3.2,3.2):
        m.box(x,0,21.41,.17,22.29,.32,"806559",top="c1b7a7")
    m.box(0,11.045,21.41,6.23,.19,.32,"806559")
    m.box(-.16,8.22,21.45,5.48,2.8,1.94,brick("8a5745"))
    m.box(-.16,8.22,23.39,5.69,3,.17,"bcb3a6",top="837e79")
    m.box(.22,6.797,21.46,1.05,.08,1.81,LIP)
    for x,y,w,d,z in [(0,-4.23,1.92,3.55,21.41),(-1.82,2.13,1.59,1.97,21.45)]:
        m.box(x,y,z,w,d,.31,LIP)
        m.box(x,y,z+.31,w-.14,d-.14,.08,glass("647880"))
        if m.detail:
            for j in (-1,0,1):
                m.box(x,y+j*d*.25,z+.39,w-.1,.066,.065,"b2aca1")
            m.box(x,y,z+.39,.063,d-.1,.078,LIP)
    for x,y in [(2.41,1.65),(2.41,3.04),(-1.86,10.34),(.98,10.34)]:
        m.box(x,y,21.45,.93,1,.77,"98938b",top="cfcbc0")
        if m.detail:
            m.column(x,y,22.22,.33,.09,IRON,12)
            m.column(x,y,22.31,.124,.06,LIP,8)
