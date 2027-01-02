"""The through-block Sloane wings. Local +y points to East 19th."""
from art import brick, metal, glass, room_window

PLACE = dict(name="W. & J. Sloane Warehouse", group="building",
             at=[-73.98942019, 40.7379347], angle=-29.15,
             view=[2, 14, 33, 19.42, 46, -164],
             replace=[[0, 0, 3, 3]])

red = brick("aa5540")
side = brick("924f40")
iron = metal("37383d")
bronze = metal("655049")
stone = "cfb296"
pale = "e4d1b5"
shade = "483739"
roof = "87827c"


def ledge(w, z, depth, h, paint, inset=0):
    w.box(w.length/2, z, w.length-2*inset, depth, h, paint, depth/2-.015)


def pane(m, w, x, z, width, h, frame=iron, divided=True):
    tint = room_window("63808b", *w.pt(x, z))
    w.panel(x, z-.12, width+.24, h+.24, frame, .065)
    w.panel(x, z, width, h, tint, .105)
    if m.detail:
        w.panel(x, z+h*.47, width, .08, frame, .14)
        if divided:
            w.panel(x, z, .085, h, frame, .145)
            w.panel(x, z+h*.77, width, .075, frame, .15)
        w.box(x, z-.14, width+.26, .21, .105, bronze, .09)


def north(m, w, tall):
    # Cast-iron screens between colossal pilasters. Both fronts share a datum.
    L = w.length
    span = L if tall else L/2
    n = 5 if tall else 2
    trim = bronze if tall else stone
    for i in range(1 if tall else 2):
        c = span*(i+.5)
        pitch = (span-1.12)/n
        w.panel(c, .03, span-.95, 7.64, iron, .04)
        for j in range(n):
            x = c+(j-(n-1)/2)*pitch
            door = (tall and j in (0, 4)) or (not tall and i == 0)
            pane(m, w, x, .18 if door else .52, pitch-.26, 3.5 if door else 3.16)
            pane(m, w, x, 4.98, pitch-.34, 2.33)
            if door and m.detail:
                for d in (-.12, .12):
                    w.box(x+d, 1, .04, .06, .66, pale, .19)
        for z, h in [(8.42, 9.68), (19.44, 7.84)]:
            w.panel(c, z, pitch*n+.12, h, iron if tall else stone, .045)
            for j in range(n):
                x = c+(j-(n-1)/2)*pitch
                for k in range(2):
                    pane(m, w, x, z+.31+k*(h+.68)/2, pitch-.37, h/2-.96)
                if m.detail:
                    for d in (-.27, .27):
                        w.panel(x+d*pitch, z+h/2-.18, pitch*.44, .46,
                                metal("51494a") if tall else pale, .11)
                if j:
                    w.box(x-pitch/2, z, .23, .23, h, iron if tall else pale, .13)
        for j in range(n):
            x = c+(j-(n-1)/2)*pitch
            pane(m, w, x, 28.96, pitch-.50, 2.61)
            if m.detail:
                w.box(x, 31.67, pitch-.22, .21, .17, stone, .1)
            if tall:
                for z in (33.48, 37.45, 41.94):
                    pane(m, w, x, z, pitch-.59, 2.76)
                    if m.detail:
                        w.box(x, z+2.83, pitch-.32, .19, .19, stone, .08)
                        w.box(x-pitch/2, z-.34, .29, .24, 3.54, red, .1)
    for x in ([.52, L-.52] if tall else [.46, span, L-.46]):
        w.box(x, 0, .89, .32, 7.8, "a4998b", .14)
        w.box(x, 0, .92, .37, 1.38, "776962", .16)
        for z,h in [(8.26,10.08),(19.2,8.26),(28.55,3.47)]:
            w.box(x, z, .81, .34, h, red, .15)
            if m.detail:
                for dz,width in [(0,.9),(.21,.83),(h-.68,.92),(h-.32,1.04)]:
                    w.box(x, z+dz, width, .44, .20, trim, .2)
                w.box(x, z+h-.49, .47, .46, .25, stone, .24)
        if not tall:
            w.box(x, 32.42, .82, .64, .96, red, .05)
    for z,d,h,color in [(7.73,.47,.53,stone),(18.28,.41,.34,trim),
                         (19,.49,.27,stone),(27.43,.37,.35,bronze),
                         (28.18,.65,.3,trim),(32.11,.46,.32,stone)]:
        ledge(w,z,d,h,color)
        if m.detail:
            ledge(w,z+h,d+.08,.095,pale if color==stone else bronze)
    if m.detail:
        count = round(L/.53)
        for j in range(count):
            w.box((j+.5)*L/count, 27.77, .27, .41, .39, trim, .28)
    if tall:
        for z in (36.61,40.68,45.05):
            ledge(w,z,.38,.32,stone)
            ledge(w,z+.32,.55,.16,bronze)
        ledge(w,45.86,.66,.24,stone)
    else:
        ledge(w,32.79,.38,.21,bronze)


def south(m, w):
    span = w.length/2
    for i in range(2):
        c = span*(i+.5)
        w.panel(c, .06, span-.74, 7.8, iron, .04)
        for j in (-1,0,1):
            x = c+j*2.09
            door = i==0 and j==1
            if door:
                w.panel(x, .06, 2.08, 3.35, "f0e9da", .08)
                for dx in (-.47,.47):
                    w.panel(x+dx,.66,.75,2.5,glass("39474a"),.13)
            else:
                w.panel(x,.39,1.97,2.98,glass("93a09a"),.1)
            w.panel(x,3.54,1.98,.95,glass("819291"),.1)
            pane(m,w,x,4.81,1.78,2.67)
            for floor in range(5):
                pane(m,w,x,8.77+4.82*floor,1.51,3.29,bronze)
                if m.detail:
                    w.box(x,12.16+4.82*floor,1.81,.23,.21,stone,.11)
    for x in (.43,span,w.length-.43):
        w.box(x,0,.78,.31,32.64,red,.13)
        w.box(x,0,.83,.38,.63,stone,.17)
    for i in range(6):
        z = 8.08+4.82*i
        ledge(w,z,.34,.23,stone)
        if i in (0,2,4,5):
            ledge(w,z-.36,.43,.29,red)
            if m.detail:
                for j in range(30):
                    w.box(.31+j*.48,z-.62,.25,.37,.27,red,.13)
    ledge(w,32.76,.51,.24,bronze)


def build(m):
    outline = [(-9.44,-32.11),(5.175,-32.11),(5.175,-4.715),
               (11.71,-4.715),(11.71,4.63),(15.06,4.63),(15.06,24.13),
               (0,24.13),(0,23.46),(-11.945,23.46),(-11.945,-4.34),(-9.44,-4.34)]
    tower = [(0,-4.715),*outline[3:8]]
    m.sides(outline,0,outline,33,side)
    m.cap([outline[0],outline[1],outline[2],tower[0],*outline[8:]],33,roof)
    m.prism(tower,33,46.1,side,"9e978c")
    for a,b,tall in [(6,7,True),(8,9,False)]:
        north(m,m.wall(outline[a],outline[b]),tall)
    south(m,m.wall(*outline[:2]))

    # Small high service openings on the exposed flank above the older store.
    flank = m.wall((0,24.13),(0,-4.715))
    for x in (3.2,12.6,15.2,23.7):
        for z in (34.6,38.6,42.8):
            pane(m,flank,x,z,1.07,1.67,bronze,False)
    for a,b in [(tower[3],tower[4]),(tower[0],tower[1])]:
        wall = m.wall(a,b)
        for j in range(1 if a == tower[0] else 3):
            for z in (36.2,40.6):
                pane(m,wall,2.4+j*3.1,z,1.18,2.1,bronze,False)
    for a,b in zip(tower,tower[1:]+tower[:1]):
        w = m.wall(a,b)
        w.box(w.length/2,46.1,w.length,.28,.38,bronze,-.14)
    for x,y,length in [(-9.26,-18,27),(4.99,-18,27),(-11.77,9.5,27)]:
        m.box(x,y,33,.32,length,.47,bronze)

    # Twin tanks on the annex and a separate lower service roof.
    for x in (5.43,9.32):
        m.box(x,3.75,46.1,3.55,3.55,.96,iron)
        m.column(x,3.75,47.06,1.63,3.38,"a17e60",16)
        m.column(x,3.75,50.44,1.77,.57,"c1a182",16,upper=.13)
        if m.detail:
            for z in (47.33,48.08,49.18,50.18):
                m.column(x,3.75,z,1.68,.076,iron,16)
    for x,y,z,w,d,h in [(7,12,46.1,8,5,2.6),(-6.5,12,33,6,6,2.3),
                        (-5.6,-10,33,5,7,2.1),(-5,-29,33,6,4,1.7)]:
        m.box(x,y,z,w,d,h,"908980",top="d9d2c4")
        if m.detail:
            m.box(x,y,z+h,w+.22,d+.22,.16,"ddd5c7")
            m.box(x,y,z+h+.16,1.7,1.36,.43,metal("a5a39b"))
    for x,y,z,w,d in [(6.9,20,46.1,8.8,4.1),(-5,4,33,6,3.7),
                      (-1.8,-21.4,33,9,7.5)]:
        m.box(x,y,z,w,d,.65,iron,top=glass("51606a"))
        for j in range(5):
            m.box(x+(j-2)*w/5,y,z+.65,.12,d,.13,"b7b4a9")
        if m.detail:
            for j in (-1,0,1):
                m.box(x,y+j*d/3,z+.65,w,.1,.12,"b7b4a9")
    if m.detail:
        for x,y,z in [(12,16,46.1),(2,7,46.1),(-8,18,33),(1,-11,33)]:
            m.box(x,y,z,2.1,3.9,1.1,"b2ada3")
            for dy in (-.9,.9):
                m.column(x,y+dy,z+1.1,.78,.17,iron,12)
