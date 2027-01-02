"""John G. Rohr House. Local x runs toward Washington Street."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="506 Canal Street (John G. Rohr House)",
             at=[-74.00965797, 40.72465269], angle=135.97506, group="building",
             replace=[[0, 0, 1, 1]], view=[0.31, -8.55, 6.55, 21.32, 62, -156], frame=350)

F = -9.244
cream = "ecdcbf"
iron = metal("493839")
sand = "75584a"
slate = "544f51"
red = brick("a95943")


def shell(m):
    # Split the surface at the ridge. Follow the two adjacent tile faces
    # behind the surveyed frontage, including the return at 508.
    ridge = -2.96
    left, right = (-2.15, ridge), (2.701, ridge)
    front = [left, (-2.134, F), (3.417, F), (3.417, -8.66),
             (2.685, -8.66), right]
    back = [right, (2.72, 3.325), (-3.169, 3.325), (-3.169, 2.14),
            (-2.16, 2.14), left]

    def roof(p):
        return (*p, 13.53 - abs(p[1]-ridge)*.557)

    for ring, faces, color in [
        (front, [(0,1,4,5), (1,2,3,4)], slate),
        (back, [(0,1,4,5), (1,2,3,4)], "635c58")
    ]:
        for a,b in zip(ring, ring[1:]):
            m.quad((*a,0), (*b,0), roof(b), roof(a), red)
        for indices in faces:
            m.quad(*(roof(ring[i]) for i in indices), color)

    wing = [(-3.169,3.325), (-.019,3.325), (-.021,12.997), (-1.338,12.027),
            (-2.515,11.15), (-2.424,11.01), (-3.17,10.48)]
    m.prism(wing, 0, 7.8, brick("865347"), cap="514d49")
    for a,b in zip(wing[1:], wing[2:]+wing[:1]):
        wall = m.wall(a,b)
        wall.box(wall.length/2,7.8,wall.length-.04,.08,.085,"948375",-.055)
    for x,w,d,h in [(-1.82,.42,.6,14.27), (2.17,.73,1.04,14.7)]:
        m.box(x,ridge,12.95,w,d,h-13.09,brick("89483a"))
        m.box(x,ridge,h-.14,w+.12,d+.12,.14,sand)
    for x in (-.95, 1.58):
        # Low asphalt hatch curbs with sloping lids.
        y = -5.22
        z = roof((x,y))[2]
        for rise,w,d,t in [(.11,.78,.96,metal("807976")), (.14,.62,.8,glass("39434a"))]:
            rim = [(x+i*w,y+j*d,z+rise+j*d*.557)
                   for i,j in [(-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)]]
            m.quad(*rim,t)
            for a,b in zip(rim,rim[1:]+rim[:1]):
                m.quad((*a[:2],a[2]-.16),(*b[:2],b[2]-.16),b,a,t)
    # Rear court elevation and narrow two-storey ell.
    for wall,n,levels in [(m.wall(back[1],back[2]),3,[7.99]),
                          (m.wall(back[1],(-.019,3.325)),1,[1.1,4.55]),
                          (m.wall(wing[1],wing[2]),4,[1.1,4.55]),
                          (m.wall(wing[2],wing[3]),1,[1.1,4.55])]:
        for z in levels:
            for i in range(n):
                s = (i+.5)*wall.length/n
                wall.box(s,z,.96,.09,1.48,"bda68c")
                wall.panel(s,z+.07,.82,1.34,room_window("45505a",*wall.pt(s,z)),.058)
                if m.detail:
                    wall.panel(s,z+.7,.84,.06,cream,.075)
                    wall.box(s,z-.09,1.08,.24,.1,sand)


def arcade(m):
    # Separate fanlight entry and the three iron shop arches.
    edges = [-1.98,-.705,.625,1.955,3.285]
    for i,x in enumerate(edges):
        m.box(x,F-.103,.14,.142,.22,2.48,iron)
        m.box(x,F-.11,0,.2,.25,.24,sand)
        m.box(x,F-.12,2.53,.215,.26,.105,iron)
        if m.detail:
            m.box(x,F-.213,.34,.078,.024,2.08,"69504a")
            m.box(x,F-.125,2.46,.18,.25,.07,sand)
    for i,(a,b) in enumerate(zip(edges,edges[1:])):
        x,r = (a+b)/2,(b-a)/2
        z = 2.635
        def point(t, inset, depth):
            return x+(r-inset)*cos(t), F-depth, z+(.54-inset)*sin(t)
        n = 16 if m.detail else 8
        for j in range(n):
            u,v = j*pi/n,(j+1)*pi/n
            m.tri((x,F-.065,z),point(u,.055,.065),point(v,.055,.065),
                  cream if i else glass("465158"))
            m.quad(point(u,0,.21),point(v,0,.21),point(v,.085,.21),point(u,.085,.21),iron)
            m.quad(point(u,0,0),point(v,0,0),point(v,0,.21),point(u,0,.21),iron)
            m.quad(point(u,.085,.21),point(v,.085,.21),point(v,.085,.06),point(u,.085,.06),iron)
            if m.detail:
                m.quad(point(u,.027,.21),point(v,.027,.21),
                       point(v,.049,.222),point(u,.049,.222),"856963")
        if not i:
            for k in range(1,6):
                m.beam((x,F-.09,z),point(pi*k/6,.06,.09),.018,cream)
        w = b-a-.142
        assert w > .4
        m.box(x,F-.04,.14,w,.1,z-.14,cream)
        if i in (0,2):
            m.box(x,F-.2,0,w,.46,.16,sand)
            m.box(x,F-.09,.16,w-.18,.052,2.32,"cbb89d")
            if m.detail:
                for dx in (-.19,.19):
                    for h,ht in [(.27,.54),(.94,.92),(1.99,.4)]:
                        m.box(x+dx,F-.117,h,.29,.04,ht,cream)
                m.box(x+.316,F-.15,1.08,.052,.08,.18,"916736")
        else:
            pane = room_window("536367",x,F,.6)
            m.box(x,F-.09,.6,w-.16,.045,1.88,pane)
            m.box(x,F-.115,.51,w,.116,.09,cream)
            if m.detail:
                for k in range(1,5):
                    m.box(x+(k/5-.5)*(w-.16),F-.116,.6,.026,.02,1.88,cream)
                for k in range(1,7):
                    m.box(x,F-.125,.6+k*1.88/7,w-.16,.024,.026,cream)


def build(m):
    shell(m)
    arcade(m)
    for x in (-1.12,.63,2.38):
        for z,h in [(4.42,1.91),(7.5,1.36)]:
            pane = room_window("465664",x,F,z)
            m.box(x,F-.025,z,1.09,.088,h,cream)
            m.box(x,F-.068,z+.068,.94,.044,h-.136,pane)
            m.box(x,F-.088,z+h/2-.035,.98,.05,.07,cream)
            m.box(x,F-.067,z-.12,1.21,.21,.12,sand)
            m.box(x,F-.062,z+h,1.24,.18,.206,iron)
            if m.detail:
                m.box(x,F-.152,z+h+.044,1.13,.022,.12,"705554")
                for dx in (-.157,.157):
                    m.box(x+dx,F-.09,z+.068,.025,.024,h-.136,cream)
                if h>1.5:
                    for t in (.265,.735):
                        m.box(x,F-.095,z+h*t,.94,.022,.028,cream)
    for z,d,h,c in [(9.46,.17,.2,cream),(9.66,.32,.095,"baa688"),
                    (9.755,.47,.16,cream),(9.915,.5,.115,iron)]:
        m.box(.64,F-d*.44,z,5.54,d,h,c)
    m.beam((3.343,F-.157,.04),(3.343,F-.157,9.96),.049,metal("4b4844"),8)
    if m.detail:
        for z in (3.58,6.99,9.21):
            for x in (-1.87,-.25,1.49,3.14):
                pts = [(x+(.144 if j%2==0 else .069)*sin(j*pi/5),F,
                        z+(.144 if j%2==0 else .069)*cos(j*pi/5)) for j in range(10)]
                for j in range(10):
                    m.tri((x,F-.09,z),pts[j],pts[j-1],"703335")
