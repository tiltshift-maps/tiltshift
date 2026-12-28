"""Dansar. The street faces local north, so the garage is at positive X."""
from art import ashlar, brick, glass, metal, room_window, warm, leaf

PLACE = dict(name="Dansar — 34 East 22nd Street", at=[-73.98792015, 40.73972386],
             angle=-29.43, group="building", replace=[[0, 0, 3, 4]],
             view=[.55, 8, 9, 20.57, 54, -156], detail=52)

# Shared vertices from the two roof faces in the detailed city tile.
BACK = [(-3.63,-7.13), (-3.65,-15.11), (-1.13,-15.12), (4.75,-15.11),
        (4.71,-13.26), (4.77,-7.13)]
FRONT = [(-3.63,-7.13), (4.77,-7.13), (4.73,13.66), (-3.63,13.61), (-3.59,13.41)]
stone = ashlar("ad887a")
trim = "c39c87"
shade = "795548"
iron = metal("39363a")
silver = metal("a4aaa6")
wood = "99755d"


def build(m):
    b = m.box
    def panel(x,y,z,w,h,color,side=1):
        a = w * side / 2
        m.quad((x+a,y,z),(x-a,y,z),(x-a,y,z+h),(x+a,y,z+h),color)

    # The garage extends through the low back wing. Leave a deep open portal.
    m.prism(BACK,0,4,brick("896356"),cap="767273")
    m.prism([*FRONT[:2],(4.74,10),(-3.60,10)],0,3.2,"504745",cap=False)
    m.prism(FRONT,3.2,4.26,stone,cap="89807b")
    m.quad((.78,10,.46),(4.32,10,.46),(4.32,13.63,.21),(.78,13.63,.21),"3d3b40")
    for x in [.68,4.46]:
        m.column(x,13.79,0,.145,.65,iron,8)
    panel(2.53,10.04,.11,3.57,3.06,"282631")
    for l,r in [(-3.59,-2.55),(-1.44,-.67),(.45,.78),(4.32,4.73)]:
        x = (l+r)/2
        b(x,11.79,0,r-l,3.58,3.21,stone)
        if m.detail:
            for j in range(7):
                b(x,13.60,j*.455,r-l,.12,.425,"b48773")
    for x in [-2,-.11]:
        b(x,11.68,0,1.13,3.36,3.2,iron)
        panel(x,13.38,.23,.91,2.79,glass("53616a" if x < -1 else "343336"))
        if m.detail:
            b(x,13.42,.19,.05,.055,2.87,iron)
            for j in range(3):
                z = .22+j*.93
                for sign in (-1,1):
                    m.beam((x-.46*sign,13.43,z),(x+.46*sign,13.43,z+.93),.033,iron,4)
                b(x,13.44,z+.45,.94,.05,.045,iron)
    for x in [-2.96,-1.06]:
        b(x,13.75,2.36,.23,.19,.46,iron)
        b(x,13.86,2.41,.16,.09,.36,warm("ffe1aa"))
    b(-1.44,14.25,3.24,4.12,1.34,.09,silver)
    for j in range(5):
        b(-3.42+j*.99,14.29,3.13,.1,1.44,.16,iron)
    for z,d,h,c in [(3.66,.09,.05,shade),(4.13,.23,.15,trim),(4.50,.08,.06,silver)]:
        b(.55,13.67,z,8.34,d,h,c)
    for j in range(9):
        b(-3.45+j,13.67,4.26,.045,.05,.25,silver)
        if j<8:
            b(-2.95+j,13.04,4.26,.97,.5,.28,wood)
            b(-2.95+j,13.04,4.54,.92,.55,.31+.12*(j%3),leaf("557347"))

    # Recessed townhouse and its progressively shorter upper sashes.
    m.prism([*FRONT[:2],(4.735,11.95),(-3.60,11.95)],4.26,17,
            brick("946c57"),cap="736c69")
    panel(.56,11.97,4.26,8.32,12.74,stone)
    for level,(z,h) in enumerate([(4.54,2.49),(8.14,2.37),(11.75,1.99),(14.82,1.31)]):
        for side,y in [(1,12),(-1,-7.16)]:
            for j,x in enumerate([-2.12,.56,3.24]):
                pane = room_window(("516575","637681","445b67")[(j+level)%3],x,11.3 if side>0 else -6.2,z)
                panel(x,y,z,1.46,h,iron,side)
                panel(x,y+.035*side,z+.095,1.25,h-.19,pane,side)
                b(x,y+.07*side,z+h*.5,1.31,.07,.074,iron)
                b(x,y+.07*side,z-.11,1.82,.31,.12,trim)
                if side<0:
                    continue
                b(x,y+.04,z+h,1.75,.17,.16,trim)
                for sign in [-1,1]:
                    b(x+sign*.796,y+.04,z,.13,.16,h,"b9917c")
                    if m.detail:
                        b(x+sign*.72,y+.13,z,.048,.046,h,shade)
                        b(x+sign*.712,y+.06,z-.245,.24,.21,.135,shade)
                        b(x+sign*.712,y+.11,z-.2,.27,.21,.06,trim)
                if m.detail:
                    b(x,y+.145,z+h,1.52,.05,.044,shade)
                    b(x,y+.14,z-.05,1.86,.24,.065,"d1ad97")
    # Projecting dark entablature, paired intermediate consoles.
    for z,d,h,c in [(16.62,.26,.12,iron),(16.74,.19,.63,"493d38"),
                    (17.37,.86,.22,iron),(17.59,1,.1,silver),(17.69,1.08,.16,iron)]:
        b(.56,11.91+d*.5,z,8.32,d,h,c)
    for x in [-3.4,-1.02,-.60,1.7,2.12,4.51]:
        b(x,12.23,16.67,.22,.45,.75,iron)
        b(x,12.39,17.12,.31,.62,.22,"63534c")
        if m.detail:
            b(x,12.29,16.59,.26,.36,.15,iron)
            b(x,12.47,17.28,.34,.55,.08,iron)
    if m.detail:
        for j in range(32):
            b(-3.33+j*.25,12.16,16.86,.12,.13,.165,"786257")

    # Deck at rear, roof access on east side, low skylight curbs in front.
    for x in [-3.48,4.61]:
        b(x,2.4,17,.21,19,.49,"8a6857")
        b(x,-11.1,4,.19,7.92,.35,"887164")
    b(.56,-15,4,8.25,.19,.35,"887164")
    b(.56,-2.92,17,7.96,8.17,.12,"a28871")
    b(.56,-7,17,8.14,.13,1.14,wood)
    b(3.11,3.35,17,2.52,3.78,2.36,"76665c")
    b(3.11,3.35,19.36,2.7,3.97,.16,"aba59b")
    panel(2.84,1.42,17.13,1,2,iron,-1)
    for x in [-1.68,2.69]:
        for y in [7.13,9.77]:
            b(x,y,17,1.42,1.82,.28,silver)
            b(x,y,17.28,1.23,1.6,.08,glass("495963"))
    for x in [-2.8,3.87]:
        for y in [-5.84,-3.39,-.92]:
            b(x,y,17.12,.72,2.23,.54,iron)
            b(x,y,17.66,.78,2.14,.78,leaf("506849"))
    b(.55,-4,17.12,1.45,2.82,.78,wood)
    if m.detail:
        for x in [-.64,1.74]:
            for y in [-4.92,-4,-3.08]:
                b(x,y,17.12,.62,.64,.45,"644638")
                b(x,y,17.57,.62,.64,.09,"dbc89f")
                b(x+(.27 if x>0 else -.27),y,17.66,.09,.64,.47,wood)
        for j in range(26):
            b(-3.27+j*.305,-7.09,17,.21,.08,1.18,"b19278")
        for x in [-2.22,-.82]:
            b(x,3.8,17,1.13,1.39,.79,"bbb5a9")
            m.column(x,3.8,17.79,.42,.08,iron,10)
