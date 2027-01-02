"""Mercer faces local -Y. Dimensions in metres."""
from art import brick, metal, glass, room_window

PLACE = dict(name="111 Mercer Street", at=[-73.99950823, 40.72390588],
             angle=57.31, group="building", view=[0, -13.8, 13.7, 20.64, 62, 3], frame=320,
             replace=[[0, 0, 2, 2]])

ivory, pearl, reveal = "eadfcb", "fff5e2", "bdae98"
iron, steel = "ddd4bc", "495052"
party = brick("907366")
front = -13.684


def build(m):
    box = m.box
    fine = m.detail
    # Continuous loft block and raised western terrace.
    m.prism([(-3.837,-13.685),(3.836,-13.683),(3.836,13.685),(-3.837,13.683)],
            0, 23.6, party, "b69a7a")
    box(0, 11.16, 23.6, 7.672, 5.048, .8, party, top="b19780", bottom=False)
    box(0, .57, 23.6, 7.672, 16.132, 4.5, "88837c", top="bfa790", bottom=False)

    def trim(x, z, w, h, depth, color, out=0):
        box(x, front-out-depth/2, z, w, depth, h, color)

    # A single continuous painted web behind the three openings.
    trim(0, 0, 7.66, 23.48, .055, ivory)
    bays = (-2.09, 0, 2.09)
    levels = [0, 5.42, 10.32, 14.94, 19.16, 23.6]
    for i, (lo, hi) in enumerate(zip(levels, levels[1:])):
        sill = lo + (.46 if i else .16)
        head = hi - (.98 if i==4 else .88)
        for j,x in enumerate(bays):
            w = 1.62 if i else 1.72
            color = ("465866", "576c76", "384e5c")[(i*2+j)%3]
            pane = room_window(color, x, front, sill)
            z = 1.35 if not i and j==1 else sill
            trim(x,z-.09,w+.18,head-z+.21,.10,reveal,.05)
            # Clipped upper corners and paired wood sash.
            a,b,y = x-w/2,x+w/2,front-.16
            h = head-.16
            m.quad((a,y,z),(b,y,z),(b,y,h),(a,y,h),pane)
            m.quad((a,y,h),(b,y,h),(b-.14,y,head),(a+.14,y,head),pane)
            if fine:
                for s in (-1,1):
                    trim(x+s*(w/2+.055), z-.04, .10, head-z+.07,.11,pearl,.105)
                    m.wire((x+s*w/2,y-.02,h),(x+s*(w/2-.14),y-.02,head),.035,ivory)
                trim(x,head+.015,w+.14,.08,.215,pearl)
                trim(x,z-.085,w+.2,.09,.24,ivory)
            if i or j!=1:
                trim(x,z,.066 if i else .12,(head if i else 3.24)-z,.06,ivory,.135)
            if not i:
                trim(x,3.2,w+.12,.15,.215,ivory)
                if j!=1:
                    trim(x,.09,w+.04,.61,.22,ivory)
                    if fine:
                        for side in (-1,1):
                            trim(x+side*.123,1.17,.048,.56,.09,steel,.19)
                else:
                    trim(x,.36,1.77,.95,.17,ivory)
                    trim(x,1.24,1.87,.12,.27,pearl)
                    for k in range(2):
                        trim(0,.16*k,2.16-.23*k,.16,.78-.24*k,steel)
            elif fine:
                trim(x,z+(head-z)*.69,w,.039,.05,ivory,.149)

        # Outer piers, recessed panels, paired inner columns and capitals.
        for s in (-1,1):
            X = s*3.48
            trim(X,lo,.68,hi-lo-.12,.37,ivory)
            trim(X,lo,.72,.46,.48,pearl)
            if fine:
                trim(X,lo+.59,.39,hi-lo-1.51,.035,reveal,.36)
                trim(X,lo+.68,.31,hi-lo-1.69,.04,ivory,.38)
                for dx in (-.26,.26):
                    trim(X+dx,lo+.53,.044,hi-lo-1.32,.065,pearl,.35)
                trim(X,hi-1.2,.24,.25,.13,pearl,.41)
            x = s*1.045
            r = .145 if i else .205
            if fine:
                m.column(x,front-.22,lo+.25,r,head-lo-.18,ivory,12)
                m.column(x,front-.22,head-.2,r+.018,.24,pearl,12,upper=r+.13)
                if not i:
                    for dx in (-.12,-.06,0,.06,.12):
                        trim(x+dx,.56,.029,1.36,.07,pearl,.376)
                    for z in (.5,1.92):
                        m.column(x,front-.22,z,.244,.09,pearl,12)
            else:
                trim(x,lo,2*r,head-lo+.05,.41,ivory)
            trim(x,lo,2*r+.11,.38,.475,ivory)
            trim(x,head+.04,2*r+.21,.15,.51,pearl)

        crown = i==4
        trim(0,hi-.73,7.64,.49,.34,ivory)
        trim(0,hi-.24,7.66,.24,.81 if crown else .53,pearl)
        if fine:
            trim(0,hi-.82,7.63,.09,.43,pearl)
            trim(0,hi-.345,7.61,.10,.44,reveal)
            for k in range(19):
                trim((k-9)*.39,hi-.53,.145,.2,.21,pearl,.33)
            trim(0,hi-.12,7.65,.075,.085,ivory,.8 if crown else .52)
        for s in (-1,1):
            trim(3.46*s,hi-.81,.61,.56,.59,ivory)
            if fine:
                trim(3.46*s,hi-.61,.33,.32,.15,pearl,.58)
        if crown:
            for k in range(9):
                trim((k-4)*.84,hi-.89,.25,.64,.38,pearl,.33)

    # Grated landings, straight runs rising to the right, drop ladder.
    edge = front-1.45
    def bar(p,q,r=.026):
        m.wire(p,q,r,iron)

    for i,z in enumerate(levels[1:5]):
        left = -3 if i==0 else -1.98
        right = 3
        mid = (left+right)/2
        if fine:
            for x in (left+.07, mid, right-.07):
                box(x,edge+.74,z-.22,.094,1.46,.105,iron)
            for dy in (.04, .87, 1.34):
                box(mid,edge+dy,z-.115,right-left,.08,.115,metal("b2a88f"))
            for k in range(41):
                x = left+(right-left)*k/40
                bar((x,edge,z-.04),(x,front,z-.04),.028)
        else:
            box(mid,edge+.73,z-.115,right-left,1.46,.115,metal("c6bda7"))
        bar((left,edge,z+1),(right,edge,z+1),.045)
        n = 32 if fine else 10
        for k in range(n+1):
            x = left+(right-left)*k/n
            bar((x,edge,z),(x,edge,z+1),.019)
        for x in (left,right):
            bar((x,edge,z+1),(x,front-.29,z+1))
            bar((x,edge,z-.08),(x,front-.29,z-.69))
            for j in range(1,6):
                bar((x,edge+j*.23,z),(x,edge+j*.23,z+1),.019)
        if i<3:
            top = levels[i+2]
            for y in (edge+.14,edge+.81):
                bar((-.89,y,z),(1.59,y,top),.072)
                bar((-.89,y,z+.91),(1.59,y,top+.91),.033)
                for t in (0,.5,1):
                    x,h = -.89+2.48*t,z+(top-z)*t
                    bar((x,y,h),(x,y,h+.91))
            for k in range(1,16):
                t = k/16
                x,h = -.89+2.48*t,z+(top-z)*t
                if fine:
                    box(x,edge+.475,h-.03,.21,.68,.06,iron)
                else:
                    bar((x,edge+.14,h),(x,edge+.81,h),.043)
    for x in (2.69,3.17):
        bar((x,edge,3.39),(x,edge,6.42),.036)
    for k in range(10):
        bar((2.69,edge,3.43+.32*k),(3.17,edge,3.43+.32*k))

    # Court-facing sash and broad folding doors at both terraces.
    for lo, hi in zip(levels,levels[1:]):
        for x in bays:
            z = lo+.8
            box(x,13.7,z,1.39,.065,hi-z-.91,room_window("495863",x,13.68,z))
            if fine:
                box(x,13.76,z,.065,.075,hi-z-.91,ivory)
                box(x,13.74,z-.13,1.64,.22,.13,reveal)
                box(x,13.74,hi-.91,1.64,.22,.21,reveal)
    for y,z,s in [(-7.496,23.6,-1),(8.636,24.4,1)]:
        for k in range(5):
            x = (k-2)*1.36
            box(x,y+.035*s,z+.09,1.28,.11,27.58-z,room_window("55727d",x,y,z))
        box(0,y+.10*s,27.68,7.6,.38,.21,steel)
    for s in (-1,1):
        box(s*3.72,-10.59,23.6,.2,6.17,.98,"a18e80")
        box(s*3.72,11.16,24.4,.2,5.01,.94,"ac9787")
    for y,z in [(-13.55,23.6),(13.55,24.4)]:
        box(0,y,z,7.24,.08,1.04,glass("637781"))
        box(0,y,z+1.04,7.47,.13,.07,steel)

    # Survey shows unequal parallel high strips about a narrow passage.
    box(-2.01,2.82,28.1,3.65,7.76,4.8,"766f68",top="97958e",bottom=False)
    box(2.49,2.2,28.1,2.67,8.48,2.7,"716e68",top="8c8982",bottom=False)
    for x,y,w in [(-2.01,-1.06,3.34),(2.49,-2.04,2.38)]:
        box(x,y-.05,28.2,w,.14,2.18,glass("3f505a"))
        if fine:
            for dx in (-.3,0,.3):
                box(x+w*dx,y-.13,28.2,.055,.08,2.18,steel)
    for s in (-1,1):
        box(0,.57+s*7.97,28.1,7.59,.12,.96,glass("627680"))
        box(0,.57+s*7.97,29.06,7.65,.16,.07,steel)
        box(3.73*s,.57,28.1,.16,15.82,1.03,"98897c")
    box(-2.04,1.3,32.9,2.34,3.4,.14,steel)
    box(-2.04,1.3,33.04,2.16,3.21,.06,glass("57717b"))
    for j in range(3):
        box(2.55,1.43+j*1.43,30.8,1.34,1.17,.56,"b6b4a9")
        if fine:
            m.column(2.55,1.43+j*1.43,31.36,.45,.06,steel,12)
            box(-2.04,.21+j*1.09,33.1,2.27,.06,.05,steel)
    if not fine:
        box(-2.04,1.3,33.1,2.27,.06,.05,steel)
