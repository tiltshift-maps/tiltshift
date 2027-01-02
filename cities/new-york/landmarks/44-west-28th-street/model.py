"""44–50 West 28th. Street on local north, east at viewer's left."""
from art import ashlar, brick, glass, metal, room_window

X, Y = 14.828, 14.026
PLACE = dict(name="44 West 28th Street", at=[-73.99001393, 40.74560887],
             angle=-29, group="building", view=[0, 5, 41, 19.04, 42, -137], frame=365,
             replace=[[0, 0, 4, 4]], buildingCut=[[-14.52, -8.31, .61, 11.42]])

stone = ashlar("ddcbb1")
buff = brick("cdb99f")
edge = "efe1cb"
iron = metal("494343")
copper = metal("496861")
pitch = 7.08
bays = [-1.5*pitch, -.5*pitch, .5*pitch, 1.5*pitch]
levels = [5.65, 10.1, 14.7] + [19 + i*3.81 for i in range(12)]


def front(m):
    def band(z, h, reach, paint, width=29.65, x=0):
        m.box(x, Y+reach/2-.02, z, width, reach+.04, h, paint)

    wall = m.wall((X,Y), (-X,Y))
    def face(x,z,w,h,color,d):
        wall.panel(X-x,z,w,h,color,d)

    # Dark metal double-storey show windows framed by channelled stone.
    for i,x in enumerate(bays):
        face(x, .05, 5.96, 13.74, iron, .052)
        for j in range(4):
            u = x+(j-1.5)*1.44
            face(u,.19,1.31,3.52,room_window("48616a",u,Y,.19),.108)
            if m.detail:
                face(u,2.85,1.32,.11,iron,.16)
                face(u,8.99,1.24,.54,"655b54",.13)
                face(u,9.06,1.07,.38,iron,.17)
        if i in (0,3):
            # Flanking projecting door hoods.
            u = x + (-1 if i==0 else 1)*1.44
            band(3.72,.28,.94,stone,3.1,u)
            band(4,.14,1.03,edge,3.26,u)
            for k in (-1,1):
                band(.02,3.7,.48,stone,.23,u+k*1.42)
        for k in (-1,1):
            band(4.17,1,.39,("716049","416563","935e43","5c524e")[i],2.91,x+k*1.49)
        if m.detail:
            for z in (5.22,8.73,9.67,13.22):
                band(z,.14,.28,iron,5.97,x)

    for j in range(5):
        x = (j-2)*pitch
        band(.01,13.7,.34,stone,1.11,x)
        if m.detail:
            for k in range(21):
                band(.05+k*.65,.587,.427,"dfcfba",1.09,x)
            face(x,14.64,.9,2.98,"aa907a",.09)
            face(x,14.78,.7,2.7,stone,.14)
        band(18.54,34.05,.205,buff,1.16,x)
        band(52.6,11.42,.29,stone,1.19,x)
        if m.detail:
            face(x,53.15,.85,10.31,"b59d83",.33)
            for k in range(3):
                face(x,53.32+k*3.43,.67,3.03,stone,.39)
                face(x,54.2+k*3.43,.35,1.25,edge,.44)
            # Abstract bosses under the crown stringcourse.
            for r,c,d in ((.55,stone,.35),(.34,edge,.48)):
                m.beam((x,Y+.19,51.9),(x,Y+d,51.9),r,c,8)

    for i,z in enumerate(levels):
        height = [2.94,2.91,2.57][i] if i<3 else 2.47
        for x in bays:
            face(x,z-.12,5.81,height+.25,"584e46",.085)
            if m.detail:
                for j in (-1,0,1):
                    band(z-.14,height+.28,.23,iron if i<2 else buff,.235,x+j*1.44)
                if i>=2:
                    band(z-.29,.18,.31,edge,5.92,x)
                    band(z+height+.11,.19,.275,stone,5.88,x)
            elif i>=2:
                # Project the reveals and courses onto the window bank.
                for j in (-1,0,1):
                    face(x+j*1.44,z-.14,.235,height+.28,buff,.155)
                face(x,z-.29,5.92,.18,edge,.205)
                face(x,z+height+.11,5.88,.19,stone,.205)
            for j in range(4):
                u = x+(j-1.5)*1.44
                pane = room_window(("394955","546470","465560")[(i+j)%3],u,Y,z)
                face(u,z,1.14,height,pane,.147)
                if m.detail or i>=2:
                    face(u,z+height*.53,1.15,.095,iron,.206)

    for z,h,r,c in [(13.71,.44,.55,stone),(14.15,.22,.79,edge),
                    (17.73,.68,.33,stone),(18.41,.13,.56,edge),
                    (52.36,.24,.51,edge),(63.64,.34,.55,stone),
                    (63.98,1.32,.46,copper),(65.3,.38,1.43,iron),
                    (65.68,.55,1.62,copper),(66.23,.1,1.67,"77988a")]:
        band(z,h,r,c)
    for j in range(33):
        x=(j-16)*.89
        if m.detail or j%2==0:
            band(64.23,1.07,1.25,copper,.31,x)
        if m.detail:
            band(65.02,.27,1.38,"789287",.47,x)
            band(13.76,.39,.7,"c0aa90",.37,x)


def courts(m):
    for k,w in enumerate(m.walls([(-X,-Y),(X,-Y),(X,Y),(-X,Y)])):
        if k==2:
            continue
        # Keep service cores and lower party walls blind.
        for i,z in enumerate(levels):
            if k and i<5:
                continue
            positions = ([2.2+2.29*j for j in range(12)] if not k else
                         [2.1,4.1,6.1,8.1,22.4,24.4])
            for a in positions:
                s = w.length-a if k==3 else a
                w.panel(s,z-.1,1.49,2.55,"695446",.054)
                if m.detail:
                    w.panel(s,z-.23,1.61,.16,"cab7a2",.16)
                    w.panel(s,z+1.14,1.29,.11,iron,.182)
                w.panel(s,z,1.27,2.28,room_window("465763",*w.pt(s,z)),.117)


def roof(m):
    deck = 64.7
    for x in (-X+.14,X-.14):
        m.box(x,0,deck,.28,2*Y,1.51,buff,top=stone)
    for y in (-Y+.14,Y-.14):
        m.box(0,y,deck,2*X-.56,.28,1.51,buff,top=stone)
    west = [(-14.52,-1.68),(-12.14,-1.68),(-12.14,1.18),(-10.39,1.18),
            (-10.39,6.14),(-12.77,6.14),(-12.77,7.96),(-14.52,7.96)]
    east = [(12,-1.75),(14.52,-1.75),(14.52,8.04),(8,8.04),
            (8,3.45),(10.31,3.45),(10.31,1.52),(12,1.52)]
    for ring,h in ((west,68.9),(east,68.3)):
        m.prism(ring,deck,h,brick("ae907b"),cap="ede7dc")
        if m.detail:
            for j in range(12):
                m.box(-13.54 if h>68.5 else 13.19,-1.32+j*.79,h,1.76,.09,.08,"bfbcb6")
    m.box(2.74,-.59,deck,9.68,5.22,3.6,"ac9884",top="ddd7ca")
    for x in (.52,4.96):
        n=16 if m.detail else 10
        m.column(x,-.59,68.3,2.14,.48,iron,n)
        m.column(x,-.59,68.78,2.02,4.98,"ab7956",n)
        m.column(x,-.59,73.76,2.11,.83,"ce9972",n,upper=.12)
        if m.detail:
            for j in range(6):
                m.column(x,-.59,69+j*.87,2.063,.096,iron,n,cap=False)
    for x in (-6,1.25):
        m.box(x,-5.67,deck,3.92,2.46,.55,"958f84")
        m.box(x,-5.67,65.25,3.54,2.11,.32,glass("829399"))
        if m.detail:
            for j in range(5):
                m.box(x-1.6+j*.8,-5.67,65.57,.1,2.14,.09,edge)
    for j in range(4):
        x,y=9.1+1.25*j,-11.86+1.41*j
        m.box(x,y,deck,1.51,1.24,1.13,"b4aaa0",top="ddd8cc")
        m.column(x,y,65.83,.45,.11,iron,10 if m.detail else 6)


def build(m):
    m.box(0,0,0,2*X,2*Y,64.7,brick("ac8871"),top="d7d2c6")
    m.wall((X,Y),(-X,Y)).panel(X,0,2*X,63.93,buff,.024)
    front(m)
    courts(m)
    roof(m)
