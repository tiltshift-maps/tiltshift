"""28–30 Greene. X runs south along the front, Y toward Mercer."""
from art import brick, metal, rectangle, room_window

PLACE = dict(name="Queen of Greene Street (28–30 Greene Street)",
             at=[-74.00232921, 40.72113086], angle=-122.855,
             group="building", replace=[[0, 0, 3, 3]],
             view=[0, -13.5, 15, 19.91, 41, 109], frame=350)

IRON = metal("c9ced2")
EDGE = "f0ede3"
SHADE = "8e989f"
SASH = "293644"
SLATE = "414356"
DECK = "c7beb0"
F = -14.515


def build(m):
    fine = m.detail

    def block(x, y, z, w, d, h, paint):
        assert min(w, d, h) > 0
        m.box(x, y, z, w, d, h, paint)

    def panel(x, y, z, w, h, paint, back=False):
        assert min(w, h) > 0
        a, b = x-w/2, x+w/2
        if back:
            a, b = b, a
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), paint)

    # Low rear extension and full height loft, with a steep street roof.
    w = 15.013
    block(0, 0, 0, w, 29.03, 8.2, brick("a28475"))
    block(0, -1.36, 8.2, w, 26.31, 17.8, brick("a78978"))
    m.prism(rectangle(0,-1.36,w,26.31), 26, 30.8, SLATE, DECK,
            roof=rectangle(0,-.58,w,24.75))
    block(0,F,0.04,14.98,.12,25.94,SHADE)

    # Shallow segmental heads on the loft floors, steeper in the dormers.
    def opening(x, y, z, width, h, rise):
        paint = room_window("415a70", x, y, z)
        panel(x,y,z,width,h,paint)
        n = 8 if fine else 4
        for j in range(n):
            a, b = 2*j/n-1, 2*(j+1)/n-1
            u, v = x+a*width/2, x+b*width/2
            s, t = z+h+rise*(1-a*a), z+h+rise*(1-b*b)
            base = z+h
            if j:
                m.tri((u,y,base),(v,y,base),(u,y,s),paint)
            if j+1 < n:
                m.tri((u,y,s),(v,y,base),(v,y,t),paint)
            m.quad((u,y-.035,s),(v,y-.035,t),(v,y-.035,t+.12),(u,y-.035,s+.12),EDGE)
        if fine:
            block(x,y-.04,z+h+rise-.055,.16,.19,.25,IRON)
            block(x,y-.025,z,.048,.085,h+rise-.08,SASH)
            for side in (-1,1):
                block(x+side*(width/2+.04),y+.015,z,.095,.19,h+.07,IRON)
        block(x,y-.05,z+h*.49,width+.035,.14,.10,SASH)

    # Projecting center pair and repeated cast iron orders.
    for row, (z, end) in enumerate(((0,5.95),(5.95,11.18),(11.18,16.05),
                                     (16.05,20.55),(20.55,25.15))):
        h = end-z
        block(0,F-.14,z+.035,4.74,.31,h-.08,"a3adb2")
        for j in range(6):
            x = (j-2.5)*2.26
            y = F-(.34 if abs(x)<2 else .10)
            if row:
                opening(x,y,z+.39,1.76,h-1.17,.21)
                if fine:
                    block(x,y-.06,z+.26,1.88,.29,.13,EDGE)
            else:
                panel(x,y,.19,1.79,5.19,room_window("344856",x,y,.19))
                block(x,y-.035,3.65,1.87,.135,.14,SASH)
                block(x,y-.04,.04,1.84,.14,.17,SASH)
                if fine:
                    for sign in (-1,1):
                        block(x+sign*.88,y,.2,.09,.13,5.2,SASH)
                    if j in (0,2,3):
                        block(x,y-.07,.18,.08,.16,3.46,SASH)
                        for sign in (-1,1):
                            block(x+sign*.14,y-.087,1.04,.045,.23,.65,"c7ac82")
        for j in range(-3,4):
            x = j*2.26
            y = F-(.41 if abs(j)<=1 else .17)
            if fine:
                m.column(x,y,z+.18,.217,h-.65,IRON,10,upper=.177)
                m.column(x,y,z+.1,.28,.29,EDGE,10,upper=.235)
                m.column(x,y,z+.32*h,.242,.095,EDGE,10)
                m.column(x,y,end-.69,.18,.30,EDGE,8,upper=.325)
                block(x,y,end-.42,.65,.61,.17,IRON)
                for a in (-.115,0,.115):
                    block(x+a,y-.182,z+.42,.033,.088,h*.32-.42,EDGE)
            else:
                block(x,y+.04,z+.1,.39,.44,h-.31,IRON)
        for sign in (-1,1):
            block(7.21*sign,F-.16,z+.045,.52,.48,h-.12,IRON)
            if fine:
                block(7.21*sign,F-.408,z+.48,.225,.066,h-.99,SHADE)
                block(7.21*sign,F-.23,end-.61,.56,.63,.27,EDGE)
        block(0,F-.19,end-.27,14.97,.66,.42,IRON)
        block(0,F-.49,end-.245,5.24,.60,.46,EDGE)
        if fine:
            block(0,F-.29,end+.065,14.92,.63,.115,EDGE)
            block(0,F-.28,end-.29,14.89,.56,.09,SHADE)
            if row == 0:
                for k in range(-5,6):
                    block(k*.38,F-.38,end+.295,.16,.23,.15,SHADE)

    block(0,F-.18,25.32,14.96,.74,.71,IRON)
    block(0,F-.44,25.97,15,.99,.26,EDGE)
    if fine:
        for k in range(-11,12):
            block(.651*k,F-.582,25.41,.29,.56,.55,EDGE)

    # Red slate courses on the rake, interrupted by three projecting hoods.
    if fine:
        for j in range(2,14):
            for k in range(-13,14):
                if (k+j)%5 and (k-j)%5:
                    continue
                x, z = k*.54, 26+j*.31
                y = F+.325*(z-26)-.025
                m.quad((x-.24,y,z),(x+.24,y,z),(x+.24,y+.126,z+.28),
                       (x-.24,y+.126,z+.28),"824b50")

    for x in (-4.52,0,4.52):
        center = x == 0
        width = 3.53 if center else 2.06
        y = F-(.53 if center else .24)
        block(x,y+1.12,26.17,width,2.24,4.34,SHADE)
        for dx in ((-.76,.76) if center else (0,)):
            opening(x+dx,y-.04,26.55,1.18 if center else 1.43,2.78,.53)
        for sign in (-1,1):
            a = x+sign*(width/2-.105)
            block(a,y-.06,26.27,.26,.32,4.05,IRON)
            if fine:
                block(a,y-.1,29.93,.44,.42,.28,EDGE)
            if center:
                m.beam((sign*2.48,F-.25,26.2),(sign*1.83,F+.87,30.47),.15,IRON,6)
                m.beam((sign*2.51,F-.86,26.22),(sign*.31,F-.86,26.83),.14,EDGE,5)
            m.beam((x+sign*(width/2+.16),y-.19,30.51),
                   (x+(sign*.32 if center else 0),y-.19,31.02),.14,EDGE,5)
        block(x,y+.83,30.27,width+.43,2.28,.27,IRON)
        if center:
            block(0,y-.08,26.24,.23,.32,4.06,EDGE)
        else:
            m.column(x,y-.18,30.94,.115,.42,IRON,6,upper=.04)

    # Corrected CityGML roof heads. Chamfer on the north stair enclosure.
    for x,y,b,d,h in ((-.08,-.91,7.04,10.59,34),(-.23,-11.85,3.76,3.59,33.7),
                       (6.13,-8.62,2.69,4.36,33.8),(1.95,10.39,5.8,2.8,33.1)):
        skirt = 3.15 if h == 34 else 0
        m.prism(rectangle(x,y,b+skirt,d+skirt),30.8,h,"575d66",DECK,
                roof=rectangle(x,y,b-.48,d-.48))
        if fine:
            block(x,y,h-.12,b-.21,d-.21,.115,"ebe3d5")
    m.prism([(-7.50,3.78),(-4.85,3.78),(-4.85,7.9),(-6.05,7.9),(-7.50,6.76)],
            30.8,33.6,"787b7b",DECK)
    for x in (-6.15,6.13):
        block(x,6 if x<0 else -9,33.58,1.52,1.81,.34,SHADE)
    for x in (-5.9,-4.72,-3.54):
        block(x,10,30.8,.86,1.24,.87,IRON)
        if fine:
            m.column(x,10,31.67,.32,.09,SASH,8)
    for z in (1,8.65,12.55,16.8,21.3,26.6):
        y = (14.515 if z<8 else 11.795)
        for j in range(6):
            x = (j-2.5)*2.27
            panel(x,y+.035,z,1.41,2.85,room_window("485762",x,y,z),True)
            block(x,y+.04,z-.115,1.65,.26,.13,"c8bbb0")
            if fine:
                block(x,y+.055,z+1.52,1.48,.14,.105,SASH)
