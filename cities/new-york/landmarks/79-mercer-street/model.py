"""Cleverdon & Putzel loft. Local x runs up Mercer, y into the block."""
from art import brick, glass, metal, room_window

PLACE = dict(name="79 Mercer Street", group="building",
             at=[-74.00039031, 40.72286876], angle=57.276072,
             view=[0, -10, 13.7, 20.37, 41, -73], replace=[[0, 0, 2, 2]])

PLAN = [(-3.8593, -13.1738), (3.8541, -13.1738), (3.8599, 12.9123),
        (3.8599, 13.1732), (-3.8534, 13.1733), (-3.8542, 9.356)]
F = -13.174
CREAM = "ebdfc7"
STONE = "c9b699"
IRON = metal("ad9b83")
FRAME = "655746"
LEVELS = [(5.42, 3.32), (9.95, 2.67), (13.76, 2.53),
          (17.40, 2.34), (20.86, 1.94)]


def build(m):
    m.prism(PLAN, 0, 24.55, brick("905c4b"), cap="e6e1d5")
    front = m.wall(*PLAN[:2])
    front.panel(3.857, 0, 7.71, 9.45, CREAM, .02)
    front.panel(3.857, 9.45, 7.71, 14.75, brick("c29572"), .02)

    def trim(x, z, width, height, depth, paint=CREAM):
        if not m.detail and depth <= .18:
            front.panel(x+3.859, z, width, height, paint, depth)
        else:
            m.box(x, F-depth/2, z, width, depth, height, paint)

    # Two paired doors flanking a deep display light, with separate transoms.
    for x in (-2.18, 2.18):
        for dx in (-.435, .435):
            trim(x+dx, .78, .64, 2.05, .08, glass("425864"))
            if m.detail:
                trim(x+dx, .16, .66, .49, .08, STONE)
                trim(x+dx, .21, .56, .39, .11)
                trim(x+dx*.25, .96, .045, .49, .16, FRAME)
        trim(x, 3.14, 1.61, .76, .08, glass("627680"))
    trim(0, .08, 2.44, .34, .09, FRAME)
    trim(0, .49, 2.42, 2.13, .08, glass("536b76"))
    trim(0, 2.71, 2.42, 1.22, .08, glass("364652"))
    for x in (-3.50, -1.32, 1.32, 3.50):
        w = .54 if abs(x)>2 else .19
        trim(x, 0, w, 4.15, .23)
        if m.detail:
            for z,h in [(.18,.66),(1.09,1.1),(2.42,1.46)]:
                trim(x, z, w*.76, h, .26, STONE)
                trim(x, z+.04, w*.59, h-.08, .30)
            for z in (.88,3.96):
                trim(x, z, w+.08, .13, .36)
    for z,h,d,c in [(4.1,.18,.32,STONE),(4.28,.81,.20,CREAM),
                    (5.09,.16,.39,STONE),(5.25,.12,.48,CREAM),
                    (9.02,.32,.23,STONE),(9.34,.15,.37,CREAM),
                    (9.49,.12,.27,FRAME),(9.61,.17,.36,CREAM),
                    (16.78,.22,.18,CREAM),(20.18,.16,.24,STONE),
                    (20.34,.24,.32,CREAM),(23.54,.16,.28,CREAM),
                    (23.70,.49,.24,STONE),(24.19,.18,.68,CREAM),
                    (24.37,.18,.76,STONE)]:
        trim(0,z,7.70,h,d,c)
    for x in (-3.59,-1.77,0,1.77,3.59):
        trim(x,5.37,.35 if abs(x)>3 else .18,3.65,.23)
        if m.detail:
            trim(x,5.42,.37,.19,.29,STONE)
            trim(x,8.80,.38,.16,.31,STONE)
            trim(x,5.68,.065,3.08,.26,STONE)
    for x in (-3.46,-1.13,1.13,3.46):
        w = .77 if abs(x)>3 else .49
        trim(x,9.78,w,10.38,.13,brick("c99c78"))
        for z in (10,13.76,17.40):
            trim(x,z,w,.13,.17,CREAM)
        if m.detail:
            trim(x,19.83,w+.07,.23,.20,STONE)

    for k,(z,h) in enumerate(LEVELS):
        arches = k==4
        bays = (-2.65,-.885,.885,2.65) if k==0 else (-2.25,0,2.25)
        for x in bays:
            w = 1.43 if k==0 else 1.52
            pane = room_window("455966" if k%2 else "516774", x,F,z)
            trim(x,z-.06,w+.2,h+.1,.095,FRAME)
            front.panel(x+3.859,z,w,h,pane,.12)
            trim(x,z+h*.51,w+.03,.075,.16,FRAME)
            if k:
                trim(x,z-.16,w+.25,.15,.25,STONE)
                if not arches:
                    trim(x,z+h+.04,2.26,.29,.18,CREAM)
            if arches:
                # Shallow segment heads with two rings of voussoirs.
                def point(i, r, out):
                    t = i/4-1
                    return (x+t*r,F-out,z+h+.33*(1-t*t)+(r-.76)*.86)
                for i in range(8):
                    a,b = point(i,.76,.12), point(i+1,.76,.12)
                    m.quad((a[0],a[1],z+h),(b[0],b[1],z+h),b,a,pane)
                    for r,s,c in ((.76,.86,FRAME),(.86,1.01,"a36e51"),(1.01,1.07,STONE)):
                        m.quad(point(i,r,.14),point(i+1,r,.14),
                               point(i+1,s,.14),point(i,s,.14),c)
            if m.detail:
                for side in (-1,1):
                    trim(x+side*(w/2+.05),z,.085,h,.18,STONE)
                if x>=0 and k in (1,2,3):
                    trim(x,z,.048,h,.17,FRAME)
    if m.detail:
        for i in range(20):
            trim((i-9.5)*.388,23.79,.14,.40,.54)
            trim((i-9.5)*.388,23.99,.19,.20,.63,STONE)
    escape(m)
    returns(m)
    roof(m)


def escape(m):
    rail = metal("bba98c")
    for k,(sill,_) in enumerate(LEVELS):
        z = sill-.22
        left = -1.95 if not k else -1.02
        right = 3.24
        width = right-left
        x = (left+right)/2
        if m.detail:
            for y in (F-.31,F-1.36):
                m.box(x,y,z-.1,width,.07,.10,IRON)
            for j in range(12):
                m.box(x,F-.385-j*.082,z-.048,width,.045,.048,IRON)
            for dx in (-.36,0,.36):
                m.box(x+width*dx,F-.84,z-.10,.06,1.01,.052,IRON)
        else:
            m.box(x,F-.84,z-.1,width,1.11,.10,IRON)
        for h in (.12,1.02):
            m.box(x,F-1.38,z+h,width,.052,.052,rail)
        count = round(width/.20) if m.detail else 3
        for j in range(count+1):
            m.box(left+j*width/count,F-1.38,z,.037,.04,1.03,rail)
        for end in (left,right):
            m.box(end,F-.84,z+1.02,.047,1.1,.05,rail)
            if m.detail:
                for i in range(5):
                    m.box(end,F-.37-i*.20,z,.04,.04,1.02,rail)
                m.beam((end,F-.16,z-.89),(end,F-1.32,z-.09),.045,IRON,4)
        rise = (LEVELS[k+1][0]-.22 if k<4 else 24.55)-z
        for y in (F-.51,F-1.21):
            m.beam((.06,y,z),(2.49,y,z+rise),.072,IRON,4)
            if m.detail:
                m.beam((.06,y,z+.87),(2.49,y,z+rise+.87),.03,rail,4)
        if m.detail:
            for j in range(1,16):
                m.box(.06+2.43*j/16,F-.86,z+rise*j/16,.19,.73,.047,IRON)
                if j%2==0:
                    m.box(.06+2.43*j/16,F-1.21,z+rise*j/16,.032,.032,.88,rail)
    m.box(2.6,F-.51,24.47,1.16,1.33,.08,IRON)
    for x in (2.06,3.14):
        m.box(x,F-.5,25.38,.05,1.32,.05,rail)
        for y in (F-1.13,F+.12):
            m.box(x,y,24.55,.05,.05,.83,rail)


def returns(m):
    side = m.wall(PLAN[1],PLAN[2])
    back = m.wall(PLAN[3],PLAN[4])
    for wall,bays in [(side,(3.1,8.7,12,19.8,22.7)),(back,(1.46,3.86,6.26))]:
        for k,(z,h) in enumerate(LEVELS):
            for s in bays:
                w = .96 if wall is side else 1.35
                h1 = min(h,2.23)
                wall.panel(s,z,w+.22,h1+.22,"633e34",.04)
                wall.panel(s,z+.11,w,h1,room_window("40535e",*wall.pt(s,z)),.07)
                if m.detail:
                    wall.box(s,z,w+.28,.20,.12,STONE,.09)
                    wall.panel(s,z+h1*.55,w,.065,FRAME,.095)
                    if wall is side and s in (3.1,19.8):
                        wall.box(s,z+.15,.85,.48,.39,IRON,.27)
                        wall.panel(s,z+.21,.69,.25,"504d48",.53)


def roof(m):
    for x in (-3.73,3.73):
        m.box(x,0,24.55,.21,26.32,.32,STONE,top=CREAM)
    m.box(0,13.04,24.55,7.24,.22,.32,STONE)
    # Pale membrane with a dark curb light and low servicework.
    m.box(2,1.55,24.55,2.07,2.28,.29,FRAME)
    m.box(2,1.55,24.84,1.87,2.07,.13,glass("71838a"))
    if m.detail:
        for x in (1.55,2,2.45):
            m.box(x,1.55,24.97,.06,2.08,.05,IRON)
    for x,y,w,d,h in [(-2.52,-7.6,1.89,3.1,1.24),(-2.65,6,1.21,1.6,.71),
                       (2.68,-9.85,1.34,2.42,.85)]:
        m.box(x,y,24.55,w,d,h,"998d80",top="c7beb1")
        if m.detail:
            m.column(x,y,24.55+h,.38,.08,FRAME,10)
            m.column(x,y,24.63+h,.28,.035,IRON,10)
    m.box(-3.2,-1,24.55,.38,9.96,.32,IRON)
