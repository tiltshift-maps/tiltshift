"""136 Montague. Local north faces the shops' sidewalk, east is viewer left."""
from art import ashlar, brick, glass, metal, room_window, window

PLACE = dict(name="136 Montague Street", at=[-73.99393027, 40.69445429],
             angle=-19.988, group="building", view=[0, 10, 9, 20.35, 60, -150],
             frame=365, detail=54, replace=[[0, 0, 2, 2]])


def build(m):
    stone = ashlar("bd8164")
    trim, shade, edge = "ac7053", "744735", "d29b75"
    iron, slate, pearl = metal("37363a"), "617581", "97a5aa"
    roof = "c7c4bc"
    b = m.box
    # Register both CityGML tiers on the survey. Close only the eastern seam
    # behind the street corner where the unplanned generated wall begins.
    base = [(-3.85,-13.68),(3.87,-13.68),(3.87,-13.06),(4.27,-13.06),
            (4.30,-6.19),(4.29,-1.41),(4.28,12.88),(3.85,12.88),
            (3.85,13.68),(-3.87,13.68)]
    high = [(-3.86,-.48),(-.38,-.48),(-.38,-7.40),(4.295,-7.40),
            *base[4:]]
    m.prism(base, 0, 4, brick("976953"), cap="aaa59c")
    m.prism(high, 4, 19.43, brick("99644e"), cap=roof)
    b(-.01,13.60,0,7.72,.20,19.42,stone)

    # Segmental glazing, recessed-looking reveals and shaped stone hoods.
    def arch(x,y,z,w,h,rise,paint):
        n = 8 if m.detail else 4
        assert w > 0 and h > rise > 0
        for i in range(n):
            u,v = 2*i/n-1, 2*(i+1)/n-1
            a,c = x+w*u/2,x+w*v/2
            m.quad((c,y,z),(a,y,z),(a,y,z+h-rise*u*u),(c,y,z+h-rise*v*v),paint)

    for row,(z,h) in enumerate([(7.35,2.72),(11.22,2.55),(15.03,2.17)]):
        for x in (-2.48,0,2.48):
            pane = room_window(("53636b","465760","61727b")[row],x,13.68,z)
            arch(x,13.72,z,1.59,h+.17,.19,trim)
            arch(x,13.75,z,1.31,h,.17,"49352c")
            arch(x,13.78,z+.06,1.13,h-.18,.15,pane)
            b(x,13.80,z+h*.49,1.19,.07,.075,iron)
            b(x,13.87,z-.13,1.73,.39,.15,edge)
            if m.detail:
                b(x,13.815,z+.03,.052,.06,h-.14,iron)
                for t in (.25,.73):
                    b(x,13.805,z+h*t,1.14,.044,.034,iron)
                for side in (-1,1):
                    b(x+side*.70,13.76,z,.10,.13,h-.16,trim)
                    b(x+side*.68,13.82,z-.36,.19,.28,.25,trim)
                    b(x+side*.68,13.84,z-.26,.25,.32,.09,shade)
                b(x,13.86,z-.18,1.66,.34,.06,shade)

    # Paneled frieze, paired moldings and projecting modillions.
    for z,d,h,col in [(17.79,.34,.13,edge),(17.92,.23,.66,trim),
                      (18.58,.50,.14,shade),(18.72,.63,.43,trim),
                      (19.15,.94,.15,shade),(19.30,1.04,.27,edge),
                      (19.57,1.10,.12,"8c735c")]:
        b(-.01,13.59+d/2,z,7.68,d,h,col)
    for i in range(10):
        x = (i-4.5)*.747
        b(x,14.19,18.54,.23,.60,.65,shade)
        if m.detail:
            b(x,14.32,18.65,.28,.39,.23,edge)
            b(x,14.42,19.02,.32,.31,.16,trim)
            if i < 9:
                b(x+.3735,13.84,18,.59,.11,.47,shade)
                b(x+.3735,13.90,18.05,.50,.07,.37,"c18e6b")

    # Two stacked shops, with a separate lower-level door underneath the stoop.
    b(-1.24,13.86,0,4.97,.47,6.87,slate)
    b(-1.24,14.12,2.82,4.47,.09,2.91,glass("66808b"))
    b(-2.10,14.14,.23,2.96,.11,1.74,window("998772"))
    b(.22,14.15,.04,1.28,.12,1.95,glass("42545b"))
    b(2.50,13.78,.04,1.76,.22,1.94,slate)
    b(2.50,13.91,.12,1.44,.07,1.70,glass("384749"))
    for x in (-2.78,-1.24,.30):
        b(x,14.13,5.83,1.42,.10,.68,glass("758993"))
        if m.detail:
            b(x,14.29,2.18,1.43,.06,.48,pearl)
            b(x,14.33,2.23,1.34,.04,.38,slate)
    for x in (-3.60,1.12):
        b(x,14.15,0,.19,.25,6.79,slate)
        if m.detail:
            b(x,14.29,2.79,.07,.07,3.8,pearl)
    for z,w,d,h,col in [(1.98,5.05,.68,.78,slate),(2.76,5.16,.81,.10,pearl),
                        (5.71,4.80,.56,.11,slate),(6.53,5,.63,.12,pearl),
                        (6.83,5.07,.70,.20,"475968"),(7.03,5.18,.80,.11,slate)]:
        b(-1.24,13.59+d/2,z,w,d,h,col)

    # Elevated vestibule with pediment and ironwork.
    b(2.52,13.74,2.13,1.82,.13,3.27,"432e29")
    arch(2.52,13.83,2.14,1.76,3.66,.23,"322826")
    for x in (2.14,2.90):
        b(x,13.86,2.42,.64,.08,2.11,glass("344149"))
    for x in (1.49,3.55):
        b(x,13.97,2.12,.28,.64,3.98,trim)
        b(x,14.12,5.58,.39,.62,.58,edge)
        if m.detail:
            b(x,14.31,5.21,.27,.26,.42,shade)
            b(x,14.32,5.93,.44,.39,.16,shade)
    b(2.52,14,6.09,2.53,.94,.27,edge)
    m.tri((3.78,14.43,6.36),(1.26,14.43,6.36),(2.52,14.43,6.84),shade)
    for x in (1.25,3.79):
        m.beam((x,14.43,6.33),(2.52,14.43,6.84),.13,edge,6)
    b(2.52,14.34,1.91,2.26,1.56,.22,"897c72")
    for i in range(11):
        b(2.52,15.26+i*.28,0,2.04,.28,2.13*(11-i)/12,"847369")
    for x in (1.53,3.51):
        m.beam((x,15.12,3.04),(x,18.18,.91),.055,iron)
        b(x,14.48,2.99,.10,1.30,.10,iron)
        for i in range(0,12,1 if m.detail else 2):
            b(x,15.12+.28*i,2.13*(11-i)/12,.062,.062,1.13,iron)
        b(x,18.18,0,.13,.13,1.02,iron)
        for i in range(4):
            b(x,13.91+i*.30,2.12,.065,.065,.93,iron)
    if m.detail:
        for x in (-3.48,-2.35,-1.22,-.09,1.04):
            b(x,14.87,0,.07,.07,1.05,iron)
        for z in (.39,1.02):
            b(-1.22,14.87,z,4.59,.06,.055,iron)

    # Split rear elevation. Keep the inner return blind.
    for y,xs in ((-.48,(-2.75,-1.27)),(-7.40,(.58,2.66))):
        for z in (4.85,8.21,11.84,15.43):
            for x in xs:
                b(x,y-.035,z,1.06,.11,1.92,room_window("526169",x,y-.09,z))
                if m.detail:
                    b(x,y-.08,z-.12,1.24,.24,.12,"bd9b80")
                    b(x,y-.10,z+.94,1.1,.065,.075,iron)
    for x in (-2.55,0,2.55):
        b(x,-13.72,.86,1.52,.14,2.02,room_window("455358",x,-13.68,.86))

    # Light membrane, flashing, curb-mounted skylights, vents and rear cap.
    for x,y,length in ((-3.72,6.57,14.1),(-.22,-3.94,6.92),(4.12,2.74,20.3)):
        b(x,y,19.43,.20,length,.26,"a69585")
    b(0,11.26,19.43,7.13,4.10,.06,"b1aca4")
    for x,y,z,w,d,h in ((.12,11.52,19.49,1.24,2.52,.33),
                         (2.59,5.72,19.43,1.68,2.35,.67),
                         (-1.72,6.81,19.43,1.19,1.30,.46)):
        b(x,y,z,w,d,h,"918b81")
        b(x,y,z+h,w+.09,d+.09,.11,metal("696967"))
        b(x,y,z+h+.11,w-.22,d-.22,.08,glass("77858a"))
        b(x,y,z+h+.19,.065,d-.20,.045,pearl)
    for x,y in ((-3,8),(3.46,1.4),(.91,-1.2),(.28,4.15)):
        b(x,y,19.43,.53,.69,.65,"8e705e")
        b(x,y,20.08,.61,.77,.12,"b9af9f")
    for x in (-1.88,1.94):
        b(x,-11.53,4,3.55,3.64,.16,"c9c1b3")
