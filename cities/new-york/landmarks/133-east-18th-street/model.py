"""Gramercy row house. East 18th Street at negative local Y."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="133 East 18th Street", at=[-73.98636687, 40.73641175],
             angle=-28.58729, group="building", replace=[[0, 0, 2, 2]],
             view=[0, -8.6, 8.7, 21.19, 44, 15], frame=320)

F = -8.769
iron = metal("303337")
bronze = metal("423835")
stone = ashlar("a77c69")
trim = "c09177"
red = brick("b45442")
roof = "534e50"


def hood(m, x, z):
    """Low segmental brownstone eyebrow with raked ends."""
    n = 8 if m.detail else 4
    for i in range(n):
        a, b = (2*j/n-1 for j in (i, i+1))
        def edge(t, y, upper):
            return (x+t*(.75 if upper else .67), F-y,
                    z+.135*(1-t*t)+(.185 if upper else 0))
        for y, back, color in [(.23, 0, stone), (.27, .23, trim)] if m.detail else [(.23, 0, stone)]:
            lip = back > 0
            def pair(t, d):
                u = edge(t, d, True)
                return ((u[0], u[1], u[2]-.055) if lip else edge(t, d, False)), u
            p,q = pair(a,y)
            r,s = pair(b,y)
            v,w = pair(a,back)
            h,k = pair(b,back)
            m.quad(p,r,s,q,color)
            m.quad(v,h,r,p,color)
            m.quad(q,s,k,w,color)
            if i == 0:
                m.quad(v,p,q,w,color)
            if i == n-1:
                m.quad(r,h,k,s,color)


def build(m):
    box = m.box
    def face(x,z,w,h,d,color,side=-1):
        box(x,side*(-F+d/2),z,w,d,h,color)

    box(0,0,0,6.516,-2*F,2.53,stone,top=False)
    box(0,0,2.53,6.516,-2*F,11.99,red,top=roof,bottom=False)
    face(0,2.44,6.51,.2,.18,trim)
    if m.detail:
        for j in range(1,6):
            face(0,j*.4,6.50,.028,.025,"835f53")

    # Tall parlor lights and progressively shorter upper sashes.
    for side in (-1,1):
        for row,(z,h) in enumerate(((.45,1.53),(3.15,2.98),(7.45,2.17),(10.98,1.94))):
            for x in (-2.04,0,2.04):
                if x>0 and side<0 and row<2:
                    continue
                w = 1.03 if row != 1 else 1.13
                paint = room_window("43545a" if row%2 else "526368",x,side*8.77,z)
                face(x,z,w+.14,h,.065,bronze,side)
                face(x,z+.08,w,h-.16,.102,paint,side)
                face(x,z+h*.52,w+.02,.075,.144,iron,side)
                if m.detail:
                    face(x,z+.06,.038,h-.12,.135,iron,side)
                    for t in (.26,.76):
                        face(x,z+h*t,w,.034,.133,iron,side)
                    for dx in (-w/2,w/2):
                        face(x+dx,z,.045,h,.153,bronze,side)
                face(x,z-.13,w+.32,.14,.212,stone,side)
                if side<0 and row:
                    hood(m,x,z+h)
                    if m.detail:
                        for dx in (-.48,.48):
                            face(x+dx,z-.26,.13,.13,.15,stone)
                else:
                    face(x,z+h,w+.23,.13,.144,stone,side)

    # Raised entrance and the garden-level grille beneath its landing.
    x = 2.04
    face(x,.06,1.29,2.16,.083,iron)
    face(x,2.55,1.78,3.72,.104,"664739")
    face(x,2.58,1.36,3.31,.144,"422c26")
    face(x,5.33,1.23,.46,.17,glass("47545a"))
    for sign in (-1,1):
        face(x+sign*.777,2.58,.19,3.45,.27,stone)
        face(x+sign*.777,5.84,.29,.2,.33,trim)
        if m.detail:
            for z,h in ((2.78,.71),(3.69,1.43)):
                face(x+sign*.31,z,.516,h,.19,"855039")
                face(x+sign*.31,z+.065,.39,h-.13,.21,"553026")
            face(x+sign*.08,3.73,.045,.32,.24,"d8ac68")
    face(x,6.04,2.01,.27,.39,stone)
    face(x,6.31,2.13,.15,.47,trim)
    box(x,F-.53,2.31,1.85,1.06,.24,stone)
    for i in range(12):
        y = F-1.06-(i+.5)*.255
        box(x,y,0,1.55,.255,2.55-(i+1)*.2,stone)
    for sign in (-1,1):
        u=x+sign*.82
        box(u,F-.53,0,.21,1.06,2.31,stone)
        for i in range(13):
            y=F-1.06-i*.255
            z=2.55-i*.2
            box(u,y-.1275,0,.2,.255,z+.06,stone)
            if m.detail or i%3==0:
                box(u,y,z,.072,.072,.93,iron)
        m.wire((u,F,3.46),(u,F-1.06,3.46),.052,iron)
        m.wire((u,F-1.06,3.46),(u,F-4.12,1.06),.052,iron)
        box(u,F-4.12,0,.2,.2,1.1,iron)
        if m.detail:
            m.column(u,F-4.12,1.1,.13,.16,bronze,8,upper=.045)

    # Dark cornice with recessed panels, paired profiles and pendant brackets.
    face(0,13.32,6.49,.99,.215,bronze)
    face(0,13.26,6.49,.105,.286,iron)
    face(0,14.18,6.51,.23,.49,iron)
    face(0,14.41,6.51,.11,.58,"5b5450")
    for u in (-3.04,-1.02,1.02,3.04):
        box(u,F-.265,13.19,.22,.43,.99,iron)
        if m.detail:
            box(u,F-.35,13.86,.3,.34,.29,bronze)
            box(u,F-.31,13.12,.16,.19,.17,bronze)
    if m.detail:
        for u in (-2.04,0,2.04):
            face(u,13.5,1.59,.5,.251,"302b2b")
            face(u,13.56,1.45,.38,.27,bronze)
        for j in range(30):
            box(-3.045+j*.21,F-.319,14.06,.104,.15,.12,"514843")

    # Low parapets, mechanical cluster and screened garden-end terrace.
    for u in (-3.16,3.16):
        box(u,0,14.52,.18,17.53,.32,"78625a")
    box(0,8.66,14.52,6.12,.19,.32,"827773")
    box(0,5.36,14.52,5.94,6.12,.12,"876e5f")
    box(1.52,3.87,14.64,2.29,2.65,1.64,"736861",top="494649")
    box(1.52,3.87,16.28,2.42,2.78,.13,"554e4d")
    box(0,2.2,14.52,6.12,.15,.45,"686160")
    for u in (-1.85,-.71):
        box(u,-3.87,14.52,1.04,1.45,.78,metal("958f83"))
        m.column(u,-3.87,15.3,.39,.08,iron,10)
        if m.detail:
            for j in range(5):
                box(u,-3.87+(j-2)*.114,15.38,.54,.034,.034,"a7a297")
    box(.47,-1.52,14.52,1.74,2.85,.33,"868080")
    box(.47,-1.52,14.85,1.52,2.64,.15,glass("687781"))
    if m.detail:
        for j in range(5):
            box(.47,-2.72+.6*j,15,1.59,.054,.05,iron)
        for j in range(8):
            box(-1.56,3.05+.67*j,14.64,2.67,.035,.026,"695144")
    for u in (-2.66,2.66):
        box(u,.64,14.52,.82,1.29,1.02,brick("905646"))
        box(u,.64,15.54,.9,1.37,.13,"b2a091")
