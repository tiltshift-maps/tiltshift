"""West 21st warehouse. Local +Y faces the loading apron."""
from art import brick, glass, metal, room_window

PLACE = dict(name="Manhattan Mini Storage — 510–520 West 21st Street",
             at=[-74.00610537, 40.74659496], angle=-28.887, group="building",
             view=[0, 3, 14, 19.25, 39, 160], detail=52, replace=[[0, 0, 5, 5]])

F = 13.935
W = 22.69
pitch = 2*W/7
stone = brick("d8d1c1")
trim = "ede5d4"
base = brick("474b58")
iron = metal("363a41")
zinc = metal("b7b9b4")
shade = "282b35"
gold = "edaf42"


def build(m):
    # The back follows the adjoining three roof polygons including the slight skew.
    rear = [(-W,-14.65), (-14.48,-14.65), (15.74,-14.68), (W,-14.68)]
    outline = rear + [(W,F), (-W,F)]
    jamb = pitch*1.5-.49
    m.prism(outline[:-1]+[(jamb,F),(jamb,5),(-jamb,5),(-jamb,F),(-W,F)],
            0,3.55,base,cap=False)
    m.box(0,(F+5)/2,3.55,2*jamb,F-5,.06,"888881",top=False)
    m.prism(outline,3.55,7.35,base,cap=False)
    m.prism(outline,7.35,25.5,stone,cap="505058")
    front = m.wall((W,F),(-W,F))
    loading(m, front)
    # Dark brick reveals run uninterrupted past the pale spandrels.
    for i in range(7):
        s = (i+.5)*pitch
        front.panel(s,7.35,1.31,16.57,shade,.045)
        for floor in range(6):
            z = 7.4+2.76*floor
            pane = room_window(("475462","596472","394959")[(floor+i*2)%3],
                               *front.pt(s,z))
            front.panel(s,z, .88,1.68,pane,.085)
            front.panel(s,z+1.74,.89,.92,stone,.09)
            if m.detail:
                front.panel(s,z+.79,.96,.075,iron,.13)
                front.box(s,z-.03,1.02,.16,.065,trim,.11)
                if i in (1,4):
                    front.panel(s,z+1.03,.51,.47,shade,.13)
                    for dz in (.1,.22,.34):
                        front.panel(s,z+1.03+dz,.46,.045,iron,.16)
        if m.detail:
            for d in (-.57,.57):
                front.box(s+d,7.35,.16,.16,16.62,brick("514a45"),.09)
    for i in range(8):
        s = min(2*W-.32,max(.32,i*pitch))
        w = .64 if i in (0,7) else .96
        front.box(s,7.35,w,.24,18.24,brick("c5beaf"),.12)
        front.box(s,25.59,w+.04,.29,.13,trim,.12)
        if m.detail:
            front.panel(s,19,.078,6.45,iron,.27)
            front.box(s,18.91,.24,.28,.19,iron,.32)
            front.box(s,7.2,.44,.34,.23,zinc,.27)
    for z,h,c in [(7.29,.1,iron),(23.94,.14,"827768"),(24.1,.24,trim),
                  (24.86,.23,brick("574e47")),(25.39,.14,trim)]:
        front.box(W,z,2*W,.13,h,c,.08)
    # Unlettered wall beside the elevated promenade.
    east = m.wall((W,-14.66),(W,F))
    east.panel(14.3,4.35,28.49,21.07,"bdcad0",.04)
    east.box(20,14.1,16.9,.18,.27,"a3b1b9",.12)
    if m.detail:
        for s in (4,14,24):
            east.box(s,25.25,.09,1.35,.09,iron,.71)
            east.box(s,25.1,.66,.28,.23,iron,1.3)
        east.panel(13.1,14.65,1.2,.52,iron,.09)
        for j in range(4):
            east.panel(13.1,14.69+.12*j,1.16,.04,zinc,.12)
    roof(m)


def loading(m, f):
    # Drive-through openings, pale reveals and raised dock behind the street wall.
    m.box(0,9.5,.08,18.4,8.94,.1,"686771")
    m.box(0,6,.18,18.4,1.9,.74,"93918c")
    m.box(0,6.97,.77,18.4,.08,.15,gold)
    for x in (-pitch/2,pitch/2):
        m.box(x,9.47,0,.98,8.93,3.55,"b8b5aa")
        m.box(x,F-.32,0,1,.67,3.55,base)
        m.box(x,F-.7,.17,1.16,1.38,.18,gold)
    for x in (-pitch,0,pitch):
        m.box(x,5.1,.92,4.13,.12,2.6,shade)
        if m.detail:
            for j in range(6):
                m.box(x,5.18,1.15+.4*j,4,.04,.045,iron)
            m.box(x,10,3.38,5.5,.36,.15,zinc)
    f.box(W,3.6,5.55,.19,1.2,iron,.1)
    f.panel(W,3.71,5.32,.98,gold,.22)
    f.box(1.5*pitch,4,.31,1.28,4.18,iron,.65)
    if m.detail:
        for d in (-.17,.17):
            m.box(W-1.5*pitch+d,F+.68,4.25,.04,1.1,3.7,gold)
    for i in (0,1,5,6):
        s = (i+.5)*pitch
        if i==5:
            f.panel(s,.1,4.63,3.49,shade)
            for d in (-1.39,0,1.39):
                f.panel(s+d,.17,1.31,2.41,glass("77828a"),.08)
                f.panel(s+d,2.67,1.31,.81,zinc,.08)
            for d in (-1.18,1.18):
                f.panel(s+d,4.57,.94,1.64,trim)
                f.panel(s+d,4.64,.82,1.5,glass("324151"),.08)
                f.panel(s+d,5.34,.86,.07,trim,.12)
            if m.detail:
                for j in range(17):
                    f.panel(s-2+j*.25,.16,.05,2.38,iron,.13)
        else:
            for d in (-1.73,0,1.73):
                t = s+d
                f.panel(t,.55,1.4,5.86,shade)
                f.panel(t,1.76,1.31,2.51,room_window("394656",*f.pt(t,1.76)),.08)
                f.panel(t,4.38,1.31,1.92,iron,.08)
                if m.detail:
                    f.box(t,1.66,1.42,.2,.1,iron,.12)
                    for j in range(5):
                        f.panel(t-.56+j*.28,1.74,.06,2.55,iron,.16)


def roof(m):
    for y in (-14.49,13.76):
        m.box(0,y,25.5,45.36,.28,.21,trim)
    for x in (-22.54,22.54):
        m.box(x,-.36,25.5,.28,27.94,.21,trim)
    for x,y,w,d,h in [(-4.2,-3.95,4.6,7.18,6.3),(14.59,3.99,3.32,5.6,4.9)]:
        m.box(x,y,25.5,w,d,h-.17,brick("b7ac99"),top=False)
        m.box(x,y,25.5+h-.17,w+.22,d+.22,.17,"55565c")
        m.box(x,y+d/2,25.56,1.34,.13,2.34,iron)
        if m.detail:
            for dx in (-.77,.77):
                m.box(x+dx,y+d/2,25.55+h-1.47,.89,.1,.85,iron)
    for x in (-1.6,1,3.5,6,8.4):
        m.box(x,-3.9,25.5,.17,7.1,.19,zinc)
    for y in (-7.4,-.4,9.1):
        m.box(0 if y>0 else 3.4,y,25.5,38 if y>0 else 10.2,.14,.16,zinc)
    m.box(1,-4,25.5,2,4.17,1.42,zinc)
    for y in (-5,-3):
        m.column(1,y,26.92,.78,.1,iron,10)
    # Tank on a braced steel table
    for x in (3.9,6.4):
        for y in (-5.25,-2.75):
            m.box(x,y,25.5,.23,.23,3.15,iron)
        if m.detail:
            for sign in (-1,1):
                m.beam((x,-4+sign*1.25,25.7),(x,-4-sign*1.25,28.54),.075,iron)
    m.box(5.15,-4,28.65,3.5,3.5,.23,iron)
    m.column(5.15,-4,28.88,1.65,3.84,"ac8661",16)
    for z in (29.11,30.26,31.41,32.56):
        m.column(5.15,-4,z,1.69,.09,iron,16)
    m.column(5.15,-4,32.72,1.8,.91,"c4a683",16,upper=.09)
    if m.detail:
        for x in (-19,19):
            m.box(x,11.5,25.5,.14,5,.16,zinc)
        for x,y in [(-22,13),(-22,-13),(22,13),(21,-13)]:
            m.box(x,y,25.5,.16,.16,2.28,iron)
            for d in (-.37,.37):
                m.box(x+d,y,26.16,.27,.31,1.53,zinc)
        for x in (-16,-10,0,6):
            m.column(x,4,25.5,.2,.66,iron,8)
            m.column(x,4,26.16,.33,.13,zinc,8)
