"""Chelsea Crossing, north-west corner of W 22nd and Eighth."""
from art import brick, glass, metal, room_window

PLACE = dict(name="301 West 22nd Street · 237–247 Eighth Avenue",
             at=[-73.99914046, 40.74493196], angle=-28.3060655,
             group="building", view=[2, -2, 10.8, 19.58, 59, -12],
             replace=[[0, 0, 1, 1]])

# NYC outline in block axes, starting at the west lip of the deep court.
PLAN = [(-13.289,-12.547), (-2.4,-12.547), (-2.399,1.725),
        (1.811,1.725), (1.81,-12.547), (13.253,-12.547),
        (13.255,13.208), (4.117,13.208), (4.116,6.611),
        (3.361,5.996), (-3.121,5.996), (-4.231,6.734),
        (-4.231,8.127), (-3.8,8.127), (-3.8,13.208), (-13.287,13.208)]
STONE = "e5d6bc"
IRON = metal("292a32")
SASH = "463834"
ROOF = "c5c0b4"


def windows(m, wall, bays, street=False):
    for floor in range(5):
        for s, width in bays:
            short = width < .78
            z = 6.08 + floor*3.39 + (.46 if short else 0)
            h = 1.45 if short else 2.15
            assert .45 < width <= min(2*s, 2*(wall.length-s))
            pane = room_window("526171" if street else "536069", *wall.pt(s,z))
            wall.panel(s,z,width,h,pane,.055)
            if width > 1.5:
                wall.panel(s,z,.10,h,SASH,.09)
            if m.detail:
                wall.panel(s,z-.065,width+.14,h+.15,SASH,.026)
                wall.panel(s,z+h*.47,width,.062,SASH,.12)
                if street:
                    wall.box(s,z-.12,width+.21,.19,.12,STONE,.06)
                    wall.panel(s,z+h+.09,width+.2,.21,"803e31",.04)
                    if width > 1.5 and floor != 4:
                        wall.panel(s,z+h+.085,.19,.32,STONE,.08)


def escape(m, wall, s):
    def rail(a,b,r=.03):
        m.wire(wall.pt(*a),wall.pt(*b),r,IRON)
    for i in range(5):
        z = 5.41+i*3.39
        wall.box(s,z-.13,3.99,1.03,.13,IRON,.49)
        for side in (-1,1):
            x = s+side*1.96
            rail((x,z+.93,0),(x,z+.93,.98))
            rail((x,z-.12,.93),(x,z-.62,0),.048)
            if m.detail:
                for j in range(1,5):
                    rail((x,z,j*.19),(x,z+.93,j*.19),.016)
        rail((s-1.96,z+.93,.98),(s+1.96,z+.93,.98),.044)
        n = 22 if m.detail else 4
        for j in range(n+1):
            x = s-1.96+3.92*j/n
            rail((x,z,.98),(x,z+.93,.98),.032 if j%2==0 else .018)
        if i:
            for d in (.2,.85):
                rail((s-.83,z-3.39,d),(s+.83,z,d),.075)
            if m.detail:
                for j in range(1,14):
                    x, y = s-.83+1.66*j/14, z-3.39+3.39*j/14
                    rail((x,y,.2),(x,y,.85),.047)
    for x in (s-.37,s+.17):
        rail((x,3.86,1),(x,6.34,1))
    for j in range(8):
        rail((s-.37,3.98+.3*j,1),(s+.17,3.98+.3*j,1),.023)


def shop(m,w,start,end,color,door):
    span = end-start
    s = (start+end)/2
    assert span > 2 and start >= 0 and end <= w.length
    w.panel(s,.12,span-.08,4.65,"453933",.035)
    for i in range(3):
        x = start+span*(i+.5)/3
        sill = .21 if door == i else .67
        w.panel(x,sill,span/3-.115,3.36-sill,glass("354952"),.08)
        if m.detail:
            w.panel(x,2.64,span/3-.115,.078,"b39b75",.124)
            if i == door:
                w.box(x+.32,1.18,.05,.14,.58,STONE,.1)
    if color:
        # Quarter barrel canopy with solid ends and hanging valance.
        profile = [(0,4.64),(.56,4.54),(.98,4.21),(1.15,3.78),(1.15,3.32)]
        for (d,h),(e,k) in zip(profile,profile[1:]):
            m.quad(w.pt(start,k,e),w.pt(end,k,e),w.pt(end,h,d),w.pt(start,h,d),color)
            for x in (start,end):
                m.tri(w.pt(x,3.32),w.pt(x,k,e),w.pt(x,h,d),color)
    else:
        w.box(s,3.42,span-.09,.23,1.06,"79573d",.095)


def build(m):
    walls = [m.wall(p,PLAN[(i+1)%len(PLAN)]) for i,p in enumerate(PLAN)]
    m.prism(PLAN,0,5.26,"d5c8b4",cap=False)
    m.prism(PLAN,5.26,22.9,brick("a85b46"),cap=ROOF)
    for i,w in enumerate(walls):
        if i == 6:
            continue
        mid = w.length/2
        w.box(mid,22.9,w.length,.21,.48,brick("884d3f"),-.105,top=STONE)
        if i in (0,4,5):
            for z,d,h in [(5.13,.21,.23),(19.46,.12,.18),(21.96,.22,.52)]:
                w.box(mid,z,w.length,d,h,STONE,.4*d)
            if m.detail:
                w.box(mid,22.49,w.length,.39,.14,"f1dfc2",.16)
                w.box(mid,5.35,w.length,.31,.1,"ab9377",.13)
                for j in range(int(w.length/.38)):
                    w.box(j*.38+.19,22.64,.16,.22,.18,"794434",.095)
    for index in (0,4):
        w = walls[index]
        c = w.length/2
        windows(m,w,[(1.96,1.91),(c-1.13,.94),(c+1.13,.94),(w.length-1.96,1.91)],True)
        escape(m,w,c)
    avenue = walls[5]
    windows(m,avenue,[(1.48,1.03),(3.98,1.02),(6.12,.67),(8.16,1.01),
                      (10.75,1.94),(14.43,1.98),(18.18,1.88),(20.98,1.02),
                      (23.9,1.96)],True)
    escape(m,avenue,19.43)
    for i in (1,3):
        windows(m,walls[i],[(s,1.04) for s in (1.5,4.52,7.7,10.57,12.93)])
    for i in (7,9,13,15):
        w = walls[i]
        count = 9 if i == 15 else 2
        windows(m,w,[(w.length*(j+.5)/count,1.1) for j in range(count)])
    for s in (1.9,4.45,6.88,9.13):
        walls[0].panel(s,1.1,1.36,2.68,glass("464849"),.045)
        if m.detail:
            for j in range(8):
                walls[0].panel(s-.59+j*.17,1.07,.04,2.75,IRON,.095)
    entry = walls[2]
    entry.panel(2.1,.1,2.49,3.87,glass("293942"),.06)
    entry.box(2.1,3.94,3.1,1.32,.23,IRON,.62)
    for x in (.78,2.1,3.42):
        entry.box(x,.05,.15,.24,3.89,IRON,.08)
    shop(m,walls[4],5.02,walls[4].length,"087367",None)
    for a,b,color,door in [(0,5.77,"087367",0),(5.77,10,"973f37",1),
                           (10,14.32,"25614e",2),(14.32,18,None,0),
                           (18,21.76,"453b40",1),(21.76,25.75,None,2)]:
        shop(m,avenue,a,b,color,door)
    # Join the two curved cloth runs over the corner door.
    x, y = PLAN[5]
    for u,v in [((0,-1),(.707,-.707)), ((.707,-.707),(1,0))]:
        def edge(d,z,direction):
            return (x+d*direction[0],y+d*direction[1],z)
        m.tri(edge(.56,4.54,u),edge(.56,4.54,v),(x,y,4.64),"087367")
        for d,h,e,k in [(.56,4.54,.98,4.21),(.98,4.21,1.15,3.78),(1.15,3.78,1.15,3.32)]:
            m.quad(edge(e,k,u),edge(e,k,v),edge(d,h,v),edge(d,h,u),"087367")
    # CityGML upper face. Paired low skylight banks flank the inner court.
    m.box(7.28,-9.96,22.88,6.54,3.31,3.45,brick("7c5142"),top="625f5e")
    m.box(7.28,-9.96,26.33,6.69,3.46,.17,metal("504c4b"))
    if m.detail:
        m.box(5.43,-8.28,22.91,1.21,.12,2.42,metal("464748"))
        for j in range(6):
            m.box(9.31,-11.64,24.35+j*.13,1.33,.13,.08,IRON)
    for x in (-5.21,4.52):
        m.box(x,.53,22.89,4.04,1.83,.64,"78746d",top=IRON)
        for j in range(4):
            m.box(x-1.47+j*.98,.53,23.53,.86,1.57,.11,glass("859398"))
    for x,y in [(-11.63,-8.4),(-10.9,1.6),(-6.45,-4.3),(9.8,2.4)]:
        m.box(x,y,22.88,.89,1.43,1.52,brick("865545"),top="594941")
        if m.detail:
            for dy in (-.34,.34):
                m.column(x,y+dy,24.4,.23,.38,metal("635854"),8)
