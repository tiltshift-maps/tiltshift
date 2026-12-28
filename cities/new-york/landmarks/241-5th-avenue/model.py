"""241 Fifth. X runs back from the avenue, Y points uptown."""
from art import glass, clear_glass, metal, room_window

PLACE = dict(name="241 Fifth", at=[-73.98724888, 40.74422159], angle=-29.41,
             group="building", view=[-3, -1, 35, 18.90, 48, 76],
             detail=52, replace=[[0, 0, 4, 4]])

clay = "aa9586"
silver = metal("dbe1df")
frame = metal("394852")
deck = "c9beb0"


def build(m):
    # Retain the small kinks at the surveyed joins of the three roof faces.
    a, b, c, d = (-13.13,-8.64), (-10.13,-8.60), (7.75,-8.64), (14.27,-8.62)
    e, f, g, h = (14.27,7.16), (7.75,7.14), (-10.10,7.13), (-13.13,7.14)
    m.prism([a,b,c,(13.4,-8.61),d,e,f,g,h], 0, 11.1, clay, cap="8c8581")
    m.prism([a,b,c,f,g,h], 11.1, 47.1, clay, cap=deck)
    # The fifteenth-floor loggia is tucked under the outer skin.
    m.box(-.94,-.13,47.1,15.8,14.43,3.16,frame,top=False)
    m.prism([b,c,f,g],50.26,66.6,silver,cap=deck,bottom=True)
    front, rear = m.wall(h,a), m.wall(c,f)
    south = m.wall(a,c)
    upper = m.wall(g,b)
    flank = m.wall(b,c)
    # Each tall light has a narrow opening leaf and a wider fixed pane.
    def light(w, s, z, width, height, j, high=False, flip=False):
        tint = ("507184","436478","547786")[j%3] if high else ("3c5967","476571","365262")[j%3]
        pane = room_window(tint,*w.pt(s,z))
        w.panel(s,z,width,height,pane,.066)
        if m.detail:
            edge = silver if high else metal("b8b8b1")
            leaf = s + (.19 if flip else -.19)*width
            w.panel(leaf,z,.078,height,edge,.095)
            w.panel(s,z-.055,width+.08,.06,frame,.09)
            if j%3 == 1:
                w.panel(s+(.34 if flip else -.34)*width,z+.8,width*.31,.065,frame,.1)

    # Shop and residential entrance, with a circular vestibule and thin metal hood.
    front.panel(7.89,0,15.73,5.48,"625952")
    for i in range(8):
        s = 1.1+i*1.94
        front.panel(s,.16,1.84,4.64,glass("324f59"),.09)
        front.panel(s,3.25,1.9,.11,frame,.15)
        if m.detail:
            front.box(s-.94,.08,.105,.16,4.83,frame,.12)
    front.box(4.02,3.44,6.65,2.12,.24,frame,1)
    front.box(4.02,3.63,6.73,2.2,.09,silver,1)
    for z,t in ((.02,.13),(2.94,.22)):
        m.column(-13.22,3.12,z,1.26,t,frame,12)
    m.column(-13.22,3.12,.15,1.15,2.79,glass("638084"),12)
    if m.detail:
        for s in (3.3,4.55,10.55,12.42):
            front.box(s,.12,.09,.14,3.09,silver,1.01 if s<5 else .19)
        front.box(11.48,2.81,3.85,.18,.13,frame,.19)

    # Four equal avenue openings framed by terracotta piers.
    for i in range(13):
        z = 5.5+3.2*i
        for j in range(4):
            light(front,2.15+3.82*j,z+.19,2.72,2.75,i+j,flip=j>=2)
            if i>=2: light(rear,2.18+3.8*j,z+.23,2.46,2.64,i+j,flip=j%2)
        if m.detail:
            front.panel(7.88,z,15.72,.042,"796e67",.06)
            if i>=7:
                south.panel(10.45,z,20.77,.05,"89786d",.046)
    for j in range(5):
        s = .35+3.77*j
        front.box(s,5.41,.32,.21,41.59,"b9a89a",.045)
        if m.detail:
            front.panel(s+.21,5.45,.055,41.51,"867669",.115)
    front.box(7.89,46.94,15.76,.36,.19,silver,.10)
    # Opaque pale panels interspersed with staggered lot-line openings.
    for i, row in enumerate(("g.g..p..g.p.g","gp..p..g..pgg","gg.p..g..p..g",
                              "g.g...pg..pgg","gpg..p..g..gg","gg..p..gg.p.g")):
        z = 28.1+i*3.2
        for j, ch in enumerate(row):
            s = .89+1.58*j
            if ch=="g":
                light(south,s,z+.21,1.33,2.72,i+j,flip=j>5)
            if ch=="p":
                south.panel(s,z+.16,1.41,2.81,"d6d6ce",.074)
            if m.detail:
                south.panel(s-.78,z,.042,3.18,"8a7b71",.06)
    for w in (m.wall((-8.84,7.085),(-8.84,-7.345)),
              m.wall((-8.84,-7.345),(6.96,-7.345)),m.wall((6.96,-7.345),(6.96,7.085))):
        for j in range(5):
            light(w,(j+.5)*w.length/5,47.18,w.length/5-.19,2.77,j)
    for w in (upper,flank,rear):
        count = 6 if w is flank else 5
        span = w.length/count
        for i in range(5):
            z = 50.26+i*3.24
            for j in range(count):
                s = (j+.5)*span
                k = (2*i+j)%4
                shift = (-.32,.26,0,.32)[k]
                light(w,s+shift,z+.28,span-(.32 if k==2 else .91),2.66,i+j,True,k%2)
                if m.detail:
                    w.panel(s-span/2+.03,z,.05,3.22,"839298",.055)
            w.box(w.length/2,z,w.length,.19,.105,silver,.055)
    # Glass guards on the terrace and roof, planted troughs along Fifth.
    for w,z in ((front,47.1),(south,47.1),(upper,66.6),(flank,66.6),(rear,66.6)):
        w.panel(w.length/2,z,w.length,1.01,clear_glass("8cabb4"),-.13)
        w.box(w.length/2,z+1,w.length,.09,.079,silver,-.13)
        if m.detail:
            for j in range(1,10):
                w.panel(w.length*j/10,z,.05,1,frame,-.11)
    for j in range(3):
        y = -5.9+j*4.86
        m.box(-12.48,y,47.1,.68,3.3,.53,"786153")
        m.box(-12.48,y,47.63,.6,3.21,.37,"637755")
    # Interlocking service roofs and screen around the fan deck.
    m.prism([(-6.76,2.98),(-5.58,2.93),(-5.6,4.36),(.05,4.38),(.07,4.1),
             (1.35,4.11),(1.39,5.57),(-.09,5.52),(-.14,7.15),(-6.75,7.15)],
            66.6,69.9,"98968e",cap="c2c2bc")
    m.prism([(-5.6,4.36),(-5.55,-.06),(-2.61,-.06),(-2.61,1.73),(.04,1.73),
             (.05,4.38)],66.6,73.4,"a7a29b",cap="d4d5ce")
    m.box(.33,1.89,66.6,3.71,3.29,1.82,"969b98")
    m.column(.32,1.91,68.42,1.36,.23,frame,12)
    m.box(-2.12,-.31,66.6,10.65,.18,1.93,silver)
    m.box(-3.95,-4.15,66.6,5.38,2.58,.32,"ebdfcd")
    m.box(-3.95,-4.15,66.92,4.98,2.21,.09,glass("80959b"))
    if m.detail:
        for i in range(3):
            m.box(.32,1.91,68.66,2.53,.13,.08,silver,i*1.047)
        for y in (-3.5,1.1):
            m.box(10.7,y,11.1,2.3,2.3,1.05,"a6a9a3")
            m.column(10.7,y,12.15,.81,.12,frame,10)
