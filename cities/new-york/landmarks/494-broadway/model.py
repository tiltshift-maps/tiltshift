"""494 Broadway. Local +Y runs back from the shop into the block."""
from art import brick, glass, metal, room_window

PLACE = dict(name="494 Broadway", group="building", at=[-73.99938961, 40.72191609],
             angle=-123.08859, frame=365, view=[0, -13.55, 8.3, 21.21, 45, 116],
             replace=[[0, 0, 3, 4]],
             buildingCut=[[(-3.757,-13.89),(-2.98,-13.89),(-2.98,14.46),(-3.75,14.46)]])

F = -14.463
stone, trim, shade = "bda996", "ebdcc5", "867567"
iron, bright = "e5e0cf", "fff6e5"
copper, lip = metal("40554d"), metal("708379")
sash = "ede6d6"


def build(m):
    # Preserve the little return beside 490's projecting front trim.
    plan = [(-3.759,F),(3.687,F),(3.687,-14.34),(3.745,-14.34),
            (3.745,10.591),(3.757,10.591),(3.758,14.463),
            (-3.752,14.463),(-3.755,1.369)]
    m.prism(plan,0,14.32,brick("976958"),cap="b9b6ab")
    m.quad((-3.759,F-.012,0),(3.687,F-.012,0),(3.687,F-.012,14.32),
           (-3.759,F-.012,14.32),stone)
    shop(m)
    for i,(sill,head) in enumerate(((4.55,7.28),(7.96,10.36),(11.12,13.17))):
        for x in (-2.36,0,2.36):
            loft(m,x,sill,head,i)
    escape(m)
    roof(m)
    # Small punched rear openings in the court wall.
    for z in (1,5,8.4,11.5):
        for x in (-2.27,0,2.27):
            m.box(x,14.49,z,1.32,.075,2.13,"614a40")
            m.box(x,14.54,z+.1,1.12,.05,1.93,room_window("455865",x,14.54,z))
            if m.detail:
                m.box(x,14.59,z,1.5,.2,.13,trim)
                m.box(x,14.58,z+1,1.16,.05,.065,shade)


def band(m,z,h,out,color):
    m.box(-.04,F-out/2,z,7.36,out,h,color)


def shop(m):
    band(m,0,4.12,.065,iron)
    for x in (-2.36,0,2.36):
        if x<2:
            for dx in (-.46,.46):
                m.box(x+dx,F-.085,.16,.895,.1,2.63,bright)
                m.box(x+dx,F-.15,.75,.66,.055,1.91,glass("354757"))
                if m.detail:
                    m.box(x+dx,F-.144,.28,.68,.04,.34,"ccc5b4")
                    m.box(x+dx*.24,F-.21,1,.043,.065,.61,metal("bfab86"))
            m.box(x,F-.10,2.94,1.8,.12,.63,glass("52616a"))
        else:
            m.box(x,F-.1,.41,2.02,.12,3.24,glass("415769"))
            if m.detail:
                m.box(x,F-.19,.32,2.13,.25,.1,bright)
                for j in range(11):
                    m.box(x-.91+.182*j,F-.09,.07,.105,.09,.19,shade)
    for x in (-3.5,-1.18,1.18,3.46):
        m.box(x,F-.18,0,.44,.46,.21,iron)
        m.column(x,F-.18,.21,.19,3.21,iron,12 if m.detail else 6,upper=.15)
        m.column(x,F-.18,3.42,.155,.3,bright,8,upper=.285)
        m.box(x,F-.2,3.72,.47,.5,.1,bright)
        if m.detail:
            for z,r in ((.21,.23),(.30,.209),(3.34,.18),(3.45,.193)):
                m.column(x,F-.18,z,r,.078,bright,12)
            for dx in (-.15,0,.15):
                m.column(x+dx,F-.37,3.48,.036,.21,iron,6,upper=.072)
    band(m,3.81,.37,.29,iron)
    band(m,4.18,.08,.34,trim)
    band(m,4.33,.145,.49,bright)
    if m.detail:
        for j in range(24):
            m.box(-3.48+j*.3,F-.32,4.26,.113,.25,.07,iron)


def loft(m,x,z,h,row):
    # Shallow segmental heads with two concentric archivolts and a key.
    paint=room_window(("435560","536669","52636d")[row],x,-14.5,z)
    def pane(a,b,c,d,y,color):
        m.quad(*[(x+u,F-y,v) for u,v in (a,b,c,d)],color)
    def rect(w,b,t,y,col):
        pane((-w,b),(w,b),(w,t),(-w,t),y,col)
    rect(.96,z,h,.038,shade)
    rect(.866,z,h,.066,sash)
    rect(.796,z+.055,h,.083,paint)
    n=8 if m.detail else 4
    for j in range(n):
        a,b=2*j/n-1,2*(j+1)/n-1
        def strip(w,low,high,y,col):
            pane((a*w,low(a)),(b*w,low(b)),(b*w,high(b)),(a*w,high(a)),y,col)
        def arch(t):return h+.165*(1-t*t)
        strip(.80,lambda t:h-.01,arch,.083,paint)
        strip(.87,arch,lambda t:arch(t)+.075,.10,sash)
        strip(.99,lambda t:arch(t)+.075,lambda t:arch(t)+.205,.124,trim)
        if m.detail:
            strip(1,lambda t:arch(t)+.205,lambda t:arch(t)+.246,.14,shade)
    m.box(x,F-.125,h+.16,.23,.21,.30,trim)
    m.box(x,F-.111,(h+z)*.5,1.64,.055,.067,sash)
    m.box(x,F-.115,z,.043,.058,h-z+.16,sash)
    m.box(x,F-.15,z-.115,1.99,.38,.115,trim)
    if m.detail:
        for side in (-1,1):
            m.box(x+.91*side,F-.076,z,.089,.13,h-z,trim)
        for j in range(9 if row==2 else 2):
            m.box(x+(-.79+j*.1975 if row==2 else -.76+j*1.52),
                  F-.117,z-.242,.10 if row==2 else .22,.215,.127,shade)


def escape(m):
    # Two straight flights climbing toward the shop window side.
    def rod(x,y,z,X,Y,Z,r=.024):
        m.beam((x,F-y,z),(X,F-Y,Z),r,iron,4)
    for z in (4.49,7.9,11.06):
        m.box(-1.19,F-.665,z-.105,4.48,1.27,.105,iron)
        for x in (-3.4,.99):
            m.box(x,F-.68,z+.88,.046,1.24,.05,bright)
            m.box(x,F-1.28,z,.058,.058,.91,iron)
            rod(x,1.2,z-.10,x,.1,z-.77,.043)
        m.box(-1.205,F-1.28,z+.88,4.44,.058,.052,bright)
        count=28 if m.detail else 9
        for j in range(1,count):
            m.box(-3.4+4.39*j/count,F-1.28,z,.032,.034,.886,iron)
        if m.detail:
            for x in (-3.4,.99):
                for j in range(5):
                    m.box(x,F-.25-.20*j,z,.03,.03,.90,iron)
            m.box(-1.2,F-1.312,z+.12,4.4,.038,.044,bright)
    for z,d in ((4.49,3.41),(7.9,3.16)):
        for y in (.39,1.12):
            rod(-3.33,y,z,.89,y,z+d,.084)
            rod(-3.33,y,z+.84,.89,y,z+d+.84,.033)
        for j in range(16):
            x=-3.33+4.22*j/16
            h=z+d*j/16
            m.box(x,F-.755,h,.274,.77,.058,iron)
            if m.detail:
                m.box(x,F-1.12,h,.03,.03,.84,bright)
    for x in (.35,.92):
        m.box(x,F-1.36,3.15,.047,.054,1.37,iron)
    for j in range(5):
        m.box(.635,F-1.36,3.18+j*.27,.58,.05,.04,iron)


def roof(m):
    band(m,13.65,.14,.23,copper)
    band(m,13.79,.58,.17,copper)
    band(m,14.31,.16,.64,lip)
    band(m,14.47,.12,.72,copper)
    for j in range(12):
        x=-3.34+.60*j
        m.box(x,F-.315,13.81,.195,.43,.48,copper)
        if m.detail:
            m.box(x,F-.423,14.10,.255,.39,.195,lip)
            m.box(x,F-.51,13.86,.12,.095,.185,lip)
    for x in (-3.65,3.64):
        m.box(x,0,14.32,.185,28.92,.32,"97877d")
    m.box(0,14.35,14.32,7.1,.21,.31,trim)
    m.box(0,F+.11,14.32,7.35,.23,.26,copper)
    # Roof membrane, small fittings and clustered fan housings near the court.
    for x,y in ((-2.33,11.91),(-.34,12.34),(1.95,12.16),(2.15,10.23)):
        m.box(x,y,14.32,1.63,1.59,.23,metal("585a57"))
        m.box(x,y,14.55,1.44,1.42,.83,metal("aaa9a0"))
        m.column(x,y,15.38,.51,.06,metal("454948"),12 if m.detail else 6)
        if m.detail:
            m.column(x,y,15.44,.14,.05,lip,8)
            for i in range(5):
                m.box(x,y-.46+.23*i,15.457,.96,.033,.027,iron)
    for y in (-6.8,1.6,8):
        m.column(-2.65,y,14.32,.107,.53,shade,6)
        m.column(-2.65,y,14.85,.17,.07,lip,6)
