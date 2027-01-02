from art import brick, glass, metal, room_window

PLACE = dict(name="38 East 23rd Street", at=[-73.98743372, 40.74035525],
             angle=-28.93, group="building", frame=320, view=[.28, 11.5, 10.9, 20.86, 42, -147],
             replace=[[0, 0, 1, 1]])

W, E, F, B = -3.837, 4.404, 13.444, -9.30
C = .2835
iron = metal("29282c")
pearl, shade, trim = "d2cfca", "aaa8a5", "f0e9da"
sash = metal("494649")


def build(m):
    box = m.box
    shell = brick("977869")
    # Split at the lower roof to keep the junction closed.
    plan = [(W,-16.558),(.302,-16.558),(.302,B),(E,B),(E,F),(W,F)]
    m.prism(plan, 0, 10.2, shell, cap=False)
    m.cap(plan[:3]+[(W,B)], 10.2, "726b67")
    m.prism([(W,B),(E,B),(E,F),(W,F)],10.2,18,shell,cap="857e78")

    def face(x,z,w,h,d,color,start=0):
        box(x,F+(d+start)/2,z,w,d-start,h,color)

    face(C,0,8.24,5.22,.06,"443e3d")
    face(C,5.22,8.24,12.78,.06,pearl)
    # Unequal shop openings either side of the transomed stair door.
    for x,w,frame in [(2.83,2.85,"ebe3cd"),(.83,1.02,iron),(-1.73,3.87,"615247")]:
        face(x,.06,w,3.12,.14,frame,.06)
        face(x,.12,w-.24,2.86,.18,glass("43555a"),.14)
        face(x,2.41,w-.24,.09,.22,frame,.18)
        if w>2:
            face(x,3.18,w-.08,.91,.29,"b28354" if x>0 else "ede1c6",.07)
            face(x,.12,.08,2.29,.23,frame,.18)
            face(x,.06,w,.19,.26,frame,.15)
            if m.detail:
                face(x+w*.29,.22,.06,2.2,.22,frame,.18)
                face(x-.13,.92,.035,.53,.27,"dfc899",.22)
        else:
            face(x,.12,w-.23,.45,.2,iron,.18)
    for z,h,d,col in [(4.54,.18,.19,iron),(4.72,.32,.26,"544c4a"),
                      (5.04,.18,.43,iron),(16.89,.13,.19,shade),
                      (17.02,.59,.14,pearl),(17.61,.13,.31,trim),
                      (17.74,.13,.4,shade),(17.87,.19,.52,iron)]:
        face(C,z,8.24,h,d,col,.06)
    if m.detail:
        for i in range(30):
            x=-3.63+i*.27
            face(x,17.38,.105,.23,.26,trim,.14)
            face(x,4.76,.1,.27,.34,sash,.26)
        for x in [-3.57,-1.04,1.61,4.12]:
            face(x,17.04,.21,.55,.37,shade,.14)
            face(x,17.25,.28,.27,.42,trim,.37)

    for row,(z,h) in enumerate([(5.94,2.32),(10.02,2.04),(13.87,1.72)]):
        for j,x in enumerate([C-2.64,C,C+2.64]):
            tint=room_window(["566978","617380","495e6b"][(row+j)%3],x,F,z)
            face(x,z-.09,1.61,h+.19,.12,shade,.06)
            face(x,z,1.39,h,.16,sash,.12)
            face(x,z+.09,1.2,h-.18,.2,tint,.16)
            face(x,z-.19,1.8,.15,.32,trim,.06)
            face(x,z+h+.1,1.88,.16,.35,trim,.06)
            face(x,z+.52*h,1.23,.063,.24,sash,.2)
            if m.detail:
                face(x,z+.09,.067,h-.18,.25,sash,.2)
                face(x,z+.79*h,1.22,.043,.23,sash,.2)
                face(x,z+h+.26,2.02,.068,.4,shade,.06)
                for side in (-1,1):
                    face(x+side*.785,z-.036,.11,h+.13,.22,trim,.12)
                    face(x+side*.64,z-.41,.14,.22,.23,shade,.06)

    # The two upper flights climb west, with a return drop over the east shop.
    for i,z in enumerate([5.72,9.8,13.65]):
        box(-1.07,F+.84,z,4.83,1.18,.106,iron)
        for h in [.22,1.03]:
            box(-1.07,F+1.41,z+h,4.83,.055,.054,iron)
        for x in [-3.46,1.31]:
            box(x,F+.84,z+1.03,.05,1.16,.054,iron)
        n=32 if m.detail else 8
        for k in range(n+1):
            box(-3.46+4.77*k/n,F+1.41,z+.1,.037,.04,.94,iron)
        if m.detail:
            for x in [-3.22,-2.13,-.98,.16,1.11]:
                m.beam((x,F+.08,z-.54),(x,F+1.32,z),.045,iron,4)
        x0,x1,dz = [(2.92,.98,1.31),(.41,-2.85,4.08),(.41,-2.85,3.85)][i]
        for y in [F+.53,F+1.19]:
            m.beam((x0,y,z-dz),(x1,y,z+.1),.092,iron,4)
        if m.detail:
            steps=17 if i else 7
            for k in range(steps):
                t=(k+.5)/steps
                box(x0+t*(x1-x0),F+.86,z-dz+t*(dz+.1),.22,.68,.048,iron)
    box(2.23,F+.83,4.38,1.58,1.08,.09,iron)
    for x in [.87,1.26]:
        box(x,F+.42,14.56,.046,.05,3.94,iron)
    for i in range(11):
        box(1.065,F+.42,14.85+i*.35,.39,.06,.042,iron)

    for z in [6.05,10.81,14.41]:
        for x in ([-2.72,-.82,1.28,3.19] if z>10 else [1.28,3.19]):
            box(x,B-.043,z,1.02,.086,1.91,room_window("465863",x,B,z))
            if m.detail:
                box(x,B-.1,z-.1,1.24,.23,.1,shade)
                box(x,B-.11,z+.91,1.05,.06,.085,sash)
    for x in [W+.09,E-.09]:
        box(x,2.072,18,.18,22.744,.29,"ada197")
    box(C,F-.1,18,7.88,.2,.32,pearl)
    box(C,B+.09,18,7.88,.18,.22,"ada197")
    for x in [W+.09,.212]:
        box(x,-12.929,10.2,.18,7.258,.23,shell)
    box(-1.767,-16.46,10.2,3.78,.19,.23,shell)
    # Small service cluster toward the rear, subdued field toward the street.
    for x,y,w,d,h in [(-1.98,-7.39,2.02,2.35,.69),(.33,-7.68,1.27,1.46,.52),
                      (3.32,6.42,1.16,2.54,.47),(-2.9,-10.86,1,1.38,.61)]:
        base=18 if y>B else 10.2
        box(x,y,base,w,d,h,metal("a29e97"))
        box(x,y,base+h,w+.09,d+.09,.08,"c9c5b8")
        m.column(x,y,base+h+.08,.36,.06,iron,10)
        m.column(x,y,base+h+.14,.27,.025,shade,10)
