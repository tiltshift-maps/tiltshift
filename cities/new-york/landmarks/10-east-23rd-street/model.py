"""Le Brun's double cast-iron front. Local +Y looks across 23rd Street."""
from math import cos, pi, sin
from art import brick, glass, metal, room_window

X, Y = 7.537, 11.882
PLACE = dict(name="10–12 East 23rd Street", group="building",
             at=[-73.98849593, 40.74081124], angle=-28.932,
             replace=[[0, 0, 3, 3]],
             frame=390, view=[0, 8, 14.5, 19.96, 54, 172])

ivory, pearl, shade = "eee5d4", "d6d0c6", "a49c93"
iron = metal("292d34")
lead = metal("777879")


def build(m):
    # Lower decks and the dogleg around the equipment yard.
    m.box(0, 0, 0, 2*X, 2*Y, 23.2, brick("a29889"), top="afa99f", bottom=False)
    m.box(0, 6.655, 23.2, 2*X, 10.454, .1, "ccc6b9", bottom=False)
    m.prism([(-X,-7.11),(X,-7.11),(X,-1.16),(5.82,-1.16),
             (5.82,1.42),(-X,1.42)], 23.2, 26.2, brick("aa9988"), cap="cdc7ba")
    m.box(.02, -2.1, 26.2, 3.22, 3.14, 3.3, brick("928475"), top="ded6c5", bottom=False)
    for side in (-1, 1):
        m.box(side*7.43, 6.66, 23.3, .21, 10.44, .31, pearl)
        m.box(side*7.43, -9.49, 23.2, .21, 4.76, .32, shade)
    m.box(0,-11.77,23.2,15.07,.22,.32,shade)
    for x,y in ((-4.6,4.2),(4,-4.9),(-4.4,-4.9)):
        z = 23.3 if y > 0 else 26.2
        m.box(x,y,z,2.6,2.05,1.12,lead,top="e5dfd0")
        if m.detail:
            for dx in (-.62,.62):
                m.column(x+dx,y,z+1.12,.49,.09,iron)
                m.column(x+dx,y,z+1.21,.17,.05,lead)
    for x in (-2.3,2.55):
        m.column(x,-1.3,26.2,.43,1.85,lead)
        m.column(x,-1.3,28.05,.49,.14,iron)

    rear = m.wall((-X,-Y),(X,-Y))
    for j in range(5):
        z = 5.89+j*3.39
        for i in range(6):
            s = 1.45+2.43*i
            rear.panel(s,z,1.31,2.16,room_window("525f63",*rear.pt(s,z)))
            if m.detail:
                rear.box(s,z-.11,1.53,.2,.12,pearl)
                rear.panel(s,z+1.16,1.34,.09,shade,.078)
    front = m.wall((X,Y),(-X,Y))
    def trim(s,z,w,h,d,c):
        front.box(X+s,z,w,d,h,c,d/2)
    def face(s,z,w,h,c,d=.04):
        front.panel(X+s,z,w,h,c,d)

    face(0,0,15.07,4.6,"3c3938")
    face(0,4.6,15.07,18.6,pearl)
    # Three shopfronts flank a narrow, dark passage.
    for i,(s,w,n,c) in enumerate(((-4.13,6.32,5,"713349"),(2.46,2.96,3,"e2d6bd"),
                                   (5.74,3.44,3,"aa5436"))):
        for k in range(n):
            a = s + w*((k+.5)/n-.5)
            door = k == (n-1 if i==0 else 0)
            face(a,.12 if door else .5,w/n-.095,3.21 if door else 2.83,
                 room_window("344c54",*front.pt(X+a,.5)),.09)
            if m.detail:
                face(a,2.54,w/n,.09,"968574",.13)
                if door:
                    trim(a+.24,.88,.05,.19,.19,ivory)
        front.box(X+s,3.03,w,.94,.38,c,.49)
        m.prism([front.xy(X+s-w/2,.02),front.xy(X+s-w/2,1),
                 front.xy(X+s+w/2,1),front.xy(X+s+w/2,.02)],3.41,4.33,c,
                roof=[front.xy(X+s-w/2,.02),front.xy(X+s-w/2,.09),
                      front.xy(X+s+w/2,.09),front.xy(X+s+w/2,.02)])
    face(0,.06,1.62,3.24,glass("1f2325"),.11)
    trim(0,3.32,1.8,1.14,.29,iron)

    for s in (-7.27,0,7.27):
        trim(s,4.62,.47,18.75,.23,ivory)
        for z in (4.65,17.97,22.37):
            trim(s,z,.52,.6,.41,pearl)
            trim(s,z+.6,.55,.13,.46,ivory)
    for z in (5.32,8.86,12.4,15.94):
        trim(0,z-.18,15,.17,.34,ivory)
        trim(0,z-.32,15,.14,.24,shade)
        for side in (-1,1):
            for i in range(4):
                s = side*(1.14+i*1.69)
                pane = room_window(("526670","667985","465965")[i%3],*front.pt(X+s,z))
                face(s,z,1.57,2.77,"807d77",.085)
                face(s,z+.08,1.42,2.59,pane,.12)
                face(s,z+1.48,1.48,.084,ivory,.16)
                if m.detail:
                    trim(s,z+2.74,1.63,.11,.21,ivory)
                    if i<3:
                        trim(s+side*.845,z,.14,2.75,.2,ivory)
                    if (i,side,z) in ((3,1,15.94),(2,-1,15.94),(3,-1,5.32),(1,1,8.86)):
                        trim(s,z,.75,.51,.57,lead)
                        face(s,z+.08,.57,.33,iron,.61)
    trim(0,18.76,15,.15,.33,ivory)
    trim(0,19.57,15,.12,.35,ivory)
    for side in (-1,1):
        for i in range(6):
            s = side*(.86+i*1.126)
            pane = room_window("4d606e",*front.pt(X+s,19.72))
            front.arch(X+s,19.69,1.085,2.22,shade,.08,8)
            front.arch(X+s,19.74,.91,2.04,pane,.12,8)
            face(s,20.55,.94,.08,ivory,.16)
            if m.detail:
                for j in range(8):
                    def rim(t,r):
                        return front.pt(X+s+r*cos(t*pi/8),21.325+r*sin(t*pi/8),.19)
                    m.quad(rim(j,.48),rim(j,.55),rim(j+1,.55),rim(j+1,.48),ivory)
                for h in (4.87,19.38):
                    def swag(t):
                        return front.pt(X+s+.5*t,h+.24*(t*t-1),.16)
                    for a,b in ((-1,-.5),(-.5,0),(0,.5),(.5,1)):
                        m.beam(swag(a),swag(b),.057,ivory,4)
    for z,h,d,c in ((22,.13,.33,ivory),(22.14,.5,.22,shade),
                    (22.64,.19,.59,pearl),(22.83,.22,.72,ivory),(23.05,.25,.39,pearl)):
        trim(0,z,15.06,h,d,c)
    for j in range(18):
        trim((j-8.5)*.807,22.21,.31,.43,.52,ivory)
    if m.detail:
        for j in range(56):
            trim((j-27.5)*.26,21.87,.14,.12,.27,ivory)
    escape(m,front)


def escape(m,f):
    def p(s,z,out=1.12):
        return f.pt(X+s,z,out)
    def rail(a,b,r=.036):
        m.beam(a,b,r,iron,4)
    for j in range(5):
        z = 5.22+j*3.54 + (.22 if j==4 else 0)
        w = 3.05 if j==4 else 4.42
        f.box(X,z,w,1.24,.115,iron,.78)
        f.box(X,z+.94,w,.08,.075,iron,1.36)
        n = 18 if m.detail else 4
        for k in range(n+1):
            f.box(X+w*(k/n-.5),z+.11,.045,.05,.83,iron,1.36)
        for s in (-w/2,w/2):
            rail(p(s,z+.97,.21),p(s,z+.97,1.36))
            if m.detail:
                rail(p(s,z-.63,.19),p(s,z,1.28))
        if j<4:
            h = 3.76 if j==3 else 3.54
            for d in (.57,1.23):
                rail(p(-.62,z,d),p(.64,z+h,d),.061)
                if m.detail:
                    rail(p(-.62,z+.81,d),p(.64,z+h+.81,d))
            if m.detail:
                for k in range(1,14):
                    f.box(X-.62+1.26*k/14,z+h*k/14,.25,.68,.055,iron,.9)
    for s in (-1.65,-1.1):
        f.box(X+s,3.39,.055,.055,2.8,iron,1.47)
    for j in range(9):
        f.box(X-1.375,3.4+.31*j,.55,.05,.045,iron,1.47)
