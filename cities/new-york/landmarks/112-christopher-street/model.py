"""Christopher Street garage conversion. Local Y runs up the lot to the street."""
from art import brick, glass, metal, room_window

PLACE = dict(name="112 Christopher Street", group="building",
             at=[-74.00517161, 40.73307515], angle=23.789058,
             replace=[[0, 0, 1, 1]], frame=320, view=[.04, 13.45, 9.35, 21.38, 42, 166])

# Survey vertices in the rear-wall basis. Keep the slight taper.
W, E = (-3.624, 14.299), (3.698, 12.696)
SW, SE = (-3.626, -13.505), (3.696, -13.505)
A, B = (-3.625, -5.76), (3.697, -5.76)
C, D, F = (3.697, -3.21), (.14, -3.21), (.14, -5.76)
iron = metal("29282a")
stone = "d5c5ab"
trim = "b1a08c"
red = brick("a65740")
roof = "cdcac1"


def build(m):
    # The east half steps twice. Use a single full plan below the low roof.
    m.prism([SW, SE, E, W], 0, 6.4, brick("99705c"), cap=False)
    m.cap([SW, SE, B, A], 6.4, "938e85")
    m.prism([A, B, C, E, W], 6.4, 9.9, red, cap=False)
    m.cap([F, B, C, D], 9.9, roof)
    main = [A, F, D, C, E, W]
    m.prism(main, 9.9, 14.06, red, cap=roof)
    front = m.wall(E, W)
    mid = front.length / 2
    # Red face brick over common brick below the second roof.
    front.panel(mid, 0, front.length, 6.4, red, .012)
    for a, b in zip(main, main[1:]+main[:1]):
        side = m.wall(a, b)
        if a != E:
            side.box(side.length/2, 14.06, side.length, .16, .39, trim, -.085)
    m.prism([E, W, front.xy(front.length-.05, -.27), front.xy(.05, -.27)],
            14.06, 15.36, red)
    for z, depth, h, color in [(13.72,.19,.12,stone), (14.48,.14,.09,trim),
                                (14.93,.22,.14,trim), (15.07,.34,.14,stone),
                                (15.36,.48,.14,stone)]:
        front.box(mid,z,front.length,depth,h,color,(depth-.22)/2)
    if m.detail:
        for i in range(32):
            front.box(.26+i*.225, 13.92, .115, .07, .47, "934534", .025)
        for z in (8.03, 8.27, 9.04):
            front.panel(mid,z,7.32,.085,"833e31",.04)

    def sash(wall, s, z, width, height, rows, color):
        wall.panel(s,z,width,height,iron,.055)
        wall.panel(s,z+.09,width-.17,height-.18,
                   room_window(color,*wall.pt(s,z)),.085)
        wall.panel(s,z+.07,.063,height-.14,iron,.121)
        if m.detail:
            for i in range(1, rows):
                wall.panel(s,z+height*i/rows,width-.12,.044,iron,.124)
            for dx in (-.23,.23):
                wall.panel(s+dx*width,z+.09,.028,height-.18,iron,.12)
            wall.box(s,z+height,width+.18,.2,.105,"773e31",.045)

    for i, s in enumerate((1.32, mid, 6.17)):
        for z, h, rows in ((4.86,2.83,7), (10.11,2.07,5)):
            sash(front,s,z,1.27,h,rows,("739298","a3ada4","627d87")[i])
            front.box(s,z-.14,1.58,.49,.14,stone,.205)
            for dz in (.07,.71):
                front.box(s,z+dz,1.58,.052,.055,iron,.43)
            for j in range(9 if m.detail else 3):
                u = s-.75+j*(.1875 if m.detail else .75)
                front.box(u,z, .033,.04,.72,iron,.43)
            if m.detail:
                for sign in (-1,1):
                    u=s+sign*.75
                    front.box(u,z+.71,.05,.43,.055,iron,.22)
                    m.beam(front.pt(u,z-.49,.025),front.pt(u,z-.14,.41),.04,iron,4)
                front.box(s,z+.55,1.56,.034,.036,iron,.43)

    # Single leaf, paired recessed doors, broad two-light display.
    for s,w,n in ((.83,1.06,3),(2.79,2.19,6),(5.79,2.86,8)):
        front.panel(s,.02,w,3.89,iron,.045)
        front.panel(s,2.95,w-.14,.86,glass("577475"),.084)
        for j in range(1,n):
            front.panel(s-w/2+w*j/n,2.93,.042,.91,iron,.111)
        for z in (3.2,3.51):
            front.panel(s,z,w-.1,.04,iron,.113)
        front.box(s,3.91,w+.15,.14,.2,"863e30",.045)
        if s<4:
            front.box(s,0,w,.39,.13,trim,.17)
            for dx in ((0,) if n==3 else (-.54,.54)):
                front.panel(s+dx,1.03,.81,1.6,glass("48616a"),.08)
                front.panel(s+dx,.26,.78,.59,"403837",.09)
                for j in range(1,4):
                    front.panel(s+dx,1.03+.39*j,.84,.05,iron,.123)
                front.panel(s+dx,1.03,.05,1.61,iron,.126)
                front.box(s+dx+(.35 if dx<=0 else -.35),.88,.042,.08,.34,stone,.13)
            if n==6:
                front.box(s,.13,.17,.29,2.61,iron,.18)
        else:
            front.box(s,0,w,.19,.67,trim,.07)
            front.box(s,.67,w,.24,.09,stone,.09)
            for dx in (-.68,.68):
                front.panel(s+dx,.77,1.28,2.02,glass("587381"),.095)
                front.panel(s+dx,.77,1.28,.75,"768384",.118)
    for s,w in ((.15,.27),(1.46,.44),(4.125,.47),(7.35,.26)):
        front.box(s,0,w,.17,.81,trim,.07)
        front.box(s,.81,w+.04,.23,.12,stone,.085)
    for z in (4.59,5.25):
        front.box(mid,z,7.48,.095,.115,stone,.043)
    front.box(4.19,3.78,.055,1.12,.05,iron,.6)
    front.box(4.19,2.91,.038,.99,.86,"38343a",.63)

    # Rear openings on the tall step and the garden wall.
    rear = m.wall(SW, SE)
    for u in (1.7,5.57):
        sash(rear,u,1.55,1.68,2.43,4,"66848c")
    for wall,zs in ((m.wall(A,F),(7.04,10.58)),(m.wall(D,C),(10.58,))):
        for z in zs:
            for u in (.91,wall.length-.91):
                sash(wall,u,z,1.13,2.05,4,"749098")
                wall.box(u,z-.12,1.29,.22,.12,trim,.065)

    for x in (-3.53,3.60):
        m.box(x,-9.63,6.4,.16,7.74,.29,trim)
    m.box(.04,-13.4,6.4,7.1,.18,.29,trim)
    # Raised ribbed light over the deep shop.
    m.box(.05,-9.43,6.4,2.76,4.52,.32,iron)
    for j in range(6):
        m.box(.05,-11.28+.74*j,6.72,2.61,.68,.09,glass("839798"))
    m.box(.05,-9.43,6.81,.095,4.5,.07,trim)
    m.box(1.93,-4.48,9.9,3.08,1.98,.16,"a69b89")
    if m.detail:
        for i in range(9):
            m.box(1.93,-5.36+i*.22,10.06,3.08,.028,.018,"766e66")
        for i in range(10):
            m.box(.03,-2.75+i*1.55,14.06,6.91,.025,.015,"aea89e")
    for x,y in ((-2.87,6.8),(-2.87,1.4),(2.96,9.1)):
        m.column(x,y,14.06,.127,.56,metal("847c73"),8)
        m.column(x,y,14.62,.19,.085,metal("625c56"),8)
