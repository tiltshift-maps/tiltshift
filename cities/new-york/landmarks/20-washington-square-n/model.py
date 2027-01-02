"""20 Washington Square North and the connected MacDougal Alley wing."""
from math import sin, cos, pi
from art import brick, metal, glass, room_window

PLACE = dict(name="20 Washington Square North", at=[-73.99762273, 40.73207813],
             group="building", angle=-28.84, view=[0, -14, 9, 20.23, 60, 13],
             detail=52, replace=[[0, 0, 3, 3]])

# Counterclockwise NYC outline, starting on the slightly skew park frontage.
plan = [(-7.175,-18.779), (7.894,-19.797), (7.889,-3.302), (7.889,-1.838),
        (2.236,-1.839), (2.233,8.782), (2.871,8.782), (2.871,9.795),
        (7.886,9.796), (7.884,13.966), (7.883,17.096), (7.883,19.490),
        (7.883,19.785), (-2.290,19.783), (-7.187,19.782), (-7.184,12.210),
        (-7.182,5.660), (-7.180,-2.332), (-7.180,-3.048), (-3.648,-3.047),
        (-3.647,-8.474), (-7.178,-8.475)]
joint = [plan[7], (2.234,9.795), (2.234,11.08), (1.05,11.08),
         (1.05,12.57), (-3.28,12.57), (-3.28,10.08), (-7.183,10.08)]
stone, cream, trim = "cab9a4", "f5e9d2", "dfd4be"
iron, sash = metal("302f36"), "51474a"


def arch_band(w, s, z, r, width, color, depth):
    count = 16 if w.model.detail else 8

    def point(i, radius):
        a = pi*i/count
        return w.pt(s+radius*cos(a), z+radius*sin(a), depth)

    for i in range(count):
        w.model.quad(point(i,r), point(i,r+width), point(i+1,r+width), point(i+1,r), color)


def opening(w, s, z, h, width=1.19, arched=False, formal=True):
    m = w.model
    pane = room_window("465969", *w.pt(s,z))
    if arched:
        w.arch(s,z,width,h+width/2,sash,.04)
        w.arch(s,z+.09,width-.18,h+width/2-.18,pane,.075)
        arch_band(w,s,z+h,width/2,.17,cream,.11)
        if m.detail:
            arch_band(w,s,z+h,width/2+.04,.045,stone,.14)
    else:
        w.panel(s,z,width,h,sash,.04)
        w.panel(s,z+.085,width-.17,h-.17,pane,.075)
    if formal:
        w.box(s,z-.125,width+.18,.265,.14,trim,.082)
        if arched:
            w.box(s,z+h+width/2-.08,.18,.29,.31,stone,.09)
        else:
            w.box(s,z+h,width+.21,.28,.135,trim,.085)
            w.box(s,z+h+.135,.40,.295,.085,cream,.09)
    else:
        w.panel(s,z-.12,width+.18,.12,stone,.09)
    if m.detail:
        w.panel(s,z+h*.50,width,.068,trim if formal else sash,.11)
        if arched or not formal:
            for dx in (-width*.14,width*.14):
                w.panel(s+dx,z+.09,.035,h+(.38 if arched else -.18),sash,.13)
        if arched:
            w.panel(s,z+h,width,.075,sash,.12)
        elif formal:
            for dx in (-.55,.55):
                w.box(s+dx,z+h-.045,.105,.095,.15,stone,.21)


def rail(w, s, start, end, rise, fall, n):
    m = w.model
    for i in range(1 if fall else 0,n+1):
        t = i/n
        w.box(s,rise-t*fall-.17,.055,.06,1.10,iron,start+t*(end-start))
    m.beam(w.pt(s,rise+.9,start),w.pt(s,rise+.9-fall,end),.052,iron,6)


def entrance(w):
    m = w.model
    s = 8.05
    w.arch(s,2,2.1,3.75,glass("392f30"),.055)
    arch_band(w,s,4.7,1.05,.27,cream,.14)
    arch_band(w,s,4.7,1.12,.055,stone,.17)
    w.box(s,5.63,.40,.38,.54,trim,.13)
    w.box(s,2,1.98,.23,2.59,cream,.08)
    w.box(s,4.59,2.28,.36,.12,stone,.15)
    for side in (-1,1):
        x = s+side*1.19
        w.box(x,2,.27,.38,2.7,trim,.11)
        for z in (2.69,3.34,4,4.63):
            w.box(x,z,.36,.48,.16,cream,.14)
        if m.detail:
            for u in (.24,.68):
                w.panel(s+side*u,3.29,.195,.65,glass("586774"),.22)
            w.panel(s+side*.46,2.34,.72,.64,trim,.225)
            w.panel(s+side*.46,2.42,.59,.48,cream,.25)
            w.box(s+side*.095,3.02,.055,.16,.25,iron,.244)
    w.box(s,0,3.1,1.06,2,stone,.49,cream)
    for i in range(9):
        w.box(s,0,3.1,.305,1.8-.2*i,stone,1.1725+.305*i,cream)
    for side in (-1,1):
        x = s+side*1.46
        rail(w,x,.25,.99,2,0,4 if m.detail else 1)
        rail(w,x,.99,3.64,2,1.78,13 if m.detail else 5)
        w.box(s+side*1.73,0,.36,.54,.55,trim,3.48,cream)
        if m.detail:
            w.box(x,.22,.10,.10,1.07,iron,3.64)


def front(w):
    m = w.model
    c = w.length/2
    w.panel(c,0,w.length,1.83,"aba49a")
    w.box(c,1.83,w.length,.26,.17,trim,.08)
    for z,h,out,d,color in [(17.49,.12,.11,.28,stone),(17.61,.57,.08,.24,trim),
                             (18.18,.15,.18,.46,stone),(18.33,.17,.24,.58,cream)]:
        w.box(c,z,w.length,d,h,color,out)
    if m.detail:
        for i in range(32):
            w.box(.26+i*.47,17.65,.155,.31,.51,cream,.18)
    bays = [1.77,5.35,8.05,10.65,13.34]
    w.panel(c,16.48,w.length,.16,trim,.026)
    for i,s in enumerate(bays):
        if i != 2:
            opening(w,s,2.86,2.68)
            opening(w,s,.16,1.20,1.32,formal=False)
            w.box(s,1.36,1.69,.29,.18,stone,.10)
            w.box(s,1.25,.29,.34,.39,trim,.12)
            if m.detail:
                for j in range(7):
                    w.box(s+(j-3)*.18,.13,.042,.075,1.25,iron,.155)
        opening(w,s,7.18,2.51)
        opening(w,s,11.36,2.02)
        opening(w,s,15.02,1.54,arched=True)
        if m.detail and i in (0,2,3):
            w.box(s,11.4,.64,.52,.39,trim,.225)
            w.panel(s,11.46,.53,.23,sash,.51)
    entrance(w)
    # Small roof cross seated behind the crown.
    w.box(c,18.49,.095,.11,1.16,trim,-.19)
    w.box(c,19.22,.71,.09,.10,cream,-.19)


def alley(w):
    m = w.model
    w.box(7.53,8.82,15,.32,.29,"874938",.08)
    for i in range(6):
        s = 1.36+i*2.47
        for z in (1.13,5.01):
            opening(w,s,z,2.13,1.4,formal=False)
            w.box(s,z+2.13,1.65,.2,.24,brick("804437"),.07)
        if m.detail:
            for j in range(8):
                w.box(s+(j-3.5)*.18,1,.04,.06,2.27,iron,.14)
    w.box(7.53,4.56,8.3,1.05,.16,iron,.47)
    w.box(7.53,5.63,8.30,.075,.08,iron,.96)
    n = 34 if m.detail else 9
    for i in range(n+1):
        w.box(3.42+8.22*i/n,4.70,.05,.065,.95,iron,.96)
    for s in (3.42,11.64):
        w.box(s,5.63,.065,.98,.08,iron,.46)
    for s in (3.58,4.15):
        w.box(s,.48,.065,.09,4.18,iron,.88)
    for i in range(12):
        w.box(3.865,.65+i*.34,.55,.055,.049,iron,.88)


def build(m):
    red = brick("ad5142")
    m.prism(plan,0,9.2,red,cap=False)
    m.cap(plan[8:16]+joint[::-1],9.2,"c6c3b9")
    upper = plan[:7]+joint+plan[16:]
    m.prism(upper,9.2,18.5,red,"55565c")
    front(m.wall(*plan[:2]))
    alley(m.wall(plan[12],plan[14]))
    for a,b,n in [(plan[4],plan[5],4),(plan[19],plan[20],2),
                  (plan[3],plan[4],2),(plan[16],plan[17],3),
                  (joint[4],joint[5],2)]:
        w = m.wall(a,b)
        for z in (2.95,7.25,11.42,15.05):
            if z<10 and a in (plan[16],joint[4]):
                continue
            for i in range(n):
                opening(w,w.length*(i+.5)/n,z,1.83,1.04,formal=False)
    # Pale coping at the court and a dark membrane with a stair head and vent.
    for a,b in [(plan[4],plan[5]),(plan[18],plan[19]),(plan[19],plan[20]),
                (plan[20],plan[21]),(plan[3],plan[4]),(joint[5],joint[6]),
                (joint[6],joint[7]),(joint[4],joint[5])]:
        w = m.wall(a,b)
        w.box(w.length/2,18.49,w.length,.16,.19,stone,-.085)
    m.box(-2.2,-2.18,18.5,2.49,2.76,1.24,brick("87483e"),top="737074")
    m.box(-2.2,-2.18,19.74,2.66,2.93,.14,"918982")
    m.box(-1.22,6.18,18.5,1.36,1.96,.72,metal("717378"))
    m.box(-1.22,6.18,19.22,1.48,2.08,.11,"909092")
    m.box(-5.62,12.0,9.2,1.31,1.32,.54,"939893")
    if m.detail:
        for i in range(6):
            m.box(-1.22,5.46+i*.28,19.33,1.14,.108,.045,iron)
        for x in (-5.88,-5.36):
            m.column(x,12,9.74,.21,.13,iron,8)
        for y in (-16,-12,-8):
            m.box(-6.29,y,18.5,.46,.52,.34,"766562")
            m.column(-6.29,y,18.84,.12,.38,metal("938e86"),8)
