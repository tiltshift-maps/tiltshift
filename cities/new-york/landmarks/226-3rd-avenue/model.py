from art import brick, metal, glass, room_window, lit

PLACE = dict(name="151 East 19th Street at 226 Third Avenue",
             at=[-73.98507854, 40.73660383], angle=-28.56743,
             group="building", frame=350, view=[1.5, -1.5, 11, 20.14, 48, -14],
             replace=[[0, 0, 2, 2]])

plan = [(-7.696,-6.333), (1.864,-6.333), (7.124,-6.333), (7.123,7.415),
        (-.06,7.415), (-.06,3.535), (-2.295,3.535), (-2.295,5.635),
        (-7.696,5.635), (-7.696,.181)]
buff, limestone, ivory = 'c8a783', 'dfc6a4', 'f4e6cc'
iron, bronze = metal('303437'), metal('584138')
roof = 'c7c2b6'


def escape(m, w, s, width, direction):
    for i in range(5):
        z = 4.88 + 3.14*i
        w.box(s,z,width,1.02,.11,iron,.49)
        for side in (-1,1):
            x = s + side*(width/2-.04)
            w.box(x,z+.99,.065,.97,.065,iron,.49)
            w.box(x,z+.1,.065,.065,.9,iron,.04)
            if m.detail:
                for j in range(1,6):
                    w.box(x,z+.1,.035,.035,.9,iron,.15*j)
                m.beam(w.pt(x,z-.57),w.pt(x,z+.04,.88),.05,iron,4)
        w.box(s,z+.99,width,.07,.065,iron,.97)
        count = 26 if m.detail else 3
        for j in range(count+1):
            w.box(s+(width-.08)*(j/count-.5),z+.1,.04,.05,.9,iron,.97)
        if i:
            a = s+direction*(width/2-.42)
            b = a-direction*1.7
            for depth in (.44,.87):
                m.beam(w.pt(a,z+.09,depth),w.pt(b,z-3.07,depth),.065,iron,4)
            if m.detail:
                for j in range(1,13):
                    w.box(a+(b-a)*j/13,z+.08-3.14*j/13,.18,.49,.05,iron,.655)


def facade(m,w,avenue):
    L = w.length
    # The second story is striped across both fronts.
    for z,h,c in [(3.96,.31,ivory),(4.28,.14,buff),(5.25,.34,limestone),
                  (6.51,.29,limestone),(7.43,.39,limestone),(17.22,.36,buff),
                  (19.46,1.98,limestone),(21.42,.23,buff),(21.65,.15,bronze)]:
        if not m.detail and z in (4.28, 21.42, 6.51, 5.25):
            w.panel(L/2,z,L,h,c,.085)
            continue
        w.box(L/2,z,L,.15,h,c,.042)
    if m.detail:
        for z in (4.18,7.76,17.47,19.55,21.36):
            w.box(L/2,z,L,.23,.075,ivory,.08)
        for j in range(1,11):
            w.box(.46,7.86+.91*(j-1),.82 if j%2 else .6,.09,.39,
                  brick('a7785d'),.055)
    if avenue:
        bays = [(1.52,1.27),(3.58,.69),(5.37,1.04),(7.23,1.04),(9.0,.69),(11.2,1.27)]
    else:
        bays = [(1.44,1.04),(2.68,1.04),(4.72,.89),(6.43,1.06),
                (8.23,1.06),(9.94,.89),(12.01,1.04),(13.25,1.04)]
        for x in (2.06,12.63):
            w.box(x,7.86,2.85,.28,11.5,brick('ac795b'),.13)
            for z in (7.92,10.85,13.99,17.08,19.27):
                w.box(x,z,3,.45,.21,limestone,.19)
            w.box(x,13.28,2.48,.11,.69,buff,.304)
            for z in (8.22,17.72):
                w.box(x,z,2.85,.5,.09,iron,.49)
                w.box(x,z+.74,2.85,.06,.06,iron,.71)
                for j in range(15 if m.detail else 4):
                    w.box(x+2.76*(j/(14 if m.detail else 3)-.5),z+.08,.05,.06,.68,iron,.71)
    for floor in range(5):
        z = 5.19+3.14*floor
        for j,(s,b) in enumerate(bays):
            end = not avenue and j in (0,1,6,7) and floor>0
            d = .28 if end else .12
            h = 1.73 if floor==4 else 1.94
            tint = room_window('536371',*w.pt(s,z+.08 if avenue else z))
            if floor==4 and not end:
                w.arch(s,z-.04,b+.25,2.29,buff,d+.04,(8 if m.detail else 5))
                w.arch(s,z,b+.06,2.16,bronze,d+.075,(8 if m.detail else 5))
            w.panel(s,z-.05,b+.075,h+.12,bronze,d+.09)
            w.panel(s,z,b-.115,h,tint,d+.12)
            if m.detail:
                w.box(s,z-.13,b+.26,d+.27,.12,limestone,(d+.25)/2)
                w.panel(s,z+.92,b,.065,bronze,d+.15)
                w.panel(s,z+h-.13,b-.09,.13,'b8a28c',d+.16)
                if floor in (1,2,3):
                    w.box(s,z+h+.05,b+.21,d+.2,.15,'98684e',(d+.19)/2)
                if (j+3*floor)%7==2:
                    w.box(s,z+.01,.64,.4,.38,'a8a59a',d+.23)
                    w.panel(s,z+.07,.53,.22,iron,d+.45)
            if floor==4 and m.detail:
                w.box(s,20.19,.4,.17,.46,buff,.112)
                w.box(s,20.28,.24,.09,.27,limestone,.2)
    escape(m,w,9.84 if avenue else 7.32,4.34 if avenue else 4.78,1 if avenue else -1)


def shops(m,w,ave):
    L = w.length
    w.box(L/2,0,L,.12,3.94,ivory,.04)
    if ave:
        panes = [(1.35,1.32),(3.19,2.0),(5.43,2.0),(7.66,2.0),(10.05,2.13),(12.22,1.65)]
    else:
        panes = [(1.12,1.55),(4.1,1.25),(6.14,1.25),(8.18,1.25),(10.22,1.25),(13.16,.92)]
    for j,(x,b) in enumerate(panes):
        door = j==0
        z = .06 if door else (.46 if ave else 1.09)
        w.panel(x,z,b,3.21-z,bronze,.135)
        w.panel(x,z+.18,b-.19,2.89-z,glass('42535a'),.17)
        w.panel(x,2.51,b,.09,ivory,.2)
        if m.detail:
            w.box(x,z-.045,b+.12,.25,.09,limestone,.16)
            for side in (-1,1):
                w.box(x+side*b/2,z,.086,.18,3.23-z,ivory,.15)
            if door:
                w.box(x+.39,.92,.05,.14,.42,bronze,.239)
            else:
                w.panel(x,z+.13,.05,2.95-z,bronze,.205)
    if ave:
        w.box(5,3.59,9.18,.22,.5,ivory,.19)
        # Seat the full rear edge in a continuous return above the storefront trim.
        w.box(4.995,3.31,9.03,.26,.09,ivory,.11)
        m.quad(w.pt(.48,2.92,.99),w.pt(9.51,2.92,.99),
               w.pt(9.51,3.4,.21),w.pt(.48,3.4,.21),'ede0be')
        w.box(4.995,2.72,9.03,.08,.21,ivory,.99)
        w.box(4.995,2.71,9.03,.1,.05,'293c61',.99)
        w.box(11.49,3.36,3.68,.23,.47,'37485e',.18)
    else:
        for x in (.22,2.02):
            w.box(x,.01,.24,.4,3.41,limestone,.24)
            w.box(x,2.13,.16,.22,.38,lit('ffd99b'),.52)
        w.box(1.12,3.34,2.23,.59,.22,buff,.27)
        w.model.tri(w.pt(.08,3.56,.45),w.pt(2.16,3.56,.45),w.pt(1.12,4.11,.45),limestone)
        if m.detail:
            for j in range(6):
                w.panel(8.47,.39+.56*j,12.45,.026,buff,.118)


def build(m):
    m.prism(plan,0,21.12,brick('99644e'),cap=roof)
    for w in m.walls(plan):
        if w.length>.3:
            w.box(w.length/2,21.12,w.length,.19,.68,'8e7868',-.095)
    for wall,ave in [(m.wall(plan[0],plan[2]),False),(m.wall(plan[2],plan[3]),True)]:
        facade(m,wall,ave)
        shops(m,wall,ave)
    for w,axes in [(m.wall(plan[8],plan[0]),[1.35,3.09,6.84,9.88]),
                   (m.wall(plan[7],plan[8]),[1.18,3.94]),
                   (m.wall(plan[4],plan[5]),[1.94])]:
        for i in range(5):
            z=5.19+3.14*i
            for x in axes:
                w.panel(x,z,.91,1.77,room_window('52606a',*w.pt(x,z)),.06)
                if m.detail:
                    w.panel(x,z+.85,.94,.07,bronze,.09)
                    w.box(x,z-.1,1.13,.21,.11,buff,.07)
    m.box(-.11,1.065,21.12,4.37,4.9,3.69,brick('a17d66'),top='81776c')
    m.box(-.11,1.065,24.81,4.46,5,.19,roof,top="938779")
    for x,y in [(-4.6,-1.3),(3.9,4.18),(-4.21,3.6)]:
        m.box(x,y,21.12,.91,.94,.54,'93918a')
        m.column(x,y,21.66,.32,.49,iron,(8 if m.detail else 5))
        if m.detail:
            m.column(x,y,22.15,.44,.15,'c2bfb5',10)
    if m.detail:
        for x in (-1.42,1.21):
            m.box(x,-1.42,22.31,.78,.11,.82,iron)
            for j in range(5):
                m.box(x,-1.49,22.37+.15*j,.74,.08,.045,'968e80')
