from art import brick, metal, glass, room_window

PLACE = dict(name="The Flatbush Lofts", at=[-73.97996626, 40.68803178],
             angle=-61.05114, group="building", frame=320, view=[0, -6, 10, 19.95, 49, 53],
             replace=[[0, 0, 3, 3]])

# Local X follows Flatbush toward Lafayette. Retain the narrow south light well.
PLAN = [(-14.145,-12.17), (-7.397,-12.185), (12.945,-12.18),
        (12.94,-8.17), (12.965,-3.057), (12.975,-1.668),
        (11.866,-1.668), (11.862,2.991), (13.0,2.992),
        (13.05,15.33), (6.558,15.325), (6.561,12.06), (4.578,12.059),
        (-2.904,12.057), (-2.902,9.855), (-6.801,9.854),
        (-6.765,11.559), (-8.922,11.435), (-8.939,9.616), (-13.834,9.785)]
CORE = [(-2.83,.08), (2.09,.07), (2.05,-1.55), (4.68,-1.58),
        (4.68,6.42), (1.82,6.43), (1.82,4.87), (-2.83,4.86)]
ROSE = brick("c28c78")
PIER = brick("d19f8c")
STONE = "ead4b7"
COPPER = metal("739d89")
IRON = metal("374046")


def roof(m):
    m.prism(PLAN, 0, 20.8, ROSE, "e2dfd4")
    m.prism(CORE, 20.78, 24.67, brick("936859"))
    m.prism(CORE, 24.67, 24.8, "7d7974", "bfbdb4")
    m.box(-.5, 2.45, 24.79, 4.1, 4.19, .01, "aaa9a4", bottom=False)
    m.box(-8.7, -4, 20.75, 1.2, 2.1, .46, "979590")
    if m.detail:
        m.column(-8.7, -4.38, 21.21, .44, .12, IRON, 10)
        m.box(-8.7,-3.57,21.21,.93,.61,.15,"c8c9bd")
        for x in (-10.5, 9.9):
            m.column(x, 6, 20.8, .16, .68, IRON, 8)
        wall = m.wall(CORE[0], CORE[1])
        wall.panel(2.5, 21.45, 2.3, 1.67, IRON)
        for j in range(6):
            wall.panel(2.5, 21.55+j*.26, 2.3, .07, "979691", .08)
    for i, n in [(4,1), (6,2), (8,6), (9,3), (10,1), (13,1), (15,1), (16,1), (18,2)]:
        wall = m.wall(PLAN[i], PLAN[i+1])
        for j in range(n):
            s = wall.length*(j+.5)/n
            for z in (12.48, 15.82):
                w = min(1.14, wall.length/n-.46)
                wall.panel(s,z,w,2.04,room_window("586870", *wall.pt(s,z)),.06)
                if m.detail:
                    wall.panel(s,z-.09,w+.22,2.25,IRON,.03)
                    wall.box(s,z-.15,w+.28,.25,.14,STONE,.06)
                    wall.panel(s,z+1.24,w,.08,IRON,.09)
    for z in (5.1,8.9,12.48,15.82):
        rear = m.wall(PLAN[12], PLAN[13])
        for j in range(4):
            s = .95+1.85*j
            rear.panel(s,z,1.16,2.03,room_window("506068",*rear.pt(s,z)),.06)
            if m.detail:
                rear.box(s,z-.15,1.4,.25,.14,STONE,.06)
                rear.panel(s,z+1.18,1.16,.08,IRON,.09)


def build(m):
    roof(m)
    front = m.wall((-14.145,-12.18),(12.945,-12.18))

    def block(x,z,w,h,paint,depth=.22,out=.08):
        front.box(x+14.145,z,w,depth,h,paint,out)

    def pane(x,z,w,h,paint,out=.06):
        front.panel(x+14.145,z,w,h,paint,out)

    def window(x,z,w,h,count):
        tint = room_window("465862",x,-12.18,z)
        pane(x,z,w,h,IRON)
        pane(x,z+.08,w-.16,h-.16,tint,.095)
        if m.detail or count > 1:
            for i in range(1,count):
                pane(x-w/2+i*w/count,z,.085,h,IRON,.13)
        if m.detail:
            block(x,z+h,w+.32,.35,STONE,.14,.055)
            pane(x,z+h+.29,w+.33,.06,"b99678",.15)
            if z < 7:
                pane(x,z+.61,w,.09,IRON,.15)

    # Two cornice runs and the narrow lobby stack between paired and wide lights.
    for a,b in [(-14.09,-1.62),(-1.58,12.92)]:
        x,w = (a+b)/2,b-a
        for z,h,d,col in [(8.38,.19,.49,STONE),(9.12,.12,.38,STONE),
                          (12.03,.11,.4,STONE),(15.3,.12,.4,STONE),
                          (18.36,.15,.46,STONE),(18.65,.89,.24,COPPER),
                          (19.55,.26,.63,"4b7469"),(20.31,.42,1.04,COPPER),
                          (20.73,.22,1.31,"99b8a5")]:
            block(x,z,w,h,col,d,d*.46)
        if m.detail:
            block(x,19.29,w,.09,"b4c3a4",.42,.19)
            block(x,20.54,w,.08,"476e63",1.15,.54)
            for j in range(round(w/.51)):
                block(a+.26+j*.51,19.81,.22,.5,"8cae97",.72,.39)
    piers = [-13.83,-11.82,-8.47,-5.12,-1.94,-1.27,.74,1.42,4.13,6.73,7.63,10.15,12.6]
    for x in piers:
        block(x,8.58,.39,9.79,PIER,.29,.1)
        block(x,18.37,.48,1.94,COPPER,.7,.32)
        block(x,20.01,.55,.31,"a5bfa6",.92,.44)
        if m.detail:
            for z in (9.25,12.19,15.46,18.12):
                block(x,z,.51,.22,STONE,.36,.16)
            block(x,18.62,.31,1.29,"537c70",.23,.69)
            block(x,18.85,.15,.9,"9ab79d",.21,.78)
    for i,(a,b) in enumerate(zip(piers,piers[1:])):
        if b-a < 1: continue
        x = (a+b)/2
        narrow = i in (0,5)
        for z,h in [(9.26,2.3),(12.2,2.47)]:
            if i in (1,2,3):
                for sign in (-1,1):
                    window(x+sign*.75,z,1.14,h,1)
            else:
                window(x,z,1.09 if narrow else 1.56,h,1)
        window(x,15.46,b-a-.62,2.24,1 if narrow else 3)
        if m.detail:
            def diamond(r,offset,col):
                m.quad(*(front.pt(x+14.145+dx,18.99+dz,offset)
                         for dx,dz in [(0,-r*.55),(r,0),(0,r*.55),(-r,0)]),col)
            diamond(.38,.26,"bfceb2")
            diamond(.25,.29,"5c8175")

    # Tall showroom glazing behind rusticated pilasters.
    divisions = [-13.83,-8.12,-1.94,-1.27,.74,1.42,6.73,7.63,12.6]
    for a,b in zip(divisions,divisions[1:]):
        if b-a>1:
            window((a+b)/2,5.05,b-a-.54,2.9,4 if b-a>3 else 1)
    for x in divisions:
        block(x,4.98,.51,3.4,ROSE,.3,.13)
        if m.detail:
            for j in range(5):
                block(x,5.39+j*.64,.55,.107,STONE,.37,.17)
    for x in (-11.82,-5.12,4.13,10.15):
        block(x,8.68,.46,.42,STONE,.39,.18)

    for a,b,col in [(-14.05,-1.65,"364342"),(-1.64,1.06,"cbb79f"),(1.07,12.9,"c18149")]:
        block((a+b)/2,3.51,b-a,1.46,col,.36,.17)
    for x,w in [(-11.1,5.31),(-4.84,5.53),(-.28,1.79),(3.86,4.86),(9.9,5.12)]:
        pane(x,.13,w,3.37,IRON)
        count = 2 if w<2 else 5
        for j in range(count):
            center = x+w*((j+.5)/count-.5)
            pane(center,.23,w/count-.095,3.19,room_window("43565b",center,-12.18,.23),.1)
        if m.detail:
            pane(x,2.5,w,.115,IRON,.15)
            block(x,.03,w,.13,"918677",.35,.15)
    for x in (-1.66,1.08):
        block(x,0,.68,3.5,PIER,.36,.15)
        if m.detail:
            for j in range(5):
                block(x,.33+.67*j,.73,.14,STONE,.45,.18)
    for x,w,col in [(-5,5.93,"344646"),(3.83,5.17,"506761"),(9.98,5.49,"af4141")]:
        block(x,3.4,w,.24,col,1.03,.49)
        block(x,3.08,w,.33,col,.12,.94)
        if m.detail and x==3.83:
            for j in range(12):
                pane(x-2.36+j*.43,3.09,.16,.53,"e3ddcc",1.02)
