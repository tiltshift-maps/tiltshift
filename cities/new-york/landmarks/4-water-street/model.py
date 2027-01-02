"""4 Water Street. The street block folds back into two terrace levels."""
from art import brick, glass, metal, room_window

PLACE = dict(name="Fulton Ferry Landing Condominium", group="building",
             at=[-73.99371341, 40.70316156], angle=0,
             view=[-2, 2, 10, 19.65, 55, 148], frame=320, detail=52,
             replace=[[0, 0, 2, 2]])

# Keep the perimeter on the NYC plan. Interior terrace corners are
# registered survey vertices shared between adjoining roof patches.
A = (-20.783, 2.960)
B = (9.902, -19.781)
C = (17.379, -9.681)
D = (9.024, 10.019)
E = (5.377, 13.956)
F = (-12.049, 14.758)


def along(a, b, t):
    return tuple(x+(y-x)*t for x, y in zip(a, b))


G, H = along(A,B,.192), along(A,B,.337)
I = along(C,D,.143)
J, K = along(C,D,.835), along(C,D,.77)
L = along(D,E,.31)
P, Q, R = (-8.82,6.07), (-6.45,4.20), (-4.76,6.32)
S, T = (-9.57,.32), (-7.64,-1.24)
U, V, W = (-2.89,-5.05), (5.8,-12.05), (9.8,-15.30)
X, Y, Z = (-1.51,-3.37), (7.18,-10.37), (11.18,-13.62)
M, N = (-2.76,-2.37), (1.68,3.57)
O, AA, AB, AC, AD = (8.43,4.38),(8.86,3.38),(6.68,2.45),(9.86,-5.18),(10.93,-6.49)
AE = along(C,D,.38)
iron = metal("373539")
trim = metal("57545a")
stone = "d9c9ac"
red = brick("bd6047")
umber = brick("985346")
deck = "c8b7a6"


def build(m):
    # Each roof owns only its exposed area. Drop a wall down to the
    # neighboring roof on internal edges, all the way to grade elsewhere.
    terraces = [
        (3.9,[H,B,C,I,W,V,U,T],"937e6f",umber),
        (11.6,[A,G,P,Q,R,L,E,F],deck,red),
        (14.3,[G,H,T,S,Q,P],"aea097",umber),
        (15.1,[U,V,Y,X],"b6a998",umber),
        (17.5,[V,W,Z,Y],"bdb7ad",umber),
        (17.7,[S,T,U,X,M,N,J,D,L,R,Q],"cebfaf",red),
        (23.3,[M,X,Y,Z,I,AE,AD,AC,AB,AA,O,K,J,N],"a4a19f",umber),
        (23.4,[AD,AE,K,O,AA,AB,AC],"ded9c8",trim)]
    heights = {}
    for z, ring, _, _ in terraces:
        for a,b in zip(ring,ring[1:]+ring[:1]):
            heights[a,b] = z
    for z,ring,roof,wall in terraces:
        m.cap(ring,z,roof)
        for a,b in zip(ring,ring[1:]+ring[:1]):
            low = heights.get((b,a),0)
            if low < z:
                m.quad((*a,low),(*b,low),(*b,z),(*a,z),wall)

    def pane(w,s,z,width,height,arched=False):
        tint = room_window("546777",*w.pt(s,z))
        w.panel(s,z,width,height,tint,.067)
        w.panel(s,z-.08,width+.14,.09,stone,.094)
        if arched:
            # Shallow segmental brick heads with a pale infill above the sash.
            for i in range(6 if m.detail else 2):
                def edge(j,r):
                    t = 2*j/(6 if m.detail else 2)-1
                    return w.pt(s+t*(width/2+.06),z+height+.16*(1-t*t)+r,.076)
                m.quad(edge(i,0),edge(i+1,0),edge(i+1,.135),edge(i,.135),"984534")
                m.quad(edge(i,-.16),edge(i+1,-.16),edge(i+1,0),edge(i,0),stone)
        if m.detail:
            for x in (-width/2,width/2):
                w.panel(s+x,z,.075,height,stone,.098)
            w.panel(s,z,.052,height,stone,.11)
            w.panel(s,z+height*.49,width,.07,stone,.123)
            if arched:
                for dz in (.18,.36,.54,.72):
                    w.panel(s,z+dz,width,.032,iron,.16)
                for x in (-.08,.08):
                    w.panel(s+x,z,.034,.79,iron,.18)
                w.box(s,z-.115,width+.22,.22,.105,"b9aa98",.06)

    def shop(w,s,width,door=False):
        sill = .09 if door else .59
        w.panel(s,sill,width-.16,3.68-sill,room_window("415563",*w.pt(s,sill)),.092)
        w.panel(s,2.87,width-.12,.09,trim,.118)
        w.panel(s,sill,.085,2.87-sill,iron,.13)
        if m.detail:
            w.panel(s,3.27,width-.16,.063,iron,.14)
            for i in range(1,6):
                w.panel(s+(i-3)*(width-.16)/6,2.91,.052,.77,iron,.157)
            if door:
                for edge in (-1,1):
                    w.box(s+edge*(width/2-.11),.02,.105,.18,3.65,trim,.098)
                for x in (-.11,.11):
                    w.box(s+x,1.05,.04,.08,.57,stone,.15)
            else:
                w.panel(s,.1,width-.35,.38,trim,.096)

    def cornice(w,z):
        mid = w.length/2
        w.box(mid,z-.64,w.length,.25,.56,iron,.055)
        w.box(mid,z-.08,w.length,.48,.15,trim,.13)
        if m.detail:
            w.box(mid,z-.70,w.length,.31,.06,trim,.086)
            count = round(w.length/.72)
            for j in range(count):
                w.box((j+.5)*w.length/count,z-.35,.135,.24,.27,trim,.21)

    for a,b,count in [(E,F,7),(F,A,5)]:
        w = m.wall(a,b)
        w.panel(w.length/2,0,w.length,4.13,iron,.042)
        w.box(w.length/2,3.74,w.length,.17,.39,iron,.062)
        for z in (4.83,8.04):
            for i in range(count):
                pane(w,(i+.5)*w.length/count,z,1.24,2.22,True)
        cornice(w,11.6)
        if a == E:
            shop(w,.72,1.36,True)
            shop(w,2.45,2.02,True)
            # Four oak panels and diagonal braces across the garage opening.
            w.panel(5.35,.06,3.62,3.58,"97552e",.087)
            for x in (4.46,6.24):
                for z in (.97,2.73):
                    w.panel(x,z-.78,1.61,1.55,"b56a37",.11)
                    for sign in (-1,1):
                        def corner(t,d):
                            return w.pt(x+.77*t,z+sign*.74*t+d,.135+sign*.012)
                        m.quad(corner(-1,-.09),corner(1,-.09),corner(1,.09),corner(-1,.09),"864724")
            start=7.22
            bays=4
        else:
            start=0
            bays=5
        pitch=(w.length-start)/bays
        for i in range(bays):
            shop(w,start+(i+.5)*pitch,pitch,a==E and i==3)
            if m.detail and i%2==0:
                s=start+(i+.35)*pitch
                m.beam(w.pt(s,3.96),w.pt(s,4.09,.47),.035,iron)
                m.column(*w.xy(s,.47),3.92,.185,.18,trim,8,.065)

    # Glazed returns beside the bridge, stepped rear and penthouse.
    for a,b,n,levels,width in [
            (L,R,5,[11.96,14.91],1.76),(R,Q,1,[11.96,14.91],1.85),(Q,S,1,[14.91],1.98),
            (J,N,4,[18.28],1.69),(N,M,3,[18.28],1.76),
            (M,Z,6,[18.26],1.92),(I,D,6,[4.76,7.99,11.47,14.74],1.32),(I,J,5,[18.24],1.51),
            (V,W,2,[5,8.3,11.6,14.74],1.4),(U,V,4,[5,8.3,11.6],1.66),
            (T,U,2,[5,8.3,11.6,14.74],1.65),(Z,I,3,[7.95,11.3,14.71,18.2],1.64)]:
        w=m.wall(a,b)
        for z in levels:
            for i in range(n):
                pane(w,w.length*(i+.5)/n,z,width,2.15 if z<18 else 3.19)

    for a,b,z in [(E,F,11.6),(F,A,11.6),(A,G,11.6),(L,E,11.6),
                  (L,R,17.7),(R,S,17.7),(D,L,17.7),(J,D,17.7),
                  (J,N,23.3),(N,M,23.3),(M,Z,23.3),(Z,I,23.3),(I,J,23.4)]:
        w=m.wall(a,b)
        w.box(w.length/2,z,w.length,.19,.21,stone,-.11)
        if z<20:
            count=round(w.length/1.55)
            for j in range(count+1):
                w.box(.08+(w.length-.16)*j/count,z+.21,.065,.065,.76,iron,-.11)
            w.box(w.length/2,z+.97,w.length,.083,.075,iron,-.11)
            if m.detail:
                for dz in (.42,.64,.84):
                    m.wire(w.pt(.06,z+dz,-.11),w.pt(w.length-.06,z+dz,-.11),.018,iron)

    # Equipment on the pale eastern strip, low vents and terrace planters.
    for x,y,z,angle in [(10.4,-2,23.4,.4),(11.47,-4.56,23.4,.4),
                        (-11.36,1.18,14.3,-.68),(12,-8.6,23.3,.4)]:
        m.box(x,y,z,1.52,1.89,.23,trim,angle)
        m.box(x,y,z+.23,1.34,1.72,.65,"c1bfb5",angle)
        if m.detail:
            m.column(x,y,z+.88,.52,.07,iron,10)
            m.column(x,y,z+.95,.16,.04,stone,8)
        else:
            m.column(x,y,z+.88,.48,.11,iron,6)
    for x,y,z in [(-14,7,11.6),(-12,10,11.6),(-10,12,11.6),(-3,12,11.6),
                  (-3,2,17.7),(2,6,17.7),(6,8,17.7)]:
        m.box(x,y,z,.7,.7,.47,"8c6552")
        m.column(x,y,z+.47,.37,.54,"677349",6,.46)
