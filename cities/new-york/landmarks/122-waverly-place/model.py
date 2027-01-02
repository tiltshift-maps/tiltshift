"""Waverly Place, looking southwest. Local +Y faces the street."""
from art import brick, glass, metal, room_window

PLACE = dict(name="122 Waverly Place", group="building",
             at=[-73.99963737, 40.73253576], angle=-32.843,
             replace=[[0, 0, 1.5, 1.5]], view=[.25, 6.9, 9.2, 20.75, 48, -129],
             frame=330)

IRON = metal("292e35")
ZINC = metal("646e74")
STONE = "876354"
RUSSET = brick("b86343")
F = 8.345
R = -8.345
T = -5.923


def build(m):
    box = m.box
    # Respect the two registered west wall segments, including the back jog.
    m.prism([(-2.62,T),(3.22,T),(3.22,F),(-2.64,F),(-2.64,1)],
            0,18.33,RUSSET,cap="ae9077")
    m.prism([(-2.59,R),(3.22,R),(3.22,T),(-2.62,T),(-2.60,-7.05)],
            0,12,brick("915543"),cap="978476")
    for a,b,x,h in [(R,-5.95,3.81,10.15),(-5.95,-.16,3.79,12.75),
                    (-.16,7.65,3.79,16.35)]:
        box((3.22+x)/2,(a+b)/2,0,x-3.22,b-a,h,brick("8b5143"),top="736966")

    def face(x,y,z,w,h,paint,sign=1):
        assert min(w,h)>0
        a,b=x+sign*w/2,x-sign*w/2
        m.quad((a,y,z),(b,y,z),(b,y,z+h),(a,y,z+h),paint)

    def sash(x,y,z,w,h,n,sign=1,door=False):
        # One light per casement group, with fine muntins on the outer skin.
        assert w/n>.36 and h>1
        def plane(d): return y+sign*d
        face(x,plane(.024),z,w,h,IRON,sign)
        pitch=w/n
        for j in range(n):
            u=x+(j-(n-1)/2)*pitch
            pane=room_window("7695a0" if j%2 else "668698",u,y,z)
            face(u,plane(.048),z+.08,pitch-.10,h-.16,pane,sign)
            if m.detail:
                for i in range(1,4):
                    a=u+pitch*(i/4-.5)
                    m.wire((a,plane(.075),z+.05),(a,plane(.075),z+h-.05),
                           .024 if i==2 else .012,IRON)
                for i in range(1,6):
                    v=z+.08+(h-.16)*i/6
                    m.wire((u-pitch/2,plane(.075),v),(u+pitch/2,plane(.075),v),.014,IRON)
        if not door:
            box(x,plane(.055),z+h*.75,w,.14,.082,IRON)
            box(x,plane(.075),z-.09,w+.115,.19,.105,"784b39")
        if m.detail:
            for a in [x-w/2+.024,x+w/2-.024]:
                box(a,plane(.043),z,.062,.13,h,IRON)
            box(x,plane(.056),z+h-.04,w+.025,.14,.06,IRON)

    # Scored stone base with a columned surround and low approach.
    box(.29,F+.045,0,5.85,.11,4.24,STONE)
    if m.detail:
        for i in range(1,10):
            face(.28,F+.113,.18+.404*i,5.81,.026,"533f39")
    for x in (-1.62,.30):
        sash(x,F+.105,1.59,1.02,1.88,1)
        face(x,F+.135,.08,1.03,.56,glass("34434a"))
        if m.detail:
            for i in range(-3,4):
                box(x+.135*i,F+.15,.07,.027,.08,.59,IRON)
    box(2.04,F+.12,.89,1.58,.12,2.68,"483831")
    sash(2.22,F+.18,1.02,.91,2.3,1,door=True)
    sash(1.55,F+.18,1.02,.38,2.3,1,door=True)
    for x in (1.13,2.97):
        box(x,F+.28,.89,.31,.51,2.8,STONE)
        box(x,F+.29,3.46,.40,.57,.15,"aa8770")
        box(x,F+.32,3.61,.44,.61,.10,"765344")
        box(x,F+1.18,0,.32,2.32,.68,STONE)
        box(x,F+.85,.68,.31,1.66,.55,STONE)
    for i in range(5):
        d=2.31-i*.29
        box(2.05,F+d/2,i*.18,1.53,d,.18,"9a7967")
    box(2.05,F+.31,3.71,2.25,.63,.42,STONE)
    for z,d,h,c in [(4.08,.67,.13,"61473c"),(4.21,.73,.105,"a3816c"),
                    (18.02,.19,.21,ZINC),(18.23,.37,.145,"444951"),
                    (18.375,.45,.115,"8c9192")]:
        box(.29,F+d/2-.03,z,5.86,d,h,c)
    for z,h in [(4.91,2.46),(8.99,2.24),(12.55,2.06),(15.93,1.89)]:
        sash(2.17,F,z,1.02,h,1)
        sash(-.84,F,z,3.02,h,3)
    if m.detail:
        box(3.152,F+.074,4.3,.076,.12,13.73,ZINC)
        for x in (-.84,2.17):
            for z,h in [(4.91,2.46),(8.99,2.24),(12.55,2.06),(15.93,1.89)]:
                box(x,F+.021,z+h+.03,3.11 if x<0 else 1.12,.065,.135,"ac583d")

    def rail(a,b,y,z,h,sections,back=None):
        step=(b-a)/sections
        box((a+b)/2,y,z+h,b-a+.06,.072,.06,IRON)
        for j in range(sections+1):
            x=a+j*step
            box(x,y,z,.059,.06,h,IRON)
            if m.detail and j<sections:
                for k in range(1,6):
                    u=x+step*k/6
                    m.wire((u,y,z),(u,y,z+h),.015,IRON)
                if j%2==0:
                    for k in (-1,1):
                        m.wire((x+step/2+k*.11,y,z),(x+step/2-k*.11,y,z+h),.018,IRON)
        if back is not None:
            for x in (a,b):
                box(x,(back+y)/2,z+h,.056,abs(back-y),.06,IRON)
                box(x,back,z,.06,.06,h,IRON)

    box(-.82,F+2.25,0,3.65,.19,.12,"494341")
    rail(-2.55,.91,F+2.25,.105,.98,4,F+.09)
    rail(-2.47,3.05,F+.63,4.31,.57,7,F+.10)
    box(-.84,F+.44,15.78,3.52,.95,.12,IRON)
    rail(-2.54,.86,F+.88,15.89,.75,5,F+.05)
    for x in (-2.36,-1.35,-.33,.68):
        m.beam((x,F-.02,15.23),(x,F+.79,15.83),.046,IRON,4)

    # Garden glazing, library terrace and canopy.
    for y,z,h in [(R,.55,3.12),(R,4.73,2.68),(R,8.65,2.48),
                  (T,12.12,2.57),(T,15.74,1.86)]:
        sash(.29,y,z,4.89,h,4,-1)
    box(.29,-7.97,12,5.48,.55,.09,glass("667e84"))
    rail(-2.46,3.04,R+.1,12,.94,6,T+.01)
    box(.29,T-.61,14.83,5.34,1.32,.12,"aaa18d")
    if m.detail:
        for x in (-2.23,2.81):
            m.beam((x,T,14.34),(x,T-1.18,14.87),.043,ZINC,5)

    # Stepped decking around paired roof lights with a rear mechanical strip.
    for x in (-2.52,3.10):
        box(x,1.21,18.33,.21,14.26,.91,"847369")
        box(x,1.21,19.24,.235,14.26,.07,ZINC)
    for y in (8.2,-5.80):
        box(.29,y,18.33,5.62,.22,.79,"736764")
        box(.29,y,19.12,5.62,.25,.09,ZINC)
    box(.29,5.47,18.33,5.37,5.19,.16,"c5ac92")
    for x,w,h in [(-.61,3.12,1.27),(2.04,1.57,.23)]:
        box(x,.53,18.33,w,4.36,h-(.035 if m.detail else 0),IRON,top=glass("79969b"))
        if m.detail:
            for i in range(4):
                box(x,.53+(i-1.5)*1.42,18.33+h-.07,w+.025,.08,.067,ZINC)
            box(x,.53,18.33+h-.045,.072,4.38,.045,ZINC)
            if x<0:
                face(x,2.743,18.46,w-.23,.99,glass("49606a"))
                face(x,-1.677,18.46,w-.23,.99,glass("49606a"),-1)
    for x,y,w,d in [(.24,7.49,4.54,.55),(-1.81,6.28,.49,2.18),(2.26,6.28,.49,2.18)]:
        box(x,y,18.49,w,d,.39,"8b6650",top="e1d2bc")
    for x in (-1.63,-.39,.85,2.09):
        box(x,-4.69,18.33,1.09,1.16,.76,"797874",top="a6a6a1")
        if m.detail:
            m.column(x,-4.69,19.09,.37,.043,IRON,12)
            for i in range(-2,3):
                box(x,-4.69+i*.105,19.13,.61,.033,.023,ZINC)
    if m.detail:
        for i in range(12):
            box(.28,3.03+i*.32,18.48,5.27,.018,.019,"8f705d")
        for i in range(15):
            box(.29,-2.27-i*.13,18.32,5.25,.057,.09,"76655c")
