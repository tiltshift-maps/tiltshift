"""36 Gramercy Park East. Local X runs from the park towards the rear."""
from art import ashlar, brick, metal, glass, room_window

PLACE = dict(name="36 Gramercy Park East", at=[-73.98495869, 40.7375724],
             angle=-28.98, group="building", view=[-2, 0, 25, 19.22, 61, 128],
             detail=52, replace=[[0, 0, 2, 2]])

# The first run meets the registered edge at No. 34.
PLAN = [(-9.75,-13.23),(-1.03,-13.23),(-1.03,-11.17),(2.38,-11.17),
        (2.38,-12.51),(8.94,-12.51),(8.94,-.41),(8.09,-.41),
        (8.09,12.89),(2.67,12.89),(2.66,12.22),(1.67,11.44),
        (-1.49,11.44),(-1.49,12.89),(-9.75,12.89),(-9.75,3.59),
        (-2.32,3.59),(-2.32,-2.94),(-9.75,-2.94)]
UPPER = [(-8.9,11.8),(-8.9,4.52),(-1.3,4.52),(-1.3,-3.7),
         (-8.8,-3.7),(-8.8,-11.2),(-2.86,-11.2),(-2.86,-9.92),
         (1.98,-10.02),(3.32,-11.28),(5.48,-11.3),(5.45,-5.32),
         (8.9,-5.31),(8.9,-.46),(8.05,-.46),(8.05,2.38),
         (3.02,2.41),(3.02,5.91),(7.52,5.9),(7.47,9.09),
         (2.38,9.13),(2.34,10.61),(-2.44,10.6),(-2.46,11.81)]
IVORY = ashlar("f1e9d9")
TRIM = "fff6df"
SHADE = "b4a796"
SASH = "514b46"
SLATE = "55545a"


def oriel(m, wall, s, width):
    # Three angled lights rise together from a projecting sill.
    half = width*.49
    pts = [wall.xy(s-half,.08), wall.xy(s-.51,.58),
           wall.xy(s+.51,.58), wall.xy(s+half,.08)]
    for j in range(3):
        face = m.wall(pts[j],pts[j+1])
        w = face.length
        face.panel(w/2,12.1,w,21.7,IVORY,0)
        if m.detail:
            face.box(w/2,12.03,w,.19,.25,TRIM)
            face.box(w/2,33.72,w,.16,.18,TRIM)
        for i in range(6):
            z = 12.38+i*3.55
            paint = room_window("526479", *wall.pt(s,z))
            face.panel(w/2,z,w-.14,2.24,paint,.045)
            if m.detail:
                face.panel(w/2,z+1.19,w-.13,.085,SASH,.08)
                face.panel(w/2,z+2.39,w-.15,.83,SHADE,.04)
                face.panel(w/2,z+2.47,w-.27,.67,TRIM,.07)
                x = w/2
                m.quad(face.pt(x-.21,z+2.8,.1),face.pt(x,z+2.54,.1),
                       face.pt(x+.21,z+2.8,.1),face.pt(x,z+3.08,.1),SHADE)
    m.cap(pts,33.8,SHADE)


def elevation(m, wall, entrance, front):
    w = wall.length
    mid = w/2
    wall.panel(mid,0,w,45.4,IVORY)
    wall.panel(mid,0,w,1.46,ashlar("a5998e"),.06)
    for z,h,d in [(1.43,.16,.24),(8.2,.24,.32),(11.8,.36,.45),
                  (37.32,.32,.41),(44.62,.33,.47),(45.14,.27,.55)]:
        wall.box(mid,z,w,d,h,TRIM,d/2)
    for s in (w*.27,w*.73):
        bw = min(w*.34,2.73)
        if not entrance:
            for j in (-1,0,1):
                wall.panel(s+j*.68,.25,.5,.93,SASH,.09)
        for i,z in enumerate((1.77,5.45,8.75)):
            if entrance and i == 0:
                continue
            paint = room_window("485867",*wall.pt(s,z))
            if i == 2:
                for sign in (-1,1):
                    wall.arch(s+sign*bw*.234,z,bw*.4,2.52,paint,.13,6)
                    if m.detail:
                        wall.arch(s+sign*bw*.234,z-.06,bw*.46,2.75,SHADE,.08,6)
            else:
                for j in (-1,0,1):
                    wall.panel(s+j*bw*.309,z,bw*.253,2.23,paint,.11)
                if m.detail:
                    wall.box(s,z-.13,bw,.22,.15,TRIM,.14)
                    if i == 0:
                        for j in range(-2,3):
                            wall.panel(s+j*bw*.17,4.28,.22,.72,SHADE,.08)
        if front or entrance:
            oriel(m,wall,s,bw)
        else:
            for i in range(6):
                z = 12.38+3.55*i
                paint = room_window("596777",*wall.pt(s,z))
                for j in (-1,1):
                    wall.panel(s+j*.53,z,.88,2.27,paint,.1)
        wall.arch(s,33.92,bw*.92,3.04,room_window("46586b",*wall.pt(s,34)),.16,8)
        if m.detail:
            wall.arch(s,33.84,bw*1.08,3.45,TRIM,.09,10)
            wall.arch(s,33.87,bw,3.25,SHADE,.12,10)
            wall.panel(s,35.66,bw*.92,.12,SASH,.2)
            for j in (-1,1):
                wall.panel(s+j*.44,33.92,.09,1.75,SASH,.22)
        for z in (38.03,41.54):
            paint = room_window("485969",*wall.pt(s,z))
            for j in (-1,0,1):
                wall.panel(s+j*bw*.303,z,bw*(.37 if not j else .18),2.48,paint,.1)
            if m.detail:
                wall.panel(s,z+1.33,bw*.8,.09,SASH,.14)
                if z<40:
                    wall.panel(s,z+2.57,bw*.89,.8,SHADE,.08)
                    wall.panel(s,z+2.65,bw*.7,.6,TRIM,.12)
    for x in (.32,mid,w-.32):
        wall.box(x,12.16,.38,.24,25.16,TRIM,.14)
        wall.box(x,37.64,.46,.34,7,TRIM,.19)
        if front:
            wall.box(x,45.41,.49,.48,1.02,IVORY,.18)
            m.column(*wall.xy(x,.18),46.43,.31,.64,TRIM,4,.06)
    if m.detail:
        for j in range(16):
            x = w*(j+.5)/16
            wall.box(x,44.29,.21,.33,.33,SHADE,.22)
            wall.panel(x,11.48,.22,.3,SHADE,.1)
            wall.panel(x,45.49,.16,.53,TRIM,.22)
    wall.box(mid,45.41,w,.22,.65,IVORY,.07)


def entry(m,wall):
    c = wall.length/2
    for i in range(5):
        wall.box(c,.18*i,2.42,1.64-.28*i,.18,"9b3731",.99-.14*i)
    wall.panel(c,.9,2.26,3.03,metal("392d27"),.22)
    for sign in (-1,1):
        wall.panel(c+sign*.52,1.05,.89,2.7,glass("433c38"),.25)
        wall.arch(c+sign*2.38,1.77,.76,1.97,SASH,.19)
        wall.box(c+sign*1.29,.91,.24,.34,3.42,TRIM,.26)
        x,y = wall.xy(c+sign*2.42,3.22)
        m.box(x,y,0,.69,.69,1.2,IVORY)
        m.box(x,y,1.2,.82,.82,.19,TRIM)
        if m.detail:
            m.beam(wall.pt(c+sign*1.33,4,.39),wall.pt(c,5.13,.39),.13,TRIM,5)
            wall.box(c+sign*1.55,2.98,.24,.36,.5,metal("493931"),.41)
    m.tri(wall.pt(c-1.31,3.93,.23),wall.pt(c+1.31,3.93,.23),wall.pt(c,5.08,.23),SHADE)


def build(m):
    m.prism(PLAN,0,45.4,brick("c7b9a4"),"c3b9a9")
    walls = list(m.walls(PLAN))
    for k in range(14,19):
        elevation(m,walls[k],k==16,k in (14,18))
    entry(m,walls[16])
    for k,cols in {0:2,2:1,4:2,5:5,7:5,8:1,11:1,13:2}.items():
        wall = walls[k]
        for j in range(cols):
            s = wall.length*(j+.5)/cols
            for i in range(10 if k==0 else 0,12):
                z = 1.9+3.54*i
                wall.panel(s,z,1.13,2.02,room_window("555e64",*wall.pt(s,z)),.06)
                if m.detail:
                    wall.panel(s,z+1.13,1.14,.09,SASH,.1)
                    wall.box(s,z-.11,1.32,.19,.11,SHADE,.1)
    m.prism(UPPER,45.4,47.6,ashlar("c9bdab"),SLATE)
    for wall in m.walls(UPPER):
        wall.box(wall.length/2,47.6,wall.length,.14,.24,"ded5c6")
    for y in (-8.63,3.99):
        m.box(7.14,y,45.4,2.46,3.03,.64,"837f79")
        m.box(7.14,y,46.04,2.23,2.8,.18,glass("80929a"))
        if m.detail:
            for i in range(-2,3):
                m.box(7.14,y+i*.52,46.22,2.3,.08,.09,TRIM)
    m.box(5.18,-1.53,47.6,3.86,5.6,.82,"797778")
    for y,r in [(-2.48,1.53),(.48,1.07)]:
        m.column(5.18,y,48.42,r,2.59,metal("83776c"),12)
        m.column(5.18,y,51.01,r+.1,.67,metal("625e59"),12,.16)
        if m.detail:
            for z in (48.72,49.68,50.64):
                m.column(5.18,y,z,r+.05,.09,SLATE,12)
