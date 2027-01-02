from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="355 West 22nd Street", at=[-74.00101701, 40.74570589],
             group="building", angle=-28.762766, replace=[[0, 0, 2, 2]],
             frame=320, view=[0, -7.5, 6.15, 21.15, 38, 34])

STONE = ashlar("bc8c7c")
EDGE = "976958"
IRON = metal("292830")
SASH = "382d2c"
F = 9.601


def build(m):
    b = m.box
    # Street end first. Preserve the eastern survey vertex at the rear reveal.
    ring = [(-2.87153, -F), (2.87002, -F), (2.87130, 7.38579),
            (2.87149, F), (-2.87016, F)]
    m.prism(ring, 0, 14.80, brick("916150"), cap="595858")
    b(0, -F-.025, 0, 5.74, .05, 2.03, ashlar("a87867"))
    b(0, -F-.04, 2.03, 5.74, .08, 12.43, STONE)
    b(0, -F-.104, 1.96, 5.73, .112, .12, EDGE)

    def panel(x, z, w, h, out, tint, side=-1):
        y = side*(F+out)
        l, r = x+side*w/2, x-side*w/2
        m.quad((l,y,z), (r,y,z), (r,y,z+h), (l,y,z+h), tint)

    # Garden, tall parlour, two full sash tiers and a short attic tier.
    for side in (-1, 1):
        front = side == -1
        for row, (z,h) in enumerate(((.35,1.15), (2.55,2.25), (6.15,1.95),
                                     (9.32,1.77), (12.32,1.46))):
            for bay, x in enumerate((-1.92, 0, 1.92)):
                if front and bay == 2 and row < 2:
                    continue
                w = .94 if row != 1 else 1.02
                lip = .08 if front else 0
                pane = room_window(("394751","52616a","384149")[(row+bay)%3], x, side*F, z)
                b(x, side*(F+lip+.04), z, w, .08, h, SASH)
                panel(x,z+.075,w-.145,h-.15,lip+.106,pane,side)
                b(x,side*(F+lip+.085),z-.104,w+.19,.19,.104,
                  EDGE if front else "c09076")
                if m.detail:
                    panel(x,z+h*.48,w-.13,.064,lip+.135,SASH,side)
                    if front and row:
                        b(x,-F-.125,z+h,w+.13,.105,.083,"b38370")
                    if front and not row:
                        for i in range(-3,4):
                            b(x+i*.119,-F-.263,z,.029,.034,h,IRON)
                        b(x,-F-.264,z+h*.58,w,.045,.043,IRON)
                    if front and bay == 0 and row in (1,2,3):
                        b(x,-F-.33,z+.085,.66,.36,.42,"d4cbbb")
                        panel(x,z+.14,.54,.29,.536,"504e49")
                        for i in range(3):
                            panel(x,z+.18+i*.083,.48,.027,.56,"ada79b")

    # Segmental recess above the dark double doors.
    door = 1.79
    b(door,-F-.093,1.8,1.38,.074,2.99,"241e20")
    for i in range(8):
        a = i/4-1
        c = a+.25
        def arch(t, rise):
            return (door+.69*t,-F-.13,4.79+rise+.142*(1-t*t))
        m.quad(arch(a,0),arch(c,0),arch(c,.088),arch(a,.088),EDGE)
        m.quad((door+.69*a,-F-.13,4.79),(door+.69*c,-F-.13,4.79),
               arch(c,0),arch(a,0),"241e20")
    for x in (door-.29,door+.29):
        panel(x,1.91,.53,2.47,.16,"55372d")
        panel(x,2.83,.403,1.43,.19,glass("262932"))
        if m.detail:
            panel(x,2.05,.38,.64,.19,"382421")
    b(door,-F-.183,2.63,.066,.084,.22,metal("c59654"))

    # Raised stoop, capped newels and a separate garden fence.
    b(door,-10.26,0,1.94,1.15,1.8,EDGE)
    for i in range(10):
        y = -10.985-.30*i
        b(door,y,0,1.94,.30,1.8-.18*i,"865947",top="bd9080")
    for x in (door-.849,door+.849):
        for y,z in ((-10.835,1.8),(-13.685,.18)):
            b(x,y,z-.06,.123,.123,.99,IRON)
            b(x,y,z+.93,.174,.174,.085,IRON)
        m.beam((x,-10.835,2.695),(x,-13.685,1.075),.056,IRON,6)
        m.beam((x,-9.64,2.695),(x,-10.835,2.695),.056,IRON,6)
        if m.detail:
            for i in range(1,19):
                b(x,-10.835-.15*i,1.8-.09*i-.12,.036,.036,1.02,IRON)
            for i in range(1,8):
                b(x,-10.835+.15*i,1.8,.034,.034,.9,IRON)
    b(-1,-13.37,0,3.67,.24,.187,"976f60")
    for z in (.32,1.11):
        b(-1,-13.37,z,3.66,.066,.061,IRON)
    n = 26 if m.detail else 6
    for i in range(n+1):
        w = .073 if i in (0,n) else .035
        b(-2.79+3.58*i/n,-13.37,.18,w,w,1.06,IRON)

    # Dark projecting crown and paired block brackets.
    for z,d,h,tint in ((14.16,.22,.11,IRON),(14.27,.155,.31,"53413a"),
                       (14.58,.39,.11,IRON),(14.69,.49,.11,"67554b")):
        b(0,-F-.08-d/2,z,5.738,d,h,tint)
    for x in (-2.62,-.96,.96,2.62):
        for dx in (-.09,.09):
            b(x+dx,-F-.31,14.24,.115,.23,.34,"392f2c")
    if m.detail:
        for i in range(25):
            b(-2.64+.22*i,-F-.295,14.472,.085,.126,.107,"826b58")

    # Low silver flashings, roof lights and a small rear service cluster.
    for x in (-2.775,2.775):
        b(x,0,14.8,.18,19.19,.24,"cdc6b8")
    for y in (-9.5,9.5):
        b(0,y,14.8,5.37,.19,.18,"918579")
    for x,y,w,d in ((0,-5.95,2.74,1.62),(-.81,.16,1.26,1.14)):
        b(x,y,14.8,w,d,.19,"85837c")
        b(x,y,14.99,w-.16,d-.16,.09,glass("61717a"))
        if m.detail:
            for t in (-.23,0,.23):
                b(x+t*w,y,15.08,.048,d-.16,.042,IRON)
    b(-1.82,6.83,14.8,1.08,1.79,.78,"90887c")
    b(-1.82,6.83,15.58,1.19,1.91,.1,"d1cec3")
    for x,y in ((-.61,6.9),(1.7,7.88),(1.7,6.98)):
        m.column(x,y,14.8,.179,.54,metal("bdb9b0"),8)
