"""Apiary Lofts. Local +Y points out onto Broadway, +X towards 498."""
from art import ashlar, brick, metal, glass, room_window

PLACE = dict(name="Apiary Lofts at 496 Broadway", group="building",
             at=[-73.99933706, 40.72196878], angle=56.8984,
             view=[0, 10, 12, 20.35, 62, 132],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(2.84,-14.985),(3.569,-14.985),
                           (3.569,14.405),(2.84,14.405)]])

iron = metal("333337")
rail = metal("262632")
stone = ashlar("e0c9ad")
trim = "eedabe"
shade = "ae9178"
sash = "c5bca2"
tin = metal("636365")


def build(m):
    b = m.box
    fine = m.detail
    # Shared brick walls, rear service roof and attic coping
    main = [(-3.57,-9.76),(3.57,-9.76),(3.57,14.988),(-3.57,14.987)]
    m.prism(main, 0, 21.92, brick("a57664"), cap="635e60")
    m.prism([(-3.571,-14.988),(3.569,-14.986),(3.57,-9.76),(-3.57,-9.76)],
            0, 5.8, brick("947260"), cap="666263")
    b(0,14.995,5.12,7.13,.07,16.8,stone)
    for x in (-3.48,3.48):
        b(x,2.61,21.92,.18,24.74,.68,"92847a")
        b(x,-12.37,5.8,.17,5.2,.32,tin)
    b(0,-9.67,21.92,6.79,.18,.68,"95877b")
    # Three tall display openings, apartment door on the left
    bays = (-2.22,0,2.22)
    b(0,15.01,0,7.12,.1,5.13,iron)
    for x in bays:
        b(x,15.082,.19,1.93,.04,4.04,room_window("43515a",x,15,.19))
        b(x,15.15,3.03,1.95,.12,.1,iron)
        if x:
            b(x,15.15,.1,1.95,.12,.43,iron)
            b(x+.51,15.15,.5,.075,.11,2.53,iron)
            if fine:
                b(x-.58,15.24,1.15,.05,.06,.73,"c3aa7d")
    for x in (-3.34,-1.11,1.11,3.34):
        b(x,15.16,0,.37,.36,4.35,iron)
        for z,w,h in [(0,.46,.32),(.32,.41,.14),(3.9,.43,.17),(4.07,.46,.23)]:
            b(x,15.19,z,w,.4,h,iron)
        if fine:
            for d in (-.11,0,.11):
                b(x+d,15.36,.47,.043,.06,3.4,tin)
                m.column(x+d,15.4,4.05,.045,.17,tin,6,.09)
    b(0,15.21,4.29,7.12,.43,.72,iron)
    b(0,15.29,5.01,7.13,.63,.17,tin)

    # Segmental heads. Each sash and fan share one occupancy decision.
    floors = [(5.94,3.07),(10.18,2.92),(14.27,2.66),(18.05,2.12)]
    for level,(z,h) in enumerate(floors):
        b(0,15.115,z-.18,7.12,.28,.16,shade)
        b(0,15.16,z-.11,7.13,.34,.11,trim)
        for x in (-3.34,-1.11,1.11,3.34):
            b(x,15.07,z,.36,.14,h,stone)
            b(x,15.13,z+h-.19,.46,.23,.19,trim)
            if fine:
                b(x,15.11,z+h-.25,.415,.2,.065,shade)
        for i,x in enumerate(bays):
            pane = room_window(("526979","68818b","465662")[(level+i)%3],x,15.08,z)
            spring = z+h-.22
            count = 8 if fine else 4
            def arch(k):
                u = 2*k/count-1
                return x+.88*u,spring+.22*(1-u*u)
            for k in range(count):
                l,a = arch(k)
                r,c = arch(k+1)
                m.quad((r,15.08,z),(l,15.08,z),(l,15.08,a),(r,15.08,c),pane)
                for y,d,e,col in [(15.13,0,.08,sash),(15.18,.08,.16,shade),
                                  (15.22,.16,.30,trim)]:
                    m.quad((r,y,c+d),(l,y,a+d),(l,y,a+e),(r,y,c+e),col)
                if fine:
                    m.quad((l,15.22,a+.30),(l,15.04,a+.30),
                           (r,15.04,c+.30),(r,15.22,c+.30),trim)
            b(x,15.14,z+h*.41,1.78,.10,.075,sash)
            if fine:
                b(x,15.115,z,.036,.044,h,sash)
                for d in (-.86,.86):
                    b(x+d,15.12,z,.072,.1,h-.2,sash)
                    b(x+d*1.06,15.16,z,.06,.18,h-.18,trim)
            # Rear loft openings onto the service court
            b(x,-9.798,z,1.54,.06,h-.19,room_window("455965",x,-9.8,z))
            b(x,-9.86,z-.11,1.8,.23,.13,"beaa94")
            if fine:
                b(x,-9.85,z,.065,.08,h-.19,iron)
                b(x,-9.85,z+h*.47,1.55,.08,.08,iron)
                b(x,-9.84,z+h-.19,1.78,.15,.21,"876154")

    # Projecting bracket cornice, longer end consoles
    for z,d,h,col in [(20.89,.31,.14,trim),(21.45,.34,.54,iron),
                      (21.99,.75,.19,tin),(22.18,.88,.27,iron),(22.45,1,.15,tin)]:
        b(0,14.97+d/2,z,7.14,d,h,col)
    for j in range(15):
        x = (j-7)*.423
        b(x,15.4,21.61,.18,.56,.38,tin)
        if fine:
            b(x,15.37,21.51,.14,.27,.13,iron)
            b(x,15.59,21.86,.23,.29,.12,"898787")
    for x in (-3.33,3.33):
        b(x,15.39,21.05,.45,.67,1.41,tin)
        b(x,15.34,20.94,.39,.5,.15,iron)
        if fine:
            for j in range(6):
                b(x,15.66-j*.045,21.85-j*.1,.36,.26,.07,iron)

    # Black iron landings spanning the two southern bays
    for i,(z,h) in enumerate(floors):
        b(-1.10,15.84,z-.105,4.61,1.22,.105,rail)
        b(-1.10,16.43,z+.91,4.61,.055,.065,rail)
        for x in (-3.38,1.18):
            b(x,15.84,z+.91,.055,1.19,.065,rail)
            b(x,16.42,z,.063,.063,.91,rail)
        for j in range(1,24 if fine else 6):
            b(-3.38+j*4.56/(24 if fine else 6),16.43,z,.032,.035,.91,rail)
        if fine:
            for x in (-3,-1.75,-.5,.8):
                m.beam((x,15.14,z-.79),(x,16.37,z-.09),.044,rail,4)
        if i:
            low = floors[i-1][0]
            for y in (15.44,16.08):
                m.beam((-.24,y,low),(-2.32,y,z),.085,rail,4)
                m.beam((-.24,y,low+.85),(-2.32,y,z+.85),.032,rail,4)
            if fine:
                for j in range(15):
                    t = (j+.5)/15
                    x = -.24-2.08*t
                    step = low+(z-low)*t
                    b(x,15.76,step,.18,.68,.055,rail)
                    if j%3==0:
                        b(x,16.08,step,.032,.032,.85,rail)

    # Deck, glazed stair enclosure, planting trough and condenser banks
    b(0,10.95,21.92,6.67,7.64,.16,"78635a")
    b(.12,7.08,21.92,6.3,.1,1.0,iron)
    b(2.37,.74,21.92,1.86,7.54,2.34,"ada59b")
    b(2.37,.74,24.26,2,7.72,.15,tin)
    b(1.39,.84,22.72,.12,5.75,1.27,glass("394a50"))
    b(2.36,5.81,21.92,1.25,2.64,.14,"877466")
    b(-2.95,1.1,21.92,.74,7.9,.48,"cec6b7")
    for j in range(6):
        b(-2.95,-2.18+j*1.3,22.4,.65,1.15,.32+.13*(j%3),"586644")
    for j in range(3):
        for x,y,z in [(-1.45+j*1.48,-7.85,21.92),(-2+j*1.91,-12.3,5.8)]:
            b(x,y,z,1.21,1.65,1.02,"bbb6aa")
            if fine:
                m.column(x,y,z+1.02,.44,.075,iron,10)
                m.column(x,y,z+1.095,.21,.04,tin,8)
    if fine:
        for j in range(5):
            b(1.315,-2+j*1.42,22.72,.07,.07,1.27,iron)
        for j in range(11):
            b(.12,7.16+j*.72,22.08,6.26,.022,.025,"534849")
