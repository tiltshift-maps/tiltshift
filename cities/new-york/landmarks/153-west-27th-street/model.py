"""Chelsea loft building. Local x follows West 27th toward Sixth Avenue."""
from art import brick, metal, glass, room_window

PLACE = dict(name="153 West 27th Street", at=[-73.99302635, 40.74653003],
             angle=-28.96974, group="building", view=[0, -3, 27, 19.05, 43, -10],
             detail=58, replace=[[0, 0, 4, 4]])

L, R, F = -15.16, 14.42, -13.512
PLAN = [(L,F), (R,F), (R,10.29), (12.25,10.29), (12.25,15.79),
        (-1.68,15.79), (-1.68,10.23), (L,10.23)]
STONE, LIGHT, SHADOW = "c8b8a4", "ebdecb", "968575"
IRON, BRONZE = metal("393636"), metal("785441")
MEMBRANE = "dfdacb"


def build(m):
    buff = brick("c2b4a2")
    red = brick("926454")
    for i, a in enumerate(PLAN):
        b = PLAN[(i+1)%8]
        w = m.wall(a,b)
        w.panel(w.length/2, 0, w.length, 45.8, buff if i == 0 else red, 0)
        if i in (2,6):
            for j in range(11):
                for s in ([1] if i == 2 else [1.5,3,5,6.5,9,10.5,12]):
                    sash(w,s,5.4+j*3.58,1.1,2.1)
        if i == 1:
            for j in range(8):
                for s in (5.9,13.8,17.7):
                    sash(w,s,17.3+j*3.46,1.36,2.16)
                    if m.detail and s == 5.9 and j in (0,2,3,6):
                        cooler(w,s,18.95+j*3.46)
        if i in (3,5):
            for j in range(9):
                sash(w,2.6,12.7+j*3.6,1.18,2)
    m.cap(PLAN,45.8,MEMBRANE)
    facade(m)
    roof(m,red)


def sash(w,s,z,width,h):
    if w.model.detail:
        w.panel(s,z-.09,width+.23,h+.2,IRON,.04)
        w.panel(s,z+h*.48,width,.09,IRON,.11)
        w.panel(s,z-.14,width+.32,.1,STONE,.09)
    w.panel(s,z,width,h,room_window("516675",*w.pt(s,z)),.075)


def cooler(w,s,z):
    w.box(s,z,.72,.65,.48,"adafaf",.41)
    w.panel(s,z+.06,.6,.35,"484e52",.76)


def facade(m):
    w = m.wall(PLAN[0],PLAN[1])
    c = w.length/2
    w.panel(c,0,w.length,8.6,STONE,.03)
    # Horizontal joints stop at the second-storey belt.
    if m.detail:
        for j in range(18):
            w.panel(c,.24+j*.46,w.length,.052,SHADOW,.055)
    for z,d,h in [(8.28,.47,.46),(12.05,.38,.6),(38,.26,.22),
                  (41.33,.52,.42),(45.37,.34,.43)]:
        w.box(c,z,w.length,d,h,LIGHT,d*.5)
        if m.detail:
            w.box(c,z-.12,w.length,d+.04,.13,SHADOW,d*.5)
            w.box(c,z+h-.09,w.length,d+.23,.13,LIGHT,d*.5+.08)
    for s in [c-9,c-3,c+3,c+9]:
        w.box(s,12.65,.99,.23,28.62,brick("cbbdaa"),.13)
        w.box(s,41.75,1.09,.33,4.24,LIGHT,.18)
        if m.detail:
            for z in (37.9,40.87,45.75):
                w.box(s,z,1.21,.44,.23,STONE,.24)
    for k in range(5):
        s = c+(k-2)*6
        edge = k in (0,4)
        n = 2 if edge else 4
        span = 2.64 if edge else 4.95
        for j in range(11):
            z = [5.22,9.02][j] if j<2 else 13.06+(j-2)*3.56
            h = 2.44 if j<10 else 1.35
            if j == 0 and edge:
                for dx in (-.84,.84):
                    w.arch(s+dx,z,1.24,2.54,IRON,.11)
                    w.arch(s+dx,z+.09,1.04,2.32,room_window("53636b",*w.pt(s+dx,z)),.14)
                    w.panel(s+dx,z+1.62,1.12,.1,BRONZE,.18)
                continue
            w.panel(s,z-.08,span,h+.23,IRON,.09)
            for p in range(n):
                x = s+span*((p+.5)/n-.5)
                pane = room_window(("576b79","455867","697d86")[(p+j+k)%3],*w.pt(x,z))
                w.panel(x,z,span/n-.19,h,pane,.13)
                if m.detail:
                    if p:
                        w.box(x-span/n/2,z,.112,.12,h,BRONZE,.17)
                    if (j*31+p*7+k*5)%13 in (0,4) and j<10:
                        cooler(w,x,z+h-.47)
            if m.detail:
                w.panel(s,z+h*.48,span,.085,IRON,.21)
                w.box(s,z-.17,span+.1,.3,.13,LIGHT,.15)
                if not edge and 2<=j<9:
                    w.panel(s,z+h+.32,4.77,.56,SHADOW,.06)
                    w.panel(s,z+h+.38,4.62,.44,STONE,.095)
                    for dx in ((-1.18,1.18) if k==2 else (0,)):
                        m.quad(*(w.pt(s+dx+x,z+h+.6+y,.13) for x,y in
                                 [(-.2,0),(0,-.2),(.2,0),(0,.2)]),LIGHT)
        if k == 4:
            entrance(m,w,s)
        else:
            w.panel(s,.1,5.16,4.86,IRON,.095)
            for i in range(4):
                x = s+(i-1.5)*1.24
                w.panel(x,.28,1.13,2.91,room_window("56737c",*w.pt(x,.28)),.146)
                w.panel(x,4.17,1.12,.64,glass("394850"),.15)
            if k:
                blue = "294979" if k!=2 else "365989"
                w.box(s,3.04,5.15,.89,.49,blue,.51)
                m.quad(w.pt(s-2.58,3.53,.96),w.pt(s+2.58,3.53,.96),
                       w.pt(s+2.58,4.11,.13),w.pt(s-2.58,4.11,.13),blue)
            if m.detail:
                w.box(s,4.95,5.24,.28,.17,LIGHT,.15)
                for dx in (-1.86,-.62,.62,1.86):
                    w.panel(s+dx,4.18,1.15,.65,SHADOW,.18)
                    w.panel(s+dx,4.24,1.04,.53,STONE,.21)


def entrance(m,w,s):
    w.box(s,4.25,5.29,.76,.61,STONE,.4)
    w.box(s,4.83,5.48,.98,.17,LIGHT,.5)
    w.panel(s,.02,3.09,3.97,SHADOW,.09)
    w.panel(s,.03,2.96,3.1,BRONZE,.14)
    for dx in (-1.09,-.37,.37,1.09):
        w.panel(s+dx,.16,.64,2.36,glass("67828b"),.19)
    w.panel(s,2.62,2.81,.4,glass("84949c"),.19)
    for dx in (-2.29,-1.78,1.78,2.29):
        x,y = w.xy(s+dx,.45)
        m.column(x,y,.37,.22,3.68,LIGHT,8,.17)
        if m.detail:
            m.box(x,y,0,.49,.49,.38,SHADOW)
            m.column(x,y,4.05,.25,.2,STONE,8)


def roof(m,red):
    for i,a in enumerate(PLAN[1:],1):
        w = m.wall(a,PLAN[(i+1)%8])
        w.box(w.length/2,45.8,w.length,.16,.49,STONE,-.08)
    for x,y,b,d,h in [(-9.93,6.62,10.32,7.04,3.4),(12.85,-1.74,2.92,11,3.2)]:
        m.box(x,y,45.8,b,d,h,red,top=MEMBRANE,bottom=False)
        if m.detail:
            m.box(x,y,45.8+h-.23,b+.09,d+.09,.16,STONE)
            m.box(x,y-d/2,46,1.42,.13,2.34,IRON)
    for x,y,z in [(-8,-3,45.8),(6,6,45.8),(-11,8,49.2)]:
        m.box(x,y,z,3.65,3.05,.44,"898882",top="55565a")
        if m.detail:
            for dx in (-1.6,-.8,0,.8,1.6):
                m.box(x+dx,y,z+.44,.08,3,.07,STONE)
    for x,y in [(-2.5,3.7),(6.8,12.9)]:
        for dx in (-1,1):
            for dy in (-1,1):
                m.box(x+dx,y+dy,45.8,.17,.17,3.8,IRON)
        m.box(x,y,49.5,3.39,3.39,.21,IRON)
        m.column(x,y,49.71,1.68,3.8,"997556",12)
        m.column(x,y,53.51,1.82,.76,"82614b",12,0)
        if m.detail:
            for z in (50,51.1,52.2,53.32):
                m.column(x,y,z,1.715,.09,IRON,12,cap=False)
            for dx in (-1,1):
                m.beam((x+dx,y-1,45.8),(x-dx,y-1,49.5),.068,IRON)
    if m.detail:
        for y in (-4,1):
            m.box(12.85,y,49,1.72,2.3,.66,"a4a39c")
            m.column(12.85,y,49.66,.63,.09,IRON,10)
