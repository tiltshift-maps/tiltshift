"""30th Street loft. X runs down the street toward Sixth Avenue."""
from art import ashlar, brick, metal, glass, room_window, edges

PLACE = dict(name="124 West 30th Street", at=[-73.99085988, 40.74753228],
             group="building", angle=-28.96, replace=[[0, 0, 4, 4]],
             view=[0, 12, 14, 20.24, 30, -151])

# Shared vertices of the roof divisions. Outer edges follow BUILDING,
# inner joins follow CityGML corrected for its offset from BUILDING.
west = -18.145  # Cass Gilbert contact ends at E.
A, B = (17.6,17.16), (west,17.18)
C, D, E = (west,3.24), (west,-5.49), (west,-9.23)
G, H = (-18.15,-13.29), (-10.08,-12.46)
I, J = (-9.87,-14.4), (-9.68,-16.14)
K, L, M = (-9.19,-16.14), (-8.88,-19.03), (-8.19,-25.85)
N, O, P = (-7.5,-25.85), (-1.06,-25.07), (-2.03,-15.63)
Q, R, S = (13.07,-14.08), (12.86,-12.07), (20.52,-11.28)
T, U, V = (19.84,-4.46), (18.97,3.7), (17.69,16.21)
a,b,c,d = (-11.21,3.64), (-11.69,8.51), (.5,9.84), (.76,7.69)
e,f,g,h = (10.23,8.65), (10.11,10.29), (4.92,9.85), (4.32,14.95)
i,j,k = (-10.95,-4.71), (-3.65,-3.96), (-4.58,4.31)
l,n,o,p,q,r = (11.34,-2.52),(15.75,-2.09),(15.97,-4.82),(15.69,3.31),(15.33,6.4),(10.49,5.86)
stone, trim = ashlar("d5cfc0"), "eee8d9"
steel, zinc = metal("34383c"), metal("a3a6a4")


def build(m):
    # Only expose the difference in elevation along shared edges.
    joins = {}
    for z, ring, color in [
        (20.7,[A,B,C,a,b,c,d,e,f,g,h,V],"d7d3c9"),
        (23.9,[V,h,g,f,e,r,q,p,U],"cac6bc"),
        (5.2,[U,p,q,r,l,n,o,T],"706c68"),
        (24,[b,a,k,j,i,I,R,S,T,o,n,l,r,e,d,c],"534f53"),
        (15.4,[C,D,i,j,k,a],"797574"),
        (18.7,[D,E,G,H,I,i],"88827d"),
        (16.1,[I,J,K,L,M,N,O,P,Q,R],"706c6c")]:
        m.cap(ring,z,color)
        for x,y in edges(ring):
            joins[x,y] = z
    for (x,y),z in joins.items():
        lo = joins.get((y,x),0)
        if z <= lo:
            continue
        w = m.wall(x,y)
        w.panel(w.length/2,lo,w.length,z-lo,stone if (x,y)==(A,B) else brick("a18c7e"),0)
        if (x,y) in [(A,B),(B,C),(C,D),(D,E),(K,L),(L,M)]:
            continue
        if w.length > 3:
            w.box(w.length/2,z,w.length,.2,.32,"afa89e",-.11)
        if (x,y) in [(I,R),(R,S),(O,P),(P,Q),(i,I),(j,i),(l,r),(n,l),(o,n),(M,N)]:
            for sill in (6.3,11.1,16.1,20.6):
                if lo < sill and sill+2.3 < z:
                    count = int(w.length/2)
                    for ix in range(count):
                        u = w.length*(ix+.5)/count
                        w.panel(u,sill,1.18,2.18,room_window("59676b",*w.pt(u,sill)))
                        if m.detail:
                            w.panel(u,sill+.84,1.22,.095,steel,.09)
                            w.box(u,sill-.12,1.38,.26,.14,trim,.09)

    front = m.wall(A,B)
    mid = front.length/2
    front.box(mid,20.7,front.length,.33,.62,stone,-.16)
    front.box(mid,21.32,front.length,.52,.14,zinc,-.13)
    # Keep the original sash centers measured from A as the west pier widens.
    mid = 17.725
    for floor,z in enumerate([5.75,10.88,16.16]):
        span = 33.28
        front.panel(mid,z-.1,span+.2,2.74,steel,.04)
        front.box(mid,z-.23,span+.38,.38,.18,trim,.16)
        front.box(mid,z+2.61,span+.27,.21,.1,trim,.09)
        for t in range(32):
            x = mid+(t-15.5)*1.04
            tint = ("84989f","70858e","93a6ab","788990")[(t//2+floor*3)%4]
            pane = room_window(tint,*front.pt(x,z))
            front.panel(x,z,.95,2.51,pane,.105)
            if m.detail:
                front.panel(x,z+(.96 if floor==2 else .68),.98,.086,steel,.16)
                if floor==2:
                    front.panel(x,z+1.85,.98,.08,steel,.16)
                if t%4==0:
                    front.box(x-.52,z,.08,.14,2.52,steel,.13)
                if (floor,t) in {(0,5),(0,12),(0,16),(0,21),(0,27),(1,2),(1,22)}:
                    front.box(x,z,.72,.57,.51,trim,.37)
                    front.panel(x,z+.07,.58,.37,steel,.69)
                    for offset in (.14,.24,.34):
                        front.panel(x,z+offset,.54,.034,zinc,.74)
    # Glazed retail stalls with a narrow dark lobby and barrel awnings.
    start = .42
    for idx,(width,fabric) in enumerate([(5.3,"374e74"),(3.2,"323650"),(5.1,"413958"),
                                         (5.6,"38655f"),(5.1,"3d5079"),(5,"356194"),(5.3,None)]):
        x = start+width/2
        front.panel(x,.06,width,5.22,steel,.05)
        if fabric:
            num = 2 if idx==1 else 4
            for t in range(num):
                u = start+(t+.5)*width/num
                door = t==(0 if idx%2 else num-1)
                sill = .09 if door else .36
                front.panel(u,sill,width/num-.14,3.45-sill,
                            glass("253137") if idx==1 else room_window("475f67",*front.pt(u,sill)),.12)
                if m.detail:
                    front.panel(u,2.5,width/num-.11,.09,zinc,.17)
                    if door:
                        front.box(u+.32,.95,.06,.15,.7,zinc,.22)
            arc = [(5.38,.09),(5.28,.55),(4.99,.9),(4.56,1.07),(3.26,1.07)]
            for (zt,ot),(zb,ob) in zip(arc,arc[1:]):
                m.quad(front.pt(start,zb,ob),front.pt(start+width,zb,ob),
                       front.pt(start+width,zt,ot),front.pt(start,zt,ot),fabric)
            front.box(x,3.19,width,.1,.08,"acb3bb",1.06)
        else:
            front.box(x,3.65,width,.83,.24,zinc,.38)
            if m.detail:
                for row in range(17):
                    front.panel(x,.32+row*.19,width-.34,.06,zinc,.13)
        front.box(start,.03,.14,.22,3.24,steel,.13)
        start += width

    # Light roof over the front, darker high rear roof and service wells.
    for x in (-10,-1):
        m.box(x,14.52,20.7,.36,4.9,.56,"847c73")
        m.box(x,14.52,21.26,.46,4.95,.08,zinc)
    for x,y,w,depth,z in [(4,1,3.45,4.55,24),(4.4,-8.4,2.8,2.75,24),
                      (13.5,10,3,3,23.9)]:
        m.box(x,y,z,w,depth,.32,steel,-.1)
        m.box(x,y,z+.32,w-.36,depth-.36,.1,glass("626971"),-.1)
        if m.detail:
            m.box(x,y,z+.42,.1,depth,.08,zinc,-.1)
    for x,y,z in [(-15,1,15.4),(-14,-9,18.7),(-3,-20,16.1),(-1,-7,24),(-8,-2,15.4)]:
        m.box(x,y,z,1.38,1.8,.78,zinc,-.1)
        m.column(x,y,z+.78,.49,.09,steel,8)
        m.column(x,y,z+.87,.16,.07,zinc,8)
