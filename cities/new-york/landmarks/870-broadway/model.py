"""The paired fronts of lot 54, joined below the light court."""
from art import brick, glass, metal, room_window, window

PLACE = dict(name="870 Broadway & 30 East 18th Street", group="building",
             at=[-73.98986798, 40.7375202], angle=0, detail=52,
             view=[-4, 1, 8, 19.94, 43, 72], replace=[[0, 0, 3, 3]])

# West to east along each party line. The last corner meets 860's wall.
A, B = (-15.595, 6.216), (-16.815, -1.247)
C, D = (-2.71, -3.552), (-1.46, 3.906)
E, F = (5.10, -4.828), (9.152, 2.171)
G, H, I = (13.668, -6.229), (17.22, .17), (10.348, 4.034)
iron, edge, black = metal("383236"), metal("685954"), "231f25"
red, stone = brick("a94e41"), "e1c5a4"


def crown(m, w, z, paint):
    mid = w.length / 2
    for dz, depth, h in [(0,.19,.07),(.07,.13,.41),(.48,.29,.09),
                         (.57,.54,.12),(.69,.47,.09),(.78,.61,.09)]:
        w.box(mid,z+dz,w.length,depth,h,paint,depth/2-.025)
    for i in range(5):
        w.box(.19+i*(w.length-.38)/4,z+.06,.115,.21,.47,paint,.105)
    if m.detail:
        for i in range(17):
            s = (i+.5)*w.length/17
            w.box(s,z+.38,.13,.32,.19,paint,.245)
            w.box(s,z+.52,.17,.36,.06,edge,.25)
        for i in range(54):
            w.box((i+.5)*w.length/54,z+.095,.063,.07,.085,edge,.14)


def broadway(m, w):
    c = w.length/2
    crown(m,w,14.27,iron)
    # Progressively shallower show windows, the uppermost without transoms.
    for level,(z,h) in enumerate([(4.29,3.20),(8.23,2.62),(11.61,1.91)]):
        w.panel(c,z,6.64,h,black)
        for i in range(5):
            s = c+(i-2)*1.277
            tint = ("547080","70909b","46616e","617986")[(i+level*2)%4]
            pane = (window if (level,i) in ((0,3),(1,0),(2,2)) else glass)(tint)
            w.panel(s,z+.11,1.14,h-.23,pane,.065)
        for i in range(6):
            s = c+(i-2.5)*1.277
            w.box(s,z,.14,.16,h,iron,.092)
            if m.detail:
                w.box(s,z+.08,.058,.05,h-.16,edge,.185)
                for y in (z+.11,z+h-.25):
                    w.box(s,y,.193,.21,.12,iron,.11)
        if level != 2:
            w.box(c,z+h-.68,6.47,.145,.105,iron,.10)
        for y in (z-.055,z+h-.08):
            w.box(c,y,6.65,.21,.15,iron,.10)
            if m.detail:
                w.box(c,y+.145,6.74,.26,.047,edge,.13)
    if m.detail:
        w.box(c-2.55,10.21,.94,.61,.52,"d4cdc2",.34)
        for j in range(5):
            w.panel(c-2.55,10.29+j*.073,.78,.04,iron,.664)
    # Black shop surround, three display lights, paired doors and side entry.
    w.panel(c,0,w.length,4.16,black)
    w.box(c,3.39,w.length,.29,.70,iron,.15)
    for y in (3.36,4.07):
        w.box(c,y,w.length,.37,.085,black,.19)
    for i,(s,width) in enumerate(((.91,1.11),(2.18,1.11),(3.45,1.11),
                                  (4.69,.89),(5.73,.89),(6.89,.94))):
        base = .87 if i<3 else .16
        w.panel(s,base,width,2.46-base,(window if i in (1,4) else glass)("526975"),.08)
        w.panel(s,2.61,width,.62,glass("778c91"),.08)
        if i>=3:
            w.box(s,.03,width,.17,.12,edge,.10)
            if m.detail:
                w.box(s+(.35 if i==3 else -.35),.85,.04,.08,.86,"c89861",.19)
    for s in (.18,4.105,6.30,w.length-.12):
        w.box(s,0,.19,.28,3.37,iron,.15)
        if m.detail:
            for y in (.06,2.45,3.17):
                w.box(s,y,.23,.35,.13,edge,.18)
    w.box(2.17,.74,3.72,.28,.11,iron,.14)
    w.box(c,2.47,w.length,.22,.13,iron,.12)


def eighteenth(m, w):
    c = w.length/2
    crown(m,w,14.22,iron)
    for floor,(z,h) in enumerate(((4.88,2.71),(8.48,2.20),(11.72,1.74))):
        for i,s in enumerate((1.67,3.94,6.21)):
            w.panel(s,z,1.38,h,iron)
            w.panel(s,z+.1,1.18,h-.2,room_window("63808b",*w.pt(s,z)),.071)
            w.panel(s,z+h/2,1.26,.083,iron,.10)
            w.panel(s,z,.055,h,iron,.11)
            w.box(s,z-.13,1.58,.27,.14,stone,.119)
            y = z+h
            w.box(s,y,1.55,.19,.22,stone,.085)
            w.box(s,y+.21,1.7,.32,.09,stone,.15)
            if m.detail:
                for j in range(7):
                    w.box(s+(j-3)*.22,y+.29,.22,.28,.05+.09*(1-abs(j-3)/3),stone,.13)
                for dx in (-.59,.59):
                    w.box(s+dx,y+.065,.095,.04,.095,edge,.2)
        # Escape platforms and alternating flights.
        w.box(2.88,z-.22,4.26,.91,.11,iron,.47)
        for height in (.08,.84):
            w.box(2.88,z+height,4.26,.06,.055,iron,.90)
        for j in range(17 if m.detail else 5):
            w.box(.8+j*4.16/(16 if m.detail else 4),z-.12,.037,.045,1,iron,.90)
        if floor:
            low = (4.88,8.48)[floor-1]
            x,dx = (1,3.7) if floor==1 else (4.7,-3.7)
            for out in (.33,.77):
                m.beam(w.pt(x,low-.1,out),w.pt(x+dx,z-.1,out),.075,iron,4)
            if m.detail:
                for j in range(16):
                    w.box(x+dx*j/16,low-.09+(z-low)*j/16,.24,.5,.055,iron,.55)
    for s in (2.43,2.92):
        w.box(s,3.74,.045,.06,1.02,iron,.93)
    for j in range(4):
        w.box(2.675,3.78+j*.25,.5,.06,.036,iron,.93)
    w.box(3.38,0,6.32,.15,3.82,black,.075)
    for s in (.25,6.51):
        w.box(s,0,.21,.33,3.98,red,.165)
        if m.detail:
            for dx in (-.05,.05):
                w.box(s+dx,.6,.028,.05,2.84,"cd7459",.34)
    for j in range(3):
        w.box(1.41,j*.165,2.22,1.02-.29*j,.165,iron,(1.02-.29*j)/2)
    w.panel(.92,.5,.89,1.99,iron,.18)
    w.panel(1.98,.5,.91,1.99,"965536",.18)
    for i in range(2):
        w.panel(3.51+1.89*i,.86,1.78,2.06,(window if i else glass)("516977"),.18)
    w.box(3.4,3.75,6.55,.5,.24,red,.23)
    w.box(3.4,3.96,6.69,.66,.095,"bb5644",.33)
    cloth = "273252"
    w.model.quad(w.pt(1.18,2.64,1.13),w.pt(6.4,2.64,1.13),
                 w.pt(6.4,3.72,.19),w.pt(1.18,3.72,.19),cloth)
    w.box(3.79,2.54,5.22,.07,.12,cloth,1.1)


def build(m):
    west = [A,B,C,D]
    east = [F,E,G,H,I]
    for ring,z,tint in ((west,15.1,brick("b16252")),(east,15,red),
                        ([D,C,E,F],6.2,brick("886050"))):
        m.prism(ring,0,z,tint,cap="bdb6ab" if z>10 else "837d78")
        for wall in m.walls(ring):
            wall.box(wall.length/2,z,wall.length,.16,.21,"968279",-.085)
    broadway(m,m.wall(A,B))
    eighteenth(m,m.wall(H,I))
    for wall in (m.wall(C,D),m.wall(F,E)):
        for z in (8.3,11.75):
            for s in (1.45,3.69,5.87):
                wall.panel(s,z,1.14,1.78,iron)
                wall.panel(s,z+.1,.97,1.58,room_window("536775",*wall.pt(s,z)),.07)
                wall.box(s,z-.1,1.25,.21,.11,stone,.10)
    # Low service runs on the Broadway roof, glazed monitor on the other wing.
    r = m.wall(B,C)
    for s,d,w,h in ((5,4.6,2.8,.8),(8,4.5,1.56,1.18),(11,5,1.28,.67),(6,2,1.2,.42)):
        r.box(s,15.1,w,1.38,h,"878787",-d)
        r.box(s,15.1+h,w+.12,1.48,.11,"d5d2c7",-d)
        if m.detail:
            m.column(*r.xy(s,-d),15.22+h,.43,.065,iron,10)
    r.box(8.5,15.12,8,.42,.38,"afa89e",-5.81)
    r.box(5,15.12,.46,3.44,.33,"ada69b",-3.5)
    front = m.wall(H,I)
    t = m.wall(front.xy(-.17,-8.65),front.xy(-.17,-.65))
    t.box(4,15,5.34,2.44,.22,iron,-5.61)
    for i in range(8):
        s = 1.42+i*.65
        for d in (-1,1):
            a,b = sorted((-5.61,-5.61+1.13*d))
            za,zb = (15.23,15.87) if d<0 else (15.87,15.23)
            m.quad(t.pt(s,za,a),t.pt(s,zb,b),t.pt(s+.63,zb,b),t.pt(s+.63,za,a),glass("779799"))
            m.beam(t.pt(s,za,a),t.pt(s,zb,b),.043,"d4d1c2",4)
    t.box(4,15.86,5.32,.11,.08,"d7d2c7",-5.61)
