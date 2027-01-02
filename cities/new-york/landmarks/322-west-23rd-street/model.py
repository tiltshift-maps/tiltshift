"""The Colonnade. Local north faces 23rd Street."""
from art import glass, metal, room_window
from math import cos, sin, pi

PLACE = dict(name="The Colonnade", at=[-73.99953986, 40.74545068],
             angle=-28.30, group="building", replace=[[0, 0, 2, 2]],
             view=[0, 7, 16, 19.55, 33, -138])

ivory = "ece4d4"
stone = "c1b5a6"
rim = "dfd3bf"
bronze = metal("443738")
brass = metal("b79356")
iron = metal("343739")
roof = "99938a"
deck = "a76d55"
F = 13.245
W = 13.284


def build(m):
    b = m.box
    fine = m.detail

    def panel(x, y, z, w, h, tint, back=False):
        assert min(w, h) > 0
        a = w/2 if back else -w/2
        m.quad((x-a,y,z), (x+a,y,z), (x+a,y,z+h), (x-a,y,z+h), tint)

    def light(x, y, z, w, h, split=False, back=False, tone="526579"):
        s = -1 if back else 1
        assert min(w,h) > .22
        panel(x,y+s*.035,z,w,h,bronze,back)
        panel(x,y+s*.068,z+.085,w-.16,h-.17,room_window(tone,x,y,z),back)
        if fine:
            if split:
                b(x,y+s*.054,z+.04,.07,.115,h-.08,iron)
            b(x,y+s*.055,z-.06,w+.09,.175,.08,rim)

    # The short bank extension, then two steps back up to the loft roof.
    b(0,0,0,W,2*F,5.36,ivory,bottom=False)
    b(0,-1.5475,5.36,W,23.395,2.54,ivory,top=roof,bottom=False)
    b(0,1.16,7.9,W,17.98,17.7,stone,top=roof,bottom=False)
    b(0,1.97,25.6,W,16.36,2.8,stone,top=roof,bottom=False)
    b(0,.52,28.4,W,13.46,.5,rim,top=roof,bottom=False)
    # Rear walls above the glazed bank roof.
    for j in range(5):
        for x in (-5.17,-2.72,0,2.72,5.17):
            light(x,-7.83,8.54+3.45*j,1.68,2.18,True,True)
    for x in (-4.7,-1.55,1.55,4.7):
        light(x,-6.21,26,2.13,1.95,True,True)
    for x in (-4.9,-2.45,0,2.45,4.9):
        light(x,-F,2,1.52,4.45,True,True)
    b(-1.78,-10.52,7.9,9.13,4.76,.33,iron,bottom=False)
    b(-1.78,-10.52,8.23,8.92,4.54,.12,glass("637882"),bottom=False)
    for i in range(1,12 if fine else 6):
        b(-6.24+i*8.92/(12 if fine else 6),-10.52,8.3,.055,4.58,.12,rim)
    for y in (-11.6,-10.52,-9.44):
        b(-1.78,y,8.36,9.03,.06,.105,iron)
    for y in (-11.8,-9.5):
        b(4.6,y,7.9,1.47,1.13,.81,"bbb6a7",bottom=False)
        m.column(4.6,y,8.71,.43,.14,iron,10)

    # Bank windows between the two separately framed entrances.
    for x in (-2.86,0,2.86):
        light(x,F,.32,1.92,3.62,False,False,"354e5b")
        b(x,F+.07,2.77,1.95,.18,.115,bronze)
        b(x,F+.05,.14,2,.2,.21,iron)
    for x in (-5.22,5.22):
        light(x,F,.03,1.62,2.96,True,False,"283944")
        for k in (-1,1):
            b(x+k*.91,F+.08,0,.19,.24,3.15,rim)
            if fine:
                b(x+k*.15,F+.145,.95,.045,.18,.56,brass)
                b(x+k*.96,F+.09,0,.29,.31,.35,stone)
        b(x,F+.09,3,2.18,.31,.4,rim)
        b(x,F+.14,3.4,2.37,.42,.11,stone)
    b(0,F+.14,4.13,7.68,.36,.68,metal("185592"))
    for z,d,h,col in [(4.9,.33,.13,stone),(5.03,.53,.2,rim),(5.23,.74,.13,ivory)]:
        b(0,F,z,W,d,h,col)

    # Deep bronze screen behind two freestanding columns.
    b(0,11.04,5.36,W,1.78,9.76,ivory,bottom=False)
    # Recess starts above the base ledge. Dark lower backing projects
    # only to the inside edge of the shafts.
    for side in (-1,1):
        x = side*5.29
        b(x,12.5875,5.36,2.704,1.315,9.76,ivory,bottom=False)
        for z in (5.68,11.05):
            light(x,F,z,1.08,3.05)
            b(x,F+.06,z-.12,1.11,.16,.32,bronze)
        panel(x,F+.04,9,1.17,1.69,bronze)
        panel(x,F+.07,9.1,.97,1.49,brass)
        for dx in (-1.14,1.14):
            b(x+dx,F+.034,5.36,.3,.15,9.16,ivory)
            b(x+dx,F+.08,14.4,.41,.23,.64,brass)
    for x in (-2.61,0,2.61):
        for z,h,y in [(5.42,4.52,11.93),(10.55,4.46,11.93)]:
            light(x,y,z,2.59,h,True,False,"39444a")
            if fine:
                b(x,y+.075,z+h-.91,2.55,.18,.095,bronze)
        b(x,12.01,9.95,2.61,.28,.59,bronze)
        if fine:
            for i in range(-6,7):
                b(x+i*.175,12.16,10.09,.061,.09,.29,brass)
    for x in (-1.31,1.31):
        y=12.83
        b(x,y,5.36,1.34,1.34,.21,rim)
        m.column(x,y,5.57,.58,8.56,ivory,20 if fine else 10,upper=.49)
        m.column(x,y,14.13,.51,.78,rim,16,upper=.73)
        b(x,y,14.91,1.53,1.48,.21,ivory)
        if fine:
            for z,r in [(5.58,.65),(5.72,.61),(14.1,.54),(14.25,.59),(14.8,.75)]:
                m.column(x,y,z,r,.09,brass if z>14 else rim,20)
            for i in range(12):
                t=i*pi/6
                m.column(x+.6*cos(t),y+.6*sin(t),14.37,.074,.44,brass,6,upper=.128)
    b(0,11.6975,15.12,W,3.095,3.58,stone,bottom=False)
    b(0,F,15.12,W,.39,.76,ivory)
    b(0,F,15.88,W,.62,.16,rim)
    for x in (-5.01,-1.12,1.12,5.01):
        light(x,F,16.15,1.9,2.19,True)
    for x in (-3.13,3.13):
        panel(x,F+.036,16.55,.94,1.38,"a3978b")
    for x in (-3.12,-.67,.67,3.12):
        b(x,F+.26,15.57,.91,.19,.39,bronze)

    # Three loggia tiers. The outer slots are open to a recessed door.
    b(0,11.6975,18.7,8.41,3.095,9.7,stone,bottom=False)
    for sign in (-1,1):
        b(sign*6.34,11.6975,18.7,.604,3.095,9.7,stone,bottom=False)
    for j in range(3):
        z=18.7+j*3.23
        b(0,F,z,W,.18,.115,rim)
        for sign in (-1,1):
            x=sign*5.12
            b(x,11.6975,z,1.834,3.095,.76,stone)
            light(x,10.15,z+.79,1.66,2.34,True)
            b(x,F-.09,z+.71,1.94,.41,.11,rim)
            b(x,F-.19,z+1.24,1.91,.097,.079,iron)
            for i in range(-3,4,1 if fine else 3):
                b(x+i*.263,F-.19,z+.82,.045,.05,.42,iron)
            for u,w in [(1.11,1.88),(3.13,.93)]:
                light(sign*u,F,z+.85,w,2.02,u<2)
                panel(sign*u,F+.05,z+.26,w,.49,bronze)
    b(0,10.2475,28.4,W,5.995,.77,stone,bottom=False)
    b(0,F-.14,29.17,W,.28,.7,rim,bottom=False)
    b(0,F-.13,29.87,7.68,.35,.41,stone)
    for y in (F+.045,F-.305):
        m.tri((-3.84,y,30.28),(0,y,31.06),(3.84,y,30.28),stone)
    for x in (-3.84,3.84):
        m.quad((x,F+.045,30.28),(0,F+.045,31.06),(0,F-.305,31.06),(x,F-.305,30.28),rim)

    # Setback penthouse, west service head and open tank well.
    b(2.45,2.805,28.9,8.384,8.89,2.8,stone,top=deck,bottom=False)
    for y,back in [(7.25,False),(-1.64,True)]:
        for x in (0,2.44,4.88):
            light(x,y,29.34,1.88,2.05,True,back)
    b(-4.192,4.59,28.9,4.9,5.32,11.2,rim,top="d7d1c5",bottom=False)
    b(-4.192,.145,28.9,4.9,3.57,5.8,stone,bottom=False)
    b(-4.192,-1.245,34.7,4.9,.79,5.3,rim,bottom=False)
    b(-2.137,.54,34.7,.79,2.78,5.3,rim,bottom=False)
    b(-4.62,.54,34.7,2.65,2.54,.48,iron,bottom=False)
    m.column(-4.62,.54,35.18,1.22,1.82,"886547",16)
    m.column(-4.62,.54,37,1.29,.33,metal("948774"),16,upper=.12)
    if fine:
        for z in (35.25,36,36.89):
            m.column(-4.62,.54,z,1.25,.07,iron,16)
        for z in (33.7,34,34.3,34.6):
            b(-3.34,7.26,z,1.34,.21,.15,iron)
    for x in (-6.53,6.53):
        b(x,10.1,29.17,.2,5.76,.76,rim,bottom=False)
    for x in (-1.6,6.51):
        b(x,2.8,31.7,.21,8.88,.48,rim,bottom=False)
    for x,y,z in [(-4,-4.2,28.9),(4.9,4.6,31.7),(3.3,4.6,31.7)]:
        b(x,y,z,1.21,1.52,.76,"b5b0a6",bottom=False)
        m.column(x,y,z+.76,.46,.12,iron,10)
