"""The Ice House. Local Y runs from North Moore to Ericsson Place."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window

PLACE = dict(name="The Ice House", group="building", angle=-7.47,
             at=[-74.00746478, 40.72022413], replace=[[0, 0, 2, 2]],
             view=[-2, 10, 22, 19.12, 56, -154], detail=52)

red = brick("ac5a49")
cream = brick("e1c597")
stone = "dfc5a2"
clay = "d1825e"
iron = metal("39383a")
sash = "713d32"
deck = "b49b82"
roof = "908783"
zinc = metal("777c79")
W, E, S, N = -19.34, 13.575, -31.30, 22.315
L = -2.97


def build(m):
    # The through lot narrows south of the light court. Keep the low link.
    north = [(W,-4.67),(-13.22,-4.67),(-13.22,-1.985),(E,-1.985),
             (E,N),(W,N)]
    m.prism(north,0,38.7,red,deck)
    m.prism([(L,-7.05),(E,-7.05),(E,-1.985),(L,-1.985)],0,26.3,red,roof)
    # Fit only the part alongside the existing lower roof to its registered edge.
    m.prism([(-2.71,S),(E,S),(E,-7.05),(L,-7.05),(L,-9.88),(-2.71,-9.88)],
            0,26.8,red,roof)
    m.prism([(L,S),(E,S),(E,-7.05),(L,-7.05)],26.8,39.8,red,deck,bottom=True)

    def tier(x,y,r,t,z,h,mat=red,cap=roof):
        assert r>x and t>y and h>z
        m.box((x+r)/2,(y+t)/2,z,r-x,t-y,h-z,mat,top=cap,bottom=False)

    # Penthouses and the two small projections into the Ericsson setback.
    m.prism(north[:3]+[(E,-1.985),(E,11.92),(4.88,11.92),(4.88,14.28),
                      (2.30,14.28),(2.30,11.92),(-8.67,11.92),(-8.67,14.28),
                      (-11.12,14.28),(-11.12,11.92),(W,11.92)],38.7,47,red,deck)
    tier(.88,4.44,4.30,10.68,47,50,zinc)
    m.prism([(-10.35,5.42),(-9.83,5.42),(-9.83,4.18),(-5.39,4.18),
             (-5.39,6.60),(-4.39,6.60),(-4.39,8.76),(-7.07,8.76),
             (-7.07,10.39),(-10.35,10.39)],47,50,zinc,roof)
    m.prism([(L,S),(.85,S),(.85,-24.8),(5.34,-24.8),(5.34,-23.22),
             (.48,-23.22),(.48,-8.46),(E,-8.46),(E,-7.05),(L,-7.05)],
            39.8,46.1,red,roof)
    tier(.48,-23.22,E,-8.46,39.8,47.4,zinc)
    tier(7.87,-24.8,E,-23.22,39.8,47,zinc)
    m.prism([(4.02,-20.94),(7.87,-20.94),(7.87,-23.22),(E,-23.22),
             (E,-11.04),(11.25,-11.04),(11.25,-9.34),(4.02,-9.34)],
            47.4,50,zinc,deck)
    tier(5.34,-24.8,7.87,-23.22,39.8,52,red)
    tier(5.34,-23.22,7.87,-20.94,47.4,52,red)

    def pane(w,s,z,b,h,count=1,off=.035):
        assert b>.3 and h>.3
        color = room_window("55717b", *w.pt(s,z))
        w.panel(s,z,b,h,color,off)
        if m.detail:
            for i in range(1,count):
                w.panel(s-b/2+b*i/count,z,.13,h,sash,off+.04)
            w.panel(s,z+h*.51,b,.067,iron,off+.065)

    def elevation(w,n,south):
        d = w.length/n
        scale = (39.8 if south else 38.7)/38.7
        base = cream if south else red
        trim = "f0ce88" if south else clay
        if south:
            w.panel(w.length/2,0,w.length,39.8,cream,.025)
        for i in range(n):
            s = (i+.5)*d
            b = d-1.5
            # Loft sash, stone lintels and slim projecting sills
            for k in range(7):
                z = (5.58+k*3.50)*scale
                pane(w,s,z,b,2.13,3,.095)
                w.panel(s,z+2.13,b,.225,stone,.107)
                if m.detail:
                    w.box(s,z-.115,b+.08,.24,.115,iron,.095)
                    for side in (-1,1):
                        w.panel(s+side*(b/2-.055),z,.11,2.13,sash,.13)
            # Round heads above the seventh rectangular tier
            z = 30.18*scale
            c = room_window("587582", *w.pt(s,z))
            w.arch(s,z,b,b/2+.8,c,.095,12)
            for j in range(12):
                def arc(k,r):
                    a = k*pi/12
                    return w.pt(s+cos(a)*r,z+.8+sin(a)*r,.125)
                r = b/2+.075
                m.quad(arc(j,r),arc(j,r+.42),arc(j+1,r+.42),arc(j+1,r),trim)
            if m.detail:
                for side in (-1,1):
                    w.panel(s+side*b/6,z,.145,.8+b*.455,sash,.15)
                w.panel(s,z+.76,b,.08,iron,.175)
            # Attic triplets with a lower round head and keyed surround.
            a = 34.33*scale
            for side in (-1,1):
                u = s+side*1.38
                pane(w,u,a,1.05,1.98,1,.095)
                w.panel(u,a+.85,1.32,.21,stone,.18)
            w.arch(s,a,1.25,1.75,room_window("435967",*w.pt(s,a)),.095,8)
            w.panel(s,a+1.78,.49,.55,stone,.105)
            w.box(s,a+2.33,4.55,.21,.16,trim,.08)
            # Ground openings and raised loading dock
            door = south and i==0
            bw = 1.52 if door else 3.65
            w.panel(s,.93,bw+ .34,3.54,iron,.095)
            w.panel(s,1.62,bw,2.53,glass("394950"),.14)
            if m.detail:
                w.panel(s,3.39,bw,.12,iron,.185)
                for j in range(1,5):
                    w.panel(s+bw*(j/5-.5),3.51,.065,.64,iron,.18)
                if not door:
                    w.panel(s,1.62,.11,1.77,iron,.18)
        for i in range(n+1):
            s = max(.66,min(w.length-.66,i*d))
            w.box(s,5.35*scale,1.02,.19,24.6*scale,base,.065)
            w.box(s,29.95*scale,1.23,.34,.84*scale,trim,.14)
            w.box(s,30.79*scale,1.31,.52,.19*scale,stone,.21)
            if m.detail:
                for q in (-.36,0,.36):
                    w.box(s+q,30.19*scale,.22,.27,.38,trim,.36)
                m.wire(w.pt(s,6.92,.18),w.pt(s,4.83,2.11),.043,iron)
        for z,h,t in [(5.04,.23,stone),(7.98,.15,stone),(25.52,.13,stone),
                      (33.95,.22,stone),(37.51,.19,trim),(38.4,.3,trim)]:
            w.box(w.length/2,z*scale,w.length,.44,h*scale,t,.16)
        if m.detail:
            for j in range(n*8):
                w.box((j+.5)*d/8,37.75*scale,.29,.18,.52,trim,.13)
        w.box(w.length/2,4.61,w.length-.16,2.32,.21,iron,1.12)
        w.box(w.length/2,0,w.length-.22,1.94,.94,iron,.95)
        for s in (d/2,w.length-d/2):
            for j in range(4):
                w.box(s,0,1.9,.32,.94*(4-j)/5,zinc,2.08+j*.32)
        for j in range(n-1):
            u = d*(j+.5)+1.03
            for k in range(4):
                w.box(u+k*(d-2.06)/3,.94,.075,.09,1,iron,1.81)
            for h in ([1.28,1.59,1.94] if m.detail else [1.94]):
                m.wire(w.pt(u,h,1.81),w.pt(u+d-2.06,h,1.81),.04,iron)

    elevation(m.wall((E,N),(W,N)),6,False)
    elevation(m.wall((L,S),(E,S)),3,True)

    # Side and court exposures above the precinct, west loft and low bridge.
    for a,b,n,z0,rows,width in [
        ((E,-3.5),(E,21),7,19,6,1.42),
        ((L,-7.4),(L,-30.7),6,27.6,3,2.0),
        ((-12.9,-1.985),(13,-1.985),7,27.6,3,2.05),
        ((E,-7.05),(L,-7.05),5,27.6,3,1.94)]:
        wall=m.wall(a,b)
        for j in range(rows):
            for i in range(n):
                if a == (E,-3.5) and i == 0 and j >= 2:
                    continue  # above the low link, open air
                pane(wall,(i+.5)*wall.length/n,z0+j*3.49,width,1.72,2)
    for a,b,n in [((E,-1.98),(E,11.92),4),((W,11.92),(W,-4.67),4),
                  ((L,-7.05),(L,-30.7),6),((E,-7.05),(L,-7.05),4),
                  ((-12,-1.985),(E,-1.985),6),((.86,-24.8),(5.33,-24.8),1),
                  ((7.88,-24.8),(E,-24.8),2),((E,11.92),(4.88,11.92),2),
                  ((2.3,11.92),(-8.67,11.92),3),((-11.12,11.92),(W,11.92),2)]:
        wall=m.wall(a,b)
        d=wall.length/n
        for i in range(n):
            for z in (40.32,43.42):
                pane(wall,(i+.5)*d,z,d-.65,2.22,3)
    # Roof garden, screened plant, collectors and the narrow south roof light.
    for x in (-9.89,3.59):
        for z in (40.32,43.42):
            pane(m.wall((x+1,14.28),(x-1,14.28)),1,z,1.62,2.22,2)
    for x,r in [(-18.8,-12.1),(-7.8,1.3),(6,13.05)]:
        tier(x,19.83,r,20.48,38.7,39.14,"775648")
        tier(x+.09,19.89,r-.09,20.42,39.14,39.85,"546e49")
    if m.detail:
        for j in range(21):
            x = -18.88+j*1.6
            tier(x,21.82,x+.065,21.89,38.7,39.72,iron)
        for z in (39.21,39.7):
            m.wire((-18.85,21.85,z),(13.15,21.85,z),.037,iron)
        for x in (-15.7,-3.1,8.3):
            tier(x-1.35,15,x+1.35,18.2,38.7,38.78,"96816e")
            for y in (15.3,17.4):
                tier(x-1,y,x+1,y+.48,38.78,39.24,"cfad87")
    for x,r in [(-18.91,-11.3),(-8.49,2.13),(5.06,13.18)]:
        tier(x,7.9,r,11.61,47,47.17,iron,glass("415568"))
        if m.detail:
            for j in range(1,7):
                u=x+(r-x)*j/7
                tier(u,7.9,u+.055,11.61,47.17,47.21,zinc)
    for x in (-16,8):
        tier(x,-.7,x+4,5.45,47,47.09,deck,"748152")
        for y in (-.55,5):
            tier(x,y,x+4,y+.38,47.09,47.68,"526943")
    tier(-18.9,-1.72,13.12,-1.12,47,47.84,"526943")
    for x in (-8.66,2.52):
        tier(x,5.2,x+1.82,7.55,50,50.65,"bcb9a9")
        m.column(x+.91,6.38,50.65,.74,.16,iron,12)
    tier(4.53,-20.41,6.41,-9.84,50,50.19,zinc,glass("374c59"))
    if m.detail:
        for j in range(12):
            y=-20+j*.86
            tier(4.53,y,6.41,y+.07,50.19,50.24,zinc)
        for x in (-2.95,-1.36):
            for j in range(3):
                y=1.12+1.79*j
                tier(x,y,x+1.25,y+1.26,47,48.3,"c9c6b6")
                m.column(x+.62,y+.63,48.3,.48,.13,iron,10)
