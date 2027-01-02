"""Waverly Place, looking along the deep axis from the west."""
from math import cos, sin, pi
from art import brick, metal, glass, warm, room_window, ashlar

PLACE = dict(name="177 Waverly Place", at=[-74.00109361, 40.73417063],
             group="building", angle=-77.55, view=[0, -9.5, 8.7, 20.86, 53, 78],
             replace=[[0, 0, 2, 2]])

# +X runs down the block. Retain both light courts and the smaller rear notch.
outline = [(-3.267,-10.365), (3.128,-10.364), (3.128,-5.421),
           (2.191,-5.421), (2.188,6.09), (3.433,6.09), (3.432,11.053),
           (-2.374,11.052), (-2.372,4.324), (-1.727,4.324), (-1.727,2.392),
           (-2.619,2.392), (-2.618,-2.258), (-3.269,-2.258)]
F = -10.365
iron = metal("384047")
edge = metal("596069")
stone = "986951"
trim = "805441"
shade = "50342d"
sash = "30292a"


def build(m):
    fine = m.detail
    m.prism(outline, 0, 17.85, brick("995e49"), "d6d0bf")
    # Sandstone facing and rustication, separated by the string courses.
    def front(x, z, w, h, col, depth=.14, out=.04):
        m.box(x, F-out, z, w, depth, h, col)

    front(-.07, 0, 6.38, 4.91, ashlar("895b44"))
    front(-.07, 4.92, 6.38, 12.12, "785047")
    if fine:
        for i in range(11):
            front(-.07, .06+i*.43, 6.36, .392, (stone, "93624c", "a06e55")[i%3], .09, .105)
    for z in [4.75, 8.03, 11.17, 14.29, 16.98]:
        front(-.07, z, 6.39, .105, shade, .26, .105)
        front(-.07, z+.105, 6.39, .09, stone, .30, .12)

    # First-floor round heads, radiating blocks and glazed fan above the sash.
    for x in [-.06, 1.98]:
        pane = room_window("54443b", x, F, 1.54)
        front(x, 1.49, 1.18, 2.24, sash, .15, .19)
        front(x, 1.57, 1.02, 2.16, pane, .09, .25)
        front(x, 2.64, 1.12, .065, sash, .08, .29)
        n = 14 if fine else 8
        def arch(a, r, d):
            return (x+r*cos(a), F-d, 3.73+r*sin(a))
        for i in range(n):
            a, b = pi*i/n, pi*(i+1)/n
            m.tri(arch(0,0,.295), arch(a,.51,.295), arch(b,.51,.295), pane)
            for r, s, c in [(.51,.59,sash),(.59,.78,stone)]:
                m.quad(arch(a,r,.31), arch(a,s,.31), arch(b,s,.31), arch(b,r,.31), c)
            m.quad(arch(a,.78,.31), arch(a,.78,.09), arch(b,.78,.09), arch(b,.78,.31), trim)
        front(x,4.29,.23,.37,"b28163",.29,.245)
        front(x,1.36,1.54,.2,shade,.45,.26)
        if fine:
            for j in range(8):
                m.column(x-.62+j*.18,F-.4,1.54,.115,.12+.05*(j%3),"536047",5)
    front(.96,1.12,4.25,.16,stone,.36,.17)
    front(1.78,.74,1.24,.37,"54362c",.14,.19)
    for x in [-.06, 1.98]:
        front(x,.04,1.54,.64,glass("312c2b"),.12,.17)
        if fine:
            for dx in [-.55,0,.55]:
                front(x+dx,.035,.046,.67,iron,.09,.247)

    # Double door with a deep transom, pilasters, capitals and paired sconces.
    front(-2.09,.1,1.65,3.89,sash,.17,.17)
    front(-2.09,2.61,1.33,1.2,warm("ae8659"),.1,.245)
    if fine:
        for u in [-2.48,-1.70]:
            front(u,2.6,.04,1.23,sash,.074,.307)
        front(-2.09,3.54,1.38,.045,sash,.082,.32)
    for x in [-2.44,-1.74]:
        front(x,.58,.55,1.87,glass("423936"),.1,.245)
        if fine:
            front(x,.19,.55,.31,"806444",.11,.25)
            front(x,1.16,.045,.21,"cd9962",.11,.30)
    for x in [-2.97,-1.21]:
        front(x,.04,.30,4.12,stone,.39,.235)
        for z in [.14,1.32,3.84,4.24]:
            front(x,z,.41,.16,trim,.48,.25)
        if fine:
            front(x,2.71,.105,.32,iron,.38,.56)
            m.column(x,F-.7,2.64,.145,.13,"e1ddd2",8,upper=.055)
            m.column(x,F-.72,.01,.13,.68,"797a72",6,upper=.205)
            m.column(x,F-.72,.68,.217,.21,"506437",8,upper=.15)
            for dx in [-.1,0,.1]:
                front(x+dx,3.96,.055,.25,stone,.19,.46)
    front(-2.09,3.99,2.04,.37,trim,.48,.23)
    front(-2.09,4.39,2.25,.15,stone,.63,.31)
    front(-2.09,0,1.75,.16,trim,.86,.42)

    def fence(a,b,y,z,h,count):
        for i in range(count+1):
            w = .068 if i in (0,count) else .036
            m.box(a+(b-a)*i/count,y,z,w,w,h,iron)
        for dz in [.14,h-.055]:
            m.box((a+b)/2,y,z+dz,b-a+.07,.08,.06,edge)
    fence(-1.07,1.8,F-1.05,0,1,22 if fine else 6)
    if fine:
        m.box(-3.18,F-.69,.88,.072,1.34,.072,iron)
        for j in range(9):
            m.box(-3.18,F-.48-.11*j,0,.04,.04,.94,iron)
        for x in [-3.18,-1.07,1.8,2.91]:
            y = F-(1.36 if x == -3.18 else 1.05)
            m.column(x,y,.92,.092,.22,iron,6,upper=.057)
            m.column(x,y,1.14,.096,.11,edge,6,upper=.015)
    for x in [-1.07,1.8,2.91]:
        m.box(x,F-.54,.94,.076,1.06,.073,edge)
        m.box(x,F-1.05,0,.095,.095,1.11,iron)

    # Tall three-bay upper facade with a pediment on the first upper right bay.
    levels = [5.04,8.26,11.4,14.52]
    for row,z in enumerate(levels):
        for x in [-2.12,-.08,1.96]:
            h = [2.07,2,1.96,1.77][row]
            front(x,z+.21,1.18,h+.11,sash,.14,.165)
            front(x,z+.27,1.04,h,room_window("536573",x,F,z),.08,.225)
            front(x,z+.26+h*.49,1.11,.057,sash,.08,.27)
            front(x,z+.11,1.42,.13,trim,.34,.145)
            top = z+h+.33
            front(x,top,1.48,.14,stone,.35,.145)
            if fine:
                front(x,top+.14,1.58,.074,shade,.4,.18)
                for u in [x-.636,x+.636]:
                    front(u,top-.25,.12,.3,trim,.26,.14)
            if row == 0 and x>1:
                m.tri((x-.76,F-.27,top+.18),(x+.76,F-.27,top+.18),
                      (x,F-.27,top+.51),trim)
                for s in [-1,1]:
                    m.beam((x+s*.78,F-.29,top+.18),(x,F-.29,top+.53),.075,shade,4)

        # Landings span only two bays. Opposing stringers carry each flight.
        front(-1.11,z,3.88,.104,iron,1.27,.62)
        fence(-3.01,.79,F-1.21,z+.09,.99,23 if fine else 6)
        for u in [-3.01,.79]:
            m.box(u,F-.69,z+1.02,.067,1.1,.06,edge)
            m.box(u,F-.19,z+.09,.065,.065,.96,iron)
            m.beam((u,F-.09,z-.47),(u,F-1.09,z+.035),.048,iron,4)
        if row:
            low = levels[row-1]
            for d in [.42,1.03]:
                m.beam((-.04,F-d,low+.06),(-2.14,F-d,z+.04),.079,edge,4)
            if fine:
                m.beam((-.04,F-1.03,low+.88),(-2.14,F-1.03,z+.86),.028,edge,5)
                for j in range(6):
                    t = j/5
                    front(-.04-2.1*t,low+(z-low)*t,.035,.89,edge,.04,1.03)
            steps = 14 if fine else 7
            for j in range(steps):
                t = (j+.5)/steps
                front(-.04-2.1*t,low+(z-low)*t,.19,.06,iron,.68,.725)
    for x in [-2.91,-2.35]:
        front(x,3.86,.054,10.92,edge,.062,1.28)
    for i in range(32 if fine else 16):
        front(-2.63,3.9+i*(.34 if fine else .68),.57,.04,edge,.056,1.28)

    # Bracketed metal crown.
    front(-.07,17.16,6.39,.57,iron,.39,.17)
    for i in range(9):
        front(-3.02+.738*i,17.22,.18,.58,edge,.64,.31)
    front(-.07,17.78,6.4,.18,edge,.83,.4)
    if fine:
        for i in range(32):
            front(-3.1+.196*i,17.12,.095,.135,edge,.47,.22)

    # Yard and light-court openings.
    for i,z in enumerate([1.35,5.25,8.47,11.61,14.73]):
        for x in [-1.24,.54,2.32]:
            if not fine:
                m.quad((x+.48,11.07,z),(x-.48,11.07,z),(x-.48,11.07,z+1.84),
                       (x+.48,11.07,z+1.84),room_window("566471",x,11,z))
                m.quad((x-.48,11.07,z),(x+.48,11.07,z),(x+.48,11.04,z),(x-.48,11.04,z),sash)
                continue
            m.box(x,11.09,z,1.01,.12,1.88,sash)
            m.box(x,11.16,z+.07,.89,.078,1.74,room_window("566471",x,11,z))
            m.box(x,11.2,z+.87,.96,.07,.065,sash)
            m.box(x,11.13,z-.09,1.19,.27,.11,stone)
        for x,side,ys in [(2.19,1,[-4,-1.8,2.65,4.83]),(-2.618,-1,[-1.16,1.19])]:
            for y in ys:
                if not fine:
                    u = x+side*.023
                    a,b = y-side*.44,y+side*.44
                    m.quad((u,a,z),(u,b,z),(u,b,z+1.64),(u,a,z+1.64),
                           room_window("475662",x,y,z))
                    m.quad((u,a,z),(u,b,z),(x-side*.01,b,z),(x-side*.01,a,z),trim)
                    continue
                m.box(x+side*.03,y,z,.1,.88,1.64,room_window("475662",x,y,z))
                m.box(x+side*.06,y,z-.1,.24,1.08,.115,trim)
                m.box(x+side*.08,y,z+.8,.074,.91,.06,sash)

    for a,b in zip(outline,outline[1:]+outline[:1]):
        wall = m.wall(a,b)
        wall.box(wall.length/2,17.85,wall.length,.14,.28,"b49e89",out=-.07)
    for x,y in [(-1.81,-.38),(1.62,4.75),(-1.66,8.8)]:
        m.box(x,y,17.83,.64,1.13,.73,brick("99664e"))
        m.box(x,y,18.56,.75,1.23,.13,"b69c83")
        for dy in [-.27,.27]:
            m.column(x,y+dy,18.68,.16,.26,iron,8)
    for x,y in [(.52,-7.65),(-.38,1.55),(.68,7.7)]:
        m.box(x,y,17.84,1.32,1.82,.28,edge)
        m.box(x,y,18.12,1.17,1.65,.075,glass("889697"))
        if fine:
            for dy in [-.41,0,.41]:
                m.box(x,y+dy,18.17,1.24,.054,.06,iron)
