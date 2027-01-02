"""L'Elysée. X along East 22nd Street, Y into the block."""
from art import ashlar, brick, glass, metal, room_window

L, R, F, B = -5.229, 4.850, -13.016, 13.039
C = -3.643
PLACE = dict(name="L’Elysée Condominium, 27 East 22nd Street",
             at=[-73.98794376, 40.74024256], angle=-28.93, group="building",
             view=[-.19, -9, 27, 19.62, 40, 39], detail=52,
             replace=[[0, 0, 2, 2]])

stone = ashlar("d7c6a8")
buff = brick("c6b394")
side = brick("987663")
trim, shadow, ivory = "c2ac8c", "88715c", "f1e1c1"
iron = metal("433f39")
deck = "a4a09a"


def build(m):
    outline = [(L,F),(R,F),(R,B),(L,B),(L,4.166),(C,3.413),(C,-2.72),(L,-3.763)]
    m.prism(outline, 0, 36.1, side, deck)
    # Four roof elevations in command 216, with the outer edges registered
    # to the building polygon. Keep the west light well open at every tier.
    m.prism([(L,-9.43),(R,-9.43),*outline[2:]],36.1,36.6,side,"908981")
    m.prism([(L,-9.43),(R,-9.43),(R,7.27),(1.23,7.27),(1.23,5.79),
             (C,5.79),(C,-2.72),(L,-3.763)],36.6,39.4,side,"85817b")
    m.prism([(L,-9.43),(R,-9.43),(R,2.1),(.66,2.1),(.66,-3.763),
             (L,-3.763)],39.4,42.3,brick("ad836c"),"aaa59f")

    front = m.wall((L,F),(R,F))
    def band(z,h,d,tint):
        front.box(5.04,z,10.075,d,h,tint,d/2-.015)

    def sash(w,x,z,width,height,depth=0,tone="526774",sill=False):
        if m.detail or sill:
            w.panel(x,z,width,height,iron,depth+.035)
        w.panel(x,z+.10,width-.16,height-.20,
                room_window(tone,*w.pt(x,z,depth+.075)),depth+.075)
        if m.detail:
            w.panel(x,z+height*.56,width,.075,iron,depth+.105)
            if sill:
                w.box(x,z-.115,width+.2,.22,.12,trim,depth+.095)

    band(0,12.39,.14,stone)
    band(16.84,19.26,.12,buff)
    # Glazed store and separate entrance, with transoms under a deep beam.
    front.panel(5.04,.18,8.94,4.35,iron,.17)
    for i in range(5):
        x=1.52+i*1.76
        sash(front,x,.32,1.69,3.98,.19,"344d56")
        front.panel(x,3.08,1.7,.13,iron,.33)
        if i in (0,3):
            front.panel(x,.38,.08,2.7,iron,.34)
            front.panel(x+.13,1.18,.07,.65,ivory,.36)
    band(4.48,.34,.37,trim)
    band(4.82,.14,.49,ivory)
    # Paired Chicago-style loft openings, two tiers below the rusticated belt.
    for z in (5.15,9.26):
        for mid in (2.71,7.37):
            for j in (-1,0,1):
                sash(front,mid+1.31*j,z,1.30,2.96,.15,"485960")
        band(z+2.97,.17,.29,shadow)
    for x in (.4,5.04,9.68):
        front.box(x,4.97,.75,.23,7.49,stone,.21)
        for z in (5.12,8.29,8.98,11.94,12.23):
            front.box(x,z,.79,.36,.14,ivory,.26)
        if m.detail:
            for k in range(6):
                front.panel(x,5.62+.48*k,.74,.04,shadow,.35)
            for dx in (-.23,0,.23):
                m.column(L+x+dx,F-.37,11.12+abs(dx),.055,.78-abs(dx),ivory,7,upper=.125)
            m.column(L+x,F-.37,11.77,.17,.21,trim,8,upper=.31)
    for z in (8.48,12.39,16.32,29.52,35.62):
        band(z,.19,.34,shadow)
        band(z+.19,.24,.48,stone)
        band(z+.43,.09,.57,ivory)
        if m.detail and z in (12.39,16.32,29.52):
            for i in range(34):
                front.box(.255+.29*i,z+.06,.15,.15,.16,ivory,.36)
    band(12.92,3.4,.165,stone)
    if m.detail:
        for i in range(7):
            band(13.12+i*.47,.034,.19,trim)
    for level,z in enumerate((13.35,17.13,20.35,23.57,26.79)):
        for mid in (2.84,7.24):
            for j in (-1,0,1):
                x=mid+j*1.18
                sash(front,x,z,.93,2.43,.20,"596f7c",True)
                if m.detail:
                    front.box(x,z+2.43,1.10,.2,.15,stone,.27)
                    if level==0:
                        front.box(x,z+2.55,.26,.23,.22,ivory,.26)
            if 0<level<4:
                front.box(mid,z+2.78,3.49,.14,.13,trim,.20)
    # Giant rounded piers and ornamental caps below the attic.
    for x in (.54,5.04,9.54):
        m.column(L+x,F+.18,16.85,.535,12.49,buff,16,cap=False)
        m.column(L+x,F+.18,29.18,.54,.34,stone,16,upper=.63)
    for x in (2.84,7.24):
        front.box(x,28.85,.85,.32,.63,trim,.32)
        for dx in (-.31,0,.31):
            m.column(L+x+dx,F-.45,28.92,.11,.44,stone,8,upper=.21)
    for x in (1.78,3.95,6.13,8.30):
        for z in (30.22,33.04):
            sash(front,x,z,1.71,2.23,.14,"63808b",True)
        front.box(x,32.52,1.83,.18,.31,trim,.22)
    for x in (.68,2.86,5.04,7.22,9.4):
        front.box(x,30.05,.37,.26,5.56,stone,.22)
        if m.detail:
            for dx in (-.1,.1):
                front.box(x+dx,30.4,.046,.08,4.56,ivory,.385)
            for z in (30.06,32.58,35.08,35.42):
                front.box(x,z,.57,.39,.16,trim,.28)

    rear=m.wall((R,B),(L,B))
    court=m.wall((C,3.413),(C,-2.72))
    flank=m.wall((L,-3.763),(L,F))
    for i,z in enumerate((1,5.48,9.5,13.4,17.2,20.42,23.64,26.86,30.26,33.08)):
        for x in (1.05,2.55,4.3,5.8,7.53,9.03):
            sash(rear,x,z,1.02,2.12, sill=True)
        for x in (1,3,5):
            sash(court,x,z,.94,2.05)
        if i>=7:
            sash(flank,7.28,z,.84,1.95,sill=True)
    terrace=m.wall((L,-9.43),(R,-9.43))
    for x in (1.4,3.2,5,6.8,8.6):
        sash(terrace,x,36.83,1.6,2.24)
    terrace.box(5.04,42.05,10.07,.25,.25,metal("6f6961"),.07)
    terrace.box(5.04,39.14,10.07,.22,.15,trim,.085)
    access=m.wall((1.23,5.79),(C,5.79))
    for x in (1.03,2.4,3.77):
        sash(access,x,36.74,1.29,2.36)
    for x in (L+.11,R-.11):
        m.box(x,-11.22,36.1,.22,3.58,.59,trim)
        m.box(x,10.15,36.6,.22,5.77,.57,trim)
    m.box(-.19,F+.11,36.1,10.07,.22,.59,stone)
    m.box(-.19,B-.11,36.6,10.07,.22,.57,trim)
    # Roof plant, timber tank and rear terrace.
    x,y=2.58,-5.65
    for dx in (-.93,.93):
        for dy in (-.93,.93):
            m.box(x+dx,y+dy,42.3,.16,.16,1.16,iron)
    m.column(x,y,43.4,1.41,2.87,"987051",20)
    for z in ((43.45,44.18,45.15,46.19) if m.detail else (43.45,46.19)):
        m.column(x,y,z,1.44,.063,iron,20,cap=False)
    m.column(x,y,46.27,1.56,.67,metal("90775f"),20,upper=.09)
    for x,y,z in [(-3.85,-8.36,42.3),(-2,-8.36,42.3),(-2.5,1,39.4),
                  (-2.5,3.18,39.4),(3,4,39.4),(-3.8,6.94,36.6)]:
        m.box(x,y,z,1.35,1.48,.81,metal("878781"),top="c3c4bd")
        m.column(x,y,z+.81,.47,.09,iron,10 if m.detail else 6)
        if m.detail:
            m.column(x,y,z+.90,.15,.06,"adaea4",8)
    m.box(-1.37,9.76,36.6,5,4.63,.09,"ae9479")
    if m.detail:
        for j in range(6):
            m.box(-4.2+j*.71,-5.4,42.3,.13,2.47,.15,"cbc5b9")
        for j in range(5):
            m.box(1.28+j*.67,8.24,36.6,.09,1.7,1.62,iron)
        m.box(2.62,8.24,38.22,2.82,1.72,.09,"958575")
