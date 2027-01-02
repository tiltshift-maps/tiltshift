"""Through loft with a stone Broadway front and brick Mercer elevation."""
from math import cos, sin, pi
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="451–453 Broadway", at=[-74.00135598, 40.72073991],
             angle=57.075, group="building", view=[0, -29, 14, 19.94, 49, -65],
             detail=52, replace=[[0, 0, 3, 3]])

W, D = 7.484, 30.491
stone = ashlar("d6c9b7")
cream, shade, iron = "efdfc5", "a79480", metal("38383b")
roof = "ada99f"


def build(m):
    # CityGML terraces registered to the footprint. The narrow return on
    # the south continues all the way to the Mercer elevator bay.
    m.box(0, 0, 0, 2*W, 2*D, 26.2, brick("957564"), top=roof)
    m.box(0, -25.09, 26.2, 2*W, 10.8, .4, shade, top="89736b")
    upper = [(-W,-19.69),(W,-19.69),(W,11.73),(-5.85,11.73),
             (-5.85,13.08),(-6.42,13.08),(-6.42,17.64),(-3.74,17.64),
             (-3.74,23.84),(-4.62,23.84),(-4.62,D),(-W,D)]
    m.prism(upper, 26.2, 31.1, brick("947263"), "bebcb4")
    m.prism([(-W,-18.8),(-3.23,-18.8),(-3.23,-16.37),(-4.79,-16.37),
             (-4.79,-10.97),(-W,-10.97)], 31.1, 33.8, "85796d", "d4cfc3")
    for a,b,n in [(upper[0],upper[1],6),(upper[2],upper[3],5),
                  ((W,.1),upper[2],5)]:
        wall = m.wall(a,b)
        for j in range(n):
            x = wall.length*(j+.5)/n
            wall.box(x,27.05,1.84,.14,3,iron)
            wall.panel(x,27.16,1.64,2.76,room_window("58717b",*wall.pt(x,27.16)),.09)
            if m.detail:
                wall.panel(x,27.16,.07,2.76,iron,.12)
        wall.box(wall.length/2,30.76,wall.length,.24,.18,cream)

    broadway(m)
    mercer(m)
    plant(m)


def broadway(m):
    # All dimensions along this elevation are relative to the centreline.
    f = m.wall((0,-D),(1,-D))
    f.box(0,0,2*W,.12,26.62,stone,.02)
    for x in (-6.88,6.88):
        f.box(x,.02,1.1,.28,.82,shade,.08)
    f.box(0,.04,12.64,.19,10.02,iron,.116)
    for x,w in [(-5.24,1.77),(-2.11,3.95),(1.04,1.95),(4.18,3.98)]:
        door = w < 2
        z = .15 if door else .78
        f.panel(x,z,w,3.23-z,room_window("354954" if door else "607782",*f.pt(x,1.25)),.24)
        f.panel(x,2.75,w,.08,iron,.27)
        if door or m.detail:
            f.box(x,z,.087,.12,2.6-z,iron,.24)
        if m.detail and door:
            for s in (-1,1):
                f.box(x+s*.12,.99,.04,.1,.68,cream,.28)
    f.box(0,3.25,12.72,.52,.18,iron,.24)
    for i in range(12):
        f.panel(-5.72+i*1.04,3.54,.93,1.52,glass("4e5559"),.24)
    for z in (5.21,6.25,9.98):
        f.box(0,z,12.76,.32,.14,iron,.17)
    for x in (-4.17,0,4.17):
        f.panel(x,6.46,3.88,3.43,room_window("435969",*f.pt(x,6.76)),.24)
        f.panel(x,9.17,3.88,.09,iron,.27)
        if m.detail:
            f.panel(x,6.46,.06,2.71,iron,.29)
            for s in (-1,1):
                f.panel(x+s*.64,9.26,.055,.63,iron,.29)
    for x in (-2.085,2.085):
        f.box(x,6.42,.22,.29,3.5,iron,.18)
    for z,h,d,c in [(11.07,.48,.33,shade),(11.55,.14,.5,cream),
                    (20.47,.2,.42,cream),(24.71,.32,.38,shade),
                    (25.03,.16,.64,cream)]:
        f.box(0,z,14.96,d,h,c,.12)
    if m.detail:
        for i in range(63):
            x = (i-31)*.235
            f.box(x,24.81,.14,.16,.18,cream,.31)
            f.panel(x,11.17,.143,.23,cream,.31)
    for pair in (-4.55,0,4.55):
        f.box(pair,16.03,3.79,.36,.18,cream,.12)
        f.box(pair,16.21,3.64,.28,.09,shade,.11)
        for s in (-1,1):
            for z,h in [(11.9,3.07),(16.31,2.88),(20.69,2.77)]:
                arch = z > 20
                x = pair+s*(.84 if arch else .96)
                pane = room_window("3d586e",*f.pt(x,z+.3))
                if arch:
                    n = 14 if m.detail else 7
                    f.arch(x,z,1.58,h,"544a42",.111,n)
                    f.arch(x,z,1.29,h-.18,pane,.138,n)
                    for i in range(n):
                        def rim(j,r):
                            return f.pt(x+r*cos(pi*j/n),z+h-.79+r*sin(pi*j/n),.17)
                        m.quad(rim(i,.82),rim(i+1,.82),rim(i+1,.75),rim(i,.75),cream)
                else:
                    f.panel(x,z,1.53,h,"5e534c",.106)
                    f.panel(x,z+.05,1.34,h-.21,pane,.134)
                    if m.detail:
                        m.quad(f.pt(x-.18,z+h,.12),f.pt(x+.18,z+h,.12),
                               f.pt(x+.27,z+h+.36,.12),f.pt(x-.27,z+h+.36,.12),"c5b39f")
                f.panel(x,z+h*.47,1.35,.09,iron,.166)
                if m.detail:
                    for u in (-.215,.215):
                        f.panel(x+u,z+.05,.044,h-(.43 if arch else .21),iron,.189)
                    for u in (.25,.7):
                        f.panel(x,z+h*u,1.31,.041,iron,.163)
        f.box(pair,20.67,.18,.28,1.99,cream,.11)
        f.box(pair,22.57,.35,.4,.13,cream,.12)
    # Low pitched parapet with plain round bosses, without relief or initials.
    for s in (-1,1):
        a,b = sorted((0,6.74*s))
        za,zb = (27.59,26.85) if s==1 else (26.85,27.59)
        for d in (.11,-.36):
            m.quad(f.pt(a,26.54,d),f.pt(b,26.54,d),f.pt(b,zb,d),f.pt(a,za,d),stone)
        m.quad(f.pt(a,za,.11),f.pt(b,zb,.11),f.pt(b,zb,-.36),f.pt(a,za,-.36),cream)
        m.beam(f.pt(a,za,.1),f.pt(b,zb,.1),.128,cream,6)
        f.box(s*6.74,26.58,.12,.5,.31,cream,-.115)
    for z,r in [(26.19,.8),(20,.42)]:
        m.ellipsoid(0,-D-.09,z,r,.26,r,"c1ae95",16 if m.detail else 9,6 if m.detail else 4)


def mercer(m):
    f = m.wall((0,D),(-1,D))
    f.box(0,0,14.96,.13,7.61,"e8d9c1",.017)
    f.box(0,7.61,14.96,.13,17.51,brick("ae5142"),.017)
    for i in range(7):
        x = (i-3)*2.41
        f.box(x,.02,.34,.38,6.62,cream,.11)
        f.box(x,.01,.48,.46,1.68,"cfbfa4",.1)
        f.box(x,6.11,.47,.52,.42,cream,.13)
        f.box(x,24.82,.36,.66,1.13,cream,.23)
        if m.detail:
            f.box(x,1.64,.56,.55,.18,cream,.14)
            f.panel(x,2,.18,3.93,"d5c3a7",.319)
    for z,h,d in [(6.57,.16,.53),(7.41,.2,.39),(24.78,.21,.45),
                  (25.13,.74,.41),(25.87,.36,1.16)]:
        f.box(0,z,14.95,d,h,cream,.18)
    for i in range(6):
        x = (i-2.5)*2.41
        lift = i in (1,5)
        f.panel(x,.12,1.52,2.64 if lift else 3.76,
                metal("877e74") if lift else glass("445357"),.12)
        f.panel(x,.14,.067,2.62,cream,.16)
        f.panel(x,4.33,1.57,1.87,glass("63727a"),.116)
        f.panel(x,5.34,1.57,.08,cream,.15)
        for z,h in [(7.62,3.73),(12.46,3.21),(16.87,3.05),(21.1,2.96)]:
            f.panel(x,z,1.54,h,cream,.107)
            f.panel(x,z+.075,1.39,h-.15,room_window("567283",*f.pt(x,z)),.13)
            f.panel(x,z+h*.47,1.46,.085,cream,.16)
            f.box(x,z+h,1.79,.33,.34,cream,.1)
            f.box(x,z-.14,1.68,.35,.14,cream,.13)
            if m.detail:
                f.panel(x,z+.05,.044,h-.1,cream,.189)
                f.box(x,z+h+.33,1.89,.42,.1,"fff1d4",.13)
                for s in (-1,1):
                    f.box(x+s*.64,z-.32,.19,.28,.18,"d5bc9b",.12)


def plant(m):
    for side in (-1,1):
        for y,z,l in [(-25.15,26.6,10.6),(21.07,26.2,18.68)]:
            if side==1 or y<0:
                m.box(side*7.35,y,z,.25,l,.48,shade)
    for y in (-25.4,-23.4):
        m.box(-1.7,y,26.6,3,1.31,.34,metal("615e59"))
        m.box(-1.7,y,26.94,2.7,1.03,.13,glass("789198"))
    m.box(1.66,21.03,26.2,10.5,17.29,.08,"b28971")
    for x,y,w,d in [(-1,-10.1,4.6,2.13),(-2,4,2.1,2.4),(3.1,8,2.2,2.67),
                    (1,.5,1.8,2.85),(-5.6,20,2.4,4.2)]:
        m.box(x,y,31.1,w,d,1.09,metal("8a8981"),top="dedacf")
        for s in (-1,1):
            m.column(x+s*w*.24,y,32.19,min(w,d)*.21,.13,iron,12 if m.detail else 7)
            if m.detail:
                m.column(x+s*w*.24,y,32.32,.13,.05,shade,8)
    # Small cylindrical head at the edge of the Mercer deck.
    n = 16 if m.detail else 9
    m.box(-5.88,26.66,31.1,2.77,2.8,.46,iron)
    m.column(-5.88,26.66,31.56,1.34,2.87,"997453",n)
    if m.detail:
        for z in (31.67,32.32,33.29,34.21):
            m.column(-5.88,26.66,z,1.36,.072,iron,n)
    m.column(-5.88,26.66,34.43,1.34,.72,"b99470",n,.09)
