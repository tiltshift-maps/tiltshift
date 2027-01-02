"""Roosevelt House. Looking in from East 20th, the library is on the right."""
from art import ashlar, brick, metal, room_window, glass, shingle

PLACE = dict(name="Theodore Roosevelt Birthplace National Historic Site",
             at=[-73.98905533, 40.73862558], angle=151.112, group="building",
             replace=[[0, 0, 2, 2]],
             view=[0, -10, 10.4, 20.52, 40, -146], frame=320)

stone = ashlar("956957")
library = ashlar("815b4f")
trim = "b28770"
shade = "573e36"
cream = "e8cdb0"
iron = metal("2e3439")
copper = metal("67837b")
side = brick("895143")
felt = "605a57"
slate = shingle("647581")
F = -11.652
W = 7.565


def build(m):
    b = m.box
    fine = m.detail

    def mass(l, r, f, back, z, top, paint, cap=None):
        b((l+r)/2, (f+back)/2, z, r-l, back-f, top-z, paint, top=cap, bottom=False)

    # A low rear gallery continues under the escape. The library front
    # stands a little behind the house and has no mansard.
    mass(-W, W, F+1.32, 8.5, 0, 19.19, side, felt)
    mass(-W, W, 8.5, -F, 0, 3.1, side, "a77863")
    mass(-W, 0, F, F+1.32, 0, 15.95, stone)
    mass(0, W, F+.1, F+1.32, 0, 19.19, library, copper)
    m.prism([(-W,F),(0,F),(0,F+1.32),(-W,F+1.32)],15.95,19.19,slate,
            roof=[(-W,F+1.05),(0,F+1.05),(0,F+1.32),(-W,F+1.32)],cap=copper)
    for x in (-7.42, -.08):
        b(x,F+.51,15.92,.26,1.56,3.48,stone)
        b(x,F+.51,19.4,.34,1.65,.14,trim)
    b(-3.76,F+.95,19.19,7.09,.53,.15,copper)
    for x,y,w,z,d,h,c in [
            (-3.78,F,15.12/2,15.78,.88,.26,shade),
            (-3.78,F,7.56,16.04,1.04,.12,trim),
            (-3.78,F,7.53,15.21,.48,.13,trim),
            (-3.78,F,7.52,15.34,.58,.44,stone),
            (3.78,F+.1,7.55,18.89,.43,.3,shade),
            (3.78,F+.1,7.55,19.19,.59,.12,copper)]:
        b(x,y,z,w,d,h,c)
    if fine:
        # Dropped cusps below the brownstone cornice.
        for i in range(22):
            x = -7.34+i*.34
            for z,w,h in [(14.84,.073,.16),(15,.13,.12),(15.12,.21,.09)]:
                b(x,F-.064,z,w,.16,h,trim)

    def sash(x,y,z,w,h,shutters=False,dormer=False,rear=False):
        s = 1 if rear else -1
        frame = "c5ac93" if rear else cream
        if rear and not fine:
            b(x,y,z+.09,w,.14,h,room_window("53616a",x,y,z))
            return
        b(x,y,z,w+.18,.19,h+.18,shade)
        b(x,y+s*.103,z+.09,w,.055,h,room_window("53616a",x,y,z))
        if fine:
            for u in (-1,1):
                b(x+u*(w/2-.03),y+s*.14,z+.09,.065,.07,h,frame)
            b(x,y+s*.15,z+.09+h*.48,w-.12,.078,.066,frame)
            for t in (-1,1):
                b(x+t*w/6,y+s*.13,z+.09,.024,.042,h,frame)
            for t in (.24,.74):
                b(x,y+s*.136,z+.09+t*h,w-.12,.043,.025,frame)
        if rear or shutters or dormer:
            b(x,y,z-.10,w+.33,.48,.10,frame if rear else trim)
            b(x,y,z+h+.18,w+.35,.45,.115,frame if rear or dormer else trim)
        if shutters:
            for t in (-1,1):
                u=x+t*(w/2+.34)
                b(u,y-.121,z+.05,.53,.28,h+.05,cream)
                if fine:
                    for j in range(2):
                        b(u,y-.26,z+.12+j*h/2,.42,.04,h/2-.12,"c7a58c")
                    for j in range(1,13):
                        b(u,y-.28,z+.07+j*h/13,.43,.032,.032,cream)
                    b(x+t*(w/2+.145),y-.128,z+h-.1,.06,.29,.29,trim)

    bays = (-6.15,-3.79,-1.43)
    for i,x in enumerate(bays):
        if i<2:
            sash(x,F,2.82,1.08,3.15,True)
        for z,h in [(7.95,2.22),(12.08,2.05)]:
            sash(x,F,z,1.05,h,True)
        b(x,F+.52,16.16,1.43,1.25,2.54,"b3947e")
        sash(x,F-.105,16.3,1.08,2.09,dormer=True)
        b(x,F+.48,18.7,1.66,1.46,.16,cream)
        b(x,F+.48,18.86,1.78,1.55,.095,copper)
    for x in (1.27,6.07):
        for z,h in [(.36,1.45),(3.45,2.64),(8.01,2.04),(11.96,1.99),(16.17,1.76)]:
            sash(x,F+.1,z,.94 if z<16 else .72,h)
    b(3.67,F+.39,2.63,2.61,1.11,18.49,library)
    b(3.67,F+.39,21.12,2.78,1.26,.28,shade)
    for x in (2.97,4.37):
        b(x,F-.166,19.32,.09,.11,1.8,shade)

    # Entry recess, paneled leaves, transom, hood with turned ends.
    b(-1.43,F,2.56,1.88,.35,3.86,shade)
    b(-1.43,F-.18,2.61,1.52,.10,3.12,"273936")
    b(-1.43,F-.18,5.76,1.46,.09,.42,glass("586060"))
    b(-1.43,F,6.42,2.28,.61,.16,trim)
    for x in (-2.49,-.37):
        b(x,F,5.63,.16,.57,.79,trim)
        b(x,F,5.53,.29,.63,.10,shade)
    if fine:
        for x in (-1.81,-1.05):
            for z,h in ((2.9,.58),(3.68,1.78)):
                b(x,F-.23,z,.54,.07,h,"51605a")
                b(x,F-.27,z+.07,.41,.052,h-.14,"233432")
    for x in (-6.82,-4.86,-2.92):
        b(x,F,.04,1.18,.33,1.87,shade)
        b(x,F-.17,.12,.94,.08,1.61,glass("27393c"))
    b(0,F,2.37,15.1,.65,.23,trim)
    b(-4.85,F-.42,2.6,5.06,.93,.19,shade)

    def fence(x,y,z,w,h,count):
        b(x,y,z+h,w,.099,.085,iron)
        for i in range(count+1):
            u=x-w/2+i*w/count
            b(u,y,z,.054,.065,h,iron)
            if fine and i<count:
                for t in (0,1):
                    m.beam((u+t*w/count,y,z+h-.18),(u+.5*w/count,y,z+h),.023,iron,4)

    fence(-4.88,F-.82,2.79,4.87,1,22 if fine else 10)
    b(-1.43,F-.59,0,2.08,1.18,2.61,stone)
    for j in range(12):
        y=F-1.34-.32*j
        z=2.61*(11-j)/12
        w=2.08+.11*max(0,j-8)
        b(-1.43,y,0,w,.32,z+.2175,stone)
        if fine:
            b(-1.43,y-.168,z+.153,w+.045,.06,.064,trim)
    for x in (-2.45,-.41):
        m.beam((x,F-.88,3.47),(x,F-4.95,1.02),.057,iron,6)
        for i in range(11):
            t=i/10
            b(x,F-.88-4.07*t,2.47-2.45*t,.065,.068,1.03,iron)
        b(x,F-4.95,0,.14,.14,1.17,iron)
    for x in (-7.46,7.46):
        y=F if x<0 else F+.1
        mass(x-.104,x+.104,-16.97,y,0,18.95,library)
        mass(x-.104,x+.104,-16.97,y,18.95,19.13,shade)
    for x,w in [(-6.02,2.8),(4.38,6.08)]:
        b(x,-16.5,0,w,.43,.25,stone)
        fence(x,-16.5,.25,w,.88,round(w*(4 if fine else 1.6)))

    # Terrace, membrane and two registered service tiers.
    mass(.1,7.31,F+1.32,8.25,19.19,19.25,"ae6451")
    for x in (-7.44,7.44,.02):
        b(x,-.92,19.19,.22,18.8,.72,side)
        b(x,-.92,19.91,.25,18.8,.09,felt)
    b(0,8.4,19.19,15.12,.2,.83,side)
    mass(-W,-5.15,-6.65,3.85,19.19,24.1,side,"c1b9ac")
    mass(-W,-4.25,3.85,8.42,19.19,25.7,side,felt)
    for y in (-5.1,-1.65,1.8):
        b(-6.36,y,24.1,1.66,2.58,.17,metal("a1a59e"))
        if fine:
            for j in range(6):
                b(-6.36,y-1+j*.4,24.27,1.43,.12,.046,iron)
    for y in (-5.6,4.92):
        b(-2.69,y,19.19,4.32,1.69,.75,side)
        b(-2.69,y,19.94,4.52,1.85,.17,"d5cbb9")
    b(-2.95,-.48,19.19,2.62,4.55,1.82,metal("757674"))
    for y in (-1.52,.56):
        m.column(-2.95,y,21.01,.88,.15,iron,10)
        m.column(-2.95,y,21.16,.29,.09,metal("99968a"),8)
    for x in (-4.56,-.88):
        b(x,-.43,19.19,.29,7.29,.62,metal("c2b6a0"))
    for x in (-5.4,.1,5.34):
        b(x,10.35,3.1,3.46,1.64,.33,metal("948776"))
        b(x,10.35,3.43,3.15,1.38,.08,glass("709396"))
    for j in range(4):
        z=3.35+j*3.91
        for x in (-6,-3.65,-1.31,1.23,3.61,5.96):
            sash(x,8.5,z+.26,1.12,2.12,rear=True)
        b(1.24,9.13,z,4.76,1.29,.16,iron)
        fence(1.24,9.69,z+.16,4.66,.93,15 if fine else 5)
        if j:
            for y in (8.8,9.42):
                m.beam((-.94,y,z-3.77),(3.42,y,z+.08),.075,iron,4)
            if fine:
                for i in range(1,15):
                    b(-.94+i*.29,9.11,z-3.77+i*.256,.31,.72,.058,iron)
