"""Three-bay office front and paired light courts on East 28th."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="37–39 East 28th Street", group="building",
             at=[-73.98461722, 40.74379777], angle=-28.93,
             replace=[[0, 0, 2, 2]], view=[0, -12, 15, 19.65, 22, 33],
             frame=320)

W, E, F, B = -6.19, 6.068, -13.62, 13.595
plan = [(W,F),(E,F),(E,-3.2),(3.144,-3.2),(3.144,3),(E,3),
        (E,B),(W,B),(W,3),(-2.192,3),(-2.192,-3.2),(W,-3.2)]
pale = "ebdfc8"
sand = "cdbb9f"
iron = metal("343a40")
bays = (-4.001, -.061, 3.879)


def build(m):
    roof = 35.6
    m.prism(plan, 0, roof, brick("99816e"), cap="514f50")
    front = m.wall((0,F),(1,F))

    def trim(x,z,w,h,d,color):
        assert min(w,h,d) > 0
        front.box(x,z,w,d,h,color,d/2)

    def band(z,h,d,color):
        trim(-.061,z,12.24,h,d,color)

    def bow(x,z,w,rise,h,out,color):
        # Segmental lintel or broken skyline, with solid soffit and coping.
        n = 10 if m.detail else 6
        def section(i):
            t = 2*i/n-1
            a, b = x+t*w/2, z+rise*(1-t*t)
            return [front.pt(a,b+v,u) for u,v in
                    ((0,0),(out,0),(out,h),(0,h))]
        for i in range(n):
            a,b = section(i),section(i+1)
            for j in range(3):
                m.quad(a[j],b[j],b[j+1],a[j+1],color)
        m.quad(*section(0)[::-1],color)
        m.quad(*section(n),color)

    band(0,4.55,.055,ashlar("e1ca9d"))
    band(4.55,30.95,.055,ashlar("d4cbb9"))
    for i,x in enumerate(bays):
        # Shop, lobby and second shop. Divided fanlights under shallow arches.
        paint = metal("673638") if i == 0 else iron
        front.panel(x,.06,2.78,3.73,glass("293743"),.09)
        bow(x,3.62,2.9,.32,.39,.17,pale)
        trim(x,4, .42,.62,.34,sand)
        trim(x,4.42,.53,.13,.39,pale)
        for dx in (-1.4,1.4):
            trim(x+dx,.02,.11,3.63,.15,sand)
        trim(x,2.75,2.7,.13,.14,paint)
        for dx in (-.73,0,.73):
            trim(x+dx,.06,.075,2.69,.14,paint)
        if m.detail:
            for dx in (-.12,.12):
                trim(x+dx,1,.035,.57,.17,metal("b99863"))
            trim(x,.08,2.68,.14,.16,paint)
            if i == 0:
                for j in range(1,6):
                    trim(x,.22+j*.4,2.66,.038,.12,paint)
        if i == 0:
            bow(x,3.18,2.83,.21,.39,.78,metal("393036"))

    band(4.55,.13,.2,pale)
    for i in range(4):
        x = -.061+(i-1.5)*3.94
        trim(x,4.68,.78,3.22,.19,ashlar("e2d6c3"))
        trim(x,7.9,.94,.28,.29,sand)
        trim(x,8.18,1.05,.13,.36,pale)
        trim(x,8.98,.91,21.58,.17,ashlar("e6ddcd"))
        trim(x,30.56,1.1,.23,.26,pale)
        if m.detail:
            for dx in (-.34,.34):
                m.beam(front.pt(x+dx,8.02,.25),front.pt(x+dx,8.02,.41),.145,pale,10)
                m.beam(front.pt(x+dx,8.02,.41),front.pt(x+dx,8.02,.45),.072,sand,8)
            for j in range(6):
                trim(x,10.98+j*3.18,.99,.11,.22,"d3c6b2")

    # Piano nobile, six regular office floors, arched ninth and attic.
    rows = [(5.23,2.77)]+[(9.21+3.18*j,2.04) for j in range(6)]
    rows += [(28.29,2.12),(31.88,1.72)]
    for j,(z,h) in enumerate(rows):
        for i,x in enumerate(bays):
            w = 2.88 if j < 8 else 2.74
            assert w > .2 and h > .2
            tint = room_window(("435660","384959","4e6069")[(j+2*i)%3],x,F,z)
            front.panel(x,z,w,h,tint,.09)
            for dx in (-w/6,w/6):
                front.panel(x+dx,z,.088,h,iron,.124)
            if m.detail:
                front.panel(x,z+h*.49,w,.068,iron,.14)
                for dx in (-w/2,w/2):
                    trim(x+dx,z,.075,h,.154,iron)
                trim(x,z-.095,w+.08,.095,.19,sand)
                trim(x,z+h,w+.06,.075,.16,iron)
            if 1 <= j <= 6:
                trim(x,z+h+.08,3,.91,.11,"b4a691")
            if j == 0:
                trim(x,5.02,3.03,.21,.32,pale)
                if m.detail:
                    for sign in (-1,1):
                        for k in range(3):
                            trim(x+sign*(1.02+.15*k),4.68,.09,.34,.26,sand)
            if j == 7:
                bow(x,30.23,3.04,.31,.26,.24,pale)
                trim(x,30.46,.29,.48,.31,sand)

    for z,h,d,c in [(8.31,.23,.25,sand),(8.54,.27,.43,pale),
                    (8.81,.17,.57,sand),(30.95,.29,.35,sand),
                    (31.24,.21,.51,pale),(33.82,.39,.23,sand),
                    (34.21,.46,.49,pale),(34.67,.24,.76,sand),
                    (34.91,.3,.92,pale),(35.21,.18,.62,sand)]:
        band(z,h,d,c)
    bow(-.061,35,4.31,.74,.44,1.04,pale)
    for x in (-1.85,1.728):
        trim(x,33.97,.46,1.07,.84,sand)
        trim(x,34.77,.64,.24,.98,pale)
    if m.detail:
        for j in range(23):
            x = -.061+(j-11)*.52
            trim(x,8.39,.24,.24,.5,sand)
            trim(x,34.27,.29,.38,.73,"e4d4bc")
            trim(x,34.59,.36,.08,.81,pale)
        for j in range(41):
            trim(-.061+(j-20)*.29,31.08,.14,.15,.42,pale)

    # Keep party walls blind. Openings face the rear yard and light courts.
    for k,n in [(6,6),(2,2),(3,2),(4,2),(8,2),(9,3),(10,2)]:
        wall = m.wall(plan[k],plan[k+1])
        w = min(1.18,wall.length/n-.42)
        assert w > .3
        for z,h in rows:
            for i in range(n):
                s = (i+.5)*wall.length/n
                tint = room_window("43535a",*wall.pt(s,z))
                wall.panel(s,z,w,h*.88,tint,.045)
                if m.detail:
                    wall.panel(s,z+h*.44,w,.072,iron,.08)
                    wall.box(s,z-.1,w+.16,.17,.1,"baa78f",.085)
        wall.box(wall.length/2,roof,wall.length,.18,.38,"b09e8b",-.09)
    for x in (W+.09,E-.09):
        for a,b in [(F,-3.2),(3,B)]:
            m.box(x,(a+b)/2,roof,.18,b-a,.38,"b09e8b")

    # Tank over the narrow core and low plant toward the street.
    m.box(.4,.1,roof,4.1,5,1.66,brick("937564"),top="656063")
    m.box(.4,.1,37.26,4.28,5.17,.15,"aca498")
    n = 18 if m.detail else 12
    m.column(.4,.45,37.41,1.54,3.05,"936b4a",n)
    m.column(.4,.45,40.46,1.64,.78,metal("554842"),n,.12)
    if m.detail:
        for i in range(5):
            m.column(.4,.45,37.54+i*.69,1.58,.065,iron,n,cap=False)
    m.box(.35,-10.2,roof,3.21,2.8,.93,"928c82",top="b2afa5")
    for i in range(3):
        m.box(-4.5+i*1.15,-10.6,roof,.95,3.4,.4,metal("827f79"),top="9faaa9")
        if m.detail:
            for j in range(4):
                m.box(-4.5+i*1.15,-11.8+j*.8,36,.84,.66,.06,glass("637983"))
    for x,y in [(-4,10.3),(4.45,11.7),(3.4,10.3)]:
        m.box(x,y,roof,1.18,1.25,.74,"9f9589")
        m.column(x,y,36.34,.43,.12,iron,10)
