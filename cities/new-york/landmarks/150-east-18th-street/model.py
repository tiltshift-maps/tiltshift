"""150 East 18th. Local X follows the cross street toward Third Avenue."""
from art import brick, glass, metal, room_window, warm

PLACE = dict(name="150 East 18th Street", at=[-73.98591003, 40.73579502],
             angle=-29.101, group="building", replace=[[0, 0, 3, 3]],
             view=[1, 4, 19, 18.82, 55, -121], detail=52)

BUFF = brick("c5a483")
SILL = "ded4c2"
IRON = metal("433e3b")
ZINC = metal("a5a4a0")
# Split along the step in the two roof surveys.
WEST = [(-33.742,-3.979),(-29.974,-3.979),(-29.974,-7.954),
        (-3.58,-7.954),(-3.58,-.94),(-4.542,-.94),(-4.542,7.945),(-33.742,7.945)]
EAST = [(-3.58,-7.954),(.725,-7.954),(.725,-14.60),(22.959,-14.60),
        (22.959,-11.063),(25.26,-11.063),(25.26,10.773),(21.687,10.773),
        (21.687,13.272),(-4.542,13.272),(-4.542,-.94),(-3.58,-.94)]


def build(m):
    for ring, h, roof in [(WEST,35.9,"57565a"),(EAST,38.6,"908780")]:
        m.prism(ring, 0, h, BUFF, roof)
        for w in m.walls(ring):
            if w.length > 1:
                w.box(w.length/2, h-.12, w.length-.04, .26, .28, SILL)

    # Dark bronze picture windows with double-hung lights either side.
    def stack(a, b, bays, rows=13, street=False, first=0):
        wall = m.wall(a,b)
        for j,(s,width) in enumerate(bays):
            assert width > .65 and width/2 < s < wall.length-width/2
            for f in range(first,rows):
                z = 4.10 + f*2.63
                tint = ("627582","4d606e","74828a","586977")[(j*7+f*5+f*j)%4]
                pane = room_window(tint,*wall.pt(s,z))
                if not m.detail:
                    wall.panel(s,z,width,1.61,pane,.065)
                    continue
                wall.panel(s,z-.055,width+.12,1.74,IRON,.04)
                wall.panel(s,z,width,1.57,pane,.085)
                if width>2:
                    for sign in (-1,1):
                        wall.panel(s+sign*width*.19,z,.09,1.58,IRON,.13)
                        if street:
                            wall.panel(s+sign*width*.345,z+.68,width*.30,.072,IRON,.14)
                    ac = s + (-1 if j%2 else 1)*(width/2-.36)
                    wall.panel(ac,z-.53,.79,.46,ZINC,.05)
                    wall.panel(ac,z-.48,.69,.36,"383639",.11)
                else:
                    wall.panel(s,z,.085,1.58,IRON,.13)
                if street:
                    wall.panel(s,z-.095,width+.15,.08,SILL,.16)

    def regular(a,b,count,rows=13,street=False,first=0):
        run=m.wall(a,b).length/count
        stack(a,b,[((i+.5)*run,min(2.97,run*.67)) for i in range(count)],rows,street,first)

    stack(EAST[5],EAST[6],[(1,.89),(3.43,2.52),(7.31,2.94),(11.47,2.94),
                           (15.61,2.94),(19.66,2.94)],street=True)
    regular(EAST[8],EAST[9],6,street=True)
    regular(EAST[9],WEST[6],2,street=True)
    stack(WEST[6],WEST[7],[(2.05,2.83),(6.22,1.9),(10.05,2.9),(14.45,2.9),
                            (18.87,2.9),(23.08,1.89),(27,2.85)],12,True)
    regular(WEST[7],WEST[0],3,12)
    regular(WEST[1],WEST[2],1,12)
    regular(WEST[2],WEST[3],6,12)
    regular(EAST[0],EAST[1],1)
    regular(EAST[1],EAST[2],2)
    regular(EAST[2],(7.1,-14.6),2,first=2)
    regular((7.1,-14.6),(11,-14.6),1,first=4)
    regular((11,-14.6),EAST[3],3,first=5)
    regular(EAST[3],EAST[4],1,first=5)
    regular(EAST[6],EAST[7],1)

    # Open corner balconies wrap to the avenue. Each deck has two free edges.
    m.box(23.348,11.703,0,3.322,1.86,3.18,"867468")
    for f in range(13):
        z=3.18+2.63*f
        m.box(23.348,11.703,z,3.322,1.86,.19,SILL)
        for a,b in [((21.69,12.55),(24.93,12.55)),((24.93,12.55),(24.93,10.78))]:
            w=m.wall(a,b)
            for i in range(3):
                m.wire(w.pt(i*w.length/2,z+.17),w.pt(i*w.length/2,z+1.21),.035,"d8d3c9")
            for rise in ([.41,.66,.92,1.21] if m.detail else [.68,1.21]):
                m.wire(w.pt(0,z+rise),w.pt(w.length,z+rise),.035,"e4dfd4")

    # Garage mouth, shops and their corner return.
    for a,b,count in [(EAST[5],EAST[6],9),((25.009,12.633),(21.687,12.633),2),
                      (EAST[8],(9,13.272),5)]:
        w=m.wall(a,b)
        size=w.length/count
        assert size>.5
        w.box(w.length/2,2.59,w.length,.42,.48,IRON)
        for i in range(count):
            s=(i+.5)*size
            if a==EAST[5] and i<2:
                w.panel(s,.04,size-.04,2.49,"37363a",.06)
                if m.detail:
                    for k in range(7):
                        w.panel(s,1.68+k*.12,size-.07,.04,ZINC,.11)
            else:
                w.panel(s,.19,size-.1,2.4,glass("344c55"),.06)
                if m.detail:
                    w.panel(s,2,size-.08,.08,ZINC,.11)
                    w.panel(s,.19,.07,2.37,IRON,.12)
    # Entrance in the recessed west range, looking north.
    m.box(-9.1,8.04,0,8.85,.28,3.08,SILL)
    m.box(-7.55,8.2,0,4.45,.16,2.94,IRON)
    for x in (-9.08,-8.06,-7.04,-6.02):
        m.box(x,8.30,.12,.92,.08,2.54,glass("394951"))
    m.box(-9.04,9.33,2.91,8.98,3.08,.42,IRON)
    for x in (-12.98,-5.12):
        m.box(x,10.43,0,.34,.34,2.91,SILL)
    for x in (-10.45,-10.99,-11.53):
        m.box(x,8.22,2.08,.23,.22,.23,warm("ffe3a8"))
    for a,b,n in [((-13.7,7.945),WEST[7],5),((9,13.272),EAST[9],3)]:
        w=m.wall(a,b)
        w.row(n,.75,1.67,2.55,glass("485966"))
        w.box(w.length/2,.04,w.length-.35,.96,.55,"ad9783",.42)
        w.box(w.length/2,.59,w.length-.57,.72,.39,"59653e",.46)

    # Survey headhouses and water tower. The square curb surrounds a round tank.
    m.box(-20.73,-.98,35.9,3.23,4.58,4.7,"81736a",top="c7c3b8")
    m.box(2.21,-1.8,38.6,4.4,2.74,2.6,"998a7c",top="d6d2c7")
    house=[(4.5,-.19),(6.2,-.19),(6.2,-3.2),(9.1,-3.2),(9.1,-7.03),
           (11.8,-7.03),(11.8,1.54),(9.18,1.54),(9.18,.89),(4.5,.89)]
    m.prism(house,38.6,43,"937967","625e5d")
    m.box(6.05,4.06,38.6,6.26,6.26,4.65,BUFF,top="494345")
    m.column(6.05,4.06,43.25,2.61,3.85,"a67c56",20)
    m.column(6.05,4.06,47.1,2.75,1.1,"c9aa83",20,upper=.13)
    if m.detail:
        for z in (43.53,44.21,45.0,45.92,46.87):
            m.column(6.05,4.06,z,2.65,.075,IRON,20,cap=False)
    for x,y,z in [(-29,3,35.9),(-14,-4,35.9),(-8,2,35.9),(15,7,38.6),
                  (16,2,38.6),(17,-4,38.6),(4,-10,38.6),(0,9,38.6)]:
        m.box(x,y,z,1.36,1.09,.69,ZINC)
        if m.detail:
            m.column(x,y,z+.69,.41,.12,IRON,10)
