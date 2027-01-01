from art import brick, glass, metal, room_window

PLACE = dict(name="136–138 West 4th Street", group="building",
             at=[-74.00029261, 40.73114919], angle=-33.079408,
             replace=[[0, 0, 2, 2]], frame=420, view=[.33, 12, 10, 20.48, 46, -138])

# Front edge runs from 134 toward 140. Retain both returns of the west court.
PLAN = [(7.564, 13.149), (-6.900, 13.149), (-6.899, 4.395),
        (-2.953, 4.395), (-2.953, -4.027), (-6.898, -4.027),
        (-6.897, -14.073), (5.265, -14.073), (5.263, 5.893),
        (7.565, 5.893)]
IRON = metal("38373a")
BUFF = brick("ad8261")
EDGE = brick("8e6248")


def build(m):
    m.prism(PLAN, -.35, 19.876, brick("996951"), "c9c3b8")
    walls = m.walls(PLAN)
    f = walls[0]
    for w in walls:
        w.box(w.length/2, 19.87, w.length, .21, .47, EDGE, -.105)
        w.box(w.length/2, 20.34, w.length, .245, .08, "ac7056", -.105)

    def opening(w, s, z, width, h, out, pair=False):
        tint = room_window("405461", *w.pt(s, z))
        w.panel(s, z-.06, width+.16, h+.14, "493633", out)
        w.panel(s, z, width, h, tint, out+.035)
        if pair:
            w.panel(s, z, .105, h, IRON, out+.073)
        if m.detail:
            w.panel(s, z+h*.48, width, .065, IRON, out+.075)
            w.box(s, z-.115, width+.24, .19, .105, "bf9b7b", out+.045)
            if w is f:
                w.box(s, z+h+.08, width+.22, .105, .16, EDGE, out+.02)
                for x in (s-width/2, s+width/2):
                    w.panel(x, z, .05, h, IRON, out+.074)

    # Shallow vertical recesses between projecting brick piers.
    f.panel(7.232, 0, 14.456, 19.86, BUFF, .025)
    for s, width in ((.28,.55),(3.42,.46),(7.232,.48),(11.044,.46),(14.184,.55)):
        f.box(s, 4.3, width, .145, 14.72, BUFF, .104)
    for z, depth, h in ((3.62,.22,.14),(3.83,.29,.13),(4.3,.18,.09),
                        (16.61,.21,.13),(19.02,.18,.15)):
        f.box(7.232, z, 14.45, depth, h, EDGE, depth/2+.03)
    for floor in range(5):
        z = 4.65 + 3.025*floor
        for s in (1.88, 12.584):
            opening(f, s, z, 2.07, 1.77, .065, True)
        for s in (4.36, 6.25, 8.214, 10.104):
            opening(f, s, z, .96, 1.77, .065)
        landing = z-.25
        f.box(7.232, landing, 3.68, .96, .115, IRON, .61)
        for h in (.28, 1.02):
            f.box(7.232, landing+h, 3.69, .06, .06, IRON, 1.08)
            for s in (5.41, 9.054):
                f.box(s, landing+h, .055, .96, .06, IRON, .61)
        for i in range(19 if m.detail else 4):
            f.box(5.41+3.644*i/(18 if m.detail else 3), landing+.11,
                  .035, .045, .92, IRON, 1.08)
        if floor:
            for out in (.37,.89):
                m.beam(f.pt(6.47,landing-2.94,out), f.pt(8,landing+.06,out), .047, IRON, 4)
            if m.detail:
                for j in range(1,12):
                    f.box(6.47+1.53*j/12, landing-2.94+j*.25, .155,.56,.045,IRON,.63)
    for s in (8.65,9.05):
        f.box(s, 2.85, .05,.05, 1.59, IRON, .95)
    for i in range(6):
        f.box(8.85, 2.9+i*.26, .4,.04,.04, IRON,.95)

    # Raised first floor, gridded basement lights and a transomed entry.
    for s in (1.16, 2.96, 4.76, 9.704, 11.504, 13.304):
        opening(f,s,1.24,.97,1.81,.085)
        f.panel(s,.23,.92,.48,glass("2a3038"),.08)
        if m.detail:
            for x in (s-.63,s+.63):
                f.box(x,1.06,.135,.14,2.22,EDGE,.12)
            f.box(s,3.27,1.5,.2,.145,EDGE,.15)
            for j in range(-3,4):
                f.panel(s+j*.12,.23,.035,.48,IRON,.13)
    f.panel(7.232,.05,2.72,3.52,"392c28",.08)
    for s in (5.77,8.694):
        f.box(s,.01,.35,.36,3.59,EDGE,.23)
    for s in (6.74,7.724):
        f.panel(s,.17,.94,2.54,"654338",.13)
        f.panel(s,.76,.72,1.76,glass("465660"),.175)
        f.box(s, .08, .99,.38,.11,"91877e",.25)
    f.panel(7.232,2.83,2.04,.53,glass("42515a"),.16)
    f.box(7.232,3.54,3.48,.58,.19,"875a42",.31)
    f.box(7.232,3.98,3.86,.78,.145,"be9777",.4)
    if m.detail:
        for s in (5.47,8.994):
            f.box(s,2.34,.2,.23,.46,"dbb480",.28)
            f.box(s,2.8,.29,.31,.09,IRON,.28)
        for z in (.19,1.17):
            f.box(1.03,z,1.96,.06,.06,IRON,.68)
        for j in range(13):
            f.box(.08+j*.155,.04,.04,.04,1.17,IRON,.68)

    # Infer service windows only where the plan opens to daylight.
    for i, bays in ((2,[1,2.92]), (3,[1.3,3.25,5.17,7.12]), (4,[1,2.92]),
                    (6,[1.24,3.11,5.01,7.15,9.05,10.92]),
                    (7,[1.6,3.82,6.25,8.38,10.68,13.05,15.32,17.8])):
        for k in range(6):
            for s in bays:
                opening(walls[i],s,1.45+k*3.04,.91,1.62,.035)
    # Low service structures along the light court. Keep the rear roof open.
    m.box(-1.83,2.31,19.87,2.12,3.94,2.23,EDGE)
    m.box(-1.83,2.31,22.1,2.28,4.08,.14,"a19d94")
    m.box(-1.8,-1.14,19.87,1.95,2.04,.48,"85756a")
    m.column(-1.8,-1.14,20.35,.68,.35,metal("585759"),10)
    m.column(-1.8,-1.14,20.7,.76,.12,metal("918e87"),10)
    if m.detail:
        for x,y in ((2,7),(.8,-6),(-2.3,-10.2),(3,-2)):
            m.column(x,y,19.87,.11,.49,IRON,6)
            m.column(x,y,20.36,.17,.08,"a6a29c",6)
