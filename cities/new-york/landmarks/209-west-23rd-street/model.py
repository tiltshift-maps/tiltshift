"""Muhlenberg Library. Local south is West 23rd Street."""
from math import cos, sin, pi
from art import ashlar, brick, metal, glass, window, warm

W, F, STEP = 5.828, -11.7625, 2.43
PLACE = dict(name="Muhlenberg Library", at=[-73.99596128, 40.74452],
             angle=-28.979635, group="building", frame=360,
             view=[0, -9.7, 8.4, 20.55, 59, 23],
             replace=[[0, 0, 1, 1]])

stone, light, shade = "d7c6ae", "efdfc5", "af9780"
iron, bronze = metal("28333b"), metal("50463a")
wall, roof = brick("965c49"), "b8b5ab"


def build(m):
    box = m.box
    # Three roof plates. Keep the street parapet independent of the deck.
    def block(l, r, a, b, z, top, paint, cap):
        box((l+r)/2, (a+b)/2, z, r-l, b-a, top-z, paint, top=cap)

    block(-W, W, F+.36, STEP, 0, 15.3, wall, roof)
    block(-W, W, STEP, -F, 0, 18.79, wall, "c9c5ba")
    block(2.68, W, -9.20, -6.54, 15.3, 18.9, brick("854f42"), "686461")
    block(-W, W, F, F+.36, 0, 16.58, ashlar("dccdb9"), stone)

    # Narrow returns, coping and low parapets
    for s in (-1, 1):
        x = s*(W-.10)
        for a,b in ([(F+.36, -9.2), (-6.54, STEP)] if s>0 else [(F+.36, STEP)]):
            block(x-.10, x+.10, a, b, 15.3, 15.76, wall, light)
        box(s*(W-.08), 7.1, 18.79, .16, 9.24, .11, shade)
    # Front plant on a curb, with a return duct towards the high deck.
    box(-.48, -5.82, 15.3, 3.36, 6.46, .35, "676863")
    box(-.48, -5.82, 15.65, 2.88, 6.1, 1.67, "d6d6c9", top="eeeadd")
    box(-2.92, -7, 15.3, 2, 1.38, 1.21, "b6baba")
    box(-3.72, -4.5, 15.3, 1.1, 4.04, 1.04, "a5a7a1")
    box(3.37, 1.21, 15.3, 2.43, 2.44, 1.22, "ada99f", top="dcd6c9")
    if m.detail:
        for n in range(3):
            y = -7.8+1.97*n
            box(.97, y, 16, .08, 1.74, 1, "697577")
            for i in range(4):
                box(1.03, y, 16.14+i*.21, .08, 1.78, .053, "bac2be")
        for y in (-2.12, -1.03):
            m.column(-3.73, y, 15.3, .41, .86, "868583", 10, cap="494849")
        box(-.8, 8, 18.79, .44, .58, .11, "656561")

    # Back wall sash positions inferred. One occupancy decision per opening.
    for row,z in enumerate((1.25, 6.55, 11.1, 15.84)):
        for j,x in enumerate((-3.55, 0, 3.55)):
            h = 2.05 if row==3 else 2.94
            pane = window("566373") if (row,j) in ((2,2),(1,0)) else glass("46535a")
            box(x, -F+.03, z, 1.74, .1, h, pane)
            box(x, -F+.09, z-.14, 2, .23, .14, shade)
            if m.detail:
                box(x, -F+.09, z+h, 2, .2, .18, stone)
                box(x, -F+.083, z+.01, .08, .06, h-.02, iron)
                box(x, -F+.10, z+h*.58, 1.75, .08, .1, iron)

    def trim(x,z,w,h,depth,paint,start=0):
        box(x,F-(depth+start)/2,z,w,depth-start,h,paint)

    # Projecting bases break at the accessible entrance.
    for x,w in ((-1.795, 8.06),(5.155,1.34)):
        trim(x,0,w,.82,.09,ashlar("b7a997"))
        trim(x,.82,w,.14,.17,shade)
        trim(x,.96,w,.16,.21,light)
    for z,h,d,c in ((5.26,.1,.11,shade),(5.36,.34,.065,stone),
                    (5.7,.09,.16,shade),(5.79,.24,.27,light),
                    (14.4,.32,.08,shade),(14.72,.1,.18,light),
                    (14.82,.25,.14,shade),(15.07,.18,.29,stone),
                    (15.25,.29,.26,shade),(15.54,.11,.49,stone),
                    (15.65,.13,.61,light),(16.55,.1,.18,light)):
        trim(0,z,11.65,h,d,c)
    for s in (-1,1):
        trim(5.05*s,15.83,1.42,.68,.08,shade)
        trim(5.05*s,15.89,1.3,.56,.13,light)
    for i in range(20):
        x = -5.51+i*.58
        trim(x,15.26,.22,.28,.44,stone,.24)
        if m.detail:
            trim(x,15.45,.29,.085,.5,light,.42)
    if m.detail:
        for i in range(67):
            trim((i-33)*.17,14.84,.085,.21,.235,light,.11)
        for i in range(32):
            x = (i-15.5)*.36
            if min(abs(x-a) for a in (-3.36,0,3.36))>.42:
                m.beam((x,F-.055,5.53),(x,F-.118,5.53),.139,light,10)
        for x in (-5.18,-1.68,1.68,5.18):
            for j in (-1,0,1):
                trim(x+.34*j,14.46,.255,.2,.115,light,.06)
                trim(x+.34*j,14.51,.138,.1,.14,shade,.10)

    # Three round-headed lights with radiating voussoirs and keyed crowns.
    for bay,x in enumerate((-3.36,0,3.36)):
        door = bay==2
        pane = window("506573") if bay==1 else glass("384d58")
        sill = 2.47 if door else 1.16
        trim(x,sill,2.18,3.91-sill,.078,pane)
        def arc(a,r,d):
            return (x+r*cos(a),F-d,3.91+r*sin(a))
        n = 18 if m.detail else 10
        for i in range(n):
            a,b = i*pi/n,(i+1)*pi/n
            m.tri(arc(0,0,.078),arc(a,1.09,.078),arc(b,1.09,.078),pane)
            for inner,outer,d,c in ((1.055,1.13,.12,iron),(1.13,1.39,.092,stone if i%3 else "cebaa1")):
                m.quad(arc(a,inner,d),arc(a,outer,d),arc(b,outer,d),arc(b,inner,d),c)
                m.quad(arc(a,outer,0),arc(b,outer,0),arc(b,outer,d),arc(a,outer,d),c)
                m.quad(arc(a,inner,d),arc(b,inner,d),arc(b,inner,0),arc(a,inner,0),c)
        trim(x,3.86,2.21,.095,.15,iron,.07)
        trim(x,4.96,.44,.71,.2,light)
        trim(x,5.58,.58,.1,.24,stone)
        for s in (-1,1):
            trim(x+s*1.095,sill,.08,3.91-sill,.12,iron)
            trim(x+s*.368,sill,.065,4.92-sill,.138,iron,.07)
            if m.detail:
                trim(x+s*.12,5.06,.049,.46,.238,shade,.18)
        if not door:
            for z in (2.04,2.99):
                trim(x,z,2.16,.063,.147,iron,.07)
        else:
            trim(x,0,2.25,2.47,.105,iron)
            for s in (-1,1):
                trim(x+s*.52,.38,.87,1.83,.13,glass("293739"),.09)
                if m.detail:
                    for k in range(5):
                        trim(x+s*(.21+.15*k),.39,.036,1.8,.156,bronze,.12)
                    trim(x+s*.135,.93,.065,.42,.205,light,.12)

        # Piano nobile has a three-part sash and bracketed hood.
        for row,z,h,w in ((1,6.59,2.96,1.88),(2,11.17,2.59,1.62)):
            pane = window("546779") if (row,bay)==(1,0) else glass("415662" if bay!=1 else "536873")
            trim(x,z-.08,w+.17,h+.16,.069,iron)
            trim(x,z,w,h,.092,pane,.055)
            for dx in ((-.41,.41) if row==1 else (0,)):
                trim(x+dx,z,.103,h,.149,iron,.08)
            trim(x,z+h-.76,w+.06,.136,.157,iron,.072)
            if m.detail:
                trim(x,z+(h-.76)/2,w,.069,.14,iron,.08)
            for s in (-1,1):
                trim(x+s*(w/2+.196),z-.35,.213,h+.67,.162,stone)
                if m.detail:
                    trim(x+s*(w/2+.264),z-.29,.055,h+.59,.211,light,.14)
            trim(x,z-.23,w+.7,.15,.239,light)
            trim(x,z+h+.08,w+.62,.237,.174,light)
            if row==1:
                trim(x,9.87,2.48,.29,.14,shade)
                trim(x,10.16,2.69,.12,.27,stone)
                trim(x,10.28,2.84,.119,.42,light)
                for s in (-1,1):
                    trim(x+s*1.14,9.59,.22,.565,.308,stone,.125)
                    if m.detail:
                        trim(x+s*1.14,10,.3,.144,.362,light,.26)
                if m.detail:
                    for j in range(-4,5):
                        m.beam((x+j*.21,F-.135,10.015),(x+j*.21,F-.192,10.015),.09,light,8)
    # Twin sconces, blank plaque and book return.
    for x in (1.66,5.16):
        trim(x,3.08,.21,.25,.44,bronze)
        m.column(x,F-.39,3.28,.135,.51,warm("ffd79e"),4,upper=.235,phase=pi/4)
        m.column(x,F-.39,3.79,.292,.16,bronze,4,upper=.045,phase=pi/4)
        if m.detail:
            for s in (-1,1):
                m.beam((x+s*.09,F-.48,3.29),(x+s*.17,F-.56,3.8),.024,bronze)
    trim(1.66,1.76,.63,1.04,.113,bronze)
    trim(5.16,1.46,.51,.35,.16,iron)
    trim(5.16,1.69,.43,.06,.2,light,.14)
