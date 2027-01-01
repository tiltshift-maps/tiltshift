"""Greene Street is at negative y. Positive x runs towards Broome."""
from art import brick, metal, glass, room_window

PLACE = dict(name="60 Greene Street", group="building",
             at=[-74.00088668, 40.72282505], angle=-122.745,
             replace=[[0, 0, 2, 2]],
             buildingCut=[[-7.25, 0, .8, 28.86]],
             view=[0, -8, 13, 19.84, 42, 155])

iron, edge, recess = "e6d9bf", "fff1d7", "af9981"
rail, slate = metal("353740"), "635f60"
F = -14.44
W = 7.653


def build(m):
    box = m.box
    bays = [(i-2.5)*2.34 for i in range(6)]
    # Terrace, lower return and low rear extension.
    box(0, .125, 0, 2*W, 22.85, 24.2, brick("a87661"), top="988678")
    box(0, -12.87, 0, 2*W, 3.14, 24.2, iron, top="988678")
    box(0, 12.995, 0, 2*W, 2.89, 5.2, brick("926754"), top="a29485")
    box(0, 9.71, 24.2, 2*W, 3.68, .2, "907c6e", top="94897f")
    # Notched upper apartment and stair return along the Broome side.
    rim = [(-W,-8.77),(4.82,-8.77),(4.82,-11.3),(W,-11.3),
           (W,.79),(5.82,.79),(5.82,-2.24),(4.11,-2.24),
           (4.11,-.38),(1.85,-.38),(1.85,.82),(4.23,.82),
           (4.23,7.87),(-W,7.87)]
    m.prism(rim, 24.2, 28, metal("574e4b"), cap=slate)

    def pane(x,y,z,w,h,color,back=False):
        a = w/2 if not back else -w/2
        m.quad((x-a,y,z),(x+a,y,z),(x+a,y,z+h),(x-a,y,z+h),color)

    for y, sign in [(-8.77,-1),(7.87,1)]:
        for i in range(6):
            x = -6.53+1.98*i
            pane(x,y+sign*.04,24.58,1.7,2.84,
                 room_window("506370",x,y,24.58),sign>0)
            if m.detail:
                box(x,y+sign*.07,24.58,.07,.07,2.84,"928678")
        box(-1.7,y,27.73,11.87,.35,.26,"413e40")
    for i in range(5):
        for x in bays:
            z = 1.1+4.72*i
            pane(x,11.6,z,1.41,2.95,room_window("485761",x,11.6,z),True)
            if m.detail:
                box(x,11.64,z-.13,1.62,.24,.14,"d1b798")
                box(x,11.65,z+1.66,1.42,.07,.08,rail)
                box(x,11.65,z+2.97,1.63,.18,.19,"795141")

    # Three hipped roof lights and rows of raised vents.
    for x,y,r in [(2.3,-5.85,1.26),(0,-2.18,1.19),(-2.55,-1.75,.76)]:
        box(x,y,28,2*r+.2,2*r+.2,.17,"d2c8b8")
        apex = (x,y,28.91)
        corners = [(x+a*r,y+b*r,28.17) for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]]
        for a,b in zip(corners,corners[1:]+corners[:1]):
            m.tri(a,b,apex,glass("708691"))
            if m.detail:
                m.beam(a,apex,.065,edge,4)
                m.beam(tuple((s+t)/2 for s,t in zip(a,b)),apex,.05,edge,4)
    for y in (-8,7.1):
        box(-1.64,y,28,11.5,.76,.13,"484346")
        for i in range(12):
            x = -6.8+i*.94
            box(x,y,28.13,.56,.56,.23,"938982",top="bbb4aa")
            if m.detail:
                box(x,y,28.36,.36,.36,.05,slate)
    for x in (-7.53,7.53):
        box(x,-11.61,24.2,.22,5.62,.73,"a48b76")
        box(x,9.72,24.4,.22,3.65,.57,"a48b76")
    for x,y in [(5.4,3.1),(5.4,5.3),(-5.8,10)]:
        box(x,y,24.2,1.43,1.53,1.04,metal("877f76"))
        m.column(x,y,25.24,.49,.14,rail,8)

    def band(z,h,d,color):
        box(0,F-d/2,z,15.29,d,h,color)

    # Six openings, paired shop lights under high transoms, diminishing loft floors.
    for level,(sill,head) in enumerate([(1.24,5.6),(6.88,10.88),(11.58,15.14),
                                        (15.84,19.04),(19.74,22.64)]):
        base = sill if level else .42
        band(head,.41,.26,iron)
        band(head+.41,.14,.41,edge)
        if m.detail:
            band(head-.08,.1,.21,recess)
            band(head+.55,.07,.29,recess)
        for j,x in enumerate(bays):
            color = room_window(("445666","536774","607077")[(j+level)%3],x,F,sill)
            pane(x,F-.04,sill,1.88,head-sill,color)
            if level:
                box(x,F-.11,sill+(head-sill)*.51,1.92,.1,.085,iron)
                if m.detail:
                    pane(x,F-.09,sill,.052,head-sill,edge)
                    box(x,F-.15,sill-.12,2.03,.3,.13,edge)
            else:
                box(x,F-.13,4.22,1.94,.19,.22,iron)
                box(x,F-.13,sill,.21,.18,3,iron)
                for s in (-1,1):
                    if m.detail:
                        box(x+s*.47,F-.1,.62,.75,.13,.48,recess)
                        box(x+s*.47,F-.18,.69,.63,.08,.34,iron)
                        if j>=3:
                            box(x+s*.18,F-.29,1.5,.052,.09,.63,rail)
            if m.detail:
                box(x,F-.19,head-.23,.24,.29,.32,iron)
                for s in (-1,1):
                    box(x+s*.97,F-.1,sill,.092,.18,head-sill,edge)
        for k in range(7):
            x = (k-3)*2.34
            if m.detail:
                m.column(x,F-.19,base,.218,head-base-.28,iron,10,upper=.17)
                for z,r,h in [(base,.29,.19),(head-.4,.23,.14),(head-.27,.3,.17)]:
                    m.column(x,F-.19,z,r,h,edge,8)
                if not level:
                    m.column(x,F-.19,2.18,.24,.14,edge,8)
                    for dx in (-.105,0,.105):
                        box(x+dx,F-.38,2.37,.034,.06,2.81,edge)
            else:
                box(x,F-.16,base,.36,.32,head-base,iron)
            box(x,F-.21,head-.13,.63,.46,.17,edge)
        for side in (-1,1):
            box(side*7.38,F-.17,base,.52,.34,head-base,iron)
            if m.detail:
                for k in range(7):
                    box(side*7.38,F-.36,base+k*(head-base)/7,.51,.12,(head-base)/7-.056,edge)

    band(0,.39,.67,rail)
    band(23.2,.46,.32,iron)
    band(23.66,.26,.66,edge)
    band(23.92,.28,.81,iron)
    if m.detail:
        for i in range(33):
            box((i-16)*.45,F-.43,23.26,.22,.42,.41,edge)
    for i in range(3):
        box(.52,F-.94+i*.19,.13*i,12.85,1.8-i*.38,.13,rail)
    for x in (-5.73,-2.1,1.56,5.2,6.86):
        for y in (-1.79,-.55):
            box(x,F+y,.12,.07,.07,1.16,rail)
        box(x,F-1.17,1.28,.08,1.32,.08,rail)

    # Cream fire escape offset half a bay to the right.
    for i,z in enumerate((6.32,11.48,15.74,19.64)):
        box(1.17,F-.91,z,4.67,1.12,.12,"c7b699")
        for dz in (.18,1.13):
            box(1.17,F-1.45,z+dz,4.69,.08,.08,edge)
        for x in (-1.14,3.48):
            box(x,F-.91,z+1.13,.064,1.1,.08,iron)
        for k in range(19 if m.detail else 5):
            box(-1.14+k*4.62/(18 if m.detail else 4),F-1.45,z+.12,.048,.06,1.01,iron)
        if i<3:
            rise = (5.16,4.26,3.9)[i]
            for dy in (-.62,-1.36):
                m.beam((.16,F+dy,z+.12),(3.1,F+dy,z+rise),.092,iron,4)
            if m.detail:
                for k in range(1,15):
                    box(.16+2.94*k/15,F-.99,z+rise*k/15,.23,.74,.066,edge)
    for x in (2.9,3.42):
        box(x,F-1.53,3.9,.06,.07,3.52,iron)
    if m.detail:
        for i in range(10):
            box(3.16,F-1.54,4+i*.33,.55,.06,.05,edge)
