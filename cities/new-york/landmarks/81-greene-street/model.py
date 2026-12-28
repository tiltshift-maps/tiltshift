"""81 Greene. Street at negative Y, Spring Street to the right."""
from art import brick, glass, metal, room_window, window

PLACE = dict(name="81 Greene Street", at=[-74.00074748, 40.72369901],
             group="building", angle=57.253516, view=[0, -12.8, 14, 20.83, 37, -42], frame=320,
             detail=52, replace=[[0, 0, 3, 4]],
             buildingCut=[[(3.06, -12.666), (3.829, -12.666),
                           (3.834, 12.666), (3.06, 12.666)]])
PLAN = [(-3.836, -12.667), (3.830, -12.667), (3.836, 12.667), (-3.831, 12.667)]
F = -12.667
ivory, chalk, shade = 'e2d7c2', 'f5eedf', 'b5a693'
iron, teal, sash = metal('312f30'), '285052', '405456'
bays = (-2.22, 0, 2.22)


def build(m):
    box = m.box
    m.prism(PLAN, 0, 24.18, brick('996757'), cap='756e69')
    box(0, F-.025, 0, 7.65, .07, 24.86, ivory)

    def band(z, h, d, color, w=7.63):
        box(0, F-d/2, z, w, d, h, color)

    # Recessed shop, paired entry leaves and the separate loft doors.
    band(0, .16, .83, iron)
    band(.16, .16, .62, '534e4c')
    band(.32, .14, .46, iron)
    for i, x in enumerate(bays):
        box(x, F-.09, .46, 2.18, .09, 4.6, teal)
        pane = window('829c9b') if not i else glass('536b6e')
        box(x, F-.15, 3.85, 1.88, .05, .98, glass('49585a'))
        for dx in ([0] if not i else [-.49, .49]):
            w = 1.84 if not i else .74
            box(x+dx, F-.15, 1.28, w, .06, 2.35, pane)
            if m.detail:
                box(x+dx, F-.16, .63, w, .07, .49, '487070')
                box(x+dx, F-.21, .69, w-.12, .05, .37, teal)
                if dx:
                    box(x+dx*.24, F-.23, 1.19, .05, .08, .42, metal('dcc397'))

    levels = [5.63, 10.48, 15.06, 19.39, 23.5]
    for j, (z, top) in enumerate(zip(levels, levels[1:])):
        h = top-z
        for i, x in enumerate(bays):
            pane = room_window(('526872','465e66','667b80')[(i+j)%3], x, F, z+.28)
            if (j, i) == (3, 1):
                pane = window("546b74")
            box(x, F-.09, z+.19, 2.03, .09, h-.65, sash)
            box(x, F-.15, z+.31, 1.79, .055, h-.92, pane)
            box(x, F-.2, z+h*.46, 1.84, .065, .095, ivory)
            box(x, F-.205, z+.12, 2.04, .28, .15, chalk)
            if m.detail:
                box(x, F-.21, z+.3, .055, .06, h-.9, ivory)
                for side in (-1, 1):
                    box(x+side*.94, F-.2, z+.26, .08, .12, h-.88, ivory)
                    # Curved shoulders under the shallow iron arch.
                    profile = [(.54,0),(.74,.035),(.89,.12),(.98,.25),(1.04,.48)]
                    for (a,b),(c,d) in zip(profile,profile[1:]):
                        u,v = x+side*a,x+side*c
                        t = top-.53
                        m.quad((u,F-.31,t-b),(v,F-.31,t-d),
                               (v,F-.31,t+.22),(u,F-.31,t+.22),ivory)
                        m.quad((u,F-.31,t-b),(v,F-.31,t-d),
                               (v,F-.12,t-d),(u,F-.12,t-b),shade)
        band(top-.53,.43,.31,ivory)
        for x in bays:
            box(x, 12.695, z+.28, 1.48, .09, h-1.08, '493e39')
            box(x, 12.76, z+.38, 1.26, .06, h-1.32, room_window('53666b',x,12.76,z))
            if m.detail:
                box(x, 12.81, z+h*.46, 1.32, .06, .09, sash)
                box(x, 12.78, z+.15, 1.65, .28, .14, shade)
                box(x, 12.76, top-.8, 1.68, .18, .24, 'ad8069')

    for j, (z, top) in enumerate(zip([.46]+levels, levels)):
        band(top-.23, .32, .47, ivory)
        if m.detail:
            band(top-.31, .09, .4, shade)
            band(top+.07, .09, .55, chalk)
        for x in (-3.33,-1.11,1.11,3.33):
            y = F-.28
            r = .205 if j else .24
            m.column(x,y,z+.18,r,top-z-.8,ivory,12 if m.detail else 7,upper=r-.035)
            box(x,y,top-.64,.5,.49,.13,chalk)
            box(x,y,z+.12,.47,.46,.17,shade)
            if m.detail:
                m.lathe(x,y,[(r,z+.27),(r+.05,z+.33),(r,z+.41)],ivory,10)
                m.lathe(x,y,[(r-.03,top-.98),(r+.02,top-.94),(r,top-.88),
                             (r+.07,top-.65)],ivory,10)
                if not j:
                    m.column(x,y,z+.26,.26,1.17,chalk,16)
                    m.column(x,y,z+1.43,.285,.1,ivory,16)
                    for dx in [-.16,-.08,0,.08,.16]:
                        box(x+dx,y-(.26**2-dx**2)**.5,z+.32,.027,.032,1.05,shade)
        for x in (-3.61,3.61):
            box(x,F-.18,z,.42,.34,top-z-.28,ivory)
            if m.detail:
                n = round((top-z)/.48)
                step = (top-z-.3)/n
                for k in range(n):
                    box(x,F-.37,z+k*step,.41,.14,step-.04,chalk)
                for k in range(3):
                    box(x,F-.42-k*.065,top-.85+k*.18,.37,.16+k*.13,.18,ivory)

    # Paired mouldings, recessed frieze and deep console brackets.
    band(23.6,.92,.38,shade)
    band(24.5,.29,.8,ivory)
    band(24.79,.22,.98,chalk)
    band(25.01,.39,.76,ivory)
    for i in range(9):
        x = (i-4)*.88
        box(x,F-.52,23.68,.24,.48,.84,ivory)
        if m.detail:
            box(x,F-.68,24.18,.32,.46,.32,chalk)
            box(x,F-.53,23.66,.32,.56,.14,chalk)
            if i<8:
                box(x+.44,F-.4,23.86,.52,.09,.45,ivory)
                box(x+.44,F-.46,23.94,.38,.06,.29,shade)

    # Grated landings over the middle and right bays.
    for j,z in enumerate(levels[:-1]):
        box(1.08,F-1.05,z+.12,4.2,1.16,.105,iron)
        box(1.08,F-1.61,z+1.18,4.2,.065,.075,iron)
        n = 28 if m.detail else 6
        for k in range(n+1):
            box(-1.0+4.16*k/n,F-1.61,z+.21,.035,.04,.98,iron)
        for x in (-1,3.16):
            box(x,F-1.05,z+1.18,.06,1.16,.075,iron)
            m.beam((x,F-.18,z-.69),(x,F-1.52,z+.12),.05,iron,4)
            if m.detail:
                for k in range(6):
                    box(x,F-.5-k*.18,z+.21,.04,.04,.98,iron)
        if j<3:
            rise = levels[j+1]-z
            for y in (F-.76,F-1.45):
                m.beam((2.92,y,z+.2),(.02,y,z+rise+.2),.078,iron,4)
                if m.detail:
                    m.beam((2.92,y,z+1.1),(.02,y,z+rise+1.1),.034,iron,4)
            n = 18 if m.detail else 8
            for k in range(n):
                box(2.92-2.9*k/n,F-1.1,z+.2+rise*k/n,.23,.72,.055,iron)
    for x in (-.87,-.34):
        box(x,F-1.72,2.86,.06,.07,3.87,iron)
    if m.detail:
        for k in range(12):
            box(-.605,F-1.72,3+k*.31,.52,.06,.045,iron)

    # Roof, with the surveyed high rectangle at the Greene / 79 corner.
    for x in (-3.73,3.73):
        box(x,0,24.18,.18,25.32,.47,brick('985f49'),top=shade)
    box(0,12.55,24.18,7.24,.22,.47,shade)
    box(-2.14,-10.845,24.18,3.35,3.61,4.89,brick('795950'))
    box(-2.14,-10.845,29.07,3.38,3.64,.13,'dedac9')
    box(-2.13,-9,24.25,1.03,.09,2.17,sash)
    box(-2.48,4.9,24.18,.57,5.5,.42,metal('aba9a0'))
    for x,y,w,d in [(-2.6,1.75,1.7,2.3),(-2.64,9.65,1.52,4.28),(-1.63,6.85,.91,1.19)]:
        box(x,y,24.18,w,d,.77,metal('bcbcb1'))
        box(x,y,24.95,w+.04,d+.04,.1,'d6d3c8')
        if m.detail:
            for k in range(round(d)):
                m.column(x,y+(k-(round(d)-1)/2)*.9,25.05,min(.39,w*.36),.07,iron,10)
