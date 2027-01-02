"""The Whitman. Local +Y goes from the park to East 27th Street."""
from math import cos, sin, pi
from art import brick, metal, room_window

PLACE = dict(name="The Whitman", group="building", at=[-73.98681879, 40.74328157],
             angle=-29.076, view=[.23, -26, 11, 20.1, 62, 24],
             replace=[[0, 0, 2, 2]])

W = -4.681
red = brick("ab5847")
cream = "eadcc5"
trim = "cfba9f"
iron = metal("303436")
ledge = "a18e79"


def east(y):
    # Close to the standing Neptune Building wall, below its cornice.
    return 5.216 - .00082*y


def build(m):
    # Split the skin at each change of roof level, including the west court.
    def face(y, back=False, left=W):
        a, b = (left, y), (east(y), y)
        return m.wall(b, a) if back else m.wall(a, b)

    def strip(a, b, lo, hi, color):
        w = m.wall(a, b)
        w.panel(w.length/2, lo, w.length, hi-lo, color, 0)

    def tier(a, b, h, top, left=W, low=0, right=None):
        u, v = right or east(a), right or east(b)
        strip((left,b), (left,a), low, h, red)
        strip((u,a), (v,b), low, h, red)
        m.cap([(left,a), (u,a), (v,b), (left,b)], h, top)

    tier(-29.47,-26.31,17,"ccb397")
    tier(-26.31,-12.9,20,"60814a")
    tier(-12.9,-3.34,25.4,"938a81")
    tier(-3.34,7.44,5,"786e67",right=-2.92)
    tier(-3.34,7.44,20,"c4ac92",left=-2.92)
    tier(7.44,8.94,20,"c4ac92")
    tier(8.94,22.78,25.6,"918980")
    tier(22.78,29.47,20.4,"b69b83")
    strip((-2.92,-3.34),(W,-3.34),5,20,red)
    strip((W,7.44),(-2.92,7.44),5,20,red)

    def band(w,z,h,d,c):
        w.box(w.length/2,z,w.length,d,h,c,d*.47)

    def sash(w,s,z,width,h,cols,rows):
        pane = room_window("496171",*w.pt(s,z))
        w.panel(s,z,width,h,iron,.045)
        w.panel(s,z+.08,width-.16,h-.16,pane,.082)
        if m.detail:
            for j in range(1,cols):
                w.panel(s+width*(j/cols-.5),z,.045,h,iron,.116)
            for j in range(1,rows):
                w.panel(s,z+h*j/rows,width,.065 if 2*j==rows else .04,iron,.116)
            w.box(s,z-.075,width+.15,.21,.095,cream,.085)

    f = face(-29.47)
    L = f.length
    f.panel(L/2,0,L,4.95,"f1e6d6",0)
    f.panel(L/2,4.95,L,12.05,red,0)
    bays = [L/2+i*3.06 for i in (-1,0,1)]
    for i,s in enumerate(bays):
        bottom = .08 if i!=1 else .62
        f.arch(s,bottom,2.18,4.22-bottom,iron,.07,16)
        f.arch(s,bottom+.09,1.94,4.10-bottom-.09,
               room_window("374c51",*f.pt(s,bottom)),.11,16)
        f.panel(s,3.04,2.14,.14,iron,.16)
        if i!=1:
            f.panel(s,.08,.11,2.99,iron,.16)
            f.panel(s,2.58,2,.11,iron,.16)
        if m.detail:
            for j in range(1,8):
                a = pi*j/8
                m.beam(f.pt(s,3.12,.16),f.pt(s+.98*cos(a),3.12+.98*sin(a),.16),.025,iron)
            for j in (-1,1):
                if i!=1:
                    f.panel(s+j*.12,.95,.045,.49,"d4ab67",.2)
        for z,h in [(5.16,3.85),(10.19,3.08),(14.62,2.17)]:
            sash(f,s,z,1.82,h,3,4 if z<14 else 3)
        f.box(s,9.01,2,.15,.32,trim,.07)
        if m.detail:
            f.box(s,9, .5,.2,.36,cream,.09)
            for j in (-1,1):
                for k in range(6):
                    f.panel(s+j*(.34+k*.11),9.04,.034,.24,ledge,.16)

    for z,h,d,c in [(4.43,.44,.18,cream),(4.87,.12,.31,"fff1d5"),
                    (13.42,.12,.21,cream),(13.54,.53,.18,trim),
                    (14.09,.18,.35,ledge),(14.27,.16,.49,cream),
                    (16.87,.16,.24,trim)]:
        band(f,z,h,d,c)
    for j in range(4):
        s = L/2+(j-1.5)*3.06
        f.box(s,4.99,.6,.2,8.43,trim,.09)
        f.box(s,5,.75,.29,.22,cream,.14)
        f.box(s,13.1,.76,.32,.31,cream,.15)
        if m.detail:
            for k in range(-2,3):
                f.panel(s+k*.108,5.24,.051,7.85,cream,.206)
            f.panel(s,13.62,.31,.31,cream,.2)
        x,y = f.xy(s,-.17)
        m.box(x,y,17,.56,.48,.89,red)
        m.column(x,y,17.89,.1,.33,cream,8,.24)
        m.column(x,y,18.22,.25,.17,trim,8,.07)
        if m.detail:
            m.column(x,y,18.39,.065,.09,cream,6)
    if m.detail:
        for j in range(25):
            f.box(.24+j*(L-.48)/24,14.01,.14,.32,.23,trim,.2)
        for j in range(9):
            for k in range(4):
                f.panel(L/2+(k-1.5)*3.06,.28+j*.47,.85,.03,ledge,.035)
    m.box(.25,-29.32,17,L-.06,.24,.73,red)
    m.box(.25,-29.32,17.73,L-.06,.3,.09,cream)

    if m.detail:
        for s in bays:
            f.panel(s,17.11,2.39,.55,brick("924939"),.03)
            f.panel(s,17.16,2.28,.44,red,.069)
        for j in range(3):
            m.box(.25,-28.51+j*.8,17.012,9.39,.027,.018,ledge)

    # French doors on the staggered duplex terraces.
    for y,back,z,h in [(-26.31,False,17,20),(-12.9,False,20,25.4),
                       (-3.34,True,20,25.4),(8.94,False,20,25.6),
                       (22.78,True,20.4,25.6)]:
        w = face(y,back)
        w.panel(w.length/2,z,w.length,h-z,red,0)
        for s in bays:
            if y == -3.34 and s == bays[-1]:
                sash(w,s,z+1.05,1.8,2.78,4,4)
            else:
                sash(w,s,z+.14,2.33,min(3.69,h-z-.34),4,5)
        band(w,h-.13,.13,.19,iron)

    rear = face(29.47,True)
    rear.panel(rear.length/2,0,rear.length,20.4,brick("985443"),0)
    for i,s in enumerate(bays):
        sash(rear,s,.18,2.54,3.23,2,2)
        rear.panel(s,3.5,2.54,.64,iron)
        if m.detail:
            for j in range(5):
                rear.panel(s,3.55+j*.12,2.5,.04,"757878",.08)
        for z in (5.12,9.12,13.07,16.65):
            sash(rear,s,z,2.36,2.58,4,4)
    for z,d in [(4.39,.22),(19.45,.26),(19.68,.36),(20.32,.18)]:
        band(rear,z,.14,d,cream)
    court=m.wall((-2.92,7.44),(-2.92,-3.34))
    for z in (5.7,9.52,13.36,17.02):
        for s in (1.8,5.38,8.96):
            sash(court,s,z,1.82,2.39,2,3)

    # Rail around the drop into the light court.
    for z in (20.14,21.06):
        m.box(-2.84,2.09,z,.08,10.86,.08,iron)
        m.box(-3.72,7.51,z,1.83,.08,.08,iron)
    for j in range(11):
        m.box(-2.84,-3.23+1.07*j,20,.07,.07,1.07,iron)
    m.box(-4.58,7.51,20,.07,.07,1.07,iron)
    for y,z in [(-26.14,20),(29.28,20.4)]:
        for t in (.15,1.03):
            m.box(.23,y,z+t,9.68,.08,.08,iron)
        for j in range(17 if m.detail else 5):
            m.box(-4.52+9.5*j/(16 if m.detail else 4),y,z,.055,.055,1.05,iron)
    for y,z in [(-25.64,20),(-17,20),(8.18,20),(28.76,20.4)]:
        for x in (-3.61,4.11):
            m.box(x,y,z,1.6,.64,.47,"825744")
            m.box(x,y,z+.47,1.68,.72,.38,"466342")
            if m.detail:
                for j in (-1,0,1):
                    m.column(x+j*.49,y,z+.76,.36,.39 if j else .56,
                             "5e7b42" if j else "52723c",7,.19)
    for y,z,w,d in [(-6.26,25.4,2.86,5.84),(15.62,25.6,2.78,5.22)]:
        m.box(W+w/2,y,z,w,d,28.2-z,brick("905646"))
        m.box(W+w/2,y,28.2,w,d,.1,"c5bdb0")
        for off in (-1.35,1.35):
            m.box(2.8,y+off,z,1.72,2.14,.64,metal("abaeaa"))
            m.column(2.8,y+off,z+.64,.64,.08,iron,10)
            if m.detail:
                m.column(2.8,y+off,z+.72,.16,.055,"b4b7b3",8)
