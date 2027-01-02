from art import brick, metal, glass, room_window

PLACE = dict(name="498 Broome Street", group="building",
             at=[-74.00262598, 40.72339454], angle=-32.67631,
             replace=[[0, 0, 2, 2]], view=[0, -8.6, 12, 20.35, 53, 44])

iron = metal("493332")
ridge = metal("795853")
escape = metal("332e30")
clay = brick("bc7051")
relief = "dc9269"
stone = "d3b79b"


def build(m):
    outline = [(-3.2196,-11.3747), (3.2242,-11.3747),
               (3.2193,11.3758), (-3.2245,11.3758)]
    m.prism(outline, 0, 21.81, brick("966553"), cap="ded6c5")
    front = m.wall(*outline[:2])

    def strip(x, z, w, h, depth, paint, out=0):
        assert min(w, h, depth) > 0
        front.box(x+3.2196, z, w, depth, h, paint, out)

    def pane(x, z, w, h, paint, out):
        assert min(w, h) > 0
        front.panel(x+3.2196, z, w, h, paint, out)

    strip(0, 0, 6.39, 5.4, .15, iron)
    strip(0, 5.4, 6.4, 16.41, .12, clay)
    # Shopfront with opposed narrow door leaves and a central display.
    for x in (-1.76, 0, 1.76):
        tint = room_window("53616a", x, -11.375, .8)
        pane(x, 3.14, 1.47, 1.52, glass("45535f"), .101)
        pane(x, .82, 1.44, 1.99, tint, .105)
        strip(x, 2.91, 1.61, .14, .17, ridge, .11)
        if x:
            sign = 1 if x < 0 else -1
            strip(x+sign*.34, .03, .11, 2.88, .16, iron, .12)
            if m.detail:
                for off,w in ((-.25,.86),(.53,.27)):
                    pane(x+sign*off,.14,w,.51,ridge,.13)
                    pane(x+sign*off,.20,w-.09,.39,iron,.15)
                strip(x+sign*.23,1.01,.04,.39,.12,stone,.21)
        else:
            strip(0, .68, 1.59, .12, .3, ridge, .12)
            if m.detail:
                for i in range(-6,7):
                    pane(i*.105,.11,.035,.43,escape,.116)
    for x in (-2.92,-.88,.88,2.92):
        w = .51 if abs(x)>2 else .19
        strip(x, 0, w, 4.89, .28, ridge, .09)
        strip(x, 0, w+.04, .32, .34, stone, .1)
        if m.detail:
            for z in (1.61,3.19,4.63):
                strip(x,z,w+.025,.105,.31,iron,.135)
            for j in range(-2,3):
                pane(x+j*w*.171,.38,w*.056,4.22,iron,.249)
    for z,h,d,c in [(4.8,.13,.5,ridge),(4.93,.4,.38,iron),(5.33,.11,.62,ridge),
                    (5.44,.14,.76,iron),(21.27,.18,.36,relief),(21.62,.19,.56,stone)]:
        strip(0,z,6.39,h,d,c,.095)
    if m.detail:
        for i in range(-19,20):
            strip(i*.156,5.21,.073,.12,.14,ridge,.307)

    decks = [5.6,9.81,13.8,17.64,21.83]
    for i,z in enumerate(decks[:-1]):
        h = [2.93,2.74,2.61,2.55][i]
        for j,x in enumerate((-1.79,0,1.79)):
            sill = z+.16
            tint = room_window(("64767e","536771","76868b")[(i+j)%3],x,-11.375,sill)
            pane(x,sill-.075,1.73,h+.15,iron,.086)
            pane(x,sill,1.51,h,tint,.119)
            strip(x,sill+h*.47,1.56,.074,.106,iron,.124)
            if m.detail:
                for dx in (-.8,.8):
                    strip(x+dx,sill-.04,.088,h+.08,.135,ridge,.108)
                pane(x,sill,.032,h,iron,.148)
                strip(x,sill+h+.04,1.73,.081,.19,ridge,.11)
        strip(0,z+.02,5.48,.105,.31,stone,.069)
        strip(0,sill+h+.16,5.51,.13,.245,relief,.06)
        for x in (-2.96,2.96):
            strip(x,z,.37,decks[i+1]-z-.13,.21,clay,.04)
            if m.detail:
                strip(x,sill+h+.14,.41,.2,.24,stone,.065)
                pane(x,z+.36,.15,h-.28,relief,.161)
        if m.detail:
            for k in range(-15,16):
                strip(k*.17,sill+h+.37,.092,.17,.16,relief,.066)
    for i in range(-8,9):
        strip(i*.36,21.06,.16,.26,.36,clay,.118)

    # The fire escape has a short lowest landing and stair strings rising left.
    def rod(a,b,r=.029):
        m.beam(a,b,r,escape,4)

    for i,z in enumerate(decks):
        left = .02 if i==0 else -2.51
        end = 2.64
        mid = (end+left)/2
        strip(mid,z-.08,end-left,.09,1.04,escape,.59)
        strip(mid,z+.88,end-left+.06,.066,.07,escape,1.075)
        n = (15 if i==0 else 29) if m.detail else (3 if i==0 else 6)
        for k in range(n+1):
            strip(left+(end-left)*k/n,z,.046,.9,.045,escape,1.075)
        for x in (left,end):
            strip(x,z+.88,.06,.06,1.04,escape,.55)
            strip(x,z,.05,.9,.05,escape,.14)
            rod((x,-11.48,z-.56),(x,-12.4,z-.04),.036)
        if i:
            lo=decks[i-1]
            for y in (-11.72,-12.31):
                rod((2.18,y,lo),(-.98,y,z),.057)
                rod((2.18,y,lo+.85),(-.98,y,z+.85))
                for x,h in ((2.18,lo),(-.98,z)):
                    rod((x,y,h),(x,y,h+.86))
            if m.detail:
                for k in range(1,16):
                    t=k/16
                    m.box(2.18-3.16*t,-12.015,lo+(z-lo)*t,.23,.68,.05,escape)

    # Setback terrace and penthouse with a separate condenser field.
    for x in (-3.11,3.11):
        m.box(x,0,21.81,.19,22.72,.53,clay)
    m.box(0,-11.24,21.81,6.01,.2,.48,clay)
    m.box(0,5.0,21.81,5.93,12.5,3.2,"a99b8c",top="93887b")
    for x in (-1.9,0,1.9):
        m.box(x,-1.28,22,1.76,.11,2.49,iron)
        m.box(x,-1.343,22.12,1.58,.038,2.24,room_window("637882",x,-1.34,22))
    for x in (-2.54,2.54):
        for y in (-7.85,-4.07):
            m.box(x,y,21.81,.66,2.64,.48,"926249")
            m.box(x,y,22.29,.53,2.49,.46,"66734a")
    for x in (-.95,.46):
        for y in (3.55,5.08,6.61,8.14):
            m.box(x,y,25.01,1.21,1.25,.81,"cbc6b9")
            m.column(x,y,25.82,.455,.12,escape,10)
            m.column(x,y,25.94,.16,.046,"bdbcb3",8)
            if m.detail:
                for j in range(4):
                    m.box(x,y-.632,25.17+j*.13,.94,.035,.054,"756f68")
