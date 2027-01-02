"""Mercer Greene. Local x runs down Greene, y across to Mercer."""
from art import metal, glass, room_window, brick

G, M = -24.819, 36.404
A, B = -9.013, 6.169
C, D = -.983, 6.182
PLACE = dict(name="Mercer Greene", group="building",
             at=[-73.99976546, 40.72397979], angle=-122.67756,
             view=[-1.42, -22, 17, 19.75, 53, 110], frame=350,
             replace=[[0, 0, 2, 2]])
white = metal("eeeae0")
silver = metal("c9cdca")
rim = metal("faf6eb")
shadow = metal("868f90")
sash = metal("46545b")
side = brick("ae9987")
deck = "af9b87"
roof = "89756c"


def facade(m, wall, height, count):
    w = wall.length
    mercer = count == 3
    pitch = (w-.84)/count
    base = 5.45
    step = (height-base-1.14)/4
    # The two display cases flank a narrow lobby on Greene.
    spans = [1,1,1] if mercer else [1,2,1,2,1]
    s = .42
    for i, span in enumerate(spans):
        width = span*pitch
        mid = s+width/2
        door = span == 1
        sill = .08 if door else .48
        wall.panel(mid,sill,width-.32,4.97-sill,sash,.04)
        wall.panel(mid,sill+.12,width-.53,3.64-sill,
                   room_window("567080",*wall.pt(mid,sill)),.085)
        wall.panel(mid,4.01,width-.52,.79,glass("39454b"),.085)
        wall.box(mid,3.8,width-.34,.16,.2,silver,.08)
        if m.detail:
            if door:
                wall.box(mid,.12,.085,.18,3.68,silver,.09)
                wall.box(mid+.15,1.1,.05,.25,.66,rim,.125)
            else:
                wall.box(mid,.03,width-.35,.27,.42,white,.13)
                for j in range(4):
                    wall.panel(mid,4.1+j*.18,width-.55,.055,shadow,.13)
        s += width
    for s in ([0,1,2,3] if mercer else [0,1,3,4,6,7]):
        m.column(*wall.xy(.42+s*pitch,.08),0,.225,5.18,white,12 if m.detail else 6)
    wall.box(w/2,5.05,w,.39,.4,white,.19)
    for f in range(4):
        z = base+step*f
        wall.box(w/2,z,w,.32,.46,white,.16)
        wall.box(w/2,z+step-.63,w,.36,.63,white,.18)
        if m.detail:
            wall.box(w/2,z+.05,w,.14,.12,rim,.39)
        for j in range(count):
            s = .42+pitch*(j+.5)
            h = step-1.45
            wall.panel(s,z+.47,pitch-.28,h+.22,sash,.04)
            wall.panel(s,z+.58,pitch-.48,h,
                       room_window(("607783","506976","71868c")[(j+f)%3],
                                   *wall.pt(s,z+.58)),.087)
            wall.panel(s,z+.58+h*.54,pitch-.46,.105,sash,.126)
            if mercer and j == 1:
                wall.panel(s,z+.58,.105,h,sash,.16)
            if m.detail:
                wall.box(s,z+.46,pitch-.41,.23,.095,silver,.115)
                wall.box(s,z+step-.75,pitch-.39,.21,.12,silver,.105)
        for j in range(count+1):
            s = .42+pitch*j
            x,y = wall.xy(s,.2)
            if m.detail:
                m.lathe(x,y,[(.23,z+.46),(.23,z+.71),(.19,z+.77),
                             (.19,z+step-1.11),(.22,z+step-1.05),
                             (.22,z+step-.86)],white,10)
                wall.box(s,z+step-.86,.53,.49,.23,white,.235)
            else:
                m.column(x,y,z+.46,.2,step-1.09,white,6,cap=False)
    for s in (.15,w-.15):
        wall.box(s,0,.3,.28,5.05,silver,.14)
        for f in range(4):
            z = base+step*f
            wall.box(s,z+.46,.30,.34,step-1.09,white,.17)
            if m.detail:
                for off in (-.085,.045):
                    wall.panel(s+off,z+.57,.047,step-1.33,shadow,.37)
                wall.box(s,z+step-.42,.14,.13,.14,silver,.425)
    wall.box(w/2,height-1.14,w,.33,.80,silver,.165)
    wall.box(w/2,height-.34,w,.65,.34,rim,.325)
    if m.detail:
        wall.box(w/2,height-.52,w,.22,.13,white,.44)
        for j in range(count*3+1):
            s = .42+pitch*j/3
            large = j%3 == 0
            wall.box(s,height-(1.12 if large else .85),.36 if large else .16,
                     .16,.60 if large else .33,white,.41)
            if large:
                for off in (-.09,0,.09):
                    wall.panel(s+off,height-1.06,.04,.31,shadow,.52)


def glazing(m, wall, low, high, floors, bays):
    step = (high-low)/floors
    pitch = (wall.length-.56)/bays
    for i in range(floors):
        z = low+i*step
        for j in range(bays):
            s = .28+(j+.5)*pitch
            wall.panel(s,z+.36,pitch-.18,step-.84,sash,.04)
            wall.panel(s,z+.51,pitch-.40,step-1.16,
                       room_window("54717b",*wall.pt(s,z+.51)),.08)
            if m.detail:
                wall.panel(s,z+step*.71,pitch-.38,.09,sash,.12)
        wall.box(wall.length/2,z+step-.31,wall.length,.2,.22,silver,.1)


def build(m):
    # Separate terrace slabs and the dog-leg, single-storey court link.
    g1,g2 = -17.86,-2.45
    m1,m2 = 14.481,29.36
    m.prism([(A,G),(B,G),(6.171,g1),(-9.012,g1)],0,24.3,white,cap=deck)
    m.prism([(-9.012,g1),(6.171,g1),(6.174,g2),(-9.008,g2)],0,32.8,side,cap=roof)
    m.prism([(-9.008,g2),(6.174,g2),(6.178,m1),(.291,m1),
             (.288,3.664),(-9.007,3.665)],0,4.8,side,cap="655e59")
    m.prism([(-.987,m1),(6.178,m1),(6.181,m2),(-.984,m2)],0,32,side,cap="c2bbb1")
    m.prism([(-.984,m2),(6.181,m2),(D,M),(C,M)],0,25.6,white,cap=deck)
    facade(m,m.wall((A,G),(B,G)),24.3,7)
    facade(m,m.wall((D,M),(C,M)),25.6,3)
    glazing(m,m.wall((-9.012,g1),(6.171,g1)),24.3,32.8,2,7)
    glazing(m,m.wall((6.181,m2),(-.984,m2)),25.6,32,2,3)
    glazing(m,m.wall((6.174,g2),(-9.008,g2)),4.8,32.8,6,6)
    glazing(m,m.wall((-.987,m1),(6.178,m1)),4.8,32,6,3)
    for a,b,y,back,z in [(A,B,G,g1,24.3),(C,D,M,m2,25.6)]:
        sign = 1 if y==G else -1
        m.box((a+b)/2,y+sign*.14,z,b-a,.28,.79,white)
        for x in (a+.13,b-.13):
            m.box(x,(back+y+sign*.28)/2,z,.26,abs(back-y)-.28,.91,silver)
        for x in (a+1.25,b-1.25):
            m.box(x,y+sign*1.62,z,1.55,.83,.62,sash)
            m.box(x,y+sign*1.62,z+.62,1.44,.73,.55,"657445")
    # Folded roof and irregular service enclosure over the broad wing.
    m.prism([(-4.46,-14.53),(-4.46,-16.65),(-.13,-16.65),(-.13,-14.35),
             (1.42,-14.35),(1.42,-11.52),(0,-11.52),(0,-11),
             (-3.11,-11),(-3.11,-6.78),(-6.78,-6.78),(-6.78,-11.45),
             (-5.7,-11.45),(-5.7,-14.53)],32.8,34.2,shadow,cap="e5ded1")
    m.box(.24,21.21,32,2.44,7.66,4.8,shadow,top="e5ded1")
    for i in range(5):
        m.box(2.2+i*.83,-10.15,32.8,.075,15.18,.075,silver)
    for x,y,z in [(-7.82,-9,32.8),(-1.55,-8,32.8),(3.2,23,32),(4.8,23,32)]:
        m.box(x,y,z,1.18,2.2,.72,silver,top=sash)
        if m.detail:
            for d in (-.49,.49):
                m.column(x,y+d,z+.72,.41,.105,shadow,12)
                m.column(x,y+d,z+.825,.29,.05,sash,10)
    if m.detail:
        for i in range(3):
            m.box(3.24,6+i*2.55,4.8,3.35,1.55,.24,shadow,top=glass("617379"))
        for x in (-8.85,6.01):
            m.box(x,-10.15,32.8,.19,15.36,.26,silver)
