"""McLeod's narrow loft, looking west from Greenwich."""
from art import brick, brass, glass, metal, room_window

PLACE = dict(name="The Gold Star · 462 Greenwich Street", group="building",
             at=[-74.00972001, 40.72386167], angle=82.29,
             replace=[[0, 0, 2, 2]], frame=340, view=[0, -11.25, 9.5, 20.89, 29, -74])

F = -11.29
iron = metal("34363c")
rail = metal("252c34")
terra = brick("b5674f")
stone = "a56e54"
sash = "382f30"
roof = "bda990"


def build(m):
    # Local x goes north along the four storefront openings.
    m.prism([(-3.743, F), (3.742, F), (3.743, 5.325),
             (3.744, 11.29), (-3.741, 11.29)], 0, 20.12, terra, roof)
    storefront(m)
    lofts(m)
    escape(m)
    plant(m)


def storefront(m):
    b = m.box
    b(0, F-.49, 0, 7.33, 1.06, .39, iron)
    b(0, F-1.17, 0, 7.33, .3, .19, metal("535459"))
    b(0, F-.115, 3.78, 7.46, .29, .69, iron)
    b(0, F-.08, 4.47, 7.46, .24, .24, "d6bda2")
    for x in (-3.47, -1.69, 0, 1.69, 3.47):
        w = .49 if abs(x) > 3 else .16
        b(x, F-.125, .39, w, .36, 3.39, iron)
        if m.detail:
            for z in (.62, 1.65, 1.81, 3.51, 3.69):
                b(x, F-.15, z, w+.04, .37, .07, metal("595357"))
            if w > .3:
                for i in range(-2, 3):
                    b(x+.083*i, F-.31, 1.93, .037, .04, 1.49, iron)
    for x, wood in [(-2.5, "813d28"), (-.845, "90482a"), (.845, "b5733e")]:
        b(x, F-.04, .39, 1.49, .14, 3.36, wood)
        b(x, F-.115, 2.99, 1.26, .05, .59, glass("745849"))
        for sign in (-1, 1):
            c = x+sign*.364
            b(c, F-.115, 1.22, .54, .05, 1.55, glass("49545a"))
            if m.detail:
                b(c, F-.12, .52, .52, .06, .54, "743c29")
                b(x+sign*.075, F-.17, 1.08, .042, .125, .37, brass("e1ae61"))
    b(2.5, F-.045, .39, 1.49, .15, 3.32, "393739")
    b(2.5, F-.15, 3.34, 1.5, .3, .39, iron)
    b(-2.5, F-.23, 3, 1.48, .24, .67, "ead59f")
    # Seasonal entrance enclosure and its sloping hood.
    b(-.845, F-.53, .39, 1.52, .95, 2.42, "643e34")
    b(-.845, F-1, 1.22, 1.25, .055, 1.17, glass("685451"))
    m.prism([(-1.64,F-1.06),(-.05,F-1.06),(-.05,F),(-1.64,F)],
            2.8, 3.07, "905f48", roof=[(-1.64,F-.19),(-.05,F-.19),
                                       (-.05,F),(-1.64,F)])
    if m.detail:
        for y, z in ((.25,.39),(1.17,.19)):
            b(-3.56, F-y, z, .05, .05, 1, rail)
        m.beam((-3.56,F-.25,1.37),(-3.56,F-1.17,1.17),.035,rail)
        b(2.69,F-.21,.39,.12,.13,.45,metal("416863"))
        b(2.69,F-.23,.73,.39,.15,.13,metal("416863"))


def lofts(m):
    b = m.box
    for level, z in enumerate((4.83, 8.48, 12.13, 15.78)):
        b(0,F-.061,z-.12,7.45,.21,.12,stone)
        for x in (-2.4, -.8, .8, 2.4):
            for y, direction in ((F,-1), (-F,1)):
                pane = room_window("53606a" if level%2 else "586673", x,y,z+1.24)
                b(x,y+direction*.02,z,1.07,.11,2.47,sash)
                b(x,y+direction*.075,z+.09,.91,.047,2.28,pane)
                b(x,y+direction*.10,z+1.24,.96,.06,.082,sash)
                if m.detail and y > 0:
                    b(x,y+.05,z-.1,1.17,.21,.10,stone)
            # Splayed central stone and darker jack arch above each sash.
            b(x,F-.026,z+2.47,1.26,.10,.36,brick("9c513e"))
            if not m.detail:
                b(x,F-.08,z+2.44,.34,.16,.44,"b48165")
            else:
                m.prism([(x-.13,F-.155),(x+.13,F-.155),(x+.13,F),(x-.13,F)],
                        z+2.44,z+2.88,"b48165",roof=[
                            (x-.207,F-.155),(x+.207,F-.155),(x+.207,F),(x-.207,F)])
        for x in (-3.27,-1.6,0,1.6,3.27):
            b(x,F-.05,z+2.45,.47,.17,.26,stone)
            if m.detail:
                for i in (-1,0,1):
                    b(x+i*.135,F-.04,z+2.24,.085,.115,.10,"884632")
    # Recessed frieze divided by projecting consoles.
    for z, depth, h, paint in ((18.92,.24,.16,stone),(19.08,.17,.58,"904a38"),
                               (19.66,.41,.18,stone),(19.84,.55,.15,"c28461"),
                               (19.99,.62,.13,"8d5743")):
        b(0,F+.04-depth/2,z,7.45,depth,h,paint)
    for x in (-3.38,-1.68,0,1.68,3.38):
        b(x,F-.155,19.08,.24,.38,.58,"b56f52")
        if m.detail:
            b(x,F-.19,19.49,.34,.47,.16,"c98a69")
            b(x,F-.347,19.18,.11,.05,.21,"874431")


def escape(m):
    b = m.box
    for n in range(4):
        z = 4.79+3.65*n
        right = .92 if n else 2.95
        left = -2.93
        w = right-left
        mid = (left+right)/2
        b(mid,F-.54,z-.105,w,1.16,.105,rail)
        count = (22 if n else 34) if m.detail else (6 if n else 9)
        for i in range(count+1):
            b(left+.03+(w-.06)*i/count,F-1.08,z,.045,.045,.94,rail)
        b(mid,F-1.08,z+.92,w,.065,.065,rail)
        for x in (left+.03,right-.03):
            b(x,F-.54,z+.92,.06,1.1,.065,rail)
            if m.detail:
                for i in range(1,6):
                    b(x,F-1.08+i*.177,z,.04,.04,.92,rail)
                m.beam((x,F,z-.76),(x,F-1,z-.08),.041,rail,4)
        if n:
            for dy in (.25,.87):
                m.beam((-1.94,F-dy,z-3.68),(.47,F-dy,z),.065,rail,4)
                if m.detail:
                    m.beam((-1.94,F-dy,z-2.79),(.47,F-dy,z+.89),.03,rail,4)
                    for i in range(6):
                        b(-1.94+.482*i,F-dy,z-3.65+.73*i,.04,.04,.91,rail)
            if m.detail:
                for i in range(1,15):
                    b(-1.94+2.41*i/15,F-.56,z-3.68+3.65*i/15,.22,.64,.05,rail)
    for x,low,h in ((2.42,3.26,2.51),(-1.4,16.58,4.65)):
        for dx in (-.265,.265):
            b(x+dx,F-1.096,low,.05,.056,h,rail)
        for i in range(1,int(h/.32),1 if m.detail else 2):
            b(x,F-1.096,low+i*.32,.55,.048,.042,rail)
        if x < 0:
            for dx in (-.265,.265):
                m.beam((x+dx,F-1.096,21.2),(x+dx,F+.22,20.12),.04,rail,4)


def plant(m):
    b = m.box
    for x in (-3.63,3.63):
        b(x,0,20.12,.19,22.57,.38,"965f4b",top="dbc5aa")
    for y in (-11.16,11.16):
        b(0,y,20.12,7.08,.21,.35,"915744",top="c9ae95")
    b(0,9.62,20.12,6.41,1.61,.18,"786c60")
    for x,y in [(-2.44,9.6),(-1.23,9.6),(0,9.6),(1.28,9.6),(2.49,9.6),
                (2.51,-7.44),(2.51,-6.16)]:
        z = 20.3 if y>0 else 20.12
        b(x,y,z,.99,1.05,.78,metal("a39889"))
        if m.detail:
            m.column(x,y,z+.78,.37,.065,iron,10)
            m.column(x,y,z+.845,.13,.04,"a59885",8)
            for i in range(4):
                b(x,y-.535,z+.12+.125*i,.78,.045,.061,iron)
    for x,y in ((-2.14,6.49),(-2.19,-3.37),(1.93,.84)):
        b(x,y,20.12,1.15,1.54,.32,metal("877366"))
        b(x,y,20.44,.98,1.35,.09,glass("adbbc0"))
        if m.detail:
            b(x,y,20.52,.063,1.36,.056,iron)
    b(-2.39,-6.2,20.12,1.63,2.25,1.27,brick("915543"),top="665b55")
