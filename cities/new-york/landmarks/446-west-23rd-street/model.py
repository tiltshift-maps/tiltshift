"""Edwin A. Brooks house. Local north faces West 23rd, east is viewer left."""
from art import brick, glass, metal, room_window

PLACE = dict(name="446 West 23rd Street", group="building",
             at=[-74.00323865, 40.74706146], angle=-29.06,
             view=[0, 3, 11.5, 20.54, 43, -143], detail=52,
             replace=[[0, 0, 1, 1]],
             buildingCut=[ [(-3.73,-8.336), (-3.12,-8.336),
                            (-3.12,7.61), (-3.729,7.61)] ])

F = 8.338
W = 7.462
iron = metal("343438")
sash = "382e2b"
stone = "d8b99a"
trim = "edd1ad"
shade = "aa8568"
cap = metal("524744")


def build(m):
    b = m.box
    # Continuous shell, stepped street roof and full-width recessed top storey.
    b(0, 0, 0, W, 2*F, 19.4, brick("996858"), top="926555", bottom=False)
    b(0, (F+3.39)/2, 19.4, W, F-3.39, .5, "ab7963", top="827970")
    b(0, .28, 19.4, W, 6.22, 3.3, "b5a698", top="eee6d7")
    b(0, F-.026, 0, W, .084, 3.21, "c4a78e", bottom=False)
    b(0, F-.026, 3.21, W, .084, 15.79, stone, bottom=False)
    b(0, F+.04, 3.15, W, .21, .14, trim)
    b(0, F+.025, .08, W, .16, .22, shade)

    def panel(x,y,z,w,h,c):
        a,d = (x+w/2,x-w/2) if y>0 else (x-w/2,x+w/2)
        m.quad((a,y,z),(d,y,z),(d,y,z+h),(a,y,z+h),c)

    def bow(x,z,r,t,y,c):
        # Shallow segmental head with a real projecting top edge.
        def point(i,lift,out):
            u = i/3
            return (x+r*u, F+out, z+.115*(1-u*u)+lift)
        for i in range(-3,3):
            a,d = point(i,0,y),point(i+1,0,y)
            e,f = point(i,t,y),point(i+1,t,y)
            m.quad(d,a,e,f,c)
            if y>.1:
                m.quad(f,e,point(i,t,0),point(i+1,t,0),c)

    for j,(z,h) in enumerate(((.55,2.02),(3.45,3.77),(8.65,2.92),
                               (12.95,2.24),(16.48,1.62))):
        for k,x in enumerate((-2.42,0,2.42)):
            panel(x,-F-.03,z,1.48,h,sash)
            panel(x,-F-.06,z+.11,1.24,h-.22,room_window("64767a",x,-F,z))
            if m.detail:
                b(x,-F-.08,z-.1,1.61,.21,.13,"bfaa93")
                panel(x,-F-.09,z+h*.5,1.3,.075,sash)
                b(x,-F-.05,z+h,1.54,.15,.15,"cba78a")
            if not j and k==2:
                continue
            w = 1.28 if j<3 else 1.19
            pane = room_window(("52676d","716c63","596669")[(k+j)%3],x,F,z)
            panel(x,F+.035,z-.04,w+.14,h+.15,sash)
            panel(x,F+.065,z+.06,w-.08,h-.14,pane)
            panel(x,F+.10,z+h*.52,w,.086,sash)
            if j:
                b(x,F+.085,z-.16,1.56,.29,.16,trim)
                bow(x,z+h+.16,.85,.17,.162,"e2c3a1")
            if not m.detail:
                continue
            bow(x,z+h-.09,w/2-.04,.085,.069,pane)
            bow(x,z+h-.005,w/2+.04,.092,.096,sash)
            panel(x,F+.103,z,.054,h+.09,sash)
            for s in (-1,1):
                b(x+s*w/2,F+.065,z,.078,.088,h,sash)
                if j:
                    b(x+s*.78,F+.082,z+h+.025,.14,.16,.2,"dec09b")
                    b(x+s*.54,F+.089,z-.33,.15,.19,.19,shade)
                    b(x+s*.54,F+.123,z-.23,.2,.21,.09,trim)
            if j in (0,1):
                rail_h = 1.96 if j==0 else .79
                for n in range(-5,6):
                    b(x+n*.125,F+.21,z,.032,.04,rail_h,iron)
                for dz in (.08,rail_h-.15,rail_h):
                    b(x,F+.21,z+dz,1.43,.06,.055,iron)
                if j:
                    b(x,F+.16,z-.04,1.46,.33,.08,iron)
            if (j,k) in ((4,0),(4,1),(3,1)):
                b(x,F+.2,z+.07,.81,.39,.42,"685c50")
                for n in range(4):
                    panel(x,F+.41,z+.13+n*.08,.71,.04,iron)

    # Garden door below the former entry bay.
    x = 2.42
    b(x,F+.12,.04,1.97,.54,.14,"baa48c")
    panel(x,F+.05,.18,1.64,2.77,sash)
    for s in (-1,1):
        b(x+s*.89,F+.1,.16,.19,.27,2.82,trim)
        b(x+s*.89,F+.14,2.73,.28,.32,.25,shade)
        panel(x+s*.375,F+.09,.67,.6,1.87,glass("384648"))
        if m.detail:
            panel(x+s*.375,F+.09,.28,.56,.29,"554337")
            b(x+s*.095,F+.145,1.04,.045,.085,.37,metal("bf975e"))
    b(x,F+.15,2.97,2.19,.42,.19,stone)
    panel(x,F+.09,2.65,1.38,.22,glass("655347"))

    # Paired consoles, recessed frieze and small modillions between consoles.
    for z,d,h,c in ((18.8,.25,.14,cap),(18.94,.21,.63,"62534a"),
                    (19.57,.65,.16,iron),(19.73,.75,.17,cap)):
        b(0,F+d/2-.06,z,W,d,h,c)
    for x in (-3.47,-1.21,1.21,3.47):
        for s in (-1,1):
            u=x+s*.145
            b(u,F+.19,18.68,.21,.41,.91,cap)
            if m.detail:
                b(u,F+.27,19.21,.23,.52,.35,iron)
                b(u,F+.22,18.73,.24,.44,.12,iron)
    if m.detail:
        for x in (-2.37,0,2.37):
            panel(x,F+.18,19.04,1.64,.21,cap)
            for n in (-2,-1,0,1,2):
                b(x+n*.33,F+.3,19.33,.15,.39,.24,"826e5e")

    for y,s in ((3.39,1),(-2.83,-1)):
        for x in (-2.42,0,2.42):
            panel(x,y+s*.025,19.96,1.66,2.21,iron)
            panel(x,y+s*.055,20.08,1.42,1.95,room_window("59696c",x,y,20.08))
            if m.detail:
                panel(x,y+s*.09,20.04,.075,2.04,iron)
    # Low rails to terraces, light roof with central skylight and vent.
    for x in (-3.64,3.64):
        b(x,5.84,19.9,.17,4.9,.26,"9e8c7b")
        b(x,-5.58,19.4,.17,5.5,.26,"a38674")
        b(x,.28,22.7,.17,6.22,.16,"c7bcae")
    for y,z in ((7.74,19.9),(-8.12,19.4)):
        b(0,y,z+.91,7.3,.074,.075,iron)
        for i in range(-4,5):
            b(i*.9,y,z,.056,.06,.92,iron)
        if m.detail:
            for dz in (.25,.58):
                b(0,y,z+dz,7.3,.046,.045,iron)
    b(.29,.34,22.7,1.49,1.55,.24,"ab9884",top=glass("75848a"))
    b(-.84,.07,22.7,.54,.55,.47,cap)
    b(-.84,.07,23.17,.64,.65,.1,"c3b7a4")
    if m.detail:
        for n in range(-1,2):
            b(.29+n*.37,.34,22.94,.05,1.55,.04,metal("d4c8ba"))
        for x,y in ((-2.8,-4.25),(-2.8,-6.1),(2.8,4.38)):
            b(x,y,19.4 if y<0 else 19.9,.9,1.2,.7,"afa699",top=cap)
