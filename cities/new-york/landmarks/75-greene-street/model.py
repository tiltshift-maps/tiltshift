"""75 Greene Street. Local x runs up Greene, y into the lot."""
from math import sin, cos, pi
from art import brick, glass, metal, room_window, standing_seam

PLACE = dict(name="75 Greene Street", at=[-74.00089448, 40.72352516],
             angle=57.253283, group="building", replace=[[0, 0, 4, 6]],
             view=[0, -12.5, 13.6, 20.38, 43, -43], detail=55)

F = -12.66725
plan = [(-3.88529,F), (3.87896,F), (3.88427,12.66724),
        (3.22571,12.66722), (-3.87989,12.66728), (-3.88060,9.30494)]
ivory = metal("f9f3e4")
cream = metal("eaddc5")
shade = "bcae99"
iron = metal("292d35")
sash = metal("e7d8b9")
zinc = metal("858886")


def build(m):
    fine = m.detail
    box = m.box
    m.prism(plan, 0, 26.10, brick("ab8270"), cap="e6e2da")

    def face(x, z, w, h, paint, out):
        y = F-out
        l, r = x-w/2, x+w/2
        m.quad((l,y,z),(r,y,z),(r,y,z+h),(l,y,z+h),paint)

    def trim(x, z, w, h, depth, paint=ivory):
        box(x, F-depth/2, z, w, depth, h, paint)

    def rail(a, b, r=.026):
        m.beam(a, b, r, iron, 4)

    # Recessed sash behind a row of three shallow, round-shouldered arches.
    def arch(x, z):
        for side in (-1,1):
            points = []
            for k in range(6):
                t = pi*k/10
                points.append((x+side*(.63+.47*cos(t)), z+.47*sin(t)))
            for (u,v),(s,t) in zip(points, points[1:]):
                m.quad((u,F-.32,v),(s,F-.32,t),(s,F-.32,z+.53),(u,F-.32,z+.53),cream)
                m.quad((u,F-.32,v),(s,F-.32,t),(s,F-.09,t),(u,F-.09,v),shade)
                m.beam((u,F-.34,v),(s,F-.34,t),.038,ivory,5)
        box(x,F-.21,z+.44,1.26,.28,.09,ivory)

    def escape(i, z, next_z):
        y = F-1.29
        box(0,F-.78,z,1.86,1.04,.085,iron)
        for x in (-.89,.89):
            box(x,F-.78,z+.95,.045,1.05,.05,iron)
            for d in (y,F-.31):
                box(x,d,z,.055,.055,1,iron)
            if fine:
                rail((x,y,z),(x,F-.25,z-.6),.04)
                for d in (.5,.7,.9,1.1):
                    box(x,F-d,z,.025,.025,.95,iron)
        box(0,y,z+.95,1.85,.055,.055,iron)
        if fine:
            for j in range(-5,6):
                box(j*.15,y,z,.027,.032,.96,iron)
            for x in (-.6,.6):
                for side in (-1,1):
                    rail((x+side*.26,y-.035,z+.11),(x-side*.26,y-.035,z+.87),.021)
        # Ladder rails lean back toward the next landing.
        if i == 3:
            return
        a, b = -.48,.48
        for x in (-.215,.215):
            rail((x+a,y-.13,z),
                 (x+b,F-.48,next_z+.35),.04)
        if fine:
            start = z
            for k in range(1,16):
                t = k/16
                x = a+(b-a)*t
                box(x,y-.13+.94*t,start+(next_z+.35-start)*t,.44,.04,.035,iron)

    face(0,0,7.75,26.1,cream,.025)
    for x in (-3.59,3.59):
        trim(x,0,.56,25.25,.36)
    levels = [6.25,11.13,15.78,20.23,24.53]
    for i,(z,top) in enumerate(zip(levels, levels[1:])):
        h = top-z
        trim(0,z-.16,7.72,.2,.48)
        trim(0,z-.28,7.7,.12,.36,shade)
        for x in (-2.23,0,2.23):
            paint = room_window("68808a" if i%2 else "78909b",x,F,z)
            face(x,z+.1,2.08,h-.87,shade,.055)
            face(x,z+.18,1.92,h-1.05,paint,.09)
            face(x,z+h*.48,1.95,.085,sash,.125)
            if fine:
                face(x,z+.18,.046,h-1.05,sash,.13)
                for s in (-1,1):
                    trim(x+s*.998,z+.08,.08,h-1,.155,sash)
                arch(x,top-1.08)
        if fine:
            trim(0,top-.63,6.75,.33,.31,cream)
        for x in (-1.115,1.115):
            m.column(x,F-.22,z+.24,.158,h-1.29,ivory,10 if fine else 6,.118)
            trim(x,z+.04,.4,.26,.42,cream)
            trim(x,top-1.1,.41,.13,.44)
            if fine:
                m.column(x,F-.22,top-1.31,.123,.22,cream,10,.206)
                m.column(x,F-.22,z+.3,.186,.11,ivory)
        if fine:
            for x in (-3.59,3.59):
                face(x,z+.35,.32,h-1,cream,.38)
                trim(x,z-.38,.57,.18,.49,cream)
                for j in (-1,0,1):
                    trim(x+j*.15,z-.58,.087,.2,.42)
        escape(i,z+.06,top)

    # Street doors, transom, tall display windows and basement grilles.
    for x in (-2.23,2.23):
        face(x,.13,1.92,.66,iron,.08)
        face(x,.96,1.99,3.92,glass("506673"),.09)
        trim(x,.78,2.11,.16,.26)
        if fine:
            for j in range(-7,8):
                trim(x+j*.12,.15,.03,.59,.13,shade)
    face(0,.03,2,4.9,shade,.07)
    face(0,3.78,1.86,1.06,glass("3e5159"),.11)
    trim(0,3.55,2,.18,.22)
    for x in (-.47,.47):
        face(x,.08,.91,3.46,ivory,.125)
        face(x,.93,.68,2.4,glass("455862"),.15)
        if fine:
            face(x,.28,.65,.47,cream,.15)
            trim(x*.38,1.1,.04,.65,.24,iron)
    for x in (-1.115,1.115):
        m.column(x,F-.25,.18,.238,4.64,ivory)
        m.column(x,F-.25,0,.3,.18,cream)
        m.column(x,F-.25,4.68,.25,.24,cream,12,.35)
        trim(x,4.92,.74,.14,.64)
        if fine:
            for j in range(-4,5):
                m.column(x+.24*sin(j*.34),F-.25-.24*cos(j*.34),.21,.024,1.47,cream,5)
            m.column(x,F-.25,1.67,.267,.14,cream)
    trim(0,5.07,7.62,.58,.4)
    trim(0,5.65,7.75,.17,.62)
    if fine:
        box(3,F-.97,4.74,.06,1.7,.075,iron)
        box(3,F-1.18,3.59,.038,1.18,1.12,ivory)
        for j in range(-8,9):
            trim(j*.41,5.51,.15,.14,.55,cream)

    # Modillion crown with paired end consoles, smaller intermediate brackets.
    trim(0,24.47,7.75,.21,.49)
    trim(0,24.68,7.72,1.15,.38,cream)
    trim(0,25.7,7.75,.23,.83)
    trim(0,25.93,7.75,.23,.92,cream)
    trim(0,26.16,7.75,.12,.98)
    for j in range(-3,4):
        x = j*1.15
        trim(x,24.59,.33,1.1,.65)
        trim(x,25.25,.4,.45,.8,cream)
        if fine:
            trim(x,24.48,.41,.19,.69,cream)
            m.beam((x-.21,F-.76,25.46),(x+.21,F-.76,25.46),.155,ivory,10)
    if fine:
        for j in range(-15,16):
            if j%5:
                trim(j*.23,25.43,.114,.27,.59)

    for x in (-3.78,3.78):
        if x < 0:
            for y,d in [(-7.04,11.24),(9.02,7.28)]:
                box(x,y,26.1,.17,d,.33,cream,top=zinc)
        else:
            box(x,0,26.1,.17,25.31,.33,cream,top=zinc)
    box(0,12.56,26.1,7.38,.18,.32,zinc)
    # Raise the central roof on the 71 side, respecting the survey step.
    box(-.837,1.98,26.1,6.08,6.8,3.3,standing_seam("979797"),top="eeeae1")
    for y,s in [(-1.42,-1),(5.38,1)]:
        for x in (-2.65,-.84,.97):
            box(x,y+s*.04,26.74,1.38,.09,1.96,room_window("536871",x,y,26.74))
        box(-.84,y+s*.07,29.19,6.06,.15,.14,zinc)
    for x,y,w,d in [(2.35,-9.6,2.42,3.42),(-2.54,10.22,1.95,2.62)]:
        box(x,y,26.1,w,d,1.53,"b4ab9f",top="dad8cf")
        box(x,y,27.63,w+.08,d+.08,.105,zinc,top="eceae4")
        if fine:
            for j in range(5):
                box(x,y-d/2-.04,26.49+j*.14,w*.65,.09,.07,iron)
    for y in (-7,-5.65,-4.30,-2.95,6.6,7.95):
        box(-3.1,y,26.1,1.01,1,.68,zinc,top="c3c3bb")
        if fine:
            m.column(-3.1,y,26.78,.36,.06,iron,10)
    m.column(.26,8.43,26.1,.31,.51,zinc,8)
    for z in levels[:-1]:
        for x in (-2.28,0,2.28):
            box(x,12.701,z+.26,1.68,.09,2.95,room_window("61727a",x,12.7,z))
            box(x,12.76,z+.13,1.91,.23,.13,cream)
            if fine:
                box(x,12.77,z+1.68,1.71,.08,.09,sash)
                box(x,12.77,z+.26,.062,.08,2.95,sash)
