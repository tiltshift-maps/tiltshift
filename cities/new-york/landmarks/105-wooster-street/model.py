"""Wooster runs along local X. Positive Y points into the block."""
from art import brick, metal, glass, room_window

PLACE = dict(name="105–113 Wooster Street", group="building",
             at=[-74.00085656, 40.72485889], angle=56.9,
             replace=[[0, 0, 3, 3]],
             view=[0, -9, 14.8, 19.56, 40, -63], frame=420)


def build(m):
    box = m.box
    red = brick("b65e42")
    pier = brick("bd6546")
    buff = "d0aa84"
    trim = "dcd4bd"
    iron = metal("a6aaa3")
    frame = metal("56514a")
    roof = "bbb9ac"
    dark = metal("514b43")

    # Command 311, in local metres. The low rear extension stops at 6.2.
    joint = [(14.688,-14.35),(14.704,-11.112),(14.715,-3.346),(14.709,11.198)]
    loft = joint + [(15.41,11.198),(15.41,11.83),(-15.41,11.83)]
    base = joint + [(14.700,13.73),(15.41,13.73),(15.41,14.35),(-15.41,14.35)]
    m.prism([(-15.41,-14.35)] + base,0,6.6,brick("904e3b"),cap="756c63")
    m.prism([joint[-1],(15.41,11.198),(15.41,13.73),(14.700,13.73)],
            6.2,6.6,brick("904e3b"),cap="756c63",bottom=True)
    m.prism([(-15.41,-14.17),(14.689,-14.17)] + loft[1:],
            6.6,26.3,brick("99543e"),cap=roof)
    box(-15.27,-1.17,26.3,.28,26,.46,red,top=buff)
    for run in [[(14.689,-14.17),joint[1],(14.709,-7.65)],
                [(14.711,5.19),joint[-1]],[(15.41,11.198),(15.41,11.83)]]:
        m.prism(run + [(x-.28,y) for x,y in reversed(run)],26.3,26.76,red,cap=buff)
    box(0,11.67,26.3,30.26,.32,.38,red,top=buff)

    # Follow the front corner only where the backing intersects the neighbor.
    def frontage(x,y,z,w,d,h,color):
        left,right = x-w/2,x+w/2
        front,back = y-d/2,y+d/2
        if right <= 14.688 or back <= -14.41:
            box(x,y,z,w,d,h,color)
            return
        assert left < 14.688 and front < back
        edge = [(14.688,front)]
        if front < -14.45:
            edge = [(right,front),(right,-14.41),(14.688,-14.41)]
        m.prism([(left,front)] + edge + [(14.688,back),(left,back)],
                z,z+h,color,bottom=True)

    frontage(0,-14.235,6.6,30.8,.15,18.6,red)
    # Registered CityGML tiers including the interlocking returns.
    south = [(-15.41,-8.92),(-7.11,-8.92),(-7.11,-2.4),(.27,-2.4),
             (.27,4.17),(-15.41,4.17)]
    north = [(7.42,-7.65),(14.709,-7.65),joint[2],(14.711,5.19),(11.9,5.19),
             (11.9,4),(4.77,4),(4.77,1.16),(1.61,1.16),(1.61,-1.32),(7.42,-1.32)]
    m.prism(south,26.3,28.8,"80766a",cap="afa99f")
    m.prism(north,26.3,29.5,"a19784",cap="dedaca")
    box(0,-12.68,26.3,5,3,1.7,"837968",top=roof)
    box(-6.8,.85,28.8,10.7,5.1,.21,dark,top=glass("515e66"))
    if m.detail:
        for i in range(9):
            box(-12.08+1.32*i,.85,29.01,.055,5.1,.05,iron)
        for y in (-1.66,.85,3.36):
            box(-6.8,y,29.01,10.7,.06,.04,iron)
    for x,y,z in [(-12,-6,28.8),(-9.6,-6,28.8),(9,1,29.5),(12,-4,29.5),
                  (4,7,26.3),(6,7,26.3),(-4,9,26.3)]:
        box(x,y,z,1.48,1.66,.57 if m.detail else .70,iron,top="cbc7b8")
        if m.detail:
            m.column(x,y,z+.57,.49,.08,dark,10)
            m.column(x,y,z+.65,.14,.05,iron,8)

    def pane(x,y,z,w,h,tint,reverse=False):
        assert w > 0 and h > 0
        if reverse:
            w = -w  # Reverse the winding for yard-facing glass.
        m.quad((x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h),tint)

    # Four triplets. Projecting piers carry the interrupted stone courses.
    for i in range(13):
        x = (i-6)*2.46
        major = i%3 == 0
        w = 1.29 if i in (0,12) else 1.06 if major else .65
        frontage(x,-14.26,6.6,w,.18,18.75,pier)
        if major:
            frontage(x,-14.47,0,w,.24,4.91,red)
            frontage(x,-14.51,0,w,.39,1.12,buff)
            for z in (1.78,2.53,3.28,4.03,4.78):
                frontage(x,-14.54,z,w+.04,.22,.12,trim)
        if m.detail:
            for z in (8.67,11.67,12.98,15.65,16.96,19.55,20.82,23.34):
                frontage(x,-14.33,z,w+.04,.14,.14,buff)
    for z,h in [(5.14,3.65),(9.46,2.98),(13.69,2.73),(17.7,2.56),(21.61,2.28)]:
        for i in range(12):
            x=(i-5.5)*2.46 + (.11,0,-.11)[i%3]
            w=1.59
            color=("41515a","536471","394852","475c67")[(i+int(z))%4]
            pane(x,-14.4,z,w,h,room_window(color,x,-14.38,z))
            if not m.detail:
                pane(x,-14.43,z+h*.49,w,.08,iron)
                pane(x,-14.41,z-.13,1.73,.13,buff)
                if z<21:
                    pane(x,-14.41,z+h,1.73,.28,buff)
                continue
            box(x,-14.35,z-.13,1.73,.35,.13,buff)
            if z<21:
                box(x,-14.32,z+h,1.73,.28,.28,buff)
            else:
                # Shallow segmental arch over the attic sash.
                for j in range(5):
                    a=(j-2)*.335
                    box(x+a,-14.33,z+h+.12-.26*a*a,.335,.23,.19,red)
            for dx in (-.78,.78):
                box(x+dx,-14.33,z,.085,.22,h,frame)
            box(x,-14.42,z,.048,.055,h,iron)
            box(x,-14.44,z+h*.49,1.58,.08,.09,trim)
            box(x,-14.37,z+h-.07,1.55,.14,.07,frame)

    # Panelled central leaves, paired glass doors and transom lights.
    for i in range(12):
        x=(i-5.5)*2.46+(.25,0,-.25)[i%3]
        door=i in (0,4,7,10)
        solid=i in (5,6)
        box(x,-14.43,0,2.19,.20,4.91,iron)
        if not solid:
            sill=.27 if door else 1.14
            pane(x,-14.56,sill,1.8,3.53-sill,glass("384b50"))
            pane(x,-14.56,3.77,1.8,1,glass("56676a"))
        if door or solid:
            box(x,-14.56,0,.105,.12,3.63,trim)
        if m.detail:
            for dx in (-.48,.48):
                box(x+dx,-14.55,.15,.76,.08,.73 if not door else .1,"92968f")
                if solid:
                    box(x+dx,-14.55,1.08,.76,.08,2.25,"979b96")
                if door:
                    box(x+dx*.36,-14.61,1.3,.05,.12,.47,buff)
            box(x,-14.56,3.55,1.94,.16,.13,trim)
    for i in (-5,-4,-2,-1,1,2,4,5):
        x=i*2.46+(.12 if i%3==1 else -.12)
        box(x,-14.57,0,.27,.30,4.91,iron)
        box(x,-14.6,0,.36,.38,.46,trim)
        box(x,-14.6,4.53,.4,.39,.34,trim)
    for z,d,h,c in [(4.91,.59,.23,iron),(5.14,.42,.13,trim),
                    (24.45,.28,.75,red),(25.2,.47,.17,buff),
                    (25.37,.42,.81,red),(26.18,.59,.22,iron),
                    (26.4,.45,.75,trim),(27.15,1.03,.28,iron)]:
        frontage(0,-14.17-d/2+.02,z,30.82,d,h,c)
    for i in range(64 if m.detail else 32):
        x=30.5*((i+.5)/(64 if m.detail else 32)-.5)
        box(x,-14.78,26.42,.18,.54,.73,iron)
        if m.detail:
            box(x,-14.72,26.33,.22,.28,.16,trim)
            box(x,-14.68,5.01,.16,.22,.14,trim)

    # Yard-facing loft sash.
    for z in (9.6,13.8,17.8,21.7):
        for i in range(12):
            x=(i-5.5)*2.46
            pane(x,11.89,z,1.46,2.53,room_window("475764",x,11.89,z),reverse=True)
            if m.detail:
                box(x,11.89,z-.13,1.62,.28,.13,buff)
                box(x,11.88,z+1.2,1.5,.15,.08,iron)
                box(x,11.88,z,.07,.13,2.53,frame)
