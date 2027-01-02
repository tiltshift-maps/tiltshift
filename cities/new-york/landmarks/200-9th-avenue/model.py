"""200 Ninth Avenue. Local x runs back from the avenue."""
from art import brick, glass, metal, room_window

A = (-10.968, -4.050)
B = (4.630, -4.045)
C = (4.629, -2.813)
D = (11.790, -2.811)
E = (11.789, 3.708)
F = (-10.969, 3.701)
G = (4.629, 3.706)

PLACE = dict(name="200 Ninth Avenue", at=[-74.00141089, 40.74587487],
             angle=-28.78, group="building", view=[-6, 0, 9, 20.45, 61, 135],
             detail=52, replace=[[0, 0, 2, 2]])

iron = metal("253039")
trim = "f8f1df"
putty = "dbcdb7"
slate = metal("617078")


def build(m):
    # Continuous base, with a narrower service extension behind the walk-up.
    m.prism([A,B,C,D,E,F], 0, 6.7, brick("a67964"), "bab6aa")
    m.prism([A,B,G,F], 6.7, 17.87, brick("a67964"), "cbc9bd")
    w = m.wall(F,A)
    rear = m.wall(B,G)
    w.panel(3.875, 4, 7.75, 13.86, "eeeae3", .024)
    for j,z in enumerate([4.71,7.97,11.14,14.25]):
        h = [2.04,1.97,1.89,1.78][j]
        for face in (w,rear):
            for i,s in enumerate([1.39,3.875,6.36]):
                if face == rear and j == 0:
                    continue
                pane = room_window(["435361","596872","374955"][(j+i*2)%3],*face.pt(s,z))
                face.panel(s,z,1.28,h,iron,.055)
                face.panel(s,z+.08,1.10,h-.16,pane,.081)
                face.box(s,z-.08,1.48,.22,.1,trim,.09)
                if m.detail:
                    face.panel(s,z+h*.49,1.14,.075,iron,.11)
                    face.box(s,z+h,1.38,.13,.074,putty,.07)
                    # Low segmental hood above a square sash.
                    for k in range(-3,4):
                        face.box(s+k*.196,z+h+.06+.012*(9-k*k),.194,.126,.105,trim,.08)
                    if (j,i) in [(0,0),(2,2),(3,1)]:
                        face.panel(s,z+h-.47,1.1,.38,"aeaaa0",.099)
        escape(m,w,z,j)
    storefront(m,w)
    crown(m,w)
    roof(m)


def escape(m,w,z,j):
    a = z-.16
    w.box(3.88,a,3.55,.97,.12,iron,.51)
    for x in [2.14,2.94,4.82,5.62]:
        w.box(x,a+.11,.049,.05,1,iron,.98)
        if m.detail:
            m.beam(w.pt(x,a-.39,.05),w.pt(x,a,.86),.038,iron,4)
    for k in range(1,6):
        if m.detail or k in (2,5):
            w.box(3.88,a+.10+k*.2,3.54,.048,.045,iron,.98)
            for x in (2.14,5.62):
                w.box(x,a+.10+k*.2,.042,.95,.045,iron,.51)
    if j < 3:
        rise = [3.26,3.17,3.11][j]
        for out in (.29,.85):
            m.beam(w.pt(4.96,a+.12,out),w.pt(3.16,a+rise,out),.078,iron,4)
        if m.detail:
            for k in range(1,13):
                w.box(4.96-1.8*k/13,a+.1+(rise-.1)*k/13,.19,.56,.045,iron,.57)
            m.beam(w.pt(4.96,a+.93,.86),w.pt(3.16,a+rise+.81,.86),.027,iron,4)
    if j in (0,3):
        base,top = (3.34,7.68) if not j else (a,18.36)
        for x in [2.33,2.87]:
            w.box(x,base,.04,.04,top-base,iron,1.02)
        if m.detail:
            for k in range(13):
                w.box(2.6,base+.31*k,.55,.04,.035,iron,1.02)


def storefront(m,w):
    w.box(3.875,0,7.75,.12,4.13,putty,.064)
    w.box(3.875,.02,7.75,.36,.19,iron,.17)
    for x in [.16,2.25,4.28,6.32,7.61]:
        w.box(x,.21,.22,.24,2.94,trim,.21)
        if m.detail:
            w.box(x,2.94,.29,.31,.16,putty,.24)
    for i,x in enumerate([1.21,3.27,5.31,6.96]):
        door = i in (1,3)
        width = 1 if i==3 else 1.74
        sill = [.86,.51,.86,1.34][i]
        mat = room_window("394950",*w.pt(x,sill))
        w.panel(x,.24,width,2.76,trim,.15)
        w.panel(x,sill,width-.17,2.28-sill,mat,.18)
        w.panel(x,2.40,width-.17,.49,glass("657878"),.18)
        if i!=3:
            w.box(x,sill,.087,.055,2.3-sill,putty,.205)
        if m.detail:
            if door:
                w.box(x-.12 if i==1 else x-.36,.99,.05,.08,.27,metal("ae813d"),.25)
            else:
                w.box(x,.77,width,.19,.09,trim,.23)
                for dx in [-.42,.42]:
                    w.panel(x+dx,.32,.7,.35,putty,.18)
    w.box(3.25,3.15,6.34,.21,.84,"f1dbad",.21)
    for z in (3.12,4.02):
        w.box(3.25,z,6.41,.33,.075,trim,.24)
    w.box(3.87,4.1,7.74,.26,.11,trim,.11)
    red = "b8263b"
    for k in range(27):
        x = .145+k*.23
        color = red if k%2==0 else trim
        m.quad(w.pt(x,2.64,1.52),w.pt(x+.23,2.64,1.52),
               w.pt(x+.23,3.13,.25),w.pt(x,3.13,.25),color)
    w.box(3.25,2.43,6.21,.066,.22,red,1.51)


def crown(m,w):
    w.box(3.875,16.49,7.75,.24,1.31,"cbccc4",.13)
    for z,d,h in [(16.42,.34,.1),(16.57,.27,.07),(17.57,.41,.11),(17.68,.57,.19)]:
        w.box(3.875,z,7.75,d,h,trim,d/2)
    for s in [1.42,3.875,6.33]:
        for z,width,h in [(16.71,1.63,.22),(17.02,.46,.45)]:
            w.panel(s,z,width,h,"858c88",.27)
            w.panel(s,z+.046,width-.1,h-.091,trim,.29)
    for s in [.17,2.51,2.79,4.96,5.24,7.58]:
        w.box(s,16.56,.19,.31,1.04,trim,.31)
        if m.detail:
            w.box(s,17.33,.235,.35,.22,putty,.36)
            w.box(s,16.64,.13,.16,.29,putty,.42)
            for z in (16.55,17.47):
                w.box(s,z,.26,.41,.085,trim,.33)


def roof(m):
    for x,z,l,y1,y2 in [(-3.17,17.87,15.59,-3.96,3.61),(8.21,6.7,7.15,-2.73,3.62)]:
        for y in (y1,y2):
            m.box(x,y,z,l,.15,.26,"bfb7a8")
        m.box(x+l/2-.1,(y1+y2)/2,z,.18,y2-y1,.26,"bfb7a8")
        if m.detail:
            for k in range(1,int(l)):
                m.box(x-l/2+k,(y1+y2)/2,z,.038,y2-y1,.024,"aeada2")
    m.box(-1.34,1.43,17.87,4.48,2.55,1.77,"b5aca0")
    m.box(-1.34,1.43,19.64,4.64,2.7,.16,"e3dfd5")
    m.box(-1.37,-.8,17.87,2.18,1.14,.27,slate)
    m.box(-1.37,-.8,18.14,1.98,.95,.12,glass("8babb2"))
    if m.detail:
        for k in range(-2,3):
            m.box(-1.37+.36*k,-.8,18.26,.047,1.02,.05,trim)
    for x,y,z in [(2.9,3.13,17.87),(-7.85,-3.52,17.87),(6.1,2.76,6.7),(9.6,-1.94,6.7)]:
        m.box(x,y,z,1.08,.74,.68,slate)
        m.box(x,y,z+.68,1.14,.8,.11,"dbd7cc")
        m.column(x,y,z+.79,.26,.11,iron,8)
