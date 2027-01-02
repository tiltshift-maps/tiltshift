"""Former Hotel Brayton. Local x runs down East 27th toward Madison."""
from art import ashlar, brick, clear_glass, glass, metal, room_window, shingle

PLACE = dict(name="62 Madison Avenue", at=[-73.98634361, 40.74361472],
             angle=-29.4014, group="building", replace=[[0, 0, 3, 3]],
             frame=365, view=[2, -1, 20, 19.48, 49, -24])

X, Y = 14.555, 3.79
ivory, stone, edge = "e2d5bc", "c1af96", "90816f"
iron, slate, zinc = "383d47", "576475", "adb8be"


def build(m):
    side = m.wall((-X, -Y), (X, -Y))
    front = m.wall((X, -Y), (X, Y))
    m.box(0, 0, 0, 2*X, 2*Y, 8.2, ashlar(stone), top=False)
    m.box(0, 0, 8.2, 2*X, 2*Y, 22.8, brick("d8ceb9"), top=False)
    m.box(0, 0, 31, 2*X, 2*Y, 6.6, shingle(slate), top="535358")

    for w in (side, front):
        long = w is side
        L = w.length
        mid = L/2
        # Paired outer lights flank the two widely separated central stacks.
        stacks = [(4.35, 2), (11.9, 1), (17.21, 1), (24.76, 2)] if long else [(2.02, 1), (5.56, 1)]
        for z, h, dep, col in [(7.94,.26,.26,edge),(8.2,.15,.36,ivory),
                               (24.25,.28,.32,stone),(24.53,.13,.38,ivory),
                               (27.35,.42,.11,stone),(30.48,.52,.12,stone),
                               (37.23,.37,.42,iron)]:
            w.box(mid,z,L,dep,h,col,dep/2)
        for z in (25.08,25.82,26.56):
            w.panel(mid,z,L,.19,edge,.05)
        if m.detail:
            for z in (7.85,24.12,27.27,37.12):
                w.box(mid,z,L,.19,.09,iron if z>36 else edge,.1)
            for i in range(29):
                for x in (0,L):
                    width = .46 if i%2 else .79
                    w.panel(width/2 if x==0 else L-width/2,8.38+i*.54,width,.48,ivory,.055)

        # Projecting stone attic with a shallow gable on the cross street.
        if long:
            w.box(mid,31,9.5,.28,6.6,brick("d7c9af"),.14)
            for x in (10.18,18.93):
                w.box(x,31,.74,.35,6.6,ashlar(stone),.18)
            for x in (9.62,19.49):
                w.box(x,31,.22,.34,6.65,iron,.19)
            m.tri(w.pt(mid-4.75,37.6,.32),w.pt(mid+4.75,37.6,.32),
                  w.pt(mid,39.12,.32),ivory)
            for dx in (-4.88,4.88):
                m.beam(w.pt(mid+dx,37.58,.42),w.pt(mid,39.2,.42),.26,iron)
            for z in (10,13.25,16.5,19.75,23,26.25,29.5,32.75,36):
                w.panel(mid,z,.42,.78,edge,.33)
                w.panel(mid,z+.08,.3,.62,iron,.36)

        for floor in range(2,12):
            z = 5.18 if floor==2 else 8.87+(floor-3)*3.25
            attic = floor>=10
            for center, count in stacks:
                gable = attic and long and count==1
                d = .39 if gable else .105
                span = 2.98 if count==2 else 1.65
                if 3<=floor<=7 or floor==10 and not gable:
                    col = iron if attic else stone
                    w.box(center,z+2.12,span+.32,.39,.19,col,d+.09)
                    if m.detail:
                        w.box(center,z+2.31,span+.48,.48,.092,iron if attic else ivory,d+.13)
                        for dx in (-1,1):
                            p = center+dx*(span/2-.1)
                            w.box(p,z+1.65,.22,.23,.47,col,d+.08)
                            w.box(p,z+1.91,.29,.34,.19,col,d+.11)
                for j in range(count):
                    x = center+(j-.5*(count-1))*1.46
                    short = floor==2 and count==2 and j==1
                    sill = z+(.48 if short else 0)
                    h = 2.02-(sill-z)
                    paint = room_window("485565", *w.pt(x,sill))
                    arch = floor==11 and count==1
                    opening = w.arch if arch else w.panel
                    opening(x,sill-.1,1.52 if attic else 1.31,h+.28,iron,d)
                    opening(x,sill,1.08,h,paint,d+.042)
                    if m.detail:
                        w.panel(x,sill+h*.52,1.1,.072,iron,d+.078)
                        w.box(x,sill-.14,1.5,.22,.105,edge if not attic else iron,d+.04)
                        if not j:
                            w.box(x+.13,sill,.76,.38,.39,zinc,d+.18)
                            w.panel(x+.13,sill+.06,.62,.27,iron,d+.4)
                            w.panel(x+.13,sill+.19,.62,.042,zinc,d+.42)
        # The corner was re-skinned, leaving the older banded stone to the west.
        start = 19.6 if long else 0
        w.panel((L+start)/2,4.32,L-start,3.6,"cbd4d8",.045)
        if m.detail:
            for i in range(1,10):
                w.panel(start+i*(L-start)/10,4.32,.032,3.6,"899499",.068)
            w.panel((L+start)/2,5.04,L-start,.038,"899499",.069)
            if long:
                for i in range(6):
                    w.panel(9.8,4.48+i*.56,19.6,.063,edge,.06)
        w.panel(mid,0,L,4.32,iron,.055)
        w.panel((L+start)/2,0,L-start,4.32,"cbd4d8",.07)
        if long:
            for i in range(6):
                w.panel(1.65+i*3.23,.35,2.77,3.14,glass("35414a"),.1)
            w.box(9.78,3.49,19.48,.19,.64,"292a31",.16)
            for i in range(4):
                w.panel(20.8+2.18*i,.14,2.05,4.16,glass("526575"),.11)
        else:
            for x in (1.96,5.56):
                w.panel(x,.06,2.97,3.86,iron,.1)
                w.panel(x,.15,2.76,3.58,glass("526575"),.14)
            for x in (4.68,5.56,6.44):
                w.box(x,.04,.08,.16,2.81,zinc,.2)
            w.box(5.56,2.8,1.9,.16,.11,zinc,.2)
            w.box(mid,3.97,6.76,1.74,.12,clear_glass("a2c6cc"),.91)
            for i in range(7):
                w.box(.64+i*1.05,3.8,.11,1.7,.16,metal("75848c"),.85)

    # Registered CityGML steps, with a low curb around the open end decks.
    m.prism([(-X,-Y),(-11.48,-Y),(-11.48,.14),(-12.85,.14),
             (-12.85,Y),(-X,Y)],37.6,38.6,stone,cap="88817a")
    m.prism([(-11.48,-Y),(4.84,-Y),(4.84,.18),(7.78,.18),(7.78,1.56),
             (9.2,1.56),(9.2,Y),(-12.85,Y),(-12.85,.14),(-11.48,.14)],
            37.6,41,brick("938076"),cap="605e60")
    m.box(-3.32,-3.65,41,16.32,.28,.42,stone)
    m.box(14.4,0,37.6,.27,7.55,.24,iron)
    for x,y in [(-9,1.9),(-6.3,1.9),(.8,-.8),(3.1,-.8)]:
        m.box(x,y,41,1.81,1.41,.36,zinc)
        m.box(x,y,41.36,1.46,1.08,.06,"535860")
    for x in (6,7.6,10.7,12.3):
        m.box(x,-2.24,37.6,1.05,1.25,.77,metal(zinc))
        if m.detail:
            m.column(x,-2.24,38.37,.42,.08,iron,10)
