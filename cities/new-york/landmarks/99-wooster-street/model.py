"""Former Engine 13. Across the facade is +x, toward the yard is +y."""
from art import brick, glass, metal, room_window

PLACE = dict(name="Gay Activists Alliance Firehouse", group="building",
             at=[-74.00107833, 40.72459895], angle=56.883328,
             view=[0, -13.8, 10.1, 21.57, 42, -60], frame=320, detail=65,
             replace=[[0, 0, 2, 2]])

W = 7.845
F = -14.275


def build(m):
    red = brick("b55d49")
    iron = metal("423738")
    black = metal("302b30")
    sandstone = "cf9980"
    cap = metal("80756a")
    membrane = "98918a"

    # The occupied front block and the lower extension share a step wall.
    m.box(0, (F+2.48)/2+.11, 0, W, 2.48-F-.22, 14.76, red)
    m.box(0, 8.3775, 0, W, 11.795, 11.8, brick("925b4d"))
    for start, end, z in [(F,2.48,14.76),(2.48,14.275,11.8)]:
        length = end-start
        mid = (end+start)/2
        m.box(0,mid,z-.04,W-.28,length,.08,membrane)
        for sign in (-1,1):
            m.box(sign*(W/2-.08),mid,z,.16,length,.34,"905848")
            if m.detail:
                m.box(sign*(W/2-.09),mid,z+.34,.18,length,.06,"c4b0a1")
        m.box(0,end-.09,z,W-.32,.18,.28,"9a7362")
    # Low set-back south roof enclosure and a vent on the rear roof.
    m.box(-2.46,-8.2,14.8,2.5,5.1,1.1,"857974")
    m.box(-2.46,-8.2,15.9,2.66,5.26,.1,cap)
    m.box(1.6,6,11.84,1.5,1.8,.48,cap)
    if m.detail:
        for j in range(6):
            m.box(1.6,5.4+j*.23,12.32,1.16,.12,.04,black)

    # Exterior depths measured out from the Wooster building line.
    def block(x,z,w,h,d,paint,back=-.23):
        m.box(x,F-(back+d)/2,z,w,d-back,h,paint)

    def panel(x,z,w,h,d,paint):
        a,b,y = x-w/2,x+w/2,F-d
        m.quad((a,y,z),(b,y,z),(b,y,z+h),(a,y,z+h),paint)

    # Tall central apparatus doors, flanking leaves and divided lights.
    block(0,0,W,5.02,-.15,black)
    for x,w in [(-2.34,.99),(-.77,1.48),(.77,1.48),(2.34,.99)]:
        block(x,.04,w,3.91,-.08,iron,-.16)
        center = abs(x)<1
        light = room_window("685e53",abs(x) if center else x,F,.4)
        for z,h in [(.32,.83),(1.36,2.08 if center else 1.18)]:
            panel(x,z,w-.28,h,-.054,light)
        if not center:
            panel(x,2.87,w-.09,.81,-.05,glass("92837c"))
            if m.detail:
                for i in range(-2,3):
                    panel(x+i*.15,2.87,.022,.81,-.021,iron)
                for i in range(1,5):
                    panel(x,2.87+i*.16,.9,.022,.006,iron)
        if m.detail:
            block(x,3.76,w,.1,.01,black,-.09)
    for x,w,n in [(-2.34,1,3),(0,3.07,5),(2.34,1,3)]:
        for j in range(n):
            u = x+w*((j+.5)/n-.5)
            panel(u,4,w/n-.045,.52,-.11,glass("897355" if j%2 else "58616a"))
            if m.detail:
                panel(u,4.23,w/n-.045,.035,-.07,black)
    for s in (-1,1):
        for x,w in [(3.41,1.02),(1.68,.32),(2.96,.22)]:
            block(s*x,0,w,4.64,.055,iron)
            for z,h in [(0,.4),(2.7,.19),(4.46,.16)]:
                block(s*x,z,w+.04,h,.13,black,.05)
            if m.detail:
                if x==3.41:
                    for j in range(6):
                        block(s*x,.43+j*.37,.85,.32,.102,metal("514343"),.05)
                    for j in range(-3,4):
                        block(s*x+j*.11,2.96,.05,1.28,.11,black,.05)
                else:
                    block(s*x,.47,w*.64,2.23,.1,metal("5e504b"),.05)
                    block(s*x,2.89,w*.72,1.54,.11,metal("54484a"),.05)
                    for z in (.41,2.64,3.9,4.35):
                        block(s*x,z,w+.02,.055,.16,cap,.045)
    block(0,4.58,W,.56,.09,iron)
    block(0,5.14,W,.14,.24,black)
    if m.detail:
        for z in (4.58,5.04):
            block(0,z,W,.055,.16,metal("655755"),.08)

    # Brick piers stand forward of the dark sashes. The two segmental
    # heads differ in span and in their stone surrounds.
    block(0,5.28,W,.49,0,red)
    for z,w,h in [(5.77,1.88,3.03),(10.22,1.52,2.7)]:
        top = z+h
        block(0,top,W,10.22-top if z<6 else 14.76-top,0,red)
        block(0,z-.19,6.08,.19,.145,sandstone)
        for s in (-1,1):
            for a,b in [(w/2,1.84),(2.88,W/2)]:
                x = s*(a+b)/2
                block(x,z,b-a,h,0,red)
                if m.detail:
                    for rise in (.49,h-.72):
                        panel(x,z+rise,b-a,.093,.018,"bd8068")
            block(s*2.36,top,1.23,.21,.06,sandstone)
        for x,span in [(-2.36,1.04),(0,w),(2.36,1.04)]:
            light = room_window("39424d",x,F,z)
            block(x,z,span,h,-.147,black)
            panel(x,z+.05,span-.13,h-.11,-.116,light)
            panel(x,z+h*.52,span,.078,-.085,black)
            if x==0:
                panel(0,z,.104,h,-.062,black)
            if m.detail:
                for s in (-1,1):
                    block(x+s*(span/2-.04),z,.075,h,-.07,iron,-.15)
        # Curved glass, radial brick header and a shallow stone hood.
        def arc(t,r,d):
            return (t*(w/2+r*.46),F-d,top+.19*(1-t*t)+r)
        n = 12 if m.detail else 6
        for j in range(n):
            a,b = 2*j/n-1,2*(j+1)/n-1
            m.quad((a*w/2,F-.026,top-.02),(b*w/2,F-.026,top-.02),
                   arc(b,0,.026),arc(a,0,.026),room_window("39424d",0,F,z))
            for r,R,d,c in [(0,.075,.048,black),(.075,.38,.077,
                              "a84a39" if j%2 else "bf654b")]:
                m.quad(arc(a,r,d),arc(b,r,d),arc(b,R,d),arc(a,R,d),c)
        block(0,top+.56,w+1.05,.19,.17 if z<6 else .085,sandstone)
        if z<6:
            for s in (-1,1):
                block(s*1.51,top+.43,.29,.4,.225,"bb866c")
            block(0,top+.75,1.7,.16,.13,"bd886e")
            block(0,top+.49,2.73,.07,.212,"e2b193")
    # Patterned frieze under a bracketed metal cornice.
    block(0,13.69,6.52,.51,.037,brick("903f34"))
    if m.detail:
        for j in range(27):
            for row in range(2):
                panel(-3.11+j*.235+row*.06,13.75+.21*row,.118,.096,.066,"c57557")
    for z,h,d,c in [(14.2,.14,.12,cap),(14.34,.53,.21,metal("726761")),
                    (14.87,.19,.32,cap),(15.06,.54,.22,metal("564e49")),
                    (15.6,.17,.61,cap),(15.77,.23,.68,metal("a79885"))]:
        block(0,z,W,h,d,c)
    for s in (-1,1):
        block(s*3.55,14.33,.7,1.25,.42,cap)
    for j in range(13):
        x = (j-6)*.49
        block(x,15.16,.225,.44,.52,cap,.21)
        if m.detail:
            block(x,15.44,.29,.16,.59,metal("ac9986"),.2)
            block(x,15.08,.147,.31,.565,metal("928272"),.23)

    # Rear openings are inferred, kept away from the blind party walls.
    for z in (1.14,5.05,8.75):
        for x in (-2.33,0,2.33):
            m.box(x,14.29,z,1.27,.08,2.1,room_window("485158",x,14.275,z))
            if m.detail:
                m.box(x,14.36,z+1,1.27,.08,.085,iron)
                m.box(x,14.34,z-.12,1.49,.19,.12,sandstone)
