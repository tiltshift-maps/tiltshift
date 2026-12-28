"""Buchman & Fox's through-block warehouse, after residential conversion."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="36 Laight Street", group="building",
             at=[-74.00743251, 40.72223348], angle=-7.32,
             replace=[[0, 0, 1.2, 1.2]],
             buildingCut=[[(-3.374,-26.27),(-3.08,-26.27),(-3.08,2.05),(-3.376,2.05)],
                          [(-2.816,6.04),(-2.52,6.04),(-2.52,26.45),(-2.818,26.45)]],
             view=[0,-23,14,19.88,63,-4])

PLAN = [(-3.374,-26.271),(3.267,-26.271),(3.266,-9.214),(2.765,-9.214),
        (2.764,3.524),(3.264,3.524),(3.262,27.308),(-2.819,27.308),
        (-2.816,4.709),(-3.377,4.709)]
cream = brick("d6c6ae")
stone = ashlar("d5c3aa")
trim = "ead9bf"
shadow = "877464"
iron = metal("323039")
slate = metal("637580")
tar = "827d76"


def pediment(m, wall, z, rise, depth):
    w = wall.length
    a,b,c = wall.pt(0,z),wall.pt(w,z),wall.pt(w/2,z+rise)
    d,e,f = [wall.pt(s,h,-depth) for s,h in [(0,z),(w,z),(w/2,z+rise)]]
    m.tri(a,b,c,stone)
    m.tri(e,d,f,stone)
    m.quad(a,c,f,d,trim)
    m.quad(c,b,e,f,trim)


def frontage(m, wall, laight):
    w = wall.length
    mid = w/2
    pitch = w*.27
    wall.panel(mid,0,w,4.36,stone,.025)
    wall.panel(mid,0,3*pitch,3.47,iron,.064)
    for j in range(3):
        s = mid+(j-1)*pitch
        # The lobby's fixed west light, double doors and high transoms.
        single = j == 0 if laight else j != 0
        wall.panel(s,0,pitch-.09,3.24,slate,.092)
        wall.panel(s,2.54,pitch-.19,.66,glass("253240"),.13)
        for side in ([0] if single else [-1,1]):
            x = s+side*pitch*.22
            wall.panel(x,.68 if single else .51,pitch*(.76 if single else .37),
                       1.59 if single else 1.82,glass("344652"),.14)
            if m.detail:
                wall.panel(x,.12,pitch*(.75 if single else .35),.29,"50606a",.14)
                if side:
                    wall.box(x-side*pitch*.14,.85,.042,.08,.44,metal("b59b70"),.19)
        if j:
            wall.box(s-pitch/2,0,.14,.22,3.44,slate,.11)
            wall.box(s-pitch/2,3.19,.24,.27,.16,slate,.12)
    wall.box(mid,3.45,3*pitch+.1,.24,.16,trim,.10)
    if m.detail:
        wall.box(mid,3.78,.23,.18,.23,iron,.10)
        wall.panel(mid,3.82,.14,.14,"e3c995",.22)
        for edge in (.35,w-.35):
            wall.box(edge,0,.69,.18,.35,"b39e88",.08)
    # Progressively shorter loft floors with a keyed second storey.
    for level,(z,h) in enumerate([(4.68,2.33),(8.38,2.14),(11.89,2.12),
                                   (15.37,2.10),(18.82,2.09),(22.42,2.03)]):
        for j in range(3):
            s = mid+(j-1)*pitch
            span = pitch*.72
            tint = room_window(("435362","364553","50606b")[(level*2+j)%3],*wall.pt(s,z))
            wall.panel(s,z,span,h,iron,.045)
            wall.panel(s,z+.09,span-.15,h-.18,tint,.084)
            wall.panel(s,z+h*.46,span,.105,iron,.12)
            wall.box(s,z-.12,span+.18,.21,.12,"b39f88",.075)
            if m.detail:
                for sign in (-1,1):
                    wall.panel(s+sign*(span-.15)/6,z+.09,.035,h-.18,iron,.12)
                    if not level:
                        wall.panel(s+sign*(span/2+.088),z,.15,h,stone,.045)
                r = span/2
                top = z+h
                m.quad(wall.pt(s-r,top,.055),wall.pt(s+r,top,.055),
                       wall.pt(s+r+.15,top+.36,.055),wall.pt(s-r-.15,top+.36,.055),trim)
                if not level:
                    wall.box(s,top,.29,.18,.49,stone,.08)
    for z in (4.08,7.76,21.78,25.29):
        wall.box(mid,z,w,.26,.11,shadow,.095)
        wall.box(mid,z+.11,w,.38,.16,trim,.12)
        if m.detail and z>20:
            for i in range(25):
                wall.box((i+.5)*w/25,z-.12,.135,.15,.14,stone,.065)
    wall.box(mid,25.56,w,.28,.83,cream,-.14)
    wall.box(mid,26.39,w,.36,.115,trim,-.14)
    pediment(m,wall,26.505,.53,.28)


def build(m):
    m.prism(PLAN,0,25.8,brick("ad9177"),cap=tar)
    for i in (0,6):
        wall = m.wall(PLAN[i],PLAN[i+1])
        wall.panel(wall.length/2,4.35,wall.length,21.38,cream,.012)
        frontage(m,wall,i==0)
    # Parapets turn in along the two offset party walls.
    for i in (1,2,3,4,5,7,8,9):
        wall=m.wall(PLAN[i],PLAN[(i+1)%len(PLAN)])
        wall.box(wall.length/2,25.8,wall.length,.17,.38,"a89581",-.09,top="c5b8a7")
    # Light court returns inside the eastern notch
    court=m.wall(PLAN[3],PLAN[4])
    for z in (4.8,8.4,11.9,15.4,18.9,22.4):
        for s in (2.2,4,9.6,11.4):
            court.panel(s,z,1.08,1.85,iron)
            court.panel(s,z+.09,.93,1.68,room_window("495661",*court.pt(s,z)),.08)
            if m.detail:
                court.panel(s,z+.9,1.08,.08,iron,.12)
                court.box(s,z-.12,1.18,.16,.12,stone,.07)
    # Four raised planes from the registered survey, including the
    # stepped headhouse at Vestry and the lower long southern enclosure.
    for x,y,w,d,h in [(-1.38,-23.97,3.98,4.60,29.8),(-1.08,-11.82,2.76,7.96,28.5),
                      (1.96,16.15,2.59,3.6,28.8),(1.56,20.25,3.39,4.6,31.1)]:
        m.box(x,y,25.8,w,d,h-25.96,brick("b9a28a"),top=False,bottom=False)
        m.box(x,y,h-.16,w,d,.16,shadow,top="948e85")
        if m.detail:
            face=m.wall((x-w/2,y-d/2),(x+w/2,y-d/2))
            for j in range(5):
                face.panel(w*.53,h-1.23+j*.13,.85,.08,iron,.06)
    pediment(m,m.wall((-3.37,-26.27),(.61,-26.27)),29.8,.42,.3)
    for x,y,w,d in [(.25,9,5.45,9),(-.15,-2,5.6,10.5)]:
        m.box(x,y,25.8,w,d,.13,"85715e",bottom=False)
        if m.detail:
            for i in range(1,16):
                m.box(x,y-d/2+d*i/16,25.93,w,.033,.024,"665749")
    for x,y in [(-1.5,19),(-1.5,21),(1.8,-22),(1.8,-19.9),(.8,1.8)]:
        m.box(x,y,25.81,1.26,1.55,.82,slate,top="bab9ad")
        m.column(x,y,26.63,.47,.08,iron,10)
        if m.detail:
            m.column(x,y,26.71,.16,.08,slate,8)
    for x in (-1.85,-.52,.81,2.14):
        m.box(x,25.36,25.8,.91,1.06,.57,"b3aca0",top="d5cfc0")
        m.column(x,25.36,26.37,.29,.13,iron,8)
