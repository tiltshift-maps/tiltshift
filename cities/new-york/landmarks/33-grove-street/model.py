"""The Lyceum. Local X runs from 33 to 37 along Grove."""
from art import brick, metal, glass, room_window

PLACE = dict(name="The Lyceum · 33–37 Grove Street", group="building",
             at=[-74.00471837, 40.73290181], angle=23.78875,
             view=[0,-10,10,20.3,49,-8], replace=[[0,0,3,3]],
             buildingCut=[[(12.19,-12.333),(12.476,-12.333),
                           (12.476,-4.818),(12.19,-4.818)]])

F = -12.333
# Clockwise, starting at the eastern front corner.
outline = [(12.477,F),(-12.634,F),(-12.634,-4.435),(-11.692,-3.603),
           (-11.691,13.096),(-4.29,13.096),(-4.29,7.444),(-4.857,6.032),
           (-4.857,-3.681),(-4.091,-4.809),(-3.235,-3.604),(-3.234,6.236),
           (-3.528,7.345),(-3.528,13.096),(4.118,13.096),(4.118,7.098),
           (3.529,5.995),(3.528,-3.87),(4.273,-4.809),(5.09,-3.949),
           (5.09,5.995),(4.922,7.098),(4.923,13.096),(12.216,13.096),
           (11.439,-4.165),(11.954,-4.489),(12.477,-4.817)]
wall = brick("ae5340")
stone, trim, clay = "90695a","c09577","be6547"
iron = metal("343338")
sash = "362e2e"
slate = "534f50"


def shell(m):
    m.prism(outline[::-1],0,2.3,stone,False)
    m.prism(outline[::-1],2.3,19.2,wall,slate)
    high = outline.copy()
    high[0],high[1] = (12.477,-7.75),(-12.634,-7.75)
    for i,y in ((4,10.36),(5,10.22),(13,10.22),(14,10.21),(22,10.19),(23,9.93)):
        high[i] = (12.073 if i==23 else outline[i][0],y)
    m.prism(high[::-1],19.2,21.3,brick("88483a"),"d6cfc0")
    # Only the middle rear terrace has a higher deck in command 503.
    middle_deck = 19.3
    m.prism([high[13],high[14],outline[14],outline[13]],19.2,middle_deck,slate)
    # Coped parapets around the two slots, lower terraces at each end.
    for i in range(2,26):
        a,b = high[i],high[i+1]
        w = m.wall(b,a)
        if i not in (4,13,22) and (m.detail or w.length > 2):
            w.box(w.length/2,21.3,w.length,.14,.19,stone,-.07)
        if i in (4,13,22):
            rear = m.wall(outline[i+1],outline[i])
            deck = middle_deck if i == 13 else 19.2
            rear.box(rear.length/2,deck,rear.length,.17,.82,stone,-.09)
            for s in (-1,1):
                if m.detail:
                    rear.box(rear.length/2+s*1.7,deck,1.15,.75,.51,"aaa59e",-1.2)
                w.panel(w.length/2+s*1.6,19.46,1.45,1.54,glass("45535b"))
            for x in (.23 if i == 22 else .13,rear.length-.13):
                rear.box(x,deck,.15,2.8,.8,stone,-1.45)
            w = rear
        if i not in (3,4,7,10,13,16,19,22,23):
            continue
        # Unfenestrated party walls stop at the shoulders of the wings.
        count = 4 if i in (4,13,22) else 5
        for j in range(count):
            s = (j+.5)*w.length/count
            for z in (2.97,6.54,9.87,13.15,16.41):
                w.panel(s,z,.96,1.91,room_window("485661",*w.pt(s,z)))
                if m.detail:
                    w.panel(s,z+.91,.98,.075,sash,.08)
                    w.panel(s,z-.12,1.16,.14,trim,.085)
    m.box(.28,4.72,21.3,5,3.25,.81,"675954")
    m.box(.28,4.72,22.11,5.17,3.4,.13,"48484b")
    for x in (-8.4,-.08,8.24):
        m.box(x,-7.77,19.34,5.92,.11,1.65,glass("38444b"))
        for t in (-3,0,3):
            m.box(x+t,-7.86,19.2,.14,.15,1.92,stone)
        for t in (-2.9,2.9):
            m.box(x+t,-9.48,19.2,1.13,1.03,.78,"afa89a")
            if m.detail:
                m.column(x+t,-9.48,19.98,.38,.06,slate,8)
        if m.detail:
            for t in (-2,0,2):
                m.box(x+t,-10.01,19.2,1.78,3.95,.04,"877463")
            for t in (-4,4):
                m.box(x+t,-9.92,19.2,.09,4.32,1.02,stone)
            m.box(x,1,21.3,.16,15,.055,"beb7ab")
    if not m.detail:
        return
    for x,y in ((-.8,-5),(.65,-4.2),(1.5,1),(-1,8)):
        m.box(x,y,21.3,.78,.91,.33,"b1a797")
        m.box(x,y,21.63,.66,.78,.06,"838886")


def entry(m,w,c):
    w.box(c,0,2.52,1.26,1.98,stone,.63)
    w.panel(c,1.98,2.04,3.28,sash,.08)
    for d in (-1,1):
        w.panel(c+d*.418,2.66,.69,2.22,glass("354148"),.13)
        x = c+d*1.12
        w.box(x,1.97,.51,.54,.8,stone,.94)
        m.column(*w.xy(x,.94),2.77,.214,2.35,"c08e71",10,.174)
        w.box(x,5.12,.55,.54,.26,stone,.94)
        if m.detail:
            for z in (2.68,2.8,4.92,5.05):
                m.column(*w.xy(x,.94),z,.26,.095,trim,8)
            w.box(c+d*.09,2.84,.04,.05,.48,"c8a367",.17)
            w.box(x,0,.34,.52,.91,stone,4.05)
            m.beam(w.pt(x,.82,4.05),w.pt(x,2.69,1.23),.13,stone,4)
            m.beam(w.pt(x,.97,4.05),w.pt(x,2.84,1.23),.046,iron,5)
    w.box(c,5.38,2.88,1.34,.24,stone,.64)
    for i in range(10 if m.detail else 5):
        n=10 if m.detail else 5
        w.box(c,0,2.21,2.8/n,1.98*(i+1)/n,stone,4.06-(i+.5)*2.8/n)


def escape(m,w,c):
    for i,z in enumerate((6.22,9.56,12.84,16.1)):
        w.box(c,z,3.36,1.17,.12,iron,.57)
        w.box(c,z+.95,3.38,.066,.075,iron,1.15)
        for side in (-1,1):
            w.box(c+side*1.65,z+.12,.065,.07,.87,iron,1.15)
            if m.detail:
                w.box(c+side*1.65,z+.96,.06,1.15,.06,iron,.58)
        if m.detail:
            w.box(c,z+.3,3.34,.055,.05,iron,1.15)
            for j in range(-8,9):
                w.panel(c+j*.18,z+.12,.037,.83,iron,1.15)
        if i:
            low=z-(3.34 if i==1 else 3.28 if i==2 else 3.26)
            for o in (.36,.95):
                m.beam(w.pt(c-1.04,low+.12,o),w.pt(c+1.04,z+.12,o),.072,iron,4)
            if m.detail:
                for j in range(1,14):
                    w.box(c-1.04+j*2.08/14,low+.1+j*(z-low)/14,.2,.62,.055,iron,.66)
                m.beam(w.pt(c-1.04,low+.89,.95),w.pt(c+1.04,z+.89,.95),.037,iron,4)
    if m.detail:
        for x in (.37,.86):
            w.box(c+x,6.22,.06,.24,.1,iron,1.23)
            w.box(c+x,3.62,.045,.06,3.33,iron,1.33)
        for j in range(12):
            w.box(c+.615,3.7+j*.28,.51,.06,.041,iron,1.33)


def build(m):
    shell(m)
    w=m.wall((0,F),(1,F))
    for z,h,tint,depth in ((2.19,.18,trim,.22),(5.57,.21,clay,.25),
                           (8.81,.32,clay,.19),(15.75,.25,clay,.21),
                           (18.37,.24,trim,.25),(18.88,.84,iron,.41),
                           (19.71,.18,iron,.83)):
        w.box(-.08,z,25.11,depth,h,tint,depth*.46)
    if m.detail:
        for z in (.38,.83,1.27,1.74,2.74,3.22,4.31,5.08,6.64,8.07,14.92):
            w.panel(-.08,z,25.1,.11 if z>2 else .035,stone if z>2 else slate,.028)
        for j in range(61):
            w.panel(-12.38+j*.41,8.89,.22,.15,"964732",.215)
    for c in (-8.45,-.08,8.29):
        entry(m,w,c)
        escape(m,w,c)
        for side in (-1,1):
            x=c+side*2.46
            for z,h in ((.35,1.43),(2.82,2.22)):
                w.panel(x,z,2.09,h,sash,.08)
                for d in (-1,1):
                    p=x+d*.49
                    w.panel(p,z+.06,.86,h-.13,room_window("394851",*w.pt(p,z)),.119)
                    if m.detail:
                        w.panel(p,z+h*.5,.88,.064,sash,.16)
                w.box(x,z-.13,2.25,.21,.14,stone,.11)
                if m.detail:
                    for j in range(-3,4):
                        w.box(x+j*.31,z+h-.02,.304,.2,.24-.025*abs(j),
                              trim if j==0 else stone,.105)
            if m.detail:
                w.box(c+side*1.91,5.77,.22,.18,12.58,wall,.065)
                for j in range(9):
                    w.panel(x-.9+j*.225,.36,.035,1.37,iron,.19)
        for j,t in enumerate((-3.16,-.84,.84,3.16)):
            x=c+t
            for k,(z,h) in enumerate(((6.36,2.03),(9.38,2.05),(12.72,2.1),(16.07,2.19))):
                w.panel(x,z,1.12,h,sash,.072)
                w.panel(x,z+.06,.97,h-.12,room_window("445461",*w.pt(x,z)),.117)
                if m.detail:
                    w.panel(x,z+h*.5,1,.075,sash,.158)
                    w.box(x,z-.095,1.26,.19,.1,stone,.1)
                    if k==0:
                        for a in range(-2,3):
                            w.box(x+a*.265,z+h,.255,.32,.26 if a else .41,trim,.17)
                    elif k==1:
                        w.panel(x,z+h,1.13,1.12,stone,.07)
                    elif k==2:
                        w.box(x,z+h,1.36,.21,.31,trim,.12)
        if m.detail:
            for j in range(-4,5):
                w.box(c+j*.88,19,.135,.62,.73,iron,.29)
                w.box(c+j*.88,19.52,.21,.72,.2,slate,.35)
            for t in (-3.96,-1.83,1.83,3.96):
                w.box(c+t,18.67,.26,.66,1.09,iron,.3)
    w.box(-.08,19.89,8.29,.71,.21,iron,.31)
    w.box(-.08,19.94,4.51,.79,.53,iron,.36)
    w.box(-.08,20.47,4.83,.92,.13,iron,.41)
