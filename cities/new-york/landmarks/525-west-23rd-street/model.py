"""West Chelsea loft. Local X follows the south frontage toward Tenth."""
from art import brick, metal, room_window, glass

# East party edge follows the supplied 521 mesh to millimetre precision.
PLAN = [(-3.9914,-14.8734),(2.2944,-14.8733),(3.98926,-14.8734),
        (3.98919,-6.6008),(3.98899,14.8744),(-3.988,14.8744)]
PLACE = dict(name="525 West 23rd Street", group="building",
             at=[-74.0049799,40.74835116], angle=-28.905292,
             frame=400, view=[0,-14,6.45,21.42,59,46], anchor=[0,0,12.02],
             replace=[[0,0,2,2]])

def build(m):
    iron = metal("343539")
    edge = metal("635950")
    stone = "e3d7c1"
    clay = brick("9d5948")
    y = -14.8734
    m.prism(PLAN,0,12.02,brick("865043"),cap="514f51")

    def front(x,z,w,h,tint,depth=.07,start=0):
        m.box(x,y-start-depth/2,z,w,depth,h,tint)

    # A graphite loading shutter and a separate lobby leaf in a broad pier.
    front(0,0,7.96,3.16,"716963")
    front(-1.44,.02,4.44,2.74,iron,.09,.07)
    front(-1.44,.08,4.11,2.51,metal("504c4b"),.04,.16)
    front(-1.44,2.66,4.67,.38,iron,.5,.07)
    front(2.83,.02,1.58,2.88,iron,.10,.07)
    for z,h in [(.28,1.79),(2.19,.56)]:
        front(2.83,z,1.27,h,glass("465861"),.04,.17)
    if m.detail:
        for i in range(15):
            front(-1.44,.16+.162*i,4.09,.032,iron,.03,.2)
        front(2.35,.91,.055,.54,metal("cea86e"),.08,.21)
        front(1.83,1.12,.18,.34,iron,.05,.07)
        for x in (-3.03,-1.44,.15):
            m.beam((x,y-.09,3.22),(x,y-.48,3.38),.04,iron)
            m.box(x,y-.48,3.32,.4,.18,.12,iron)

    # Five double sash units per ribbon. Recess the glass behind brick returns.
    for row,z in enumerate((3.65,6.55,9.45)):
        front(0,z-.65,7.97,.30,stone,.19)
        front(0,z-.35,7.97,.35,clay,.14)
        front(0,z,5.56,2.04,iron,.06)
        for x in (-3.38,3.38):
            front(x,z,1.20,2.04,clay,.17)
        if row < 2:
            front(0,z+2.04,7.97,.21,clay,.14)
        for i in range(-2,3):
            x=i*1.1
            pane=room_window(("546675","394a55","485969")[(i+row)%3],x,y,z)
            front(x,z+.07,1.01,1.89,pane,.03,.06)
            if m.detail:
                front(x,z+1.03,1.05,.06,edge,.05,.09)
                front(x+.52,z,.055,2.04,iron,.075,.06)
                if (row,i) in [(0,-1),(1,1),(2,-2)]:
                    front(x,z+1.63,.98,.32,"797671",.02,.09)
        front(0,z-.04,5.58,.075,"b3a493",.24)
        if m.detail:
            front(0,z-.67,7.97,.045,edge,.16)
            for j in range(12):
                front(-3.68+j*.67,z-.22,.28,.054,"bd8065",.02,.14)
    # Pale lintel beneath the brick parapet, and projecting loading bracket.
    front(0,11.49,7.97,.24,stone,.19)
    front(0,11.73,7.97,.55,clay,.15)
    if m.detail:
        front(-.7,6.13,.15,.16,iron,1.18,.14)
        m.beam((-.7,y-.18,5.18),(-.7,y-1.24,6.16),.052,iron)
        front(-.7,5.72,.24,.64,iron,.09,.18)
    if m.detail:
        for i in range(-8,9):
            front(.45*i,11.78,.19,.36,"af6b55",.04,.15)
    front(0,12.28,7.97,.12,stone,.21)
    # Roof edge, a low front rooflight and service cluster further back.
    m.box(0,-14.77,12.02,7.97,.21,.38,clay,top=stone)
    for x in (-3.89,3.89):
        m.box(x,.02,12.02,.18,29.34,.28,clay,top="bcafa0")
    m.box(0,14.76,12.02,7.96,.22,.28,clay,top=stone)
    m.box(0,-11.1,12.02,3.28,1.76,.26,edge)
    m.box(0,-11.1,12.28,3.06,1.53,.12,glass("93adb4"))
    for i in range(-2,3):
        m.box(i*.75,-11.1,12.4,.055,1.56,.05,iron)
    m.box(2.17,10.82,12.02,2.86,4.73,1.91,brick("734839"))
    m.box(2.17,10.82,13.93,3,4.85,.15,edge,top="999393")
    for j in range(3):
        x=-1.22
        t=-4.1+j*2.48
        m.box(x,t,12.02,1.38,1.62,.68,"948f84",top="c2bcb1")
        m.column(x,t,12.7,.49,.07,iron,12)
        if m.detail:
            m.column(x,t,12.77,.12,.04,edge,8)
            for k in range(-3,4):
                m.box(x+.11*k,t,12.81,.028,.69,.02,edge)
    if m.detail:
        m.box(-2.24,2,12.02,.34,13.8,.23,edge)
        for t in (6,8,10):
            m.column(-2.94,t,12.02,.17,.73,edge)
            m.column(-2.94,t,12.75,.25,.09,iron)
