"""High Line 537. Coordinates along 27th Street, looking into the block."""
from art import brick, glass, metal, room_window

PLACE = dict(name="High Line 537", at=[-74.00407097, 40.75115911],
             angle=-29.03, group="building", replace=[[0, 0, 4, 4]],
             view=[0, -8, 8, 19.89, 30, 47], frame=320)

W, E, F = -19.36, 19.12, -11.13
CLAY = brick("bd7759")
EDGE = brick("d59270")
STEEL = metal("292831")
COPING = metal("484249")
DECK = "d2c2ac"


def build(m):
    def block(l, r, a, b, z, h, paint):
        assert l < r and a < b and h > 0
        m.box((l+r)/2, (a+b)/2, z, r-l, b-a, h, paint)

    # One-storey gallery tail, then the stepped apartment terraces.
    back = -.29
    m.prism([(W,F+.27),(E,F+.27),(E,11.54),(W,10.71)], 0, 6.1,
            CLAY, cap="928b82")
    block(W,E,F+.27,back,6.1,12.02,CLAY)
    for l,r,y,h in [(W,-10.72,6.47,15.5),(-10.72,10.57,6.59,12.2),
                    (10.57,18.97,6.65,15.4)]:
        block(l,r,back,y,6.1,h-6.19,CLAY)
        block(l,r,back,y,h-.09,.09,DECK)
        # Rear parapets with end returns on the two higher terraces.
        block(l,r,y-.18,y,h,.49,CLAY)
        if h > 13:
            for x in (l+.09,r-.09):
                m.box(x,(back+y-.18)/2,h,.18,y-.18-back,.49,CLAY)
        count = 7 if h < 13 else 3
        for row in range(2 if h < 13 else 3):
            for j in range(count):
                x = l+(j+.5)*(r-l)/count
                z = 6.52+row*3.04
                m.box(x,y+.03,z,1.96,.08,2.27,room_window("52616a",x,y,z))
                if m.detail:
                    m.box(x,y+.09,z,.09,.08,2.27,STEEL)
                    m.box(x,y+.07,z-.1,2.14,.16,.1,EDGE)

    # Set-back upper rear wall flanking the cores.
    for row, xs in enumerate(([-9.5, -4.25, 8.7], [-17,-14,-12,-9.6,-4.25,8.7,12,15,17.6])):
        for x in xs:
            z = 12.75+row*3.04
            m.box(x,back+.03,z,1.32,.08,2.16,room_window("52616a",x,back,z))

    # Inset black sash, offset split light and opaque ventilation panel.
    def sash(x,z,w,h,split):
        assert w > 1 and h > 1.2
        paint = room_window("495560",x,F,z)
        m.box(x,F+.225,z,w,.11,h,paint)
        if m.detail:
            for dx in (-w/2+.05,w/2-.05,split*.19):
                m.box(x+dx,F+.14,z,.095,.09,h,STEEL)
            for dz in (.05,.76,h-.05):
                m.box(x,F+.105,z+dz-.045,w,.09,.09,STEEL)
            m.box(x-split*.47,F+.155,z+.11,1.14,.05,.59,COPING)
            for dz in (.23,.36,.49,.62):
                m.box(x-split*.47,F+.12,z+dz,1.05,.045,.045,STEEL)

    pitch = (E-W)/12
    for i in range(13):
        x = W+i*pitch
        l,r = max(W,x-.49),min(E,x+.49)
        block(l,r,F,F+.27,5.66,12.46,CLAY)
        if m.detail and 0 < i < 12:
            for dx in (-.25,.25):
                m.box(x+dx,F-.02,6.32,.055,.07,11.15,EDGE)
        if i == 12:
            break
        x += pitch/2
        width = pitch-.98
        for j in range(4):
            z = 5.66+j*3.115
            block(x-width/2,x+width/2,F,F+.27,z,.56,CLAY)
            sash(x,z+.56,width,2.555,1 if i%2 else -1)
            if m.detail:
                m.box(x,F-.035,z+.42,width+.26,.15,.14,EDGE)
                m.box(x,F-.025,z+.01,width+.26,.09,.12,EDGE)

    # Double-height shopfronts, slender service doors and central canopy.
    last = W
    for start,end in ((0,2),(2,4),(4,5),(5,7),(7,8),(8,10),(10,12)):
        l,r = W+start*pitch+.47,W+end*pitch-.47
        block(last,l,F,F+.27,0,5.66,CLAY)
        last = r
        n = 2 if end-start == 1 else 4
        span = (r-l)/n
        assert span > .4
        for k in range(n):
            x = l+span*(k+.5)
            m.box(x,F+.22,.07,span,.12,5.59,room_window("35424b",x,F,.07))
            m.box(x-span/2+.055,F+.11,0,.11,.15,5.66,STEEL)
            if m.detail and k in (1,2):
                m.box(x+(.46 if k==1 else -.46),F+.12,.86,.055,.12,.82,"bbad98")
        for z in (0,3.12,4.23):
            block(l,r,F+.01,F+.17,z,.13,STEEL)
        if m.detail:
            block(l,r,F-.05,F+.07,5.5,.16,EDGE)
    block(last,E,F,F+.27,0,5.66,CLAY)
    m.box(-.12,F-.93,3.08,6.9,2.24,.49,STEEL)
    if m.detail:
        m.box(-.12,F-.99,3.02,6.76,2.02,.06,COPING)
        for x in (-2.8,-1.46,-.12,1.22,2.56):
            m.box(x,F-1.08,2.99,.21,.21,.03,"f3d6a2")

    # Roof garden, low brick enclosure and contrasting folded coping.
    block(W,E,F,back,18.12,.15,DECK)
    for y in (F+.12,back-.12):
        m.box(-.12,y,18.27,E-W,.24,.56,CLAY)
        m.box(-.12,y,18.83,E-W,.29,.07,COPING)
    for x in (W+.12,E-.12):
        m.box(x,(F+back)/2,18.27,.24,back-F-.48,.56,CLAY)
        m.box(x,(F+back)/2,18.83,.24,back-F-.58,.07,COPING)
    for l,r,a,b,h in [(-8.4,-5,-3.61,1.7,23.1),(-3.52,5.39,-1.03,2.04,21.1),
                      (6.05,7.36,back,2.06,18.9)]:
        block(l,r,a,b,12.2,h-12.38,brick("9b6753"))
        block(l,r,a,b,h-.18,.18,"c0b9ae")
        if h > 20:
            m.box(l+1,a-.04,18.27,1.22,.11,2.16,COPING)
            if m.detail:
                m.box(l+1,a-.11,19.2,.92,.06,1,glass("546574"))
                for k in range(4):
                    m.box(r-1,a-.04,19.62+k*.17,1.32,.13,.1,STEEL)
    for x in (-16,-12,11,15):
        m.box(x,-2,18.27,2.5,1.55,.74,"aaa59b")
        if m.detail:
            for dx in (-.6,.6):
                m.column(x+dx,-2,19.01,.47,.11,COPING,10)
    if m.detail:
        for x in (-16,-13,-10,2,5,8,11,14):
            m.box(x,-8,18.27,1,2.1,.24,"94735a")
            m.box(x,-8,18.51,.96,2.06,.16,"ebe0c9")
            m.box(x,-7.31,18.67,.96,.68,.27,"f3ead7")
        for x in (-5,-2,1):
            m.column(x,-5.3,18.27,.46,.61,"876456",10)
            m.column(x,-5.3,18.88,.59,.48,"67794a",10)
