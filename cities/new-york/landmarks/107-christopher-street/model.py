"""107–109 Christopher. Local x runs along the shopfront toward lower numbers."""
from art import brick, glass, metal, room_window, window

PLACE = dict(name="107–109 Christopher Street", group="building",
             at=[-74.00512753, 40.73344835], angle=12.113682,
             replace=[[0, 0, 3, 4]], frame=320, view=[0, -10, 12.2, 20.48, 48, 12])

F = -11.740
plan = [(-7.051,F),(6.764,F),(6.764,-4.659),(3.704,-4.659),
        (2.492,-4.096),(2.492,3.581),(3.808,3.862),(6.764,3.862),
        (6.764,11.924),(-6.331,11.924),(-6.331,4.251),(-3.639,4.251),
        (-2.834,3.737),(-2.834,-4.114),(-4.066,-4.275),(-7.051,-4.275)]
stone, shade, cream = 'e6c79e', 'ac8265', 'f7dfb8'
iron, sash = metal('302d30'), '382f30'
green = '225548'


def build(m):
    b = m.box
    # Recess the shop doors and the residential vestibule behind the piers.
    base = [plan[0],(-4.42,F),(-4.42,F+.53),(-2.24,F+.53),(-2.24,F),
            (.83,F),(.83,F+.45),(2.50,F+.45),(2.50,F),
            (5.26,F),(5.26,F+.36),(6.53,F+.36),(6.53,F)] + plan[1:]
    m.prism(base, 0, 3.89, '393233', cap=False)
    m.prism(plan, 3.89, 21.5, brick('986456'), cap='dedad0', bottom=True)
    front = m.wall(*plan[:2])
    front.panel(6.907,3.89,13.81,17.60,brick('ac5240'),.025)

    def bar(x,z,w,h,c,d=.11,out=.09):
        b(x,F-out,z,w,d,h,c)

    def pane(x,z,w,h,c,out):
        front.panel(x+7.051,z,w,h,c,out)

    # Shop windows and two sets of double doors.
    for x,w,paint in [(-5.66,2.41,green),(-.86,2.7,green),(3.89,2.68,'51443d')]:
        bar(x,.06,w,3.13,paint,.09,.045)
        pane(x,.74,w-.17,2.27,glass('546366'),.115)
        bar(x,.66,w,.09,paint,.17,.13)
        if m.detail:
            bar(x,2.75,w,.055,paint,.05,.14)
            pane(x+(-.45 if x<-3 else .45),.1,.82,.49,'202725',.105)
            for dx in [-.29,.29]:
                pane(x+dx,2.54,.23,.06,window('e1bd89'),.15)
    for x,w,inset,c in [(-3.33,2.13,.53,green),(1.665,1.59,.45,'876044'),
                         (5.895,1.23,.36,'403331')]:
        bar(x,0,w,.15,shade,inset+.08,-inset/2)
        bar(x,.15,w,3.12,c,.09,.05-inset)
        for sign in [-1,1]:
            pane(x+sign*w*.25,.65,w*.5-.14,1.91,glass('494346'),.112-inset)
            if m.detail:
                bar(x+sign*.12,1.1,.045,.33,stone,.06,.145-inset)
        pane(x,2.74,w-.14,.32,glass('705844'),.115-inset)
    for x in [-6.94,.69,2.63,6.65]:
        bar(x,0,.22,3.8,iron,.23)
        if m.detail:
            for z in [.12,2.99,3.55]:
                bar(x,z,.29,.14,'544845',.28)
    bar(-.14,3.68,13.8,.23,iron,.34)
    bar(-3.27,3.15,7.34,.53,green,.17)
    for x in [-5.64,-.81]:
        bar(x,3.08,2.54,.61,cream,.16,.28)
        if m.detail:
            for dx in [-.77,.77]:
                b(x+dx,F-.38,3.76,.05,.63,.055,green)
                m.column(x+dx,F-.65,3.56,.1,.23,green,8)
    bar(-3.33,3.62,.09,.85,cream,1.01,.65)
    bar(4.65,3.05,3.95,.57,'29282a',.25,.17)
    bar(4.65,2.96,3.96,.12,'b6a58c',.53,.28)

    # Buff string courses and a broad plain parapet above the attic.
    for z in [3.93,7.41,17.48,19.94]:
        bar(-.143,z,13.81,.145,stone,.26)
        if m.detail:
            bar(-.143,z-.07,13.81,.07,shade,.18)
    bar(-.143,20.13,13.81,.41,'c5aa92',.16)
    bar(-.143,21.39,13.81,.11,stone,.22)
    bays = [-5.86,-4.06,-2.08,-.18,1.72,3.73,5.54]
    for floor,z in enumerate([4.18,7.99,11.31,14.52,17.85]):
        h = [2.25,2.07,2.07,2.04,1.84][floor]
        if m.detail:
            for dz in [.43,1.06,1.68]:
                pane(-.143,z+dz,13.81,.055,'e8b588',.052)
        for i,x in enumerate(bays):
            arch = floor in (0,3) and i in (0,1,5,6)
            c = room_window('485461',x,F,z)
            pane(x,z,1.04,h,sash,.08)
            pane(x,z+.07,.86,h-.15,c,.11)
            bar(x,z-.095,1.17,.11,stone,.21,.12)
            if m.detail:
                pane(x,z+h*.49,.92,.07,sash,.142)
                if (floor,i) in [(0,0),(0,4),(1,0),(2,6),(4,3)]:
                    bar(x,z+.06,.57,.38,'b2aba1',.41,.24)
                    pane(x,z+.12,.48,.25,'575356',.46)
            top = z+h
            if arch:
                # Segmental hoods with stepped archivolts and spring blocks.
                for k in range(-3,3):
                    def point(j,r):
                        return (x+j*r/3,F-.175,top+.21*(1-(j/3)**2)+r-.51)
                    m.quad(point(k,.51),point(k+1,.51),point(k+1,.78),point(k,.78),stone)
                    m.tri((x,F-.175,top),point(k+1,.51),point(k,.51),sash)
                    if m.detail:
                        m.quad(point(k,.78),point(k+1,.78),point(k+1,.84),point(k,.84),cream)
                for dx in [-.66,.66]:
                    bar(x+dx,top-.19,.22,.23,shade,.23,.13)
                    bar(x+dx,top,.29,.09,cream,.25,.14)
            elif floor<4:
                def wedge(w,t,r,paint):
                    m.quad((x-w,F-r,top),(x+w,F-r,top),
                           (x+t,F-r,top+.43),(x-t,F-r,top+.43),paint)
                wedge(.53,.78,.17,stone)
                if m.detail:
                    wedge(.064,.12,.2,shade)
                    wedge(.04,.085,.23,cream)
            if floor==2 and i in (0,1,5,6):
                bar(x,z-.73,1.11,.60,stone,.11,.13)
                if m.detail:
                    pane(x,z-.65,.87,.44,shade,.198)
                    for dx in [-.22,.22]:
                        bar(x+dx,z-.56,.28,.26,stone,.12,.24)

    # Iron landings, drop ladder and flights over the middle pair.
    for j,z in enumerate([4.09,7.90,11.22,14.43,17.76]):
        bar(-1.15,z,3.62,.105,iron,1.09,.65)
        bar(-1.15,z+.94,3.62,.065,iron,.075,1.17)
        for k in range(17 if m.detail else 5):
            bar(-2.93+k*(.222 if m.detail else .887),z+.09,.038,.85,iron,.046,1.17)
        for x in [-2.93,.62]:
            bar(x,z+.94,.06,.065,iron,1.07,.65)
        if j<4:
            rise=[3.81,3.32,3.21,3.33][j]
            for y in [.38,.99]:
                m.beam((-1.96,F-y,z+.09),(.02,F-y,z+rise),.067,iron,4)
                if m.detail:
                    m.beam((-1.96,F-y,z+.89),(.02,F-y,z+rise+.8),.031,iron,4)
            if m.detail:
                for k in range(1,13):
                    bar(-1.96+1.98*k/13,z+rise*k/13,.19,.046,iron,.65,.68)
    for x in [-2.79,-2.28]:
        bar(x,3.49,.055,4.37,iron,.06,1.28)
    for k in range(14):
        bar(-2.535,3.55+.31*k,.52,.045,iron,.05,1.28)

    # Yard and both light wells.
    for idx,count in [(8,7),(4,3),(12,3),(2,1),(6,1),(10,1),(14,1)]:
        wall = m.wall(plan[idx],plan[idx+1])
        for row in range(6):
            z = 1.05+row*3.34
            for k in range(count):
                s = (k+.5)*wall.length/count
                tint = room_window('505963',*wall.pt(s,z))
                wall.panel(s,z,.96,1.91,tint,.055)
                if m.detail:
                    wall.panel(s,z+.9,.98,.076,sash,.09)
                    wall.box(s,z-.1,1.11,.16,.105,'bf9b80',.08)

    # East half of the neck rises to the CityGML high point.
    b(1.325,.18,21.5,2.32,4.72,2.34,'958478')
    b(1.325,.18,23.84,2.32,4.72,.10,'e9e3d9')
    b(1.325,.18,23.94,1.66,3.58,.06,metal('575958'))
    b(-1.22,.13,21.5,2.25,5.68,.24,'958e81')
    for k in range(3):
        b(-2+k*.77,.13,21.74,.65,5.55,.15,glass('a3b0b0'))
    for x,y in [(-3.42,4.79),(4.01,4.37),(-3.62,-4.91),(3.95,-5.17)]:
        b(x,y,21.5,1.02,.84,.45,'c7beb2')
        if m.detail:
            m.column(x,y,21.95,.26,.22,metal('85817c'),8)
