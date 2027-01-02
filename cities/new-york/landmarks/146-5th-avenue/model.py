"""146 Fifth Avenue. Local X points out toward Fifth."""
from art import brick, glass, metal, room_window

F = 15.2645
S, N = -4.17944, 4.17814
PLACE = dict(name="146 Fifth Avenue", group="building",
             at=[-73.99152043, 40.73946451], angle=-29.26913,
             replace=[[0, 0, 2, 2]],
             view=[12, 0, 14, 20.42, 49, -38], frame=320)

iron = metal("272832")
sash = "423938"
stone = "dec9b3"
tar = "737478"
face = brick("ceb09a")
back = brick("957261")


def build(m):
    # Roof steps, from low rear extension through the apartment floors.
    for start, base, height in [(-F,0,9.6),(-6.62,9.6,21.6),(1.97,21.6,24.79)]:
        ring = [(start,S),(F,S),(F,N),(start,N)]
        for i,a in enumerate(ring):
            b = ring[(i+1)%4]
            m.quad((*a,base),(*b,base),(*b,height),(*a,height),face if i==1 else back)
        m.cap(ring,height,tar)
    m.box(4.4,1.45,24.79,2.2,5.456,2.58,brick("ad9280"),bottom=False)
    m.box(4.4,1.45,27.37,2.32,5.45,.13,"c3c2b9",bottom=False)
    m.box(F-.105,0,24.79,.27,8.35,.23,face,bottom=False)
    m.box(F-.11,0,25.02,.38,8.35,.08,stone,bottom=False)
    for a,b,h in [(-F,-6.62,9.6),(-6.62,1.97,21.6),(1.97,F-.24,24.79)]:
        for y in (S+.103,N-.103):
            m.box((a+b)/2,y,h,b-a,.206,.22,"ab9180",bottom=False)
    # Small service fixtures on the shaded deck.
    for x,y,z in [(7.4,2.4,24.79),(8.8,2.4,24.79),(-4,1,21.6)]:
        m.box(x,y,z,1.12,1.34,.68,"b2b4b1",bottom=False)
        if m.detail:
            m.column(x,y,z+.68,.43,.08,iron,10)
            m.column(x,y,z+.76,.15,.06,"949790",8)
            for i in range(4):
                m.box(x,y-.68,z+.13+i*.12,.89,.04,.052,"555960")
    m.box(5.51,.18,24.79,.08,1.01,2.1,iron)
    for i in range(3):
        m.column(11+i*.61,3.44,24.79,.16,.88,metal("979b9c"),8)
    # Rear step faces above the two-storey tail.
    for x,rows in [(-6.62,[10.66,13.8,16.94,19.74]),(1.97,[22.39])]:
        for z in rows:
            for y in (-2.83,-1.1,1.1,2.83):
                m.box(x-.028,y,z,.078,1.02,1.57,room_window("53636c",x,y,z))
                if m.detail:
                    m.box(x-.06,y,z-.12,.18,1.17,.12,stone)
                    m.box(x-.07,y,z+.77,.05,1.03,.07,sash)

    def front(y,z,w,h,color,depth=.09,out=0):
        m.box(F+out+depth/2,y,z,depth,w,h,color)

    # Service door, shop and separate glazed apartment entry.
    for y,w in [(-3.12,1.29),(-.37,3.3),(2.68,1.83)]:
        front(y,0,w,2.75,sash,.12)
        if y>-3:
            front(y,.16,w-.19,2.47,glass("425762"),.04,.12)
            front(y-.33,.16,.085,2.47,iron,.08,.16)
            front(y,2.21,w-.19,.085,iron,.08,.16)
            if m.detail:
                front(y-.46,.92,.054,.56,stone,.075,.16)
    front(.18,0,2.04,.72,"895443",.12,.16)
    front(-1.28,2.78,5.15,1.01,iron,.25)
    front(1.56,3.05,.095,.83,iron,1.06)
    if m.detail:
        for y in (-3.3,-2.1,-.9,.3):
            front(y,4.09,.061,.07,iron,.53)
            m.column(F+.49,y,3.94,.139,.16,metal("335454"),8,upper=.054)
        for y,c in [(-.36,"454f42"),(.38,"963d31")]:
            front(y,.17,.38,.34,c,.067,.28)

    for level in range(6):
        z = 4.81 + level*3.29
        for side in (-1,1):
            y = side*1.99
            pane = room_window(("637783","526673","788790")[(level+side)%3],F,y,z+1.01)
            front(y,z,3.2,2.03,sash,.1)
            front(y,z+.095,3.01,1.84,pane,.043,.1)
            front(y,z-.105,3.35,.105,stone,.19)
            for d in (-1,1):
                front(y+.641*d,z+.095,.077,1.84,iron,.059,.143)
                front(y+1.09*d,z+.96,.83,.068,iron,.047,.143)
            if level == 0 or (level,side) in [(1,1),(2,-1),(4,-1),(5,1)]:
                pos = y+side*1.07
                front(pos,z+.11,.76,.51,"d2d1c9",.42,.143)
                if m.detail:
                    front(pos,z+.18,.61,.35,"646b70",.04,.563)
                    for j in range(3):
                        front(pos,z+.23+.1*j,.61,.029,"aaaead",.04,.603)
        if m.detail:
            # Scattered darker and lighter headers in the variegated face brick.
            for j in range(23):
                k = (j*11+level*7)%23
                front((k-11)*.35,z+2.14+((k*17+level*3)%6)*.142,
                      .285,.105,("a48273","e2cebb","b79984")[j%3],.041)
        landing(m,z,level)


def landing(m,z,level):
    # Narrow iron balconies and return stairs.
    x = F+1.12
    m.box(F+.56,0,z-.16,1.16,3.73,.16,iron)
    m.box(x,0,z+.98,.084,3.77,.075,iron)
    count = 16 if m.detail else 6
    for i in range(count+1):
        y = -1.83+3.66*i/count
        m.box(x,y,z,.053,.052 if m.detail else .074,.98,iron)
    for side in (-1,1):
        y = side*1.826
        m.box(F+.54,y,z+.98,1.079,.072,.075,iron)
        m.box(F+.52,y,z,.052,.05,.98,iron)
        if m.detail:
            m.beam((F,y,z-.67),(x,y,z-.09),.058,iron,4)
    if level<5:
        for dx in (.28,.88):
            m.beam((F+dx,1.43,z),(F+dx,-1.43,z+3.21),.069,iron,4)
        if m.detail:
            for j in range(1,12):
                m.box(F+.58,1.43-2.86*j/12,z+3.21*j/12-.04,.63,.22,.08,iron)
    if level==0:
        for y in (-1.83,-1.4):
            m.box(x+.03,y,3.38,.06,.056,1.34,iron)
        for i in range(4):
            m.box(x+.03,-1.615,3.4+i*.31,.05,.43,.052,iron)
