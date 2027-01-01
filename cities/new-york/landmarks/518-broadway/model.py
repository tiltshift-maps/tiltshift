"""518 Broadway. Local x runs toward Broome, y into the lot."""
from art import ashlar, brick, glass, metal, room_window

L, R = -4.15157, 4.14235
front = [(L,-14.61162),(R,-14.78173)]
back = 10.6765
PLACE = dict(name="518 Broadway", group="building", at=[-73.99882283,40.72257387],
             angle=-121.914717, replace=[[0,0,2,2]],
             buildingCut=[[(L,-14.6116),(-3.38,-14.627),(-3.38,14.695),(L,14.695)]],
             view=[0,-14.8,14,20.93,53,85], frame=320)

def build(m):
    stone = ashlar("b9a693")
    trim, edge, shade = "d8c6ac", "eddcc1", "897666"
    iron, rail = metal("323842"), metal("202733")
    skin = brick("896052")
    # Leave room behind the shop windows for the recessed double door.
    m.prism([(L,-13.65),(R,-13.82),(R,back),(L,back)],0,5.56,iron,False)
    m.prism(front+[(R,back),(L,back)],5.56,22.35,skin,"888582")
    m.prism([(L,back),(R,back),(R,14.69744),(L,14.69556)],0,9.98,skin,"748376")
    def face(x,z,w,h,color,d=.1,out=.0):
        m.box(x,-14.697-.02051*x-out+d/2,z,w,d,h,color,-.02051)
    def bar(a,b,z,h,color,d=.1,out=.0):
        face((a+b)/2,z,b-a,h,color,d,out)

    # Lobby at the left, separate from the display returns.
    face(0,4.76,8.26,.8,iron,.96,.08)
    for a,b in [(-4.12,-3.82),(-2.13,-1.80),(3.78,4.11)]:
        bar(a,b,0,4.8,iron,1,.085)
        if m.detail:
            bar(a-.02,b+.02,.05,.53,rail,.2,.14)
            bar(a-.02,b+.02,4.46,.24,rail,.2,.14)
    for x,w,z,h,recess in [(-2.97,1.69,.12,4.56,.22),(.99,1.82,.1,4.62,.76),
                            (-.86,1.9,.57,4.16,0),(2.84,1.91,.57,4.16,0)]:
        face(x,0,w,4.76,iron,1-recess,-recess)
        face(x,z,w-.13,h,room_window("777d80",x,-14.7,z),.06,.04-recess)
        if recess:
            face(x,z,.085,2.8,iron,.09,.09-recess)
            face(x,2.83,w,.14,iron,.09,.09-recess)
            if m.detail:
                for s in (-1,1):
                    face(x+s*.13,1.09,.04,.55,trim,.08,.14-recess)
        else:
            face(x,.47,w,.095,rail,.17,.105)
            if m.detail:
                face(x,.11,w-.26,.25,metal("434853"),.07,.04)
    face(.99,0,1.82,.13,"948c83",1.13,.17)
    for x in (.06,1.92):
        face(x,.55,.082,4.2,glass("586775"),.81,.04)
    for z in (4.73,5.48,9.61):
        face(0,z,8.28,.15,rail,.35,.22)
    face(0,5.56,8.27,4.15,metal("504e47"),.21,.06)
    for i,x in enumerate((-2.89,-.97,.97,2.89)):
        face(x,5.8,1.8,3.55,room_window("61737d",x,-14.7,5.8),.09,.13)
        face(x,8.63,1.84,.1,iron,.12,.19)
    for x in (-3.92,-1.93,0,1.93,3.92):
        face(x,5.61,.16,3.96,iron,.27,.23)

    # The stone piers frame a close pair between two widely spaced singles.
    face(0,9.74,8.24,12.97,stone,.26,.05)
    for z,h in ((10.64,2.99),(14.89,2.78),(18.84,2.22)):
        for i,x in enumerate((-2.87,-.67,.67,2.87)):
            w = 1.08 if i in (0,3) else 1.01
            face(x,z-.07,w+.17,h+.16,shade,.12,.11)
            face(x,z,w,h,room_window(("465768","526576","384b5b")[i%3],x,-14.857-.02051*x,z),.08,.16)
            face(x,z+h*.44,w,.087,rail,.08,.21)
            face(x,z-.16,w+.45,.15,trim,.32,.30)
            if m.detail:
                for s in (-1,1):
                    face(x+s*(w/2+.087),z,.14,h,trim,.21,.21)
                    face(x+s*(w/2-.026),z,.053,h,iron,.06,.20)
                face(x,z+h,w+.33,.12,trim,.22,.22)
                face(x,z+h+.12,w+.49,.096,edge,.33,.31)
                if z<18:
                    for s in (-1,1):
                        face(x+s*.47,z-.36,.16,.21,shade,.21,.22)
        if z<18:
            for x,w in [(-2.87,1.71),(0,2.94),(2.87,1.71)]:
                face(x,z+h+.23,w,.14,trim,.42,.36)
                if m.detail:
                    face(x,z+h+.37,w+.11,.082,edge,.48,.41)
    for z in (9.86,10.17,14.46,18.38,22.62):
        face(0,z,8.28,.16,trim,.36,.28)
    if m.detail:
        for i in range(-5,5):
            a,b=i*.284,(i+1)*.284
            def crown(x):
                return (x,-15.14-.02051*x,14.05+.38*(1-(x/1.42)**2))
            m.beam(crown(a),crown(b),.083,edge,5)
        for x in (-3.86,-2,-.83,.83,2,3.86):
            face(x,9.78,.22,.39,shade,.31,.31)

    # Stairs rise to the right on every flight. Offset landings and drop ladder.
    levels=[(5.52,-3.94,2.34),(10.34,-1.76,3.96),(14.57,-1.76,3.96),(18.54,-1.76,3.96)]
    for k,(z,a,b) in enumerate(levels):
        bar(a,b,z,.13,rail,1.09,1.37)
        for h in (.18,1.06):
            bar(a,b,z+h,.062,iron,.07,1.38)
        n=round((b-a)/(.22 if m.detail else .94))
        for i in range(n+1):
            x=a+i*(b-a)/n
            face(x,z+.13,.044,.95,iron,.056,1.37)
        for x in (a,b):
            face(x,z+1.04,.065,.071,iron,1.06,1.37)
            if m.detail:
                for j in range(1,5):
                    face(x,z+.12,.05,.96,iron,.05,.28+j*.21)
                m.beam((x,-14.9,z-.76),(x,-16,z),.05,iron,4)
        z2=levels[k+1][0] if k<3 else 22.71
        start,end=(-3.33,1.46) if k==0 else (-1.35,3.28)
        for y in (-15.23,-15.94):
            for h,r in ((0,.11),(.92,.044)):
                m.beam((start,y,z+h),(end,y,z2+h),r,iron,4)
        if m.detail:
            for j in range(17):
                t=j/17
                x=start+(end-start)*t
                h=z+(z2-z)*t
                m.box(x,-15.59,h,(end-start)/17+.02,.72,.061,iron)
                if j%3==0:
                    m.box(x,-15.94,h,.05,.05,.94,iron)
    face(3.43,22.64,.94,.13,rail,1.31,1.33)
    for y in (-15.23,-15.94):
        m.box(3.28,y,22.74,.06,.06,.92,iron)
    for x in (-3.89,-3.32):
        face(x,3.9,.057,6.45,rail,.08,1.47)
    if m.detail:
        for j in range(20):
            face(-3.6,4+j*.32,.6,.05,iron,.062,1.49)

    # Recessed terrace and plain service elevation.
    for z in (10.39,14.83,18.78):
        for x in (-2.58,0,2.58):
            h=2.96 if x==0 and z<11 else 2.36
            m.box(x,back+.04,z,1.26,.1,h,room_window("566975",x,back,z))
            if m.detail:
                m.box(x,back+.09,z+1.24,1.28,.08,.08,iron)
                m.box(x,back+.09,z-.12,1.52,.23,.13,shade)
    m.box(0,14.6,9.98,8.28,.15,1.46,"816859")
    for x in (-4.04,4.03):
        m.box(x,12.64,9.98,.18,3.82,1.46,"816859")
        m.box(x,-1.92,22.35,.19,25.18,.38,skin,top=trim)
    m.box(0,10.56,22.35,7.9,.21,.38,skin,top=trim)
    m.box(0,-14.45,22.35,7.91,.39,.38,stone)
    for x,y in ((-2.9,3.9),(-2.9,6.05),(2.93,-6.6)):
        m.box(x,y,22.35,1.39,1.7,.37,metal("aaa8a0"))
        m.column(x,y,22.72,.47,.12,iron,10)
        if m.detail:
            for j in range(-2,3):
                m.box(x,y+j*.15,22.84,.74,.055,.04,"999792")
