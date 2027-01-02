"""416 West 23rd. Local north is out towards the street."""
from math import cos, sin, tau
from art import brick, glass, metal, room_window

PLACE = dict(name="416 West 23rd Street", at=[-74.00218245, 40.74660125],
             angle=-29.064365, group="building", view=[0, 1, 11, 19.85, 35, -146], frame=390,
             replace=[[0, 0, 2, 2]])

F = 9.67046
plan = [(-7.17754,-10.50751), (.99552,-10.50753), (.9957,-8.51489),
        (7.55137,-8.51486), (7.55159,-6.57334), (7.55318,F),
        (-7.17557,F), (-7.17735,-8.52722)]
iron = metal("29282a")
sash = "302a29"
coping = "a59181"
wall = brick("995542")


def build(m):
    box = m.box
    # A recessed vestibule interrupts the first storey only.
    recess = [(1.03,F), (1.03,F-.92), (-.68,F-.92), (-.68,F)]
    m.prism(plan[:6]+recess+plan[6:], 0, 3.08, wall, cap=False)
    m.prism(plan, 3.08, 22.4, wall, "bcb7aa")
    box(.175, F-.46, 3.04, 1.71, .92, .04, "51413b", top=False)
    box(.175, F-.88, .04, 1.7, .09, 3, iron)
    box(.175, F-.82, .23, 1.45, .05, 2.65, glass("434644"))
    box(.175, F-.4, 0, 1.7, 1.12, .09, "c2b198")
    if m.detail:
        for x in (-.37,.72):
            box(x, F-.78, .12, .06, .06, 2.34, iron)
        box(.175, F-.78, 2.45, 1.65, .06, .09, iron)
        box(.6, F-.72, .97, .045, .07, .5, metal("ccad73"))
        box(.17, F-.52, 2.99, .55, .21, .05, "ffe5ba")

    def panel(x,y,z,w,h,tint):
        dx = w/2 if y > 0 else -w/2
        m.quad((x+dx,y,z),(x-dx,y,z),(x-dx,y,z+h),(x+dx,y,z+h),tint)

    def bay(x,y,z,w,h,parts,vent=False):
        s = 1 if y>0 else -1
        pane = room_window("50606a" if parts==1 else "495961",x,y,z)
        panel(x,y+s*.035,z-.08,w+.16,h+.17,sash)
        panel(x,y+s*.07,z,w,h,pane)
        for k in range(1,parts):
            panel(x-w/2+w*k/parts,y+s*.105,z,.085,h,iron)
        if m.detail:
            panel(x,y+s*.14,z+h*.53,w,.075,iron)
            box(x,y+s*.088,z-.12,w+.18,.19,.085,"897869")
            box(x,y+s*.068,z+h+.055,w+.21,.155,.095,"613e32")
        if vent:
            vx = x+(w/4 if parts==2 else 0)
            panel(vx,y+.05,z-.84,.78,.55,"644338")
            panel(vx,y+.09,z-.79,.68,.45,iron)
            if m.detail:
                for j in range(4):
                    panel(vx,y+.13,z-.73+j*.10,.64,.033,"786e60")

    for level in range(6):
        z = .85+level*3.58
        if level:
            for x,w,n in [(6.16,1.06,1),(2.74,1.75,2),(-.28,1.59,2),
                          (-3.16,.94,1),(-5.91,1.12,1)]:
                bay(x,F,z,w,1.97,n,True)
        else:
            for x,w,n in [(6.16,1.06,1),(2.93,2.36,3),(-2.58,2.38,3),(-5.91,1.12,1)]:
                bay(x,F,.71,w,2.24,n)
        for x in (-5.95,-3.21,-.5,2.58,5.96):
            bay(x,-10.508 if x<1 else -8.515,z,1.68 if x in (-3.21,2.58) else 1.05,
                1.92,2 if x in (-3.21,2.58) else 1)

    # Shallow coping and four round vents in the high face of the parapet.
    box(.189,F-.13,22.4,14.72,.26,.92,wall)
    box(.189,F-.13,23.32,14.72,.31,.07,coping)
    for x in (6.16,2.74,-.28,-5.91):
        for rad,y,t in [(.33,F+.04,"784233"),(.246,F+.08,iron)]:
            for j in range(12):
                def pt(k):
                    return (x+rad*cos(k*tau/12), y, 22.57+rad*sin(k*tau/12))
                m.tri((x,y,22.57),pt(j+1),pt(j),t)
        if m.detail:
            for dz in (-.08,.06):
                panel(x,F+.12,22.57+dz,.42,.042,"897768")

    # Black iron runs rise toward the east, between the paired bays.
    def rail(x,y,z,w,count):
        box(x,y,z+.93,w,.064,.065,iron)
        for j in range(count+1):
            box(x-w/2+j*w/count,y,z,.047,.048,.94,iron)
    for i in range(5):
        z = 3.94+3.58*i
        box(1.24,F+.59,z,3.63,1.19,.13,iron)
        rail(1.24,F+1.16,z+.13,3.58,20 if m.detail else 5)
        for x in (-.55,3.03):
            box(x,F+.6,z+1.06,.06,1.15,.065,iron)
            if m.detail:
                for j in range(1,6):
                    box(x,F+j*.19,z+.13,.05,.05,.93,iron)
                m.beam((x,F,z-.68),(x,F+1,z),.05,iron,4)
        if i<4:
            for y in (F+.36,F+1.03):
                for dh in (0,.88):
                    m.beam((.04,y,z+.12+dh),(2.44,y,z+3.7+dh),.062,iron,4)
            if m.detail:
                for j in range(1,15):
                    u=j/15
                    box(.04+2.4*u,F+.695,z+.06+3.58*u,.19,.68,.065,iron)
                    if j%2==0:
                        box(.04+2.4*u,F+1.03,z+.12+3.58*u,.045,.045,.88,iron)
    if m.detail:
        rail(-4.51,F+1,.05,4.66,29)
        for x in (-6.84,-2.18):
            box(x,F+.5,.98,.067,1,.07,iron)
            for j in range(1,6):
                box(x,F+j*.16,.04,.05,.05,.94,iron)

    # Registered stair/elevator volume corrected with the main roof.
    hut = [(-7.17,-.52),(.60,-.52),(.60,.64),(1.75,.64),
           (1.75,2.84),(-4.62,2.84),(-4.62,1.97),(-7.17,1.97)]
    m.prism(hut,22.4,24.5,brick("794c40"),"605e59")
    for x,y,w,d in [(-7.06,-5.51,.22,9.99),(-7.06,5.68,.22,7.41),
                    (7.43,.44,.23,17.91),(-3.09,-10.39,8.16,.23),
                    (4.27,-8.4,6.55,.22),(.88,-9.4,.22,1.74)]:
        box(x,y,22.4,w,d,.46,wall,top=coping,bottom=False)
    for x,y in [(-.39,6.76),(3.03,4.59),(-1.4,-4.76)]:
        box(x,y,22.4,1.74,1.27,.28,"82776e",top=glass("56616a"),bottom=False)
        if m.detail:
            for a in (-.81,0,.81):
                box(x+a,y,22.68,.065,1.27,.06,coping)
    for x in (-1.8,2.75):
        box(x,9.31,22.4,.45,.56,1.45,wall,top="684940")
    if m.detail:
        for x,y in [(4.9,2),(5.4,-2.3),(-5.6,-2.1),(3.3,-4.8)]:
            m.column(x,y,22.4,.22,.64,metal("797878"),8)
            m.column(x,y,23.04,.29,.1,metal("aaa79c"),8)
