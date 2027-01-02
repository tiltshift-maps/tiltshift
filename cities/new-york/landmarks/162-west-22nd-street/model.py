from art import brick, metal, glass, room_window, warm

PLACE = dict(name="The Henry · 166 West 22nd Street", group="building",
             at=[-73.99580292, 40.743107], angle=-29.117782,
             replace=[[0, 0, 2, 2]], view=[0, 6, 11.8, 19.65, 47, -158])

F = 9.485
PLAN = [(11.332,F),(-11.736,F),(-11.736,.382),(-7.941,.382),
        (-7.941,-2.844),(-9.363,-2.844),(-9.363,-7.969),(-5.564,-7.969),
        (-5.564,-11.432),(8.544,-11.432),(8.544,.691),(11.332,.691)]
HEAD = [(-2.75,1.04),(-7.34,1.04),(-7.34,.40),(-7.96,.35),
        (-7.96,-1.17),(-.39,-1.17),(-.39,-3.04),(1.80,-3.04),
        (1.80,.70),(-.92,.70),(-.92,1.89),(-2.75,1.89)]
buff = brick("d6bf99")
rib = brick("b29979")
iron = metal("34404b")
sash = metal("453e38")
cap = "ede0bf"
roof = "99958d"


def build(m):
    box = m.box
    wire = m.wire
    m.prism(PLAN, 0, 20.18, buff, roof)
    m.prism(HEAD, 20.18, 25, brick("ac795c"), "746f68")

    # Faces on the street, back wall and light court returns.
    def pane(x,y,z,w,h,paint,n=1):
        assert min(w,h) > 0
        a,b = x+n*w/2,x-n*w/2
        m.quad((a,y,z),(b,y,z),(b,y,z+h),(a,y,z+h),paint)

    def opening(x,y,z,w,n,pair=False,ac=False):
        h = 1.86 if pair else 1.69
        tint = room_window("526371",x,y,z)
        pane(x,y+n*.024,z,w,h,sash,n)
        pane(x,y+n*.048,z+.075,w-.14,h-.15,tint,n)
        if pair:
            pane(x,y+n*.075,z,.16,h,sash,n)
        if m.detail:
            box(x,y+n*.066,z+.84,w,.084,.075,sash)
            box(x,y+n*.055,z-.07,w+.16,.21,.09,"b6a78f")
            box(x,y+n*.045,z+h,w+.12,.14,.07,rib)
            if ac:
                dx=x+(.46 if pair else 0)
                box(dx,y+n*.225,z+.04,.72,.39,.46,"cbc8ba")
                pane(dx,y+n*.43,z+.12,.61,.29,iron,n)
                for j in range(3):
                    wire((dx-.29,y+n*.44,z+.17+j*.09),
                         (dx+.29,y+n*.44,z+.17+j*.09),.014,"989da1")

    # Outside paired bays with ribbed, slightly darker spandrels.
    for x in (-9.43,9.03):
        for j in range(4):
            z=6.39+j*3.18
            box(x,F+.017,z,1.94,.063,1.29,rib)
            for dx in (-.48,0,.48):
                box(x+dx,F+.073,z,.075,.10,1.29,buff)
        if m.detail:
            for dx in (-1.27,1.27):
                for j in range(32):
                    box(x+dx,F+.032,4.1+.48*j,.115,.10,.135,rib)
        for j in range(4):
            box(x-.9+j*.60,F+.033,3.72,.13,.10,.16,rib)

    front = [-9.43,-6.64,-4.68,-2.60,-.84,1.21,3.13,5.30,6.96,9.03]
    for j in range(6):
        z=1.26 if not j else 4.52+(j-1)*3.18
        for i,x in enumerate(front):
            if not j and i in (5,6):
                continue
            pair=i in (0,9)
            w=1.94 if pair else .62 if i==5 else .96
            opening(x,F,z,w,1,pair,(j,i) in ((1,4),(2,0),(2,8),(3,4),
                                            (4,0),(4,4),(4,8),(5,4),(5,9)))
            if j==0 and m.detail:
                for k in range(-int(w*4),int(w*4)+1):
                    a=x+k*.12
                    wire((a,F+.12,z+1.86),(a,F+.34,z+.35),.021,iron)
                    wire((a,F+.34,z+.35),(a,F+.1,z),.021,iron)
                for h,d in ((0,.1),(.35,.34),(1.86,.12)):
                    wire((x-w/2,F+d,z+h),(x+w/2,F+d,z+h),.026,iron)
        for i,x in enumerate((-4.32,-2.22,.18,2.3,4.68,7.24)):
            opening(x,-11.432,z,1.52 if i in (1,4) else .91,-1,i in (1,4))
        for x,y in ((-8.25,-7.969),(-6.55,-7.969),(-10.4,.382),(-8.92,.382),(10,.691)):
            opening(x,y,z,.86,-1)
        for x,n,ys in ((8.544,1,[-9.9,-7.38,-4.92,-2.21]),
                       (-5.564,-1,[-9.74]),(-9.363,-1,[-6.54,-4.12]),(-7.941,-1,[-1.27])):
            for y in ys:
                a,b=y-n*.43,y+n*.43
                u=x+n*.031
                m.quad((u,a,z),(u,b,z),(u,b,z+1.65),(u,a,z+1.65),
                       room_window("495761",x,y,z))
                if m.detail:
                    box(u,y,z+.81,.085,.91,.072,sash)

    # Offset glazed entry framed by stepped brick jambs and a canvas hood.
    x=1.27
    box(x,F+.052,0,3.95,.13,3.85,rib)
    box(x,F+.15,0,2.54,.18,2.91,iron)
    for d in (-1,1):
        for k in range(3):
            box(x+d*(1.34+.175*k),F+.17-.023*k,0,.17,.27,3.12,buff)
        pane(x+d*.77,F+.254,.37,.54,2.28,glass("46545b"))
        box(x+d*1.42,F+2.88,0,.06,.06,3.1,iron)
        wire((x+d*1.42,F+2.88,2.61),(x+d*1.42,F+2.31,3.05),.027,iron)
    pane(x,F+.26,.18,.88,2.47,glass("756452"))
    box(x,F+.28,2.75,.28,.14,.13,warm("ffdb99"))
    box(x,F+1.55,3.04,3.15,3.12,.56,"242938")
    box(x,F+1.54,3.01,3.19,3.17,.07,"58554d")
    if m.detail:
        for k in range(4):
            box(x,F+.14,3.24+.16*k,3.98,.16,.065,cap)
        for dx in (-.47,.47,-1.085,1.085):
            box(x+dx,F+.26,0,.062,.085,2.72,"acaa98")

    # Mirrored iron flights climb inward, then reverse direction.
    for cx,sign in ((-5.66,1),(4.21,-1)):
        for j in range(5):
            z=4.29+j*3.18
            box(cx,F+.575,z,3.34,1.17,.13,iron)
            for dx in (-1.61,1.61):
                wire((cx+dx,F,z-.62),(cx+dx,F+1.11,z+.03),.04,iron)
                wire((cx+dx,F,z+1.17),(cx+dx,F+1.14,z+1.17),.037,iron)
            for dx in (-1.61,0,1.61):
                box(cx+dx,F+1.13,z+.115,.055,.055,1.07,iron)
            for h in (.42,.79,1.17):
                wire((cx-1.61,F+1.13,z+h),(cx+1.61,F+1.13,z+h),.034,iron)
            if m.detail:
                for k in range(-7,8):
                    wire((cx+k*.20,F+1.13,z+.13),(cx+k*.2,F+1.13,z+1.17),.015,iron)
            if j==4:
                continue
            d=sign*(-1)**j
            for depth in (.31,.91):
                wire((cx+d,F+depth,z+.13),(cx-d,F+depth,z+3.23),.088,iron)
            if m.detail:
                for k in range(1,14):
                    box(cx+d*(1-k/7),F+.61,z+.08+k*.225,.20,.63,.052,iron)
        a=cx-sign*1.43
        for dx in (-.21,.21):
            wire((a+dx,F+1.14,3.23),(a+dx,F+1.14,6.03),.036,iron)
        for k in range(10):
            wire((a-.21,F+1.14,3.35+k*.28),(a+.21,F+1.14,3.35+k*.28),.023,iron)

    # Stepped parapet, vertical accents and fluted central fin.
    for x,w,h in ((-9.83,3.81,20.12),(-6.85,2.15,21.12),(-.2,11.15,21.60),
                  (6.45,2.15,21.12),(9.43,3.81,20.12)):
        box(x,F-.154,19.07,w,.38,h-19.07,buff)
        box(x,F-.16,h,w,.49,.11,cap)
    for d in (-1,1):
        for k in range(4):
            box(-.2+d*(5.12+.67*k),F+.07,19.41,.115,.105,1.15,rib)
        for k in range(4):
            box(-.2+d*2.39,F+.076,19.41+.38*k,2.57,.105,.085,rib)
        for k in range(1,4):
            box(-.2+d*k*.12,F+.155,19.51+k*.11,.113,.29,2.48-k*.24,rib)
    box(-.2,F+.2,19.4,.13,.39,2.68,cap)
    for (x,y),(a,b) in zip(PLAN[1:],PLAN[2:]+PLAN[:1]):
        dx,dy=a-x,b-y
        box((a+x)/2-(.09 if dy>0 else -.09 if dy<0 else 0),
            (b+y)/2+(.09 if dx>0 else -.09 if dx<0 else 0),
            20.17,abs(dx) or .18,abs(dy) or .18,.37,rib,top=cap)
    for x in (-9.86,9.45):
        for dx in (-1.8,-.9,0,.9,1.8):
            wire((x+dx,F-.27,20.18),(x+dx,F-.27,21),.031,iron)
        wire((x-1.8,F-.27,21),(x+1.8,F-.27,21),.04,iron)
    # Membrane seams and small service fittings.
    if m.detail:
        for k in range(-5,11):
            y=-11.22 if k<=8 else .9
            wire((k,y,20.185),(k,9.15,20.185),.018,"77746e")
        for k in range(6):
            pane(.71,-3.07,21.6+k*.16,1.26,.104,iron,-1)
    for x,y in ((-6,-4.3),(-3.7,5.8),(3.6,-1.4),(4.7,-1.4)):
        box(x,y,20.18,.92,.92,.16,"595853")
        m.column(x,y,20.34,.3,.48,metal("b9b5aa"),8)
        m.column(x,y,20.82,.38,.1,iron,8)
