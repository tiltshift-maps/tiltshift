"""Richmond Hill Apartments. Origin at the park / MacDougal corner."""
from art import ashlar, brick, metal, glass, room_window

PLACE = dict(name="The Richmond Hill", group="building",
             at=[-73.998472840074, 40.732260699056], angle=-32.770504,
             replace=[[6.664, 17.119, 2, 2]],
             frame=390, view=[6.7, 12, 15.4, 19.45, 58, 46])

PLAN = [(0,0),(9.733,0),(16.328,0),(16.188,2.038),(16.153,2.534),
        (15.684,9.336),(9.074,9.336),(9.073,10.777),(12.755,10.777),
        (12.754,26.624),(10.05,26.624),(10.05,29.884),(11.788,29.884),
        (11.788,36.576),(-.003,36.576)]
IRON = metal("373637")
TRIM = "e1cfb6"
SHADE = "957e69"
CROWN = metal("564940")


def build(m):
    m.prism(PLAN, 0, 1.46, ashlar("948e85"), cap=False)
    m.prism(PLAN, 1.46, 5.22, ashlar("cbbba6"), cap=False)
    m.prism(PLAN, 5.22, 28.2, brick("cbb398"), cap="eee8dc")
    front = m.wall((0,0), (16.328,0))
    side = m.wall(PLAN[-1], (0,0))
    alley = m.wall(PLAN[-2], PLAN[-1])
    court = m.wall(PLAN[8], PLAN[9])
    tail = m.wall(PLAN[12], PLAN[13])
    park = [1.85, 3.8, 6.68, 9.65, 12.53, 14.48]
    west = [1.55,3.8,6.1,8.35,10.65,13.8,15.75,17.7,
            20.8,23.05,25.5,27.55,30.55,32.65,35.05]

    # Rustication, narrow recessed courses and the two major belt courses.
    for wall, bays in [(front,park),(side,west),(alley,[1.4,3.45,6,8.3,10.35]),
                       (court,[1.3,3.25,6.65,9,12.5,14.55]),(tail,[1.55,4.9])]:
        street = wall in (front,side)
        length = wall.length
        if street:
            for z,h,d,c in [(1.38,.16,.15,TRIM),(4.92,.14,.18,SHADE),
                            (5.06,.22,.37,TRIM),(20.36,.12,.18,SHADE),
                            (20.48,.18,.29,TRIM),(24.36,.15,.19,TRIM),
                            (27.55,.17,.26,TRIM),(27.72,.48,.42,CROWN),
                            (28.2,.18,.73,IRON),(28.38,.11,.82,CROWN)]:
                wall.box(length/2,z,length,d,h,c,d/2)
            if m.detail:
                for j in range(1,9):
                    wall.panel(length/2,1.49+j*.38,length,.032,SHADE,.022)
                for j in range(1,22):
                    wall.panel(length/2,5.28+j,length,.035,"aa947c",.021)
                for j in range(round(length/.53)):
                    wall.box(.25+j*.53,27.75,.21,.27,.45,"756152",.545)
                for s in (.4,length-.4):
                    for j in range(44):
                        wall.box(s,5.33+j*.5,.77 if j%2 else .62,.115,.45,TRIM,.058)
        for floor in range(7):
            z = 1.84 if not floor else 5.83+(floor-1)*3.74
            h = 2.62 if not floor else 2.28 if floor<5 else 2.02
            for i,s in enumerate(bays):
                if wall is front and not floor and i in (2,3):
                    continue
                if wall is front and not floor:
                    s = (1.42,3.07,0,0,13.26,14.91)[i]
                width = 1.19 if wall is front else 1.04 if street else .94
                pane = room_window(("46535a","53626a","42484d")[(i+floor)%3],
                                   *wall.pt(s,z))
                if m.detail:
                    wall.panel(s,z-.09,width+.22,h+.22,TRIM,.06)
                    wall.panel(s,z-.025,width+.09,h+.08,"57483e",.088)
                    wall.box(s,z-.14,width+.32,.21,.105,TRIM,.109)
                    wall.panel(s,z+h*.53,width,.075,"443c36",.15)
                    if street and floor in (1,5,6):
                        wall.box(s,z+h+.08,width+.31,.18,.13,"decaad",.09)
                wall.panel(s,z,width,h,pane,.12 if m.detail else .065)
    entrance(m,front)
    escape(m,side,6.1)
    roof(m)


def entrance(m,w):
    center = 8.165
    # Stone landing and six risers flanked by paneled piers.
    for j in range(6):
        w.box(center,0,3.75,.305,.24*(6-j),TRIM,1.1925+.305*j)
    w.box(center,0,3.75,1.04,1.44,"c8b49e",.52)
    for sign in (-1,1):
        s = center+sign*2.16
        w.box(s,0,.56,1.46,1.61,"c2ae97",.73)
        w.box(s,1.61,.65,1.51,.16,TRIM,.755)
        rail = center+sign*1.8
        for j in range(6):
            a = w.pt(rail,1.44-j*.24,1.18+j*.305)
            m.wire(a,(*a[:2],a[2]+.94),.033,IRON)
        for h in (.24,.94):
            m.wire(w.pt(rail,1.44+h,1.18),w.pt(rail,.24+h,2.705),.043,IRON)
        w.panel(center+sign*.53,1.45,1.03,2.35,glass("302d29"),.12)
        w.panel(center+sign*.53,1.87,.81,1.75,glass("57584e"),.15)
        w.box(center+sign*.13,2.25,.055,.09,.48,"cca96a",.19)
        w.panel(center+sign*3.18,1.84,1.39,2.62,glass("474849"),.14)
        if m.detail:
            w.panel(center+sign*3.18,3.21,1.39,.085,IRON,.18)
            for j in range(9):
                w.panel(center+sign*.53,1.94+j*.19,.81,.027,"988b79",.18)
        for dx,out in [(1.54,.78),(2.16,.78),(4.06,.25)]:
            x = center+dx*sign
            low = 1.77 if dx==2.16 else 1.44
            if dx==4.06:
                # Engaged outer pilaster, just inside the paired windows.
                x = center+4.02*sign
                out = .26
                m.box(x,-.26,0,.54,.52,1.44,"c2ae97")
            m.column(x,-out,low,.255,.21,TRIM,10)
            m.column(x,-out,low+.21,.21,4.57-low,"a19488",10,upper=.184)
            m.box(x,-out,4.78,.54,.54,.23,TRIM)
            if m.detail:
                for d in (-.18,.18):
                    m.beam((x+d,-out-.26,4.79),(x+d,-out+.22,4.79),.093,TRIM,8)
    w.panel(center,3.84,2.16,.68,glass("494644"),.11)
    w.box(center,5.01,8.8,1.21,.31,"d9c7ad",.605)
    w.box(center,5.32,8.99,1.32,.14,TRIM,.66)


def escape(m,w,s):
    for j in range(5):
        z = 5.53+3.74*j
        w.box(s,z-.13,5.85,1.16,.13,IRON,.58)
        for t in (-2.88,2.88):
            m.wire(w.pt(s+t,z),w.pt(s+t,z+.97,1.12),.04,IRON)
            m.wire(w.pt(s+t,z+.97),w.pt(s+t,z+.97,1.12),.04,IRON)
            m.wire(w.pt(s+t,z-1),w.pt(s+t,z-.1,1.08),.046,IRON)
        m.wire(w.pt(s-2.88,z+.97,1.12),w.pt(s+2.88,z+.97,1.12),.055,IRON)
        count = 24 if m.detail else 6
        for k in range(count+1):
            x = s-2.88+k*5.76/count
            m.wire(w.pt(x,z,1.12),w.pt(x,z+.97,1.12),.027,IRON)
        if j:
            for d in (.35,.95):
                m.wire(w.pt(s-1.6,z-3.74,d),w.pt(s+1.6,z,d),.077,IRON)
            if m.detail:
                for k in range(1,15):
                    x = s-1.6+3.2*k/15
                    w.box(x,z-3.74+3.74*k/15,.24,.65,.058,IRON,.65)


def roof(m):
    # Pale membrane, broad coping on the street sides and inset service house.
    for a,b in zip(PLAN,PLAN[1:]+PLAN[:1]):
        wall = m.wall(a,b)
        street = a[1]==b[1]==0 or a==PLAN[-1]
        d = .64 if street else .17
        wall.box(wall.length/2,28.2,wall.length,d,.59 if street else .38,
                 "cebfaa",-d/2)
    house = [(4.42,23.38),(9.9,23.41),(10.05,26.624),(10.046,28.26),(4.394,28.265)]
    m.prism(house,28.2,32.2,"b0a597",cap="f4efe4")
    m.box(7.3,25.8,32.2,1.71,1.74,.19,"867c6d")
    m.box(7.3,25.8,32.39,1.28,1.31,.21,metal("68615a"))
    for x,y in [(1.15,13.3),(1.15,26.3),(1.15,34.7),(8.8,10.9)]:
        m.box(x,y,28.2,.79,1.14,1.41,brick("998071"))
        m.box(x,y,29.61,.94,1.27,.18,"dccfbe")
        if m.detail:
            for dy in (-.3,.3):
                m.column(x,y+dy,29.79,.18,.12,IRON,8)
    if m.detail:
        for x,y,w,d in [(7,5,11,6),(6,16.7,8,11),(6,32,8,5)]:
            for j in range(2):
                m.box(x,y+(d/2-.19)*(-1)**j,28.2,w,.38,.046,"c0b5a4")
                m.box(x+(w/2-.19)*(-1)**j,y,28.2,.38,d-.76,.046,"c0b5a4")
