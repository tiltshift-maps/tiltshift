"""265 Wythe, from the narrow end around the corner onto Grand."""
from art import metal, glass, room_window

A = (4.97087, 13.03800)
D = (-11.96501, -7.19591)
C = (-.15746, -11.57566)
B = (10.45817, 10.78673)
PLAN = [A, D, C, B]
PLACE = dict(name="265 Wythe Avenue", group="building", at=[-73.96416049, 40.71585983],
             angle=0, view=[-1, -1, 10.6, 19.76, 61, 65], replace=[[0, 0, 2, 2]],
             buildingCut=[[C, (5.845, 1.072), (5.74, 1.105), (-.25, -11.535)]])

skin = metal("e3e5e2")
rib = metal("c2c8ca")
edge = metal("f6f4ed")
steel = metal("787f81")
shadow = "51585d"
deck = "a39385"
roof = "69686a"


def build(m):
    wy, grand, back, end = m.walls(PLAN)

    def window(w, s, z, width, height, panes=1, color="496074", shop=False):
        light = glass(color) if shop else room_window(color, *w.pt(s, z))
        w.box(s, z, width, .075, height, shadow, .032)
        w.panel(s, z+.085, width-.16, height-.16, light, .081)
        if m.detail:
            w.box(s, z-.035, width+.08, .18, .075, edge, .08)
            w.panel(s, z+height-.12, width-.05, .065, steel, .092)
            for side in (-1, 1):
                w.panel(s+side*(width/2-.045), z+.05, .05, height-.1, rib, .093)
        for i in range(1, panes):
            w.box(s+width*(i/panes-.5), z+.045, .07, .055, height-.09, rib, .084)

    def flutes(w, start, stop, z, top):
        if m.detail:
            for i in range(round((stop-start)/.185)):
                s = start+.185*i
                m.quad(w.pt(s,z), w.pt(s+.054,z,.029),
                       w.pt(s+.054,top,.029), w.pt(s,top), rib)

    def rail(w, left, right, z, out=-.10, h=1.02):
        n = max(2, round((right-left)/1.48))
        for i in range(n+1):
            w.box(left+(right-left)*i/n, z, .052, .052, h, steel, out)
        w.box((left+right)/2, z+h, right-left+.06, .075, .065, steel, out)
        if m.detail:
            for f in (.27,.52,.77):
                w.box((left+right)/2, z+h*f, right-left, .035, .031, steel, out)

    def recess(w, s, width, depth):
        l, r = s-width/2, s+width/2
        return [w.xy(l), w.xy(l,-depth), w.xy(r,-depth), w.xy(r)]

    # The lobby steps in from Wythe. Grand has two separate shop fronts.
    lobby = recess(wy, 10.6, 4.15, .84)
    m.prism([A,*lobby,D,C,B], 0, 4.28, skin, cap=False)
    m.cap(lobby, .055, deck)
    door = m.wall(*lobby[1:3])
    window(door, 1.31, .06, 2.26, 3.13, 3, "354958", True)
    door.box(3.38, .06, 1.35, .075, 3.13, "d3d1cb", .027)
    wy.box(3.32, 0, 3.56, .11, 3.02, rib, .045)
    for s in (16.95, 22.95):
        window(wy, s, 1.31, 3.32, 1.52, 1, "304154", True)
    for s in (3.29,9.38):
        window(grand, s, .08, 5.64, 3.16, 3, "293e48", True)
        if m.detail:
            grand.box(s, 3.27, 5.7, .22, .09, steel, .1)
            grand.box(s+1.06, .92, .054, .105, .86, edge, .125)
    flutes(wy, .06, 8.48, 0, 4.28)
    flutes(wy, 12.76, 26.3, 0, 4.28)
    flutes(grand, .08, 12.52, 0, 4.28)

    # Continuous floor plates with two stacks of deeply shaded loggias.
    bays = [(2.37,3.02),(6.64,1.68),(15.79,1.64),(19.47,1.68),(23.74,3.27)]
    for i in range(3):
        z = 4.28+i*3.35
        m.prism(PLAN, z, z+.22, skin, cap=deck, bottom=True)
        ring = [A]
        for w, s, width, depth, split in [(wy,10.92,5.27,1.53,4),(grand,9.76,4.53,1.66,3)]:
            if i:
                notch = recess(w,s,width,depth)
                ring.extend(notch)
                window(m.wall(*notch[1:3]),width/2,z+.23,width-.19,2.53,split,"354756")
                w.box(s,z+.22,width,.18,.44,skin,-.15)
                rail(w,s-width/2+.08,s+width/2-.08,z+.66,-.15,.64)
            else:
                for side in (-1,1):
                    window(w,s+side*width*.243,z+.78,1.62,1.71)
            ring.append(w.b)
            flutes(w,.07,w.length-.09,z,z+.22)
            flutes(w,.07,s-width/2-.08,z+.22,z+3.35)
            flutes(w,s+width/2+.08,w.length-.09,z+.22,z+3.35)
        m.prism([*ring,B], z+.22, z+3.35, skin, cap=False)
        for j,(s,width) in enumerate(bays):
            window(wy,s,z+.76,width if j or i!=2 else 1.65,1.78,
                   2 if width>3 and (j or i!=2) else 1, ("51677a","42596a","627584")[(j+i)%3])
        for s in (1.47,3.74,6.01):
            window(grand,s,z+.77,1.56,1.75)
        window(end,4.63,z+.76,1.55,1.75)
        if i<2:
            window(end,1.66,z+.26,2.31,2.46,2)
            end.box(1.66,z+.10,2.82,1.15,.16,shadow,.55)
            rail(end,.30,3.02,z+.26,1.055)
            for s in (.30,3.02):
                rail(m.wall(end.xy(s),end.xy(s,1.055)),0,1.055,z+.26,0)
        if i==2:
            for s in (4.25,8.1,18.6,21.35):
                window(back,s,z+.88,1.42,1.53)
    # Terrace setbacks parallel to each street. The spine rises on the east.
    fifth = [(6.5726,12.3809),(-8.7222,-5.8923),(.8542,-9.4445),B]
    sixth = [(8.2228,11.7038),(-5.634,-4.8513),(1.7368,-7.5853),B]
    for j,(base, upper, z) in enumerate(((PLAN,fifth,14.33),(fifth,sixth,17.68))):
        m.prism(base,z,z+.19,edge,cap=deck,bottom=True)
        front, south, east, north = m.walls(base)
        for w in (front,south):
            rail(w,.2,w.length-.18,z+.19)
        m.prism(upper,z+.19,z+3.35,"b7b7b4",cap=False)
        front,south,east,north = m.walls(upper)
        count = 6-j
        pitch = (front.length-1.25)/count
        for k in range(count):
            window(front,.625+(k+.5)*pitch,z+.25,pitch-.28,2.53,2,"435462")
        for k in range(2):
            window(south,south.length*(.27+.46*k),z+.25,south.length*.41,2.48,2)
        for s in (2.6,5.4,east.length-4.04):
            window(east,s,z+.93,1.65,1.59)
    m.prism(sixth,21.03,21.19,rib,cap=roof,bottom=True)
    front,south,east,north = m.walls(sixth)
    for w in (front,south,east,north):
        w.box(w.length/2,21.19,w.length,.14,.2,edge,-.08)
    # Raised roof access with a pale-edged divided light and condenser bank.
    east.box(9.8,21.19,3.75,3.5,2.14,steel,-2.04)
    east.box(9.8,23.33,3.93,3.68,.14,edge,-2.04)
    east.box(9.8,23.47,3.44,3.21,.06,roof,-2.04)
    for s in (9.1,10.5):
        east.box(s,23.53,1.08,2.84,.10,glass("82949c"),-2.04)
    for i in range(3):
        for j in range(2):
            s = east.length-1.1-i*1.16
            out = -.77-j*1.02
            east.box(s,21.19,.91,.81,.77,rib,out)
            if m.detail:
                m.column(*east.xy(s,out),21.96,.31,.05,shadow,10)
