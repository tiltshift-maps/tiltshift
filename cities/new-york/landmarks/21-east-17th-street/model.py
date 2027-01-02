"""Eastern member of the Silliman & Farnsworth pair."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window

PLACE = dict(name="21 East 17th Street", group="building",
             at=[-73.99079994, 40.73754617], angle=-28.90036,
             replace=[[0, 0, 3, 4]], view=[0, -12.6, 17.25, 21.23, 34, 27], frame=320)

F = -12.2725
LOT = [(-3.8916, F), (4.0953, F), (4.0951, 6.588), (3.529, 8.8186),
       (2.4122, 13.2192), (-4.7012, 11.6438), (-3.8918, 6.588)]
stone, buff, rust = "c5ad96", "ddc9b0", "985c4a"
iron, frame = metal("30313a"), metal("504844")


def build(m):
    m.prism(LOT, 0, 23.92, brick("986b5b"), cap="59565a")
    front = m.wall((0, F), (1, F))
    panel = front.panel
    box = front.box
    panel(.10, 0, 7.98, 23.9, brick("bf8871"), .018)

    # Cast storefront with a separate upper-floor entrance and shop transoms.
    shop = metal("736f65")
    box(.1, 0, 7.92, .20, .33, shop, .09)
    for x, w, day in [(-2.74, 1.38, "39434a"), (-.47, 2.68, "926777"),
                      (1.95, 1.80, "714a56"), (3.35, .66, "915f70")]:
        panel(x, .33, w, 3.56, glass(day), .08)
        box(x, 3.06, w, .14, .11, shop, .13)
        if m.detail:
            box(x, .32, .07, .12, 2.74, frame, .12)
            if x == 1.95 or x < -2:
                for dx in (-.14, .14):
                    box(x+dx, 1.16, .04, .09, .56, buff, .20)
    for x, w in [(-3.66,.44), (-1.93,.24), (.95,.20), (2.935,.17), (3.88,.40)]:
        box(x, .33, w, .32, 3.57, shop, .15)
        if m.detail:
            box(x, .34, w+.08, .38, .39, shop, .18)
            box(x, 3.63, w+.06, .39, .25, stone, .19)
    box(.1, 3.9, 7.96, .36, 1.48, shop, .16)
    panel(.1, 4.07, 7.19, 1.07, "918a7e", .35)
    box(.1, 5.38, 7.98, .53, .29, frame, .25)
    for x in (-3.665, 3.865):
        box(x, 5.67, .44, .30, 17.99, brick("ab705f"), .14)

    floors = [5.84, 10.48, 14.88, 19.02]
    for i, z in enumerate(floors):
        h = [3.52, 3.35, 3.13, 2.95][i]
        box(.1, z-.17, 7.11, .35, .17, stone, .16)
        for j, (x,w) in enumerate([(-2.54,1.62),(-.54,1.2),(.74,1.2),(2.74,1.62)]):
            base = z if not j else z+.22
            height = z+h-base
            panel(x, base, w+.14, height+.09, frame, .066)
            pane = room_window(("50606b","61717b","59656d")[j%3], x, F, base)
            panel(x, base+.09, w-.09, height-.15, pane, .09)
            panel(x, base+height*(.76 if not j else .5), w, .095, frame, .119)
            if m.detail:
                for k in range(1, 2+(j==3)):
                    panel(x+w*(k/(3 if j==3 else 2)-.5),base+.04,.045,height-.06,frame,.13)
                for t in (.25,.5,.75) if not j else (.26,.74):
                    panel(x,base+height*t,w-.07,.042,frame,.14)
                box(x,base-.045,w+.10,.27,.13,buff,.14)
        for x in (-1.44,1.64):
            box(x,z,.49,.26,h,brick("c6967b"),.12)
            box(x,z+h-.25,.58,.34,.34,stone,.17)
            if m.detail:
                box(x,z,.54,.31,.32,stone,.16)
                panel(x,z+.4,.075,h-.75,rust,.26)
                for dx in (-.185,.185):
                    panel(x+dx,z+.33,.053,h-.58,buff,.265)
                panel(x,z+h-.18,.26,.18,rust,.35)
                if i==0:
                    for s in (-1,1):
                        m.beam((x,F-.185,z+h-.68),(x+s*.49,F-.185,z+h),.085,stone,4)
        box(.1,z+h+.09,7.09,.33,.18,stone,.154)
        if m.detail:
            for x in (-3.665,3.865):
                box(x,z+h-.3,.45,.39,.51,stone,.19)
                panel(x,z+h-.2,.25,.28,rust,.40)
            for x,w in [(-2.54,1.56),(.1,2.42),(2.74,1.56)]:
                panel(x,z+h+.33,w,.29,rust,.06)
                panel(x,z+h+.38,w-.12,.19,stone,.073)

    # Molded gable with recessed fields, radial ribs and flanking parapet.
    for z,d,h,c in [(22.66,.36,.20,frame),(22.86,.58,.18,stone),
                    (23.04,.69,.13,frame),(23.78,.46,.22,stone)]:
        box(.1,z,7.97,d,h,c,d/2-.01)
    for x in (-2.8,3.0):
        panel(x,23.19,1.63,.51,frame,.09)
        panel(x,23.27,1.44,.33,stone,.12)
    a,b,c=(-1.95,F-.32,23.49),(2.15,F-.32,23.49),(.1,F-.32,25.18)
    back = [(x,F+.2,z) for x,y,z in (a,b,c)]
    m.tri(a,b,c,stone)
    m.tri(*back[::-1],stone)
    for p,q,r,s in [(a,c,back[2],back[0]),(c,b,back[1],back[2])]:
        m.quad(p,q,r,s,frame)
        m.beam(p,q,.102,frame,6)
    if m.detail:
        for n in range(13):
            t = pi*n/12
            m.wire((.1,F-.34,23.99),(.1+cos(t)*.83,F-.34,23.99+sin(t)*.83),.032,rust)
        box(.1,23.96,.59,.14,.29,frame,.37)

    # Open west landings. Stairs climb to the left in the street view.
    def rail(p,q,r=.037):
        m.wire(p,q,r,"282832")

    for i,z in enumerate(floors):
        box(.1,z-.14,7.04,1.19,.14,iron,.59)
        out = 1.15
        for u in (.50,1.02):
            rail((-3.4,F-out,z+u),(3.6,F-out,z+u),.046)
        for k in range(29 if m.detail else 9):
            x=-3.4+7*k/(28 if m.detail else 8)
            rail((x,F-out,z),(x,F-out,z+1.02),.022 if m.detail else .035)
        for x in (-3.4,3.6):
            rail((x,F-1.15,z+1.02),(x,F-.14,z+1.02))
            rail((x,F-.14,z+1.02),(x,F-.14,z))
            rail((x,F-.16,z-.86),(x,F-1.1,z-.1),.055)
        rise = (floors+[23.95])[i+1]-z
        for d in (.36,1.09):
            m.beam((2.52,F-d,z),(-2.49,F-d,z+rise),.102,iron,4)
            rail((2.52,F-d,z+.89),(-2.49,F-d,z+rise+.89),.05)
            for k in range(9):
                x=2.52-5.01*k/8
                rail((x,F-d,z+rise*k/8),(x,F-d,z+rise*k/8+.89),.027)
        for k in range(1,20):
            x=2.52-5.01*k/20
            if m.detail:
                box(x,z+rise*k/20-.04,.27,.77,.065,iron,.725)
            else:
                rail((x,F-.36,z+rise*k/20),(x,F-1.09,z+rise*k/20),.049)

    # Short return from the last flight onto the west end of the parapet.
    box(-2.88,23.84,1.08,1.19,.11,iron,.66)
    for d in (.36,1.09):
        rail((-3.38,F-d,23.95),(-3.38,F-d,24.84))
    rail((-3.38,F-1.09,24.84),(-3.38,F-.36,24.84))
    rail((-3.38,F-1.09,24.84),(-2.49,F-1.09,24.84))

    for wall in m.walls(LOT)[1:]:
        wall.box(wall.length/2,23.91,wall.length,.13,.27,"827572",-.075)
    rear = m.wall(LOT[4],LOT[5])
    for z in floors:
        for s in (1.05, 2.83, 4.47, 6.18):
            rear.panel(s,z+.5,1.21,2.56,frame)
            rear.panel(s,z+.61,1.04,2.33,room_window("515d64",*rear.pt(s,z+.61)),.065)
            if m.detail:
                rear.panel(s,z+1.7,1.09,.08,frame,.09)
                rear.box(s,z+.4,1.34,.27,.14,stone,.1)
    for x,y,w,d,h in [(-2.27,-9.64,2.42,2.38,1.10),(-2.75,7.9,1.38,3.86,.69)]:
        m.box(x,y,23.91,w,d,h,metal("898481"),top="d5d2c7")
        if m.detail:
            for k in range(5):
                m.box(x,y-d/2,24.05+k*.085,w*.74,.09,.048,iron)
    for x,y in [(-1.22,4.55),(1.77,11.23),(.89,-5.4)]:
        m.column(x,y,23.91,.15,.5,iron,8)
        m.column(x,y,24.41,.23,.12,stone,8)
