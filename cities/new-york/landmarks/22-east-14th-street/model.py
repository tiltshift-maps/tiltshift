"""Baumann Brothers, from the iron shopfront through to the Parsons studios."""
from art import brick, glass, metal, room_window

PLACE = dict(name="Baumann Brothers Store (Parsons East)", group="building",
             at=[-73.99266569, 40.73512379], angle=-28.88751,
             frame=320, view=[0, 31, 13, 20.12, 54, 156], detail=52,
             replace=[[0, 0, 3, 3]],
             # Trim only the old roof survey's intrusion inside the west party wall.
             buildingCut=[[-10.58, 9.5, .72, 44]])
PLAN = [(-13.266,-31.122), (11.361,-31.122), (11.359,4.64),
        (11.358,24.986), (11.358,32.017), (-10.943,32.017),
        (-10.941,-11.484), (-10.94,-20.359), (-13.267,-20.975)]
IRON = "b1987e"
EDGE = "dfc8a7"
SHADE = "816754"
SASH = "403b38"
SLATE = metal("424951")
STONE = "cfbda6"


def shop(w, rear, fine):
    count = 9 if rear else 8
    step = w.length/count
    w.panel(w.length/2, 0, w.length, 5.85, "9b9690" if rear else "373d42")
    for j in range(count):
        x = step*(j+.5)
        door = j in ((0,1,6,8) if rear else (0,3,4,7))
        sill = .08 if door else .57
        w.panel(x,sill,step-.34,3.32-sill,room_window("395463",*w.pt(x,sill)),.09)
        if rear:
            w.panel(x,3.75,step-.36,1.44,glass("354552"),.1)
        if fine:
            w.panel(x,sill,.09,3.32-sill,SLATE,.15)
            w.panel(x,2.65,step-.31,.10,SLATE,.16)
            if rear:
                w.panel(x,3.75,.12,1.44,"bcbab3",.16)
                w.panel(x,4.39,step-.34,.10,"bcbab3",.17)
            if door:
                w.box(x+.17,1,.055,.09,.66,EDGE,.18)
    for j in range(count+1):
        x = max(.14,min(w.length-.14,step*j))
        w.box(x,0,.28,.36,5.48 if rear else 3.5,"aaa6a1" if rear else SLATE,.12)
        if rear and fine:
            for z in (0,2.8,5.14):
                w.box(x,z,.45,.47,.24,STONE,.18)
    if rear:
        w.box(w.length-step/2,3.28,step,1.45,.23,SLATE,.71)
    else:
        for x,n,tint in ((.5,1,SLATE),(3.5,5,"d8d2c2"),(7,2,"494749")):
            w.box(x*step,3.39,n*step-.05,.46,1.66,tint,.23)
        w.box(w.length/2,5.09,w.length,.48,.28,"8a483b",.2)


def iron_front(m,w):
    mid = w.length/2
    w.panel(mid,5.4,w.length,19.53,IRON)
    shop(w,False,m.detail)
    for floor,(z,h) in enumerate(((5.95,4.14),(11.35,3.49),(15.91,3.24),(20.13,2.88))):
        for j in range(8):
            x = mid+(j-3.5)*2.67+(-.16 if j<4 else .16)
            pane = room_window(("50636a","435b65","596c74")[(j+floor)%3],*w.pt(x,z))
            rise = (0,.21,.21,.39)[floor]
            w.panel(x,z,2.36,h-rise,pane,.08)
            if rise:
                # Splayed shoulders below the segmental attic heads.
                for sign in (-1,1):
                    a,b = sorted((0,sign*1.18))
                    c,d = sorted((0,sign*(.59 if floor==3 else .92)))
                    m.quad(w.pt(x+a,z+h-rise,.08),w.pt(x+b,z+h-rise,.08),
                           w.pt(x+d,z+h,.08),w.pt(x+c,z+h,.08),pane)
            w.panel(x,z+h*.52,2.36,.09,SASH,.15)
            if m.detail:
                w.panel(x,z,.057,h,SASH,.14)
                w.box(x,z+h+.02,.31,.37,.27,EDGE,.17)
                w.box(x,z-.15,2.42,.4,.14,SHADE,.15)
                for dx in (-.8,0,.8):
                    w.panel(x+dx,z-.52,.6,.26,SHADE,.09)
                    w.panel(x+dx,z-.48,.49,.17,IRON,.15)
        for j in range(9):
            pier = j in (0,4,8)
            x = mid+(j-4)*2.67+(-.16 if j<4 else .16 if j>4 else 0)
            width = .63 if pier else .29
            if pier or not m.detail:
                w.box(x,z-.19,width,.42,h+.53,IRON,.17)
            else:
                m.column(*w.xy(x,.22),z-.19,.18,h+.53,IRON,8)
            if m.detail:
                for dz,extra in ((-.15,.15),(.21,.06),(h-.38,.12),(h-.14,.23)):
                    w.box(x,z+dz,width+extra,.58,.16,EDGE,.2)
                if pier:
                    w.panel(x,z+.53,.33,h-1.2,SHADE,.41)
                    w.panel(x,z+.62,.22,h-1.38,IRON,.46)
    for z in (5.39,10.45,15.2,19.5,23.36,24.64):
        w.box(mid,z,w.length,.75,.23,EDGE,.31)
        if m.detail:
            w.box(mid,z-.12,w.length,.55,.12,SHADE,.25)
    w.box(mid,24.87,w.length,1.2,.25,IRON,.48)
    for j in range(17):
        x = .45+j*(w.length-.9)/16
        w.box(x,23.76,.32,.83,.87,IRON,.4)
        if m.detail:
            w.box(x,24.26,.44,1.04,.31,EDGE,.48)
            w.panel(x,23.93,.16,.3,SHADE,.86)


def studios(m,w):
    shop(w,True,m.detail)
    mid = w.length/2
    for z,h in ((6.36,3.76),(11.48,3.44),(16.06,3.05),(20.42,2.87)):
        w.panel(mid,z+h-.12,w.length,.13,"c28e74")
        for j in range(13):
            x = mid+(j-6)*1.84
            w.panel(x,z,1.09,h,room_window("425567",*w.pt(x,z)),.09)
            w.panel(x,z+h*.47,1.09,.1,SASH,.15)
            w.panel(x,z+h,1.47,.27,STONE,.1)
            if m.detail:
                w.box(x,z-.13,1.29,.24,.14,STONE,.09)
                if z<16:
                    w.panel(x,z,.06,h,SASH,.16)
                    for f in (.23,.74):
                        w.panel(x,z+h*f,1.09,.05,SASH,.17)
    for z in (5.57,23.98,24.78):
        w.box(mid,z,w.length,.51,.21,STONE,.18)
    if m.detail:
        for j in range(44):
            w.box((j+.5)*w.length/44,24.34,.28,.28,.39,"914f3e",.13)

    x = mid+1.84
    levels = (6.24,11.36,15.94,20.3,25.07)
    for i,z in enumerate(levels):
        w.box(x,z,5.9,1.4,.13,SLATE,.78)
        w.box(x,z+1.05,5.9,.08,.08,SLATE,1.46)
        for j in range(21 if m.detail else 5):
            w.box(x-2.88+j*5.76/(20 if m.detail else 4),z,.047,.06,1.06,SLATE,1.46)
        if i:
            low = levels[i-1]
            for out in (.45,1.21):
                for dz in (0,.96):
                    m.beam(w.pt(x-1.96,low+dz,out),w.pt(x+1.96,z+dz,out),
                           .052 if dz else .105,SLATE,4)
            if m.detail:
                for k in range(15):
                    w.box(x-1.96+k*.261,low+k*(z-low)/15,.28,.8,.065,SLATE,.84)


def roof(m):
    # Register the CityGML faces to the current south and east walls.
    for height,ring in [
        (28.8,[(6.85,-31.1),(11.34,-31.1),(11.34,-27.11),(6.85,-27.11)]),
        (28.8,[(-13.24,-29.88),(-9.79,-29.88),(-9.79,-27.24),(-10.23,-27.24),
               (-10.23,-22.66),(-13.24,-22.66)]),
        (28.8,[(7.2,15.77),(11.34,15.77),(11.34,27.32),(8.18,27.32),
               (8.18,22.87),(7.2,22.87)]),
        (26.9,[(4.65,-22.55),(6.94,-22.55),(6.94,-23.4),(8.9,-23.4),
               (8.9,-22.55),(11.34,-22.55),(11.34,-18.84),(9,-18.84),
               (9,-20.64),(4.65,-20.64)])]:
        m.prism(ring,24.38,height,brick("936454"),"bebbb1")
    for x,y in ((9.1,-29.1),):
        m.column(x,y,28.8,1.61,2.84,"795849",12)
        m.column(x,y,31.64,1.82,.93,"994f3e",12,.12)
        if m.detail:
            for z in (29.08,30.21,31.41):
                m.column(x,y,z,1.66,.1,SLATE,12)
    for x,y,length,width in ((-6.5,0,14,4),(5.7,-1,14,4),(-2,19,6,3),
                             (2,19,6,3),(-2,-23,6,3)):
        m.box(x,y,24.38,width+.35,length+.35,.4,"97938a")
        for side in (-1,1):
            def p(t,s):
                return (x+t*width/2,y+s*length/2,25.53-.75*abs(t))
            m.quad(p(0,-1),p(side,-1),p(side,1),p(0,1),glass("556773"))
            if m.detail:
                for i in range(int(length)+1):
                    s = 2*i/length-1
                    m.beam(p(0,s),p(side,s),.049,"cbc9be",4)
    for x,y in ((-8,-11),(-5,26),(4,11),(3,-17),(-8,16)):
        m.box(x,y,24.38,2.8,3.4,1.12,"adaaa1",top="dad7ce")
        for dy in (-.77,.77):
            m.column(x,y+dy,25.5,.61,.13,SLATE,8)
    m.box(0,4,24.38,2.4,15,.68,"c7c4bc")
    m.box(2.28,-4,24.38,2.16,1.3,.68,"c7c4bc")


def build(m):
    walls = m.walls(PLAN)
    m.cap(PLAN,24.38,"d7d3c8")
    for i,w in enumerate(walls):
        w.panel(w.length/2,0,w.length,24.38,"b9a590" if i in (1,2,3) else brick("aa604a"),0)
        if i not in (0,4):
            w.box(w.length/2,24.38,w.length,.24,.62,"987564",-.12)
    iron_front(m,walls[4])
    studios(m,walls[0])
    m.box(-.95,-30.97,24.38,24.62,.3,.4,brick("aa604a"))
    for i in range(6):
        for z in (6.36,11.48,16.06,20.42):
            w = walls[5] if i<3 else walls[6]
            x = 37+i*2.35 if i<3 else 1.5+(i-3)*2.35
            w.panel(x,z,1.03,2.71,room_window("484e54",*w.pt(x,z)))
    roof(m)
