"""The Louis Philippe. Local +Y faces 23rd Street."""
from art import brick, metal, glass, room_window, rectangle

PLACE = dict(name="The Louis Philippe", group="building",
             at=[-73.99930571, 40.74533665], angle=-28.31,
             replace=[[0, 0, 2, 2]],
             frame=320, view=[0, 10, 9.4, 19.7, 39, -125])

W, F = 16.775, 15.016
iron = metal("393637")
buff = brick("c19970")
terra = brick("bb7651")
back = brick("9b634d")
felt = "54545b"
stone = "d4bfa3"


def build(m):
    # Street block above a continuous cellar and low rear service deck.
    m.prism(rectangle(0, 0, 2*W, 2*F), 0, 7.2, back, cap="706867")
    # Recessed shop glazing is built forward of the structural wall.
    rear = [(-W, -4.55), (W, -4.87), (W, F), (-W, F)]
    m.prism(rear, 7.2, 18.25, back, cap=felt)
    for left, right, y, z in [(-3.48, 2.95, -12.09, 10.1), (10.18, W, -12.25, 10)]:
        m.prism([(left,y), (right,y), (right,-4.5), (left,-4.5)],
                7.2, z, back, cap="837977")
        for i in range(3):
            x = left+1.23+i*2.03
            m.wall((left,y),(right,y)).panel(x-left,7.87,1.18,1.55,room_window("54606a",x,y,8))
    street(m)
    alley = m.wall(*rear[:2])
    for row in range(3):
        for j in range(14):
            s = 1.25+j*2.39
            z = 8.95+row*3.2
            x,y = alley.xy(s)
            if row == 0 and (-3.95 < x < 3.6 or x > 9.5):
                continue
            alley.panel(s,z,1.27,1.91,iron)
            alley.panel(s,z+.08,1.11,1.72,room_window("63737b",x,y,z),.074)
            if m.detail:
                alley.panel(s,z+.91,1.18,.09,iron,.11)
                alley.box(s,z-.09,1.42,.21,.12,"aa917e",.065)
    rooftop(m)


def street(m):
    wall = m.wall((W,F),(-W,F))

    def panel(x,z,w,h,c,d):
        assert w > 0 and h > 0
        wall.panel(W-x,z,w,h,c,d)

    def block(x,z,w,h,c,depth=.18,out=.06):
        assert min(w,h,depth) > 0
        m.box(x,F+out,z,w,depth,h,c)

    # Warm brick central risalit, paler flanking sections.
    block(0,5.04,10,13.62,terra,.22,.03)
    for sign in (-1,1):
        x = sign*(W+5)/2
        block(x,5.04,W-5,13.62,buff,.12,-.01)
        for dx,w in ((6.88,3.76),(14.9,3.75)):
            block(sign*dx,18.66,w,.44,buff,.37,-.135)
        grille(m,sign*10.89,4.26)
    for x,w in [(-4.4,1.2),(-1.52,1.65),(1.52,1.65),(4.4,1.2)]:
        block(x,18.66,w,.44,terra,.42,-.07)
    for x in (-3.06,0,3.06):
        grille(m,x,1.49)

    for row in range(4):
        sill = 5.12+3.23*row
        panel(0,sill+1.88,10,.23,"d69569",.17)
        for j in range(-5,6):
            x = j*3.045
            center = abs(j)<2
            d = .19 if center else .105
            if abs(j) in (3,4) or j == 0:
                panel(x,sill+2.13,1.37,1.03,"ae7553" if center else "b48c66",d-.02)
                if m.detail:
                    for t in (-.44,0,.44):
                        panel(x+t,sill+2.2,.095,.91,"d49b71",d+.02)
            if not center:
                panel(x,sill+1.88,1.95,.24,"dfb991",.09)
            panel(x,sill,1.53,1.9,iron,d)
            pane = room_window(("536776","647988","486071")[(row+j*j)%3],x,F,sill)
            panel(x,sill+.095,1.34,1.71,pane,d+.04)
            panel(x,sill+.07,.095,1.76,iron,d+.08)
            if m.detail:
                panel(x,sill+.93,1.4,.085,iron,d+.09)
                block(x,sill-.055,1.63,.105,stone,.36,.12)
                if (j*7+row*3)%11 in (1,3,4,8):
                    u = x+(.36 if j%2 else -.36)
                    block(u,sill+.06,.61,.44,"b4b0a4",.43,.36)
                    panel(u,sill+.12,.51,.28,"5b6061",.61)
                    for k in range(3):
                        panel(u,sill+.15+k*.09,.46,.036,"969991",.65)
        if m.detail:
            for sign in (-1,1):
                for k in range(4):
                    for x,w in [(7.77,.86),(10.66,1.45),(13.53,.78)]:
                        block(sign*x,sill+.18+k*.42,w,.09,"a17b5a",.16,.044)

    # Differently framed retail bays under a continuous coping.
    block(0,4.9,33.51,.14,stone,.52,.2)
    for a,b,n,paint,trim in [
        (-W,-8.35,6,"414949","837768"),(-8.35,-1.85,5,"452e30","603d32"),
        (1.85,6.5,3,"762b40","977567"),(6.5,12.25,4,"a88a49","474448"),
        (12.25,W,3,"913e38","686660")]:
        width=b-a
        mid=(a+b)/2
        block(mid,0,width,4.9,trim,.23,.09)
        panel(mid,3.57,width-.24,1.14,paint,.253)
        for i in range(n):
            x=a+(i+.5)*width/n
            door = i == (n-1 if a<0 else 0)
            z=.13 if door else .54
            w=width/n-.14
            panel(x,z,w,3.43-z,room_window("445760",x,F,1),.25)
            if m.detail:
                panel(x,2.49,w,.115,trim,.3)
                if door:
                    block(x+.26,1,.055,.53,stone,.145,.302)
                else:
                    panel(x,.59,w,.085,"aa947a",.296)
        if a in (1.85,12.25,-8.35):
            aw = width-.22 if a>0 else 2.55
            cx = mid if a>0 else -3.32
            cloth = paint if a>0 else "232b39"
            block(cx,3.22,aw,.24,cloth,1.22,.78)
            m.quad((cx+aw/2,F+.18,3.89),(cx-aw/2,F+.18,3.89),
                   (cx-aw/2,F+1.39,3.46),(cx+aw/2,F+1.39,3.46),cloth)
    for sign in (-1,1):
        block(sign*1.36,0,.98,4.12,brick("cc7651"),.59,.24)
        if m.detail:
            block(sign*1.36,2.44,.34,.19,iron,.26,.57)
            block(sign*1.36,0,.68,.65,"584745",.64,.83)
            m.column(sign*1.36,F+.83,.65,.25,.99,"496040",8,upper=.19)
    block(0,4.12,3.7,.78,brick("cc7651"),.59,.24)
    block(0,0,1.74,.13,"a8a098",.69,.32)
    block(0,.13,1.74,3.99,glass("394e59"),.16,.065)
    for x in (-.81,0,.81):
        block(x,.13,.069,2.17,stone,.11,.186)
    block(0,2.3,1.74,.14,stone,.15,.19)
    if m.detail:
        for sign in (-1,1):
            for k in range(3):
                x = sign*(.31+.22*k)
                m.beam((sign*.09,F+.194,2.44),(x,F+.194,3.45),.029,stone,4)
                m.beam((x,F+.194,3.45),(0 if not k else x*1.1,F+.194,4.1),.029,stone,4)


def grille(m,x,w):
    m.box(x,F-.1,19.01,w,.073,.08,iron)
    count = 7 if w>2 else 3
    for i in range(count+1):
        m.box(x+w*(i/count-.5),F-.1,18.66,.05,.06,.35,iron)


def rooftop(m):
    for sign in (-1,1):
        m.box(sign*(W-.1),5.27,18.25,.2,19.15,.38,"94867b")
    m.box(0,-4.43,18.25,33.1,.2,.28,"9d897a")
    # Long stair head and adjoining smaller equipment housing.
    for x,y,w,d,h in [(-2.3,2.11,2.75,7.61,21.6),(1.58,2.0,2.98,2.86,20.15)]:
        m.box(x,y,18.25,w,d,h-18.25,back,top=False)
        m.box(x,y,h-.15,w+.18,d+.18,.15,"b6afa3",top=felt)
        if m.detail:
            m.wall((x+w/2,y+d/2),(x-w/2,y+d/2)).panel(w/2,18.37,1.1,1.45,"453e38")
    for x in (-12.3,-5.85,.6,7.05,13.5):
        m.box(x,12.6,18.25,.78,.56,.22,"ada99f",top=glass("b1cad2"))
        for y in (8.45,3.23):
            if y<5 and abs(x)<5:
                continue
            m.box(x,y,18.25,2.26,.82,.41,"76777b",top="424650")
            for dx in (-.84,0,.84):
                m.column(x+dx,y,18.66,.21,.63,"92897e",6,cap="363640")
                if m.detail:
                    m.column(x+dx,y,19.21,.256,.09,"aba293",8,cap="37353a")
            if m.detail:
                for dx in (-1.54,1.54):
                    m.column(x+dx,y,18.25,.18,.32,"c2bfb8",6)
    for x in (-13,-8,6.2):
        m.box(x,-9.34,7.2,2.1,1.65,.81,"938f83",top="57595c")
