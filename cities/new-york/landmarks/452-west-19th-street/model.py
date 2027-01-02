"""West 19th Street runs along the positive Y end. Front stations go west."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="452 West 19th Street", at=[-74.00553306, 40.74483162],
             angle=-29.19, group="building", view=[0, 6, 10, 20.13, 39, -141],
             replace=[[0, 0, 2, 2]])

cream = brick("e5d6bc")
stone = "c8ae8e"
iron = metal("292932")
edge = metal("575354")
roof = "c7c5bd"
front = 13.47


def build(m):
    plan = [(-7.71,-13.47), (7.73,-13.47), (7.71,front), (-7.726,front)]
    # Return to the footprint at both ends of the three registered west
    # faces (24.4, 37.2 and 4.3 m). Round inward on the 5 mm mesh grid.
    plan.extend([(-7.725,12.605), (-7.145,12.605), (-7.155,8.015),
                 (-7.195,.905), (-7.16,-9.03), (-7.71,-9.03)])
    m.prism(plan, 0, 4.08, "7c7470", cap=False)
    m.prism(plan, 4.08, 18.7, cream, cap=roof)
    f = m.wall(plan[2], plan[3])
    rear = m.wall(*plan[:2])

    # Group the paired middle openings around the escape stairs.
    for side in (f, rear):
        for level in range(5):
            if side is f and not level:
                continue
            z = 1.23 + level*3.51
            for j,s in enumerate((1.31,3.46,5.61,9.72,11.91,14.09)):
                pane = room_window(("466077","536875","3e5061")[(level+j)%3],
                                   *side.pt(s,z))
                if level == 4 and side is f:
                    for width, paint, out in ((1.02,iron,.04),(.84,pane,.08)):
                        side.arch(s,z,width,1.86,paint,out)
                    if not m.detail:
                        continue
                    # Projecting archivolt with short horizontal imposts
                    for i in range(12):
                        def arc(k,r,d):
                            a = pi*k/12
                            return side.pt(s+r*cos(a), z+1.37+r*sin(a), d)
                        m.quad(arc(i,.67,.16),arc(i,.81,.16),
                               arc(i+1,.81,.16),arc(i+1,.67,.16),stone)
                        for r in (.67,.81):
                            m.quad(arc(i,r,.01),arc(i+1,r,.01),
                                   arc(i+1,r,.16),arc(i,r,.16),stone)
                    for dx in (-.74,.74):
                        side.box(s+dx,z+1.27,.25,.22,.10,stone,.08)
                else:
                    side.panel(s,z,1.01,1.87,iron,.04)
                    side.panel(s,z+.08,.85,1.71,pane,.08)
                    if side is f:
                        side.box(s,z+1.87,1.18,.20,.22,stone,.07)
                if m.detail:
                    side.panel(s,z+.92,.94,.07,iron,.115)
                    side.box(s,z-.11,1.14,.23,.11,stone,.08)
                if m.detail and side is f and (j in (2,3,5) or j==0 and level<3):
                    side.panel(s,z-.51,.68,.34,edge)
                    for k in range(3):
                        side.panel(s,z-.45+.1*k,.65,.035,iron,.07)

    for z,d,h,c in ((3.83,.14,.25,"69625e"),(15,.24,.12,stone),
                    (15.14,.32,.12,"ead8ba"),(17.48,.18,.1,stone),
                    (17.72,.2,.09,stone),(18.03,.21,.09,stone),
                    (18.32,.27,.13,"edddc5"),(18.46,.37,.24,stone)):
        f.box(7.72,z,15.43,d,h,c,d*.42)
    for k in range(16 if m.detail else 0):
        s = .21+k
        f.box(s,17.58,.24,.25,.74,"dfcdb0",.14)
        if m.detail:
            f.box(s,17.64,.29,.14,.13,stone,.24)
    if m.detail:
        for k in range(44):
            f.box(.18+.35*k,14.91,.19,.14,.09,stone,.06)

    for s,w in ((1.93,1.92),(5.93,1.28),(12.68,.95),(14.31,1.96)):
        f.panel(s,1.18,w,1.98,iron)
        f.panel(s,1.27,w-.15,1.8,room_window("384959",*f.pt(s,1.27)),.075)
        f.panel(s,2.12,w,.075,edge,.11)
        f.panel(s,1.18,.07,1.98,iron,.12)
        if m.detail and s<7:
            for j in range(-4,5):
                f.panel(s+j*w/10,1.18,.025,1.98,iron,.15)
    f.panel(8.55,.76,1.55,2.64,iron)
    f.panel(8.44,.84,.96,2.22,glass("263139"),.08)
    f.panel(8.84,1.57,.045,.48,"c9b290",.13)
    f.box(8.55,3.44,2.8,1.84,.34,iron,.9)
    for i in range(6):
        f.box(8.55,i*.13,2.11,1.9-.26*i,.13,"928982",.95-.13*i)
    for s,w in ((5.05,4.83),(12.01,4.73)):
        f.box(s,0,w,1,.91,edge,.5)
        for i in range(5):
            m.column(*f.xy(s+(i-2)*.89,.52),.91,.43,1.31+.33*(i%2),
                     "4b6041",7,upper=.14)
    if m.detail:
        for s in (7.49,9.61):
            m.wire(f.pt(s,1.65,.15),f.pt(s,1,1.82),.045,"272729")
            for j in range(6):
                m.wire(f.pt(s,.78-.13*j,.2+.32*j),f.pt(s,1.63-.13*j,.2+.32*j),.027,"272729")
        for s in (7.64,9.46):
            f.box(s,2.12,.14,.14,.64,iron,.08)
            f.panel(s,2.24,.08,.38,"f3d9ad",.17)
    escape(m,f)
    rooftop(m)


def escape(m,f):
    def rail(a,b,r=.023):
        m.wire(f.pt(*a),f.pt(*b),r,"292833")
    for level in range(4):
        z=4.57+3.51*level
        for s,w in ((5.61,1.71),(9.72,1.71),(7.665,2.4)):
            f.box(s,z-.12,w,1.25 if w<2 else .39,.12,iron,.625 if w<2 else .195)
        for s in (4.8,6.43,8.89,10.53):
            rail((s,z-.76,0),(s,z-.1,1.21),.046)
            rail((s,z,1.23),(s,z+.94,1.23),.04)
        for s in (4.8,10.53):
            rail((s,z+.94,0),(s,z+.94,1.23),.033)
        rail((4.8,z+.94,1.23),(10.53,z+.94,1.23),.035)
        rail((4.8,z-.07,1.23),(10.53,z-.07,1.23),.055)
        n=34 if m.detail else 12
        for k in range(1,n):
            s=4.8+5.73*k/n
            rail((s,z-.07,1.23),(s,z+.94,1.23),.017)
        if level==3:
            continue
        for d in (.45,1.16):
            rail((6.44,z,d),(8.91,z+3.51,d),.076)
            rail((6.44,z+.8,d),(8.91,z+4.31,d))
            for k in range(6):
                s,h=6.44+.494*k,z+.702*k
                rail((s,h,d),(s,h+.8,d))
        if not m.detail:
            m.quad(f.pt(6.44,z,.45),f.pt(6.44,z,1.16),f.pt(8.91,z+3.51,1.16),f.pt(8.91,z+3.51,.45),iron)
        for k in range(15 if m.detail else 0):
            f.box(6.51+.164*k,z+.234*k,.19,.75,.055,iron,.8)
    for s in (10.04,10.45):
        rail((s,3.55,1.24),(s,5.46,1.24))
    for k in range(7):
        rail((10.04,3.6+k*.29,1.24),(10.45,3.6+k*.29,1.24))


def rooftop(m):
    m.box(5.24,9.75,18.7,4.94,7.4,3.5,cream,top="afa99f",bottom=False)
    ridge=[(-4.49,-1.11),(-.46,-1.15),(1.08,-.58),(2.93,-.55),
           (2.92,2.16),(.90,2.18),(-.77,1.46),(-4.49,1.46)]
    m.prism(ridge,18.7,21.7,brick("b5a796"),cap="e2ded4")
    for x in (-2.18,2.18):
        m.box(x,-5.69,18.7,1.92,1.89,.25,edge,bottom=False)
        m.box(x,-5.69,18.95,1.71,1.67,.11,glass("546270"),bottom=False)
        if m.detail:
            m.box(x,-5.69,19.06,.09,1.7,.06,edge)
    m.box(4.87,9.42,22.2,1.63,2.4,.39,edge,bottom=False)
    for y in (8.91,9.96):
        m.column(4.87,y,22.59,.47,.14,"858886",10)
    m.box(7.59,-3.7,18.7,.2,19.47,.34,stone,bottom=False)
    # Fold the coping around the rear return, staying on the main roof.
    m.prism([(-7.69,-13.435), (-7.49,-13.435), (-7.49,-9.25),
             (-6.94,-9.25), (-6.975,.905), (-6.945,6.035),
             (-7.145,6.035), (-7.175,.905), (-7.14,-9.05),
             (-7.69,-9.05)], 18.7, 19.04, stone)
    m.box(0,-13.34,18.7,14.98,.22,.34,stone,bottom=False)
