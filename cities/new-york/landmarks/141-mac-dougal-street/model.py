"""Washington View, looking across the corner from the park."""
from art import brick, glass, room_window
from math import pi, cos, sin

PLACE = dict(name="Washington View · 39½ Washington Square South",
             at=[-73.9998943, 40.73104258], angle=-33.06425, group="building",
             replace=[[0, 0, 3, 3]], view=[0.7, 1.7, 8.6, 20.36, 58, -99], frame=395)

# Local +Y looks across W 4th. Keep the two returns onto the light court.
PLAN = [(4.199,-5.290), (6.541,-5.291), (12.493,-5.293),
        (12.494,2.908), (9.976,4.703), (-1.030,4.706), (-12.622,4.709),
        (-12.623,-4.751), (-5.856,-4.753), (-4.583,-3.830), (4.200,-3.832)]
RED = brick("ad5342")
STONE = "92574c"
BAND = "e8cfaa"
TRIM = "c39c7b"
IRON = "472f32"
ESCAPE = "8a3028"
SILLS = (1.39, 4.92, 8.22, 11.43, 14.61)


def arch_edge(w, s, z, r, width, paint, out):
    def point(j, radius):
        a = pi*j/10
        return w.pt(s+radius*cos(a), z+radius*sin(a), out)
    for j in range(10):
        w.model.quad(point(j,r), point(j,r+width), point(j+1,r+width),
                     point(j+1,r), paint)


def elevation(m, w, bays, piers, plaque=None, entry=False):
    mid = w.length/2
    def course(z, h, color, depth):
        w.box(mid,z,w.length,depth,h,color,depth*.47)

    w.panel(mid,0,w.length,1.05,STONE)
    course(4.30,.26,STONE,.20)
    course(7.28,.32,BAND,.19)
    course(16.54,.19,BAND,.16)
    course(17.32,.30,BAND,.48)
    if m.detail:
        for z,h,c,d in [(1.04,.14,STONE,.16),(4.54,.16,BAND,.12),
                        (7.67,.09,TRIM,.16),(8.06,.14,BAND,.15),
                        (10.77,.10,TRIM,.13),
                        (14.37,.13,BAND,.16),(16.99,.12,TRIM,.24),
                        (17.58,.11,TRIM,.55)]:
            course(z,h,c,d)
        half = .76 if len(bays)==1 else .61
        for a,b in zip([0]+[x+half for x in bays], [x-half for x in bays]+[w.length]):
            w.panel((a+b)/2,13.02,b-a,.12,TRIM,.09)
        for i in range(round(w.length/.48)):
            s = (i+.5)*w.length/round(w.length/.48)
            w.box(s,17.04,.19,.32,.32,BAND,.17)
            w.panel(s,16.77,.19,.14,"70362a",.08)
        for s in piers:
            w.box(s,7.62,.32,.17,9.37,RED,.06)
            for z in (8.06,10.77,13.02,14.37,16.54):
                w.box(s,z,.41,.23,.16,BAND,.12)
        for z in (5.43,6.49):
            w.panel(mid,z,w.length,.12,BAND,.045)

    if plaque:
        s, length = plaque
        w.box(s,17.52,length,.42,1.07,RED,-.15)
        w.box(s,17.72,length-.56,.13,.77,BAND,.10)
        w.box(s,18.55,length+.09,.53,.16,BAND,-.14)
        for sign in (-1,1):
            x = s+sign*(length/2-.21)
            w.box(x,17.50,.43,.55,1.21,RED,-.10)
            w.box(x,18.71,.54,.64,.14,BAND,-.09)
        if m.detail:
            w.panel(s,17.84,length-.79,.51,TRIM,.19)
            w.panel(s,17.91,length-.96,.37,BAND,.22)

    for i,s in enumerate(bays):
        width = 1.29 if len(bays)==1 else 1.01
        for j,z in enumerate(SILLS):
            if entry and j==0 and i in (4,5):
                continue
            h = (2.13,2.08,1.93,2.19,1.83)[j]
            pane = room_window(("384650","465764","354250")[(i+j)%3],*w.pt(s,z))
            if j in (0,3):
                w.arch(s,z,width,h,pane,.115,8 if m.detail else 4)
                if m.detail:
                    spring = z+h-width/2
                    arch_edge(w,s,spring,width/2,.19,STONE if not j else "89392e",.108)
                    if j:
                        w.panel(s,z+h-.04,.22,.32,BAND,.16)
                    for side in (-1,1):
                        w.panel(s+side*(width/2+.09),z,.18,spring-z,
                                STONE if not j else "943c31",.105)
            else:
                if j==1:
                    w.panel(s,z-.22,width+.49,h+.49,BAND,.07)
                w.panel(s,z,width,h,pane,.115)
            if m.detail:
                w.panel(s,z+h*.52,width,.074,IRON,.15)
                w.box(s,z-.10,width+.23,.20,.11,STONE if not j else TRIM,.08)
                if j==2:
                    w.panel(s,z+h,width+.20,.21,BAND,.09)
                if (j,i) in ((2,1),(1,3),(4,7)):
                    w.box(s,z,.72,.37,.37,"b3aaa0",.21)
                    w.panel(s,z+.07,.58,.20,"544e4b",.41)
        if m.detail and not (entry and i in (4,5)):
            w.panel(s,.19,width,.54,glass("33333a"),.09)
            for d in (-1,1):
                for z in (1.68,2.38,3.04):
                    w.panel(s+d*(width/2+.20),z,.22,.26,STONE,.12)
            for k in range(4):
                w.panel(s-.36+k*.24,.19,.045,.54,IRON,.14)

    if m.detail:
        for a,b in ([(0,9.55),(13.65,w.length)] if entry else [(0,w.length)]):
            for z in (.13,.83):
                w.box((a+b)/2,z,b-a,.08,.07,IRON,.54)
            n = round((b-a)/.30)
            for k in range(n+1):
                x = a+(b-a)*k/n
                if k in (0,n//2,n):
                    w.box(x,0,.085,.095,.92,IRON,.54)
                else:
                    w.panel(x,.15,.055,.73,IRON,.55)


def entrance(m,w):
    s = 11.30
    w.arch(s,.96,2.52,3.14,"643f36",.16)
    w.arch(s,.96,1.76,2.81,"51291c",.20)
    for side in (-1,1):
        x = s+side*1.28
        w.box(x,.92,.41,.47,3.29,STONE,.26)
        w.box(x,3.67,.53,.77,.58,STONE,.40)
        w.panel(s+side*.4,1.65,.65,1.14,glass("4a4541"),.25)
        if m.detail:
            m.column(*w.xy(s+side*.99,.30),.94,.15,1.92,"ad7060",8)
            w.box(x,2.58,.21,.21,.39,"e1be91",.57)
            w.panel(s+side*.40,1.09,.61,.44,"82462c",.26)
    if m.detail:
        arch_edge(w,s,2.89,.9,.19,"b27c65",.34)
        w.panel(s,.97,.09,2.79,"955332",.28)
    w.box(s+.32,0,3.23,1.54,.96,STONE,.82)
    w.box(s+.32,0,3.34,.22,1.52,STONE,1.58)
    for i in range(5):
        w.box(s-1.44-.28*i,0,.28,1.32,.80-i*.16,"ac7665",.88)

    for j,z in enumerate((4.39,7.98,11.19,14.37)):
        width = 4.31 if j else 3.28
        # Embed the deck 3 cm into the wall and retain the 1.27 m outer edge.
        w.box(s,z,width,1.30,.14,IRON,.62)
        for dz in (.25,.94):
            w.box(s,z+dz,width,.08,.09,ESCAPE,1.24)
        spans = 11 if m.detail else 3
        post = .05 if m.detail else .085
        for k in range(spans+1):
            w.box(s+width*(k/spans-.5),z+.12,post,.065,.85,ESCAPE,1.24)
        if m.detail:
            for side in (-1,1):
                w.box(s+side*width/2,z+.94,.08,1.28,.09,ESCAPE,.61)
        if j:
            low = (4.53,8.12,11.33)[j-1]
            for d in ((.43,1.06) if m.detail else (1.06,)):
                m.beam(w.pt(s-1.14,low,d),w.pt(s+.85,z,d),.075,ESCAPE,4)
            if m.detail:
                for k in range(1,11):
                    w.box(s-1.14+1.99*k/11,low+(z-low)*k/11,.23,.66,.062,ESCAPE,.74)


def build(m):
    m.prism(PLAN,0,17.52,RED,cap="d4cec1")
    north = m.wall(PLAN[4],PLAN[6])
    east = m.wall(PLAN[2],PLAN[3])
    corner = m.wall(PLAN[3],PLAN[4])
    elevation(m,north,[1.02,3.58,6.34,8.23,10.41,12.19,14.37,16.26,19.02,21.58],
              [.23,2.18,5.17,9.34,13.26,17.43,20.42,22.37],(11.30,4.03),True)
    elevation(m,east,[1.43,4.18,7.13],[.32,2.64,5.92,7.98])
    elevation(m,corner,[1.546],[.28,2.81],(1.546,2.97))
    entrance(m,north)
    # Plain service elevation across the alley and the inset court.
    for w,bays in [(m.wall(PLAN[6],PLAN[7]),[1.66,4.62,7.59]),
                   (m.wall(PLAN[9],PLAN[10]),[1.2,3.42,5.36,7.58])]:
        w.panel(w.length/2,0,w.length,17.51,"a78876")
        for s in bays:
            for z in SILLS:
                w.panel(s,z,.94,1.76,room_window("42505a",*w.pt(s,z)),.08)
                if m.detail:
                    w.panel(s,z+.87,.94,.07,IRON,.13)
                    w.panel(s,z-.11,1.14,.11,TRIM,.11)

    for i,a in enumerate(PLAN):
        b = PLAN[(i+1)%len(PLAN)]
        w = m.wall(a,b)
        w.box(w.length/2,17.52,w.length,.22,.24,"b99780",-.12,top="e2d5c3")
    for x in (-8.85,5.74):
        m.box(x,4.15,17.52,1.18,.64,.97,RED)
        m.box(x,4.15,18.49,1.30,.76,.13,TRIM)
    m.box(-9.97,-2.36,17.52,3.88,3.34,1.45,"af9b87",top="eee6d7")
    m.box(.12,-2.39,17.52,2.85,1.86,1.06,"968679",top="eee4d7")
    for x,y in [(-6.2,1.5),(-3.9,1.5),(4.4,-2.2),(7.8,.3)]:
        m.box(x,y,17.52,1.08,.87,.38,"9f9e98",top="ece6d8")
        if m.detail:
            m.column(x,y,17.91,.30,.07,"787875",8)
