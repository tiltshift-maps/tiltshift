from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="295 Fifth Avenue (Textile Building)", group="building",
             at=[-73.9857253, 40.746064], angle=-28.81,
             replace=[[0, 0, 4, 4]], view=[-5, 0, 34, 18.43, 51, 80])

# Walk from the 30th Street corner around the eastern court to 31st.
body = [(-27.55,-31.98), (22.62,-31.99), (22.62,-7.85), (10.67,-7.85),
        (10.68,4), (33.92,4.01), (33.92,28.81), (-27.53,28.83)]
attic = [(-21.12,-25.18), (22.62,-25.18), *body[2:6], (33.92,21.67), (-21.12,21.67)]
stone = ashlar('dfcdb1')
buff = brick('b1997e')
trim = 'f3e1c3'
bronze = metal('413d39')
verdigris = metal('55867c')


def avenue(w, count, detail, fifth=False):
    length = w.length
    step = (length-11)/count
    def belt(z, h, depth, color):
        w.box(length/2, z, length, depth, h, color, .02)
    w.panel(length/2, 0, length, 13.8, stone, .05)
    w.panel(length/2, 52, length, 8.9, stone, .05)
    belt(13.45,.5,.9,trim)
    belt(51.9,.42,.84,trim)
    belt(60.36,.64,1.65,verdigris)
    if detail:
        for z in (9.6,12.97,14,51.58,58.97,60.06):
            belt(z,.19,.72,stone)
        for i in range(count*7):
            w.box((i+.5)*length/(count*7),59.74,.32,.72,.37,trim,.27)
    for sign in (1,-1):
        x = length/2 + sign*(length/2-2.75)
        w.panel(x, .25, 1.9, 3.65, bronze,.12)
        w.panel(x, 5.25, 1.42, 3.14, glass('43525a'),.12)
        if detail:
            w.box(x,3.94,2.5,.68,.34,trim)
            w.box(x,17.48,4,.6,.29,stone)
            w.box(x,17.77,1.7,.46,.29,trim)
            for offset in (-1.69,0,1.69):
                w.box(x+offset,14.04,.24,.43,3.44,stone)
            for offset in (-2.44,2.44):
                w.panel(x+offset,13.95,.56,37.95,stone,.06)
    for i in range(count+1):
        s = 5.5+i*step
        w.box(s,52.32,.92,1.08,7.65,stone,.13)
        if detail:
            for z in (52.36,59.41):
                w.box(s,z,1.32,1.35,.41,trim,.15)
            for off in (-.26,0,.26):
                w.panel(s+off,52.81,.09,6.58,'b89f82',.72)
        if i == count:
            break
        c = s+step/2
        width = step*.78
        w.arch(c,.21,width,8.83,room_window('394950',*w.pt(c,.21)),.16,10 if detail else 4)
        w.panel(c,4.56,width,.75,bronze,.24)
        if detail:
            w.arch(c,.1,width+.37,9.15,bronze,.11)
            for dx in (-.17,.17):
                w.panel(c+dx*width,.21,.13,8.52,bronze,.27)
            w.panel(c,4.81,width,.08,'a18d72',.3)
            w.box(s,6.31,step-width+.26,.63,.22,trim)
            w.panel(c,52.85,step-1,6.3,'736355',.1)
        if fifth and abs(i-3)<=1:
            w.box(c,4.49,width,2.54,.21,bronze,1.23)
            if detail:
                w.box(c,4.71,width-.32,2.18,.05,glass('78a699'),1.23)
                for dx in (-1,1):
                    w.panel(c+dx,.21,.14,3.13,bronze,.34)
                w.panel(c,3.34,width,.19,bronze,.34)

    bays = [1.91,3.59]+[5.5+(i+.5)*step/3 for i in range(3*count)]+[length-3.59,length-1.91]
    for j,x in enumerate(bays):
        end = j<2 or j>=len(bays)-2
        for floor,z in enumerate([10.03]+[14.57+4.16*k for k in range(9)]+[52.99,56.45]):
            width = 1.27 if end else step*.204
            h = 2.58 if floor==0 or floor>=10 else 2.77
            pane = room_window(('546575','465866','647581')[(j*7+floor*5)%3],*w.pt(x,z))
            if detail:
                w.panel(x,z-.075,width+.17,h+.2,bronze,.13)
                if floor==0:
                    w.panel(x-.85,z,.15,h,trim,.16)
            w.panel(x,z,width,h,pane,.2)


def build(m):
    m.prism(body,0,61,buff,cap='d3c4b2')
    m.prism([(27.08,-5.27),(33.92,-5.27),(33.92,4.01),(27.08,4.007)],0,7,buff,cap='968b7b')
    walls = m.walls(body)
    for index,count in ((7,7),(0,5),(6,7)):
        avenue(walls[index],count,m.detail,index==7)
    # Rear wings have blank party walls and plainer light court openings.
    for i,n in ((2,4),(3,5),(4,7),(5,10)):
        w = walls[i]
        for j in range(n):
            x = (j+.5)*w.length/n
            for k in range(12):
                z = 10.04+4.16*k
                if i==5 and (z<47 and not 9<x<14):
                    continue
                pane = room_window('495661',*w.pt(x,z))
                w.panel(x,z,1.27,2.55,pane,.09)
    m.prism(attic,61,66.1,brick('958675'),cap='d6caba')
    for i in (0,6,7):
        w = m.walls(attic)[i]
        n = round(w.length/2.9)
        for j in range(n):
            x = (j+.5)*w.length/n
            w.panel(x,61.65,2.21,3.68,room_window('556878',*w.pt(x,61.65)),.1)
        if m.detail:
            w.box(w.length/2,65.76,w.length,.63,.34,trim)
    for i in (2,3,4,5):
        w = m.walls(attic)[i]
        for j in range(int(w.length/3)):
            x = 1.6+j*3
            w.panel(x,62,1.67,2.85,room_window('53626c',*w.pt(x,62)),.08)
    if m.detail:
        for i in (0,6,7):
            w = walls[i]
            w.box(w.length/2,61,w.length,.32,.44,stone,-.23)
            w.box(w.length/2,61.92,w.length,.09,.08,bronze,-.24)
            n = round(w.length/3)
            for j in range(n):
                w.box((j+.5)*w.length/n,61.44,.08,.08,.48,bronze,-.24)
    # Rebuilt copper-toned arch screen wraps two recessed office levels.
    crown = [(-17,-21),(19,-21),(19,-10),(9,-10),(9,6),(23,6),(23,18),(-17,18)]
    copper = metal('a56850')
    m.prism(crown,66.1,75.9,copper,cap='774f47')
    for i,w in enumerate(m.walls(crown)):
        n = max(1,round(w.length/5.6))
        step = w.length/n
        for j in range(n):
            x = step*(j+.5)
            for z in (66.32,70.88):
                pane = room_window('446070',*w.pt(x,z))
                if z>70 and i in (0,6,7):
                    w.arch(x,z,step-.54,4.49,pane,.09,8 if m.detail else 4)
                else:
                    w.panel(x,z,step-.54,4.25,pane,.09)
            if m.detail:
                w.panel(x,66.32,.14,8.96,bronze,.16)
                w.box(x-step/2+.12,66.1,.27,.49,9.62,copper)
        if m.detail:
            w.box(w.length/2,75.83,w.length,.48,.22,trim)
    m.box(1,0,75.9,16,32,.15,'c1b5a8')
    for y in (-13,13):
        for x in (-3,5):
            m.box(x,y,76.05,7.4,3.13,2.73 if not m.detail else 2.55,metal('898f90'),top='d4d0c7')
            if m.detail:
                for off in (-2.35,0,2.35):
                    m.column(x+off,y,78.6,.94,.18,bronze,10)
    if m.detail:
        for x,y,a,b in ((0,3,10,2),(6,5,3,9),(-3,-5,3,8),(2,-7,7,2)):
            m.box(x,y,76.05,a,b,1.27,'dedbd2')
