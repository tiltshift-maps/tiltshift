"""Irving Place, east side. Local x runs back from the street."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window, warm

PLACE = dict(name="82 Irving Place", at=[-73.9861297, 40.73714126],
             angle=-28.57, group="building", replace=[[0, 0, 3, 3]],
             view=[-10, -1, 11, 20.04, 51, 86], frame=460)

# Registered outlines from command 66, starting at the party-wall corner.
PLAN = [(-13.077,-8.836), (1.020,-8.846), (.986,-6.302), (3.421,-6.329),
        (3.425,-7.251), (14.723,-7.220), (14.732,6.094), (9.699,6.057),
        (9.675,7.539), (.448,7.495), (.446,5.146), (-4.702,5.189),
        (-4.661,6.421), (-13.051,6.407)]
CORE = [(-2.801,-1.177), (-6.073,-1.179), (-6.059,-3.165),
        (-5.107,-3.215), (-5.152,-4.307), (-2.803,-4.309)]
FRAME = metal("b5aa93")
IRON = metal("333437")
BRASS = metal("ac8653")


def casement(m, wall, s, z, width, front, ac):
    h = 1.77 if front else 1.56
    pane = room_window("50616a" if front else "596469", *wall.pt(s,z+.2))
    wall.panel(s,z,width,h,pane,.075)
    if not m.detail:
        return
    wall.panel(s,z-.065,width+.15,h+.15,"503a31",.03)
    wall.box(s,z-.10,width+.17,.17,.095,"965f47",.08)
    if front:
        for k in range(5):
            wall.panel(s+(k-2)*width/4,z,.066 if k%2==0 else .04,h,FRAME,.11)
        for k in range(6):
            wall.panel(s,z+k*h/5-.018,width,.053 if k==4 else .035,FRAME,.12)
    else:
        wall.panel(s,z,.058,h,FRAME,.11)
        wall.panel(s,z+.94,width,.05,FRAME,.11)
    if ac:
        x = s+ac*(width/2-.31)
        wall.box(x,z+.01,.59,.55,.51,metal("c8bda6"),.31)
        wall.panel(x,z+.06,.49,.40,IRON,.60)
        for k in range(3):
            wall.panel(x,z+.13+k*.12,.48,.03,FRAME,.62)


def entrance(m, w):
    c = 9.83
    w.box(c,0,2.55,.28,2.99,"49362c",.1)
    for sign in (-1,1):
        s = c+sign*.477
        w.panel(s,.18,.875,2.36,glass("28373a"),.26)
        w.box(c+sign*1.18,1.91,.18,.26,.46,warm("ffdb97"),.33)
        if m.detail:
            w.box(c+sign*.115,.88,.04,.09,.51,BRASS,.31)
            w.box(c+sign*1.18,2.37,.24,.32,.07,IRON,.33)
        w.box(c+sign*1.27,0,.074,.074,2.82,BRASS,4.41)
    # Canvas barrel with deep straight valances.
    fabric = "28304b"
    arch = [(c+1.34*cos(i*pi/10),3.02+.64*sin(i*pi/10)) for i in range(11)]
    arch += [(c-1.34,2.71),(c+1.34,2.71)]
    for a,b in zip(arch,arch[1:]+arch[:1]):
        m.quad(w.pt(*a,0),w.pt(*b,0),w.pt(*b,4.54),w.pt(*a,4.54),fabric)
        m.tri(w.pt(c,3,4.54),w.pt(*a,4.54),w.pt(*b,4.54),fabric)
    for lo,hi in ((.18,c-1.44),(c+1.44,15.04)):
        mid = (lo+hi)/2
        w.box(mid,0,hi-lo,.86,.35,"56433b",.62)
        w.box(mid,1.0,hi-lo,.065,.075,IRON,1.09)
        n = round(hi-lo)
        for i in range(n):
            w.box(lo+(i+.5)*(hi-lo)/n,.35,.89,.73,.62+.17*(i%3),
                  ("42593a","536f42","394c32")[i%3],.61)
        if m.detail:
            for i in range(n*6+1):
                w.box(lo+i*(hi-lo)/(n*6),0,.032,.04,1.08,IRON,1.09)


def roof(m,walls):
    for w in walls:
        w.box(w.length/2,19.2,w.length,.20,.26,brick("966651"),-.10,top=False)
        w.box(w.length/2,19.46,w.length,.23,.075,"c2b9a8",-.10)
    m.prism(CORE,19.2,23.58,brick("966451"))
    m.prism(CORE,23.58,23.7,"837c70",cap="ded9c9")
    m.box(-1.02,-2.52,19.2,3.51,1.36,1.26,metal("948f86"),top="bab9ae")
    m.box(12.03,3.27,19.2,.77,4.58,.32,"979891")
    for x,y,h in [(-10,-8,1.46),(-5,-8,1.12),(.35,-4.99,.92),(3,2,1.2),
                  (4,3,.88),(5,1,1.36),(8,-.32,1.33),(2.2,4.1,.94)]:
        m.column(x,y,19.2,.16,h,IRON,6)
        if m.detail:
            m.column(x,y,19.2+h,.21,.11,"b7ae9f",6)
    if m.detail:
        m.box(.79,-.95,19.21,27.32,.105,.08,"888279")
        for i in range(17):
            m.box(-2+i*.89,-.12,19.205,.83,.73,.03,"ded9cc")
        for i in range(6):
            m.box(12+i*.36,.7+i*.78,19.205,.78,.78,.03,"ded9cc",-.43)
        for i in range(4):
            m.box(-2.39+i*.86,-2.52,20.46,.71,1.14,.06,"5d605f")
        for i in range(3):
            m.box(12.03,1.65+i*1.6,19.52,.6,1.36,.07,"717674")


def build(m):
    m.prism(PLAN,0,19.2,brick("ae7254"),cap="c3bfb4")
    walls = list(m.walls(PLAN))
    street = walls[-1]
    entrance(m,street)
    for s in (6.95,11.62):
        street.box(s,3.68,.095,.10,15.52,"93583f",.06)
    # Paired northern bays, wider central brick pier and a narrower end bay.
    for j,(s,width,units) in enumerate(((2.03,2.43,"0+0--+"),(5.62,2.42,"0++--+"),
                                       (9.83,2.32,"00+++0"),(13.44,2.05,"0+00+-"))):
        for floor,unit in enumerate(units):
            if floor or j!=2:
                casement(m,street,s,.72+3.10*floor,width,True,
                         {"0":0,"+":1,"-":-1}[unit])
    # Recessed courts and back wing. Leave the shared south wall uninterrupted.
    for idx,bays in [(2,[1.15]),(4,[1.3,4.1,6.6,9.97]),(5,[1.52,4.6,8.64,11.77]),
                     (6,[1.25,3.83]),(8,[1.42,4.87,7.59]),(10,[1.16,3.93]),(12,[2,6])]:
        for j,s in enumerate(bays):
            width = 1.94 if idx==5 else (1.06 if (j+idx)%3==0 else 1.54)
            for f in range(6):
                casement(m,walls[idx],s,.89+3.10*f,width,False,
                         int((j+idx+f*3)%7==0))
    roof(m,walls)
