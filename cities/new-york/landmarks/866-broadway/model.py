"""Broadway row house with a low shop extension under the terrace."""
from art import along, brick, glass, metal, room_window, brass

# North to south along Broadway when viewed from across the street.
N = (-12.7854, 5.8494)
S = (-14.0023, -1.6000)
SE = (11.4083, -5.7514)
NE = (15.2974, 1.2596)
joint = (-12.2458, 5.7612)
north = along(joint, NE, (1.65-joint[0])/(NE[0]-joint[0]))
south = along(S, SE, (.65-S[0])/(SE[0]-S[0]))

PLACE = dict(name="866 Broadway", group="building", at=[-73.98993497, 40.73738735],
             view=[-10, 1.6, 8.4, 20.55, 63, 88],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[joint, along(joint, S, .131), along(NE, SE, .131), NE]])

cream = "f5ecd9"
shadow = "b6a593"
stone = "a57e73"
iron = metal("52494a")
roof = "b6b2a9"


def build(m):
    front = m.wall(N, S)
    back = m.wall(south, north)
    L = front.length
    # Continuous base and narrower upper volume, one shared terrace edge.
    m.prism([N, S, SE, NE, joint], 0, 6.4, brick("995848"), cap=False)
    m.cap([south, SE, NE, north], 6.4, "877569")
    m.prism([N, S, south, north, joint], 6.4, 15.76, brick("995848"), roof)
    front.panel(L/2, 3.94, L, 11.82, brick("ba6856"), .022)

    # Diminishing two-over-two sash, projecting stone caps and thin drips.
    for z, h, sky in [(4.38, 2.72, "52616a"), (8.77, 2.04, "79919c"),
                      (12.23, 1.42, "8d9eaa")]:
        for i in range(3):
            x = L*(i+.5)/3
            pane = room_window(sky, *front.pt(x, z+h*.5))
            front.panel(x, z, 1.19, h, "624842", .052)
            front.panel(x, z+.045, 1.105, h-.09, cream, .07)
            front.panel(x, z+.12, .961, h-.24, pane, .085)
            front.panel(x, z+h*.5, 1, .065, "dfd9cb", .115)
            front.box(x, z-.10, 1.28, .21, .11, stone, .095)
            front.box(x, z+h, 1.34, .19, .19, stone, .08)
            if m.detail:
                front.panel(x, z+.1, .027, h-.2, cream, .114)
                front.box(x, z+h+.16, 1.43, .25, .052, "c09582", .11)
                for dx in (-.54, .54):
                    front.box(x+dx, z+.04, .055, .094, h-.08, cream, .094)
    # Frieze, bed mould, dentils, corona and pale metal coping.
    for z, d, h, tint in [(14.12,.16,.45,cream),(14.57,.23,.09,shadow),
                          (14.66,.14,.22,"9e8879"),(14.88,.56,.14,cream),
                          (15.02,.42,.24,"e5d8c3"),(15.26,.50,.13,cream),
                          (15.39,.59,.15,"efe5d4"),(15.54,.67,.10,metal("cecac2")),
                          (15.64,.23,.46,"bfb6aa")]:
        front.box(L/2, z, L, d, h, tint, d/2-.012)
    if m.detail:
        for i in range(54):
            front.box((i+.5)*L/54, 14.66, .083, .28, .22, cream, .17)
        for x in (.063, L-.063):
            m.column(*front.xy(x,.119), 3.77, .058, 10.53, iron, 8)
            front.box(x,14.14,.12,.43,.74,shadow,.22)

    # Three cafe bays plus a separate apartment entrance at the south jamb.
    front.panel(L/2, 0, L, 3.89, "eadbcb", .04)
    for x,w in [(1.20,1.78),(3.24,1.80),(5.29,1.78),(6.91,.84)]:
        door = x in (3.24,6.91)
        off = .065 if x == 6.91 else .14
        frame = "c2b29d" if x == 6.91 else cream
        front.panel(x, .02, w+.09, 3.32, frame, off)
        front.panel(x, 2.68, w, .58, glass("40515b"), off+.022)
        front.panel(x,.59,w-(.22 if door else 0),1.80 if door else 1.99,
                    glass("354650"), off+.022)
        if door:
            front.panel(x,.015,.024,2.58,iron,off+.04)
            if x==3.24:
                front.panel(x,.57,.26,1.93,cream,off+.038)
            if m.detail:
                for dx in ((-.083,.083) if x==3.24 else (-.31,)):
                    front.box(x+dx,1.02,.034,.077,.42,brass("b89352"),off+.07)
        if m.detail:
            for k in (-1,1) if x == 3.24 else (0,):
                span = w/2 if k else w
                u=x+k*w/4
                front.panel(u,.097,span-.13,.38,shadow,off+.022)
                front.panel(u,.126,span-.19,.32,frame,off+.04)
    for x in (.17,2.22,4.26,6.33,7.435):
        front.box(x,0,.21,.29,3.34,cream,.154)
        if m.detail:
            front.box(x,.02,.24,.34,.32,"dfcfbd",.176)
            front.box(x,3.19,.27,.35,.10,cream,.176)
            if x in (.17,6.33):
                front.panel(x,.43,.124,2.69,shadow,.308)
                for j in range(9):
                    front.box(x,.53+j*.29,.081,.048,.18,cream,.322)
    for z,d,h,c in [(3.30,.32,.41,"eddfcf"),(3.71,.44,.1,cream),
                    (3.81,.31,.12,shadow),(3.93,.48,.11,cream),
                    (4.04,.34,.08,metal("b5aaa0"))]:
        front.box(L/2,z,L,d,h,c,d/2)
    front.box(3.24,3.35,1.85,.07,.31,"d6b6c4",.35)

    for z,h in [(6.47,2.47),(9.77,1.93),(12.73,1.56)]:
        for i in range(3):
            x=back.length*(i+.5)/3
            w=1.85 if z<7 else 1.18
            back.panel(x,z,w,h,iron)
            back.panel(x,z+.09,w-.16,h-.18,room_window("536571",*back.pt(x,z)),.063)
            if m.detail:
                back.panel(x,z,.055,h,iron,.09)
                back.box(x,z-.09,w+.14,.24,.1,stone,.08)

    # Copings inside the party lines and enclosure around the lower deck.
    for a,b in [(S,south),(north,N),(south,north)]:
        edge=m.wall(a,b)
        edge.box(edge.length/2,15.76,edge.length,.17,.34,"ae9f93",-.09)
    for a,b in [(south,SE),(SE,NE),(NE,north)]:
        edge=m.wall(a,b)
        edge.box(edge.length/2,6.4,edge.length,.19,1.02,brick("8a5242"),-.10)
        edge.box(edge.length/2,7.42,edge.length,.22,.08,roof,-.11)
    if m.detail:
        for j in range(13):
            m.box(*front.xy(3.78,-15.25-j*.76),6.405,7.04,.026,.018,
                  "695950",front.angle)
    # Low roof lights and utility curb below coping height.
    for x,y,w,d in [(2.65,4.6,.87,1.24),(5.9,11.8,1.14,1.48)]:
        m.box(*front.xy(x,-y),15.76,w,d,.19,iron,front.angle)
        m.box(*front.xy(x,-y),15.95,w-.14,d-.14,.09,glass("657783"),front.angle)
    m.box(*front.xy(.89,-10.3),15.76,1.12,2.24,.32,metal("d4cfc3"),front.angle)
    if m.detail:
        for y in (9.83,10.79):
            m.column(*front.xy(.89,-y),16.08,.37,.02,iron,12)
