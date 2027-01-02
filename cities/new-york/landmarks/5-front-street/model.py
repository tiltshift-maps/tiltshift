"""5–7 Front Street, looking across the three stoops toward the bridge."""
from art import brick, glass, metal, room_window, warm

PLACE = dict(name="5–7 Front Street", at=[-73.99312592, 40.70268172],
             group="building", frame=420, angle=23.217505, view=[.27, -4, 6.6, 20.77, 63, -43],
             replace=[[0, 0, 2, 2]])

F, R, B = -9.00769, -1.22, 6.69327
L, H = -4.07111, 4.61357
stone, cream, shadow = "c9b49c", "f6ecda", "786559"
iron, wood = metal("373437"), "302c2d"
sand = "cbbba6"


def build(m):
    box = m.box
    # Local y follows the depth of the lot. Preserve the slight survey taper.
    def west(y):
        return L + .00819 * (y-F) / (11.23512-F)

    def east(y):
        return H + .00636 * (y-F) / (B-F)

    def panel(x, y, z, w, h, color):
        m.quad((x-w/2,y,z), (x+w/2,y,z), (x+w/2,y,z+h), (x-w/2,y,z+h), color)

    panel((L+H)/2, F, 0, H-L, 11.52, brick("b55e44"))
    # Rear wall wraps the lower, narrower return.
    W, J = west(B), -.18822
    panel((east(B)+J)/2, B, 0, J-east(B), 11.32, brick("97654f"))
    panel((W+J)/2, B, 9.5, W-J, 1.82, brick("97654f"))
    m.prism([(W,B),(J,B),(-.18641,11.23504),(-4.06292,11.23512)],
            0,9.5,brick("97654f"),cap="8e8983")

    for y,t,z,u,color in [(F,R,11.52,13.30,"eee8df"),(R,B,13.30,11.32,"989da0")]:
        a,b,c,d = (west(y),y,z),(east(y),y,z),(east(t),t,u),(west(t),t,u)
        m.quad(a,b,c,d,color)
        m.quad((a[0],y,0),a,d,(d[0],t,0),brick("94614d"))
        m.quad((b[0],y,0),(c[0],t,0),c,b,sand)
        # Fired-clay coping along the blind gable.
        m.beam(b,c,.087,"894e39",5)
        if m.detail:
            for i in range(1,12):
                x = L+i*.724
                m.beam((x,y,z),(x,t,u),.017,"c8c1b6" if y==F else "808587",4)

    a, b = east(F)+.032, east(B)+.032
    m.quad((a,F,0),(b,B,0),(b,B,2.55),(a,F,2.55),"ded6c9")

    def roof(y):
        return 13.3 - (R-y)*1.78/(R-F) if y<R else 13.3-(y-R)*1.98/(B-R)

    for y in (-4.8,2.85):
        z = roof(y)
        box(4.31,y,z-.32,.57,.73,1.46,"c0ae98")
        box(4.31,y,z+1.14,.67,.84,.105,iron)
        m.column(4.31,y,z+1.245,.128,.18,iron,8 if m.detail else 5)
    for y in (.18,2.83):
        box(.12,y,roof(y)-.37,1.19,1.52,.68,iron,top=glass("8aa0ab"))
        if m.detail:
            for x in (-.43,.12,.67):
                box(x,y,roof(y)+.31,.062,1.52,.06,iron)
    # Exhaust stack returns up the exposed rear corner.
    m.column(4.4,6.79,0,.215,11.96,metal("919798"),10)
    m.column(4.4,6.79,11.96,.34,.41,metal("b7bab5"),10)
    box(-2.27,9.4,9.5,1.42,1.25,.64,metal("a19f95"))
    m.column(-2.27,9.4,10.14,.48,.085,iron,10)
    if m.detail:
        for z in range(2,12,2):
            m.column(4.4,6.79,z,.244,.08,iron,10)
        for x in (-3.94,-.31):
            box(x,8.95,9.5,.18,4.51,.21,"aa8976")
        box(-2.12,11.12,9.5,3.44,.2,.21,"aa8976")

    for y,xs,levels in [(B,(.61,2.16,3.71),(1.1,4.75,8.32)),
                        (11.235,(-3.1,-1.17),(1.1,4.75))]:
        for x in xs:
            for z in levels:
                box(x,y+.018,z,.99,.08,1.75,"c2ad96")
                panel(x,y+.07,z+.07,-.83,1.6,room_window("485662",x,y,z))
                if m.detail:
                    box(x,y+.067,z+.88,.86,.06,.05,cream)
                    box(x,y+.08,z-.09,1.08,.21,.12,stone)

    def trim(x,z,w,h,depth,color):
        box(x,F-depth/2+.009,z,w,depth+.018,h,color)

    for z,w,h,d,color in [(4.04,8.68,.39,.21,stone),(4.43,8.68,.095,.29,shadow),
                          (4.525,8.68,.105,.33,stone),(10.77,8.61,.09,.068,brick("954333")),
                          (11.22,8.68,.09,.13,shadow),(11.31,8.68,.235,.21,cream),
                          (11.545,8.68,.084,.28,cream)]:
        trim(.271,z,w,h,d,color)

    for i in range(6):
        x = .271+(i-2.5)*1.674
        trim(x,0,.282,3.84,.206,stone)
        trim(x,3.84,.324,.12,.234,stone)
        trim(x,3.96,.397,.08,.254,"dccab1")
        if m.detail:
            trim(x,0,.31,.66,.226,iron)
            trim(x,3.8,.309,.04,.221,shadow)

    for i in range(-2,3):
        x = .271+i*1.674
        for z,h in [(4.99,2.18),(8.18,1.98)]:
            trim(x,z,1.055,h,.058,cream)
            panel(x,F-.075,z+.073,.91,h-.146,room_window("516370",x,F,z))
            trim(x,z-.14,1.18,.14,.172,cream)
            trim(x,z+h,1.19,.204,.155,"e9d9c0")
            if m.detail:
                trim(x,z+h+.204,1.29,.061,.222,cream)
                trim(x,z+h-.043,1.06,.043,.096,shadow)
                trim(x,z+h*.5,.94,.048,.1,cream)
                trim(x,z+.075,.032,h-.15,.087,cream)

        trim(x,0,1.392,4.04,.096,wood)
        if i%2:
            panel(x,F-.126,1.24,1.16,2.62,room_window("463e38",x,F,1.24))
            trim(x,1.045,1.391,.195,.182,stone)
            if m.detail:
                for dx in (-.49,-.165,.165,.49):
                    trim(x+dx,.21,.24,.66,.124,"423a37")
                for dx in (-.597,.597):
                    trim(x+dx,1.24,.034,2.62,.145,"9c744e")
        else:
            trim(x,.72,1.095,2.56,.142,"443e3b")
            start = 2.72 if i==0 else 1.04
            panel(x,F-.158,start,.87,3.11-start,glass("423d39"))
            if m.detail:
                for dx in (-.25,.25):
                    trim(x+dx,3.375,.434,.49,.126,"403939")
                    if not i:
                        for z in (1.03,1.89):
                            trim(x+dx,z,.385,.714,.17,wood)
                for dx in (-.145,.145):
                    trim(x+dx,start,.04,3.11-start,.188,wood)
                if i:
                    for k in range(1,5):
                        trim(x,1.04+.414*k,.87,.045,.19,wood)
                trim(x+.39,1.54,.045,.25,.21,"b29465")
            for k in range(4):
                box(x,F-(.29 if k==0 else .435+k*.29),0,1.61,.58 if k==0 else .29,.72-.18*k,"575252")
            for sign in (-1,1):
                q = x+sign*.748
                for k in (range(5) if m.detail else (0,2,4)):
                    box(q,F-.23-.25*k,.63-.127*k,.046,.046,.885,iron)
                m.beam((q,F-.23,1.51),(q,F-1.23,1.002),.04,iron,6)
        if m.detail:
            m.beam((x,F,4.76),(x,F-.48,4.76),.032,iron,6)
            m.column(x,F-.475,4.57,.16,.19,iron,10,upper=.04)
            m.column(x,F-.475,4.53,.061,.04,warm("ffca85"),8)
