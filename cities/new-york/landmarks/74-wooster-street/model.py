from art import brick, metal, room_window, glass, water

PLACE = dict(name="74 Wooster Street", group="building",
             at=[-74.00137065, 40.72351363], angle=-32.758573,
             replace=[[0, 0, 2, 2]], view=[-11, -.1, 10, 20.55, 41, 112],
             frame=360)

# X runs from Wooster towards Greene. Keep the splayed light well.
F, R, S, N = -14.626, 14.711, -3.835, 3.617
ring = [(F,S), (-3.194,S), (-2.295,-2.978), (5.054,-2.978),
        (5.706,S), (R,S), (R,N), (F,N)]
iron = metal("29292e")
edge = metal("45434a")
stone = "e0cbab"


def build(m):
    m.prism(ring, 0, 18, brick("995f4e"), cap="c9b39b")
    front = m.wall((F,N), (F,S))
    rear = m.wall((R,S), (R,N))
    mid = front.length/2
    front.panel(mid, 4.5, front.length, 13.5, brick("c05d41"), .025)
    # Black shop frame, independent transoms and paired doors.
    front.box(mid, 0, 7.43, .14, 4.5, iron, .065)
    for i in range(4):
        s = mid+(i-1.5)*1.75
        front.panel(s, 2.85, 1.44, .48, glass("685951"), .17)
        paint = room_window("52616a", *front.pt(s,.49))
        front.panel(s, .49, 1.39, 2.16, paint, .175)
        if i != 1:
            front.box(s,.21,.115,.12,2.53,iron,.20)
        if m.detail:
            for dx in (-.735,.735):
                front.box(s+dx,.14,.066,.11,3.25,edge,.17)
            front.box(s,2.7,1.51,.13,.095,edge,.17)
            if i != 1:
                front.box(s+.145,1.02,.04,.09,.46,metal("ad8c60"),.215)
    for i in range(5):
        s = mid+(i-2)*1.75
        front.box(s,0,.21,.33,3.53,iron,.17)
        if m.detail:
            front.box(s,.04,.34,.39,.32,edge,.20)
            front.box(s,3.26,.32,.41,.19,edge,.21)
            front.panel(s, .5, .1, 2.6, edge, .355)
    front.box(mid,3.41,7.41,.39,.13,edge,.2)
    front.box(mid,4.27,7.44,.49,.18,iron,.25)
    front.box(mid,4.45,7.44,.32,.12,stone,.16)
    front.box(6.38,3.14,1.75,.98,.13,iron,.55)

    for level in range(4):
        z = 4.66 + level*3.08
        for h in (z,z+2.05):
            front.panel(mid,h,7.44,.105,stone,.055)
        for i in range(4):
            s = mid + (i-1.5)*1.65
            front.panel(s,z,1.22,2.17,iron,.078)
            front.panel(s,z+.09,1.02,1.97,
                        room_window("718895",*front.pt(s,z+1.1)),.103)
            front.panel(s,z+1.035,1.07,.09,iron,.13)
            front.box(s,z+2.16,1.35,.21,.23,stone,.101)
            front.box(s,z-.07,1.33,.29,.11,stone,.135)
            if m.detail:
                front.panel(s,z+.09,.035,1.97,iron,.15)
                for dx in (-.565,.565):
                    front.box(s+dx,z+.05,.084,.15,2.1,iron,.098)
                front.panel(s,z+2.06,1.18,.075,edge,.134)
        for i in range(3):
            s = mid+(i-1)*2.17
            rear.panel(s,z,1.67,2.24,iron)
            rear.panel(s,z+.09,1.47,2.04,room_window("657986",*rear.pt(s,z)),.065)
            if m.detail:
                rear.panel(s,z+.09,.075,2.04,iron,.095)
                rear.box(s,z-.1,1.79,.23,.14,"b99a81",.1)
                rear.panel(s,z+1.42,1.54,.08,iron,.1)
        escape(m,front,z,level)
    # Frieze with circular bosses, paired end brackets and stepped crown.
    front.box(mid,16.46,7.41,.32,1.64,iron,.155)
    for z,d,h in [(16.44,.39,.12),(17.03,.48,.1),(17.88,.81,.18),(18.06,.9,.15)]:
        front.box(mid,z,7.45,d,h,edge,d/2)
    for i in range(9):
        s = mid+(i-4)*.87
        front.box(s,17.18,.22,.63,.73,iron,.344)
        if m.detail:
            front.box(s,17.69,.31,.65,.16,edge,.395)
            m.beam(front.pt(s,16.8,.29),front.pt(s,16.8,.41),.115,edge,10)
    terrace(m)


def escape(m,w,z,level):
    # The lowest landing extends across the southern entrance.
    left, right = 1.94, 7.24 if level == 0 else 5.51
    center = (left+right)/2
    width = right-left
    w.box(center,z-.12,width,1.09,.1,iron,.545)
    def rod(a,b,r=.028):
        m.beam(w.pt(*a),w.pt(*b),r,iron,4)
    w.box(center,z+.78,width,.064,.064,iron,1.055)
    count = 6 if not level else 4
    for i in range(count+1):
        s = left+width*i/count
        w.box(s,z-.04,.055,.06,.85,iron,1.047)
        if m.detail and i<count:
            for h,k in ((0,.77),(.77,0)):
                rod((s,z+h,1.04),(s+width/count,z+k,1.04),.021)
    for s in (left,right):
        w.box(s,z+.78,.065,1.05,.064,iron,.525)
        if m.detail:
            rod((s,z-.56,0),(s,z-.11,.94),.037)
    if level < 3:
        for d in (.25,.85):
            rod((3.04,z-.02,d),(4.83,z+3.06,d),.075)
            if m.detail:
                rod((3.04,z+.78,d),(4.83,z+3.86,d))
                for s,h in ((3.04,z),(4.83,z+3.08)):
                    rod((s,h,d),(s,h+.8,d))
        if m.detail:
            for j in range(12):
                w.box(3.1+j*.149,z+.07+j*.257,.19,.67,.047,iron,.55)
    elif m.detail:
        for s in (4.32,4.77):
            w.box(s,z,.055,.06,4.58,iron,.97)
        for i in range(14):
            w.box(4.545,z+.22+i*.32,.45,.06,.043,iron,.97)
    if not level:
        for d in (.22,.88):
            rod((1,z-1.03,d),(5.36,z-1.24,d),.055)
            rod((5.36,z-1.24,d),(6.42,z-.11,d),.067)
        if m.detail:
            for i in range(16):
                w.box(1.06+i*.278,z-1.035-i*.013,.06,.7,.055,iron,.55)


def terrace(m):
    for a,b in zip(ring,ring[1:]+ring[:1]):
        w = m.wall(a,b)
        w.box(w.length/2,18,w.length,.15,.52,"927365",-.08)
        if m.detail:
            w.box(w.length/2,18.52,w.length,.177,.065,"ddd2bf",-.09)
    # Low guard above the two outer terrace parapets.
    for x, sign in ((F,1),(R,-1)):
        for i in range(6):
            m.box(x+sign*.09, -.109+(i-2.5)*1.42, 18.49, .06, .06, .6, iron)
        m.box(x+sign*.09,-.109,19.06,.076,7.2,.065,iron)
        for y in (N-.09,S+.09):
            m.box(x+sign*3.2,y,19.06,6.4,.069,.065,iron)
            for i in range(5):
                m.box(x+sign*(.12+i*1.54),y,18.49,.063,.063,.6,iron)
    # Recessed sixth floor, terrace glazing and pool deck.
    m.box(.45,.25,18,15.5,5.94,3.22,"787675")
    m.box(.45,.25,21.22,15.74,6.13,.16,"cdc5b5")
    for w in (m.wall((-7.3,3.22),(-7.3,-2.72)),m.wall((8.2,-2.72),(8.2,3.22))):
        for i in range(4):
            s = .825+i*1.43
            w.panel(s,18.13,1.33,2.85,room_window("597582",*w.pt(s,18.13)))
    m.box(5.56,.25,21.38,4.48,5.27,.38,"f2e6d0")
    m.box(5.56,.25,21.76,4.02,4.8,.04,water("378779"))
    m.box(-1.68,-.94,21.38,6.38,2.89,1.23,"898780")
    m.box(-1.68,-.94,22.61,6.58,3.09,.13,"b3afa6")
    for x in (-5.93,-4.18,-2.43):
        m.box(x,1.84,21.38,1.43,1.2,.55,metal("929899"))
        if m.detail:
            m.column(x,1.84,21.93,.46,.06,iron,10)
    m.box(11.37,-.11,18,5.8,6.61,.12,"71835b")
    for y in (-3.14,2.91):
        m.box(11.4,y,18.12,5.64,.52,.54,"40593b")
    if m.detail:
        for x,y in [(-13,2.65),(-12,-2.8),(-8.5,-2.8),(-8.5,2.64)]:
            m.column(x,y,18,.51,.56,"987458",8)
            m.column(x,y,18.56,.64,.74,"577249",8,.39)
        for i in range(4):
            m.box(-11.68+i*.87,.8,18,.69,1.89,.33,"ede2c9")
        m.box(11.41,0,18.12,1.1,3.4,.72,"d6c6ab")
