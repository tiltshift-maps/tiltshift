"""John Ward House. Plan axes follow 23rd Street and the party walls."""
from math import sin, cos, pi
from art import ashlar, brick, glass, metal, room_window, warm

PLACE = dict(name="John Ward House · 328 West 23rd Street", group="building",
             at=[-73.9996906, 40.74556399], angle=-28.31,
             view=[0, 5.6, 8.45, 20.64, 44, -161], frame=320,
             replace=[[0, 0, 1.6, 1.6]])

W, E, F, R = -3.9655, 3.891, 8.706, -8.2
stone, trim, shade = "f4ecdf", "fff6e8", "c8b9a6"
iron, dark = metal("292830"), "36343b"
brickwork = brick("a26450")


def build(m):
    def box(x,y,z,w,d,h,c):
        assert min(w,d,h) > 0
        m.box(x,y,z,w,d,h,c)

    def panel(x,y,z,w,h,c,side=1):
        assert min(w,h) > 0
        a,b = x+side*w/2, x-side*w/2
        m.quad((a,y,z),(b,y,z),(b,y,z+h),(a,y,z+h),c)

    # Return the stone around a full double-height entry recess.
    bay = [(W,R),(-1.036,R),(-.172,-9.241),(2.348,-9.24),(E,R)]
    back = [(W,R),(E,R)]
    front = [(E,F),(-1.86,F),(-1.86,7.82),(-3.51,7.82),(-3.51,F),(W,F)]
    m.prism(bay+front,0,.28,brickwork,cap="a89888")
    m.prism(back+front,.28,6.45,brickwork,cap=False)
    m.prism(back+[(E,F),(W,F)],6.45,16.67,brickwork,cap="d0bcaa",bottom=True)
    for x1,x2,z,h in [(W,-3.51,0,6.45),(-1.86,E,0,6.45),(W,E,6.45,10.22)]:
        panel((x1+x2)/2,F+.021,z,x2-x1,h,ashlar(stone))
    box(-2.685,7.84,.25,1.65,.09,6.2,"d7c8b4")
    for x in (-3.51,-1.86):
        box(x,8.31,.24,.09,.96,6.2,trim)
    box(-2.685,8.31,0,1.62,1.08,.31,"b9ad9e")
    box(-2.685,7.92,.31,1.39,.12,2.44,"162442")
    box(-2.685,7.99,.32,1.22,.08,2.33,"19468b")
    if m.detail:
        for z,h in [(.48,.62),(1.32,1.15)]:
            box(-2.685,8.04,z,.96,.045,h,"235598")
        box(-2.68,8.08,1.4,.36,.055,.075,"d0a269")
    for y,r,c in [(7.91,.71,iron),(7.94,.63,glass("40505a"))]:
        for i in range(24):
            def edge(j):
                return (-2.685+r*cos(j*pi/12),y,4.38+r*sin(j*pi/12))
            m.tri((-2.685,y,4.38),edge(i+1),edge(i),c)
    box(-2.685,8.43,4.29,.04,.04,2.18,iron)
    m.column(-2.685,8.43,3.82,.17,.5,warm("ecd3a0"),8)
    for z in (3.78,4.3):
        m.column(-2.685,8.43,z,.21,.07,iron,8)
    if m.detail:
        for i in range(4):
            box(-2.685+.16*cos(i*pi/2),8.43+.16*sin(i*pi/2),3.84,.028,.028,.46,iron)

    def hood(x,z,w):
        box(x,F+.095,z,w,.26,.16,shade)
        box(x,F+.14,z+.16,w+.13,.35,.12,trim)
        if m.detail:
            box(x,F+.14,z+.07,w+.05,.29,.05,"eadbc5")

    def sash(x,z,w,h,street=True):
        s,y = (1,F) if street else (-1,R)
        assert w>.2 and h>.24
        c = room_window("354957",x,y,z)
        box(x,y+s*.048,z,w,.13,h,iron)
        panel(x,y+s*.137,z+.074,w-.14,h-.148,c,s)
        if m.detail:
            for j in (1,2):
                panel(x+w*(j/3-.5),y+s*.158,z+.07,.029,h-.14,dark,s)
            for j in (1,2,3):
                panel(x,y+s*.169,z+h*j/4-.02,w-.13,.069 if j==2 else .033,dark,s)
        if street and z>2:
            if m.detail:
                for t in [-1,1]:
                    box(x+t*(w/2+.088),F+.078,z,.168,.19,h,trim)
            box(x,F+.118,z-.13,w+.48,.29,.13,"dfd2be")
            hood(x,z+h,w+.52)

    hood(-2.685,6.45,2.29)
    for x in (-2.66,-.04,2.58):
        if x>-1:
            sash(x,.38,1.36,1.64)
            sash(x,2.62,1.28,3.83)
        for z,h in [(7.64,2.47),(11.28,2.18),(14.52,1.22)]:
            sash(x,z,1.25,h)
    box(1.02,F+.093,2.29,5.68,.28,.18,trim)
    # Paired consoles and inset centre tablet.
    for z,d,h,c in [(16.08,.23,.12,iron),(16.2,.35,.36,dark),(16.56,.58,.11,iron)]:
        box(-.037,F+d/2-.02,z,7.85,d,h,c)
    for x in [-3.78,-1.64,-1.09,1.01,1.56,3.7]:
        box(x,F+.2,15.98,.18,.46,.56,iron)
        if m.detail:
            box(x,F+.23,16.32,.26,.53,.16,"48424a")
            box(x,F+.18,15.91,.14,.39,.11,dark)
    if m.detail:
        for i in range(5):
            x = -.04+(i-2)*.31
            for sign in [-1,1]:
                m.beam((x-.14,F+.36,16.37),(x,F+.36,16.37+sign*.105),.027,"70605a")
                m.beam((x,F+.36,16.37+sign*.105),(x+.14,F+.36,16.37),.027,"70605a")

    def rail(x,y,z,w,h):
        box(x,y,z+h,w+.06,.068,.065,iron)
        count = round(w/(.155 if m.detail else .76))
        for i in range(count+1):
            t = .05 if i in (0,count) else .032
            box(x-w/2+i*w/count,y,z,t,t,h,iron)
        if m.detail:
            box(x,y,z+h-.16,w,.04,.036,iron)
    rail(0,10.02,0,7.53,1.12)
    box(1.01,9.55,0,5.22,.61,.19,"ac9883")
    box(1.01,9.55,.19,5.14,.54,.42,"466044")
    for x in (-3.765,3.765):
        box(x,9.38,1.12,.055,1.3,.065,iron)
        box(x,9.35,0,.05,.05,1.13,iron)

    for z,h,xs,w in [(.34,2.38,[-2.18,0,2.18],1.73),
                     (3.29,3.29,[-2.18,-.49,.87,2.23],1.26),
                     (7.78,2.54,[-2.26,0,2.26],1.23),
                     (11.71,1.94,[-2.05,2.05],1.18),
                     (14.49,1.75,[-2,0,2],1.22)]:
        for x in xs:
            sash(x,z,w,h,False)
            if m.detail:
                box(x,R-.09,z+h,w+.23,.22,.14,"845442")
    for z in (3.12,7.61,14.32):
        box(0,-8.86,z,6.78,1.4,.17,"584437")
        rail(0,-9.51,z+.17,6.64,.96)
        for x in [-3.32,3.32]:
            box(x,-8.86,z+1.13,.06,1.32,.065,iron)
            for j in range(1,7 if m.detail else 2):
                box(x,-9.51+j*(.2 if m.detail else .67),z+.17,.04,.04,.96,iron)
            if m.detail:
                m.beam((x,R,z-.68),(x,-9.41,z),.049,iron)

    # Terrace, narrow street clerestory and west-side glazed stair lantern.
    for x in [-3.83,3.75]:
        box(x,.25,16.67,.22,16.87,1.02,"e0d2bc")
    box(0,8.41,16.67,7.38,.45,.86,stone)
    box(0,8.64,16.69,6.48,.06,.79,glass("597184"))
    for i in range(11):
        box(-3.2+.64*i,8.68,16.68,.056,.065,.85,iron)
    box(0,8.4,17.53,7.41,.56,.12,iron)
    rail(0,7.95,16.67,6.99,1.64)
    box(0,-8.06,16.67,7.38,.2,.37,stone)
    rail(0,-8.06,17.04,7.28,.7)
    box(-2.28,3.26,16.67,2.6,6.49,1.03,stone)
    box(-2.28,3.26,17.7,2.6,6.49,1.07,glass("3f5968"))
    panel(-2.28,-.011,16.71,2.36,2.02,glass("40525d"),-1)
    for x in (-3.58,-.98):
        m.quad((x,0,18.77),(x,6.52,18.77),(-2.28,6.52,19.93),(-2.28,0,19.93),glass("507083"))
        box(x,3.26,18.71,.09,6.53,.09,iron)
    for y in [0,6.52]:
        m.tri((-3.58,y,18.77),(-.98,y,18.77),(-2.28,y,19.93),glass("4e6576"))
    for i in range(7):
        if not m.detail and i%3: continue
        y = i*6.52/6
        for x in (-3.58,-.98):
            box(x,y,17.69,.072,.08,1.1,iron)
            m.beam((x,y,18.77),(-2.28,y,19.93),.052,iron,4)
    box(-2.28,3.26,19.91,.1,6.56,.08,iron)
    box(3.24,1.05,16.67,.88,1.97,2.04,"cfbaa1")
    box(3.24,1.05,18.71,.96,2.05,.12,dark)
    for y in [4.1,5.46]:
        box(1.02,y,16.67,1.12,1.17,1.18,"b6b5aa")
        m.column(1.02,y,17.85,.43,.08,iron,10)
        if m.detail:
            for j in range(7):
                panel(1.02,y-.6,16.9+.1*j,.86,.045,dark,-1)
    for x in [-3.28,3.21]:
        box(x,-4.4,16.67,.66,4.6,.51,"a17b59")
        box(x,-4.4,17.18,.6,4.51,.49,"526742")
    for y in (-2,-6.41):
        box(0,y,16.67,3.41,.92,.45,"ae7056")
        box(0,y,17.12,3.41,.84,.13,"dd9a72")
    box(0,-4.25,16.67,1.56,1.44,.37,"eee3d3")
