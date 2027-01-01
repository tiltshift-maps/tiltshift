from art import glass, metal, room_window

PLACE = dict(name="Schaefer Landing South", at=[-73.96943502, 40.70884652],
             group="building", angle=-5.19, replace=[[0, 0, 5, 5]],
             view=[-2, 0, 22, 18.25, 62, 55])

# The river edge recedes obliquely above the fifth floor.
foot = [(-20.53,-8.81),(20.27,-8.81),(20.27,8.94),(-15.35,8.94),
        (-15.35,7.91),(-20.53,7.91)]
shaft = [(-15.62,-8.81), *foot[1:5], (-18.02,7.91)]
stone = "d9c0a9"
sage = metal("789a99")
rim = metal("b2c6bd")
joint = metal("425c61")
paver = "c6bba8"
levels = [0,3.85,7.05,10.3,13.35,16.4] + [round(16.4+i*2.88,2) for i in range(1,9)] + [42.6]


def elevation(m, wall, start, stop, bays, end=False, court=False):
    span = wall.length
    pitch = span/bays
    for i in range(start, stop):
        z = levels[i]
        h = levels[i+1]-z
        belt = i in (2,11)
        crown = i >= 12
        if belt or crown or (end and i in (3,4)):
            wall.panel(span/2,z,span,h,sage,.045)
        for j in range(bays):
            edge = j in (0,bays-1)
            door = court and j==0 and i==0
            center = (j+.5)*pitch
            paired = 6 <= i <= 9 and (j in (2,3) if end else j%4 in (1,2))
            wrap = edge or belt or crown or i<2
            if edge and not (belt or crown):
                wall.panel(center,z,pitch-.04,h,sage,.045)
            if paired:
                wall.panel(center,z if i%2 else z+.29,pitch*.79,h-.29,joint,.05)
            wide = pitch*(.95 if wrap else .76)
            sill = z + (.06 if door else .26 if wrap or paired else .53)
            height = h-(.26 if door else .59 if wrap else .78 if paired else 1.03)
            tint = "61868e" if wrap else "486875"
            wall.panel(center,sill,wide,height,room_window(tint,*wall.pt(center,sill)),.108)
            if m.detail:
                wall.panel(center,sill-.085,wide+.1,.09,joint,.14)
                wall.panel(center,sill+height,wide+.1,.08,rim,.14)
                wall.panel(center,sill,.075,height,rim,.155)
                wall.panel(center,sill+height*.31,wide,.065,sage,.17)
                if not wrap:
                    wall.panel(center-wide/2,sill,.07,height,joint,.14)
                    wall.panel(center+wide/2,sill,.07,height,joint,.14)
                if wrap and not door:
                    wall.panel(center+wide*.32,sill,.06,height,rim,.15)
        if i in (1,4,10,11,13):
            wall.box(span/2,z+h-.17,span,.23,.17,stone if i in (1,10) else rim,.10)
    if start==0:
        for k in range(1,bays):
            wall.box(k*pitch,0,.38,.32,7.02,stone,.14)
        if court:
            wall.box(pitch/2,3.46,pitch,1.46,.14,sage,.72)
            for k in range(4):
                wall.box(.16+k*(pitch-.32)/3,3.29,.09,1.5,.17,joint,.74)
    if stop==14:
        for k in range(1,bays):
            if m.detail:
                wall.box(k*pitch,34.0,.13,.2,8.45,rim,.13)
        if end:
            # Framed upper loggia with darker glass at its returns
            for k in (1,bays-1):
                wall.box(k*pitch,36.68,.36,.48,5.84,"aeaaa0",.22)
            wall.box(span/2,42.24,span-2*pitch,.5,.29,"aeaaa0",.22)


def roof(m):
    # Registered roof clusters, ordered west to east. Shared edges snap together.
    for x,y,w,d,h in [(-10.45,1.72,3.7,5.95,46.4),(-8.97,-4.95,3.5,4.96,46.4),
                      (4.19,3.24,5.38,4.4,46.3),(4.34,-2.22,5.1,3.64,46.4),
                      (13.82,-5.72,3.82,3.76,46.3)]:
        m.box(x,y,42.6,w,d,h-42.6,"bb987f",top="eee9d7",bottom=False)
        if m.detail:
            m.box(x,y,h-.18,w+.15,d+.15,.13,rim)
            m.box(x,y-d/2,h-1.65,1.45,.1,.81,joint)
    core=[(6.97,-3.34),(15,-3.34),(15,1.62),(13.7,1.62),
          (13.7,4.02),(7.37,4.02),(7.37,.96),(6.97,.96)]
    m.prism(core,42.6,52.4,"c39f80",cap="eee9d7")
    for wall in m.walls(core):
        if wall.length>3:
            wall.box(wall.length/2,52.14,wall.length,.14,.2,rim)
            if m.detail:
                wall.panel(wall.length/2,48,1.8,1.55,joint)
                for i in range(6):
                    wall.panel(wall.length/2,48.1+i*.25,1.8,.07,sage,.09)
    for i,w in enumerate(m.walls(shaft)):
        if i!=1:
            w.box(w.length/2,42.6,w.length,.16,.85,sage,-.09)
            if m.detail:
                w.box(w.length/2,43.45,w.length,.19,.08,rim,-.09)
    # Open timber dining arbor and low terrace screens
    for x in (-5.7,-2.1):
        for y in (-3,0,3):
            m.box(x,y,42.6,.18,.18,2.65,"916545")
        m.box(x,0,45.25,.19,7.3,.24,"ad8056")
    if m.detail:
        for y in (-2.8,0,2.8):
            m.box(-3.9,y,42.6,1.24,1.87,.72,"947259")
        for x in (-12,-6,1,12,16):
            m.box(x,7.7,42.6,1.85,.74,.44,joint,top="617451")
        for x in (1,9,11):
            m.column(x,-6,42.6,.4,1.15,rim,8)
        m.box(-6.55,-4.7,42.6,.12,7,1.7,joint)


def build(m):
    m.prism(foot,0,16.4,stone,cap=False)
    m.cap([foot[0],shaft[0],shaft[-1],foot[-1]],16.4,paver)
    m.prism(shaft,16.4,42.6,stone,cap=paver)
    for ring,lo,hi in [(foot,0,5),(shaft,5,14)]:
        walls=list(m.walls(ring))
        elevation(m,walls[0],lo,hi,12 if lo==0 else 11)
        elevation(m,walls[2],lo,hi,11,court=True)
        elevation(m,walls[4],lo,hi,2 if lo==0 else 1)
        elevation(m,walls[5],lo,hi,6,end=True)
    for a,b in [(foot[-1],foot[0]),(foot[0],shaft[0]),(shaft[-1],foot[-1])]:
        w=m.wall(a,b)
        w.box(w.length/2,16.4,w.length,.1,.92,sage,-.06)
        if m.detail:
            w.box(w.length/2,17.32,w.length,.12,.08,rim,-.06)
    roof(m)
