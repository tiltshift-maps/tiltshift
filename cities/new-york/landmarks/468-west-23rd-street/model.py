"""Chelsea Gardens, looking from West 23rd toward the garden."""
from art import brick, glass, metal, room_window

PLACE = dict(name="Chelsea Gardens Condominium · 468 West 23rd Street",
             at=[-74.00404776064, 40.74738600936], angle=-29.062734,
             group="building", frame=320, view=[0, 5, 5.7, 20.46, 49, -138],
             replace=[[0, 0, 2, 2]],
             # Clip the shifted survey shell only inside the shared line.
             buildingCut=[[-2.99, 1, .70, 17.2]])

PLAN = [(-3.345,-10.035), (3.343,-10.035), (3.343,-7.163),
        (3.344,3.179), (3.345,10.035), (-3.343,10.035),
        (-3.344,-2.630), (-3.344,-6.732)]
IRON = metal("302e33")
TRIM = "a37454"
LIP = "d3a77c"


def hood(w, s, z, radius, rise, thickness, out, tint):
    # Segmental eyebrow, with a flat soffit at either spring.
    def point(i, h):
        t = i/6 - 1
        return w.pt(s + radius*t, z + rise*(1-t*t) + h, out)
    for i in range(12):
        w.model.quad(point(i, 0), point(i+1, 0),
                     point(i+1, thickness), point(i, thickness), tint)


def openings(m, w, front):
    for floor, (z,h) in enumerate(((.48,1.96),(3.94,3.04),(8.42,2.62),
                                    (12.36,2.14),(15.87,1.83))):
        for bay,s in enumerate((1.18,3.34,5.50)):
            if front and not bay and floor < 2:
                continue
            width = 1.04 if floor > 1 else 1.13
            pane = room_window(("607478","51666c","758587")[(bay+floor)%3], *w.pt(s,z))
            w.panel(s,z-.08,width+.18,h+.16,"473733",.042)
            w.panel(s,z,width,h,pane,.073)
            w.box(s,z-.16,width+.48,.32,.14,TRIM if front else "bba795",.09)
            if front:
                hood(w,s,z+h-.06,.75,.14,.22,.119,TRIM)
            if not m.detail:
                continue
            w.panel(s,z+h*.5,width,.065,IRON,.098)
            w.panel(s,z,.04,h,IRON,.098)
            if front:
                hood(w,s,z+h+.135,.79,.14,.065,.164,LIP)
                w.box(s,z-.07,width+.52,.36,.06,LIP,.10)
                for sign in (-1,1):
                    w.box(s+sign*.53,z-.32,.15,.20,.17,TRIM,.06)
                if floor == 0:
                    for i in range(-4,5):
                        w.box(s+i*.12,z,.032,.06,h,IRON,.16)
                if floor == 2 and bay:
                    w.box(s,z,.7,.43,.38,"bcb6a9",.25)
                    w.panel(s,z+.07,.52,.24,"524d49",.48)


def stoop(m,w):
    s = 1.18
    w.panel(s,3.24,1.59,3.52,"382a26",.06)
    for side in (-1,1):
        t = s+side*.34
        w.panel(t,3.32,.62,3.27,"241e22",.09)
        w.panel(t,4.18,.43,1.95,glass("39494a"),.13)
        w.box(s+side*.86,3.22,.23,.34,3.44,TRIM,.12)
        for level,width in ((3.25,.35),(6.22,.32),(6.42,.39)):
            w.box(s+side*.86,level,width,.45,.16,LIP,.16)
    w.box(s,6.64,2.24,.54,.17,LIP,.19)
    for i in range(12):
        def fan(j):
            t = j/6-1
            return w.pt(s+.89*t,6.81+.48*(1-t*t),.126)
        m.tri(w.pt(s,6.81,.126),fan(i+1),fan(i),"33272a")
    hood(w,s,6.81,1.04,.52,.18,.20,TRIM)
    hood(w,s,6.97,1.09,.52,.08,.24,LIP)
    w.box(s,0,1.99,1.02,3.24,"857572",.49)
    for i in range(16):
        w.box(s,0,1.98,.262,3.24-.19*(i+1),"897e79",1.13+.26*i,top="b5a99f")
    for t in (.23,2.13):
        m.beam(w.pt(t,4.1,1),w.pt(t,1.04,5.15),.085,IRON)
        w.box(t,4.02,.15,1,.13,IRON,.5)
        for i in range(17 if m.detail else 5):
            k = i if m.detail else i*4
            w.box(t,3.04-.19*k,.052,.06,1.06,IRON,1+k*.26)
    for t in (.23,2.13,4.42,6.51):
        w.box(t,0,.14,.14,1.21,IRON,5.18)
        w.box(t,1.2,.22,.22,.10,IRON,5.18)
    for z in (.18,1.02):
        w.box(3.37,z,6.28,.08,.08,IRON,5.18)
    for i in range(35 if m.detail else 17):
        w.box(.39+i*(.18 if m.detail else .38),0,.046,.05,1.11,IRON,5.18)


def roof(m):
    # Register the three CityGML faces to the current plan.
    high = [(2.21,5.29),(-1.79,5.29),(-1.79,3.58),(-2.39,3.58),
            (-2.39,1.33),(-3.34,1.33),(-3.34,-1.57),(-2.26,-1.57),
            (-2.26,-3.69),(-1.77,-3.69),(-1.77,-5.38),(2.27,-5.38),
            (2.27,-1.91),(3.34,-1.91),(3.34,2.01),(2.21,2.01)]
    m.prism(high,19.1,21.2,"8e8176","d5d1c4")
    for x in (-3.23,3.23):
        m.box(x,0,19.1,.20,20,.54,"91867e")
    m.box(0,-9.93,19.1,6.35,.18,.46,"987e6c")
    m.box(0,7.66,19.1,5.98,4.36,.09,"655652")
    for x in (-.97,.98):
        m.box(x,-2.63,21.2,.83,3.14,.125,"746e66",top=glass("71868b"))
        for y in (-3.95,-3.3,-2.65,-2,-1.35):
            m.box(x,y,21.325,.88,.045,.055,IRON)
    for x,y in ((-2.32,-7.4),(2.29,-8.3),(2.53,6.79),(-2.45,7.1)):
        m.box(x,y,19.2 if y>0 else 19.1,.86,1.05,.83,"aca99c")
        m.column(x,y,20.03 if y>0 else 19.93,.32,.09,IRON,8)
    for y in (-9.6,-5.64,5.59,9.71):
        m.box(0,y,20.10,6.22,.07,.07,IRON)
        for i in range(-5,6):
            m.box(i*.61,y,19.1,.045,.045,1,IRON)
    if m.detail:
        for j in range(14):
            m.box(0,5.66+j*.30,19.19,5.9,.027,.025,"948174")


def build(m):
    m.prism(PLAN,0,19.1,brick("966b59"),"a99d91")
    front = m.wall(PLAN[4],PLAN[5])
    rear = m.wall(PLAN[0],PLAN[1])
    front.panel(3.344,0,6.688,3.2,"875e4f",.018)
    front.panel(3.344,3.2,6.688,15.9,"bd8e69",.018)
    front.box(3.344,3.06,6.68,.19,.18,TRIM,.07)
    for i in range(1,7):
        front.panel(3.344,.43*i,6.68,.029,"66483e",.032)
    openings(m,front,True)
    openings(m,rear,False)
    stoop(m,front)
    for z,d,h,color in ((18.19,.28,.15,"443531"),(18.34,.36,.65,"413530"),
                        (18.99,.66,.21,"282526"),(19.20,.85,.15,"4b403a")):
        front.box(3.344,z,6.68,d,h,color,d*.46)
    for i in range(3):
        for offset in (-.83,.83):
            s = 1.18+2.16*i+offset
            front.box(s,18.03,.19,.48,.98,IRON,.23)
            front.box(s,18.58,.24,.64,.32,IRON,.29)
        if m.detail:
            for j in range(-3,4):
                front.box(1.18+2.16*i+j*.20,18.81,.11,.47,.17,"655348",.24)
    roof(m)
