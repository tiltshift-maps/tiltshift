"""Tenth and West 18th. Origin at the avenue corner, x runs down the side street."""
from art import brick, glass, metal, room_window
from math import cos, sin, pi

D, W, STEP, END, N = 11.06, 8.016, 18.853, 22.942, 6.456
PLACE = dict(name="130 Tenth Avenue", at=[-74.006181101914, 40.7446587248],
             angle=-29.146586, group="building", anchor=[5,4,12.2],
             view=[8,3,6,20.45,60,72], detail=52, replace=[[11.15,3.92,2,2]])

iron = metal("454448")
sage = metal("586056")
trim = "e2d7be"
wine = "73333a"
roof = "b8b5ac"


def sash(w, x, z, width, height, detail):
    pane = room_window("435662", *w.pt(x,z))
    w.panel(x,z-.04,width+.1,height+.08,"493f37")
    w.panel(x,z,width,height,trim,.06)
    w.panel(x,z+.05,width-.1,height-.1,pane,.085)
    if detail:
        w.panel(x,z+height*.49,width,.046,trim,.11)
        w.box(x,z-.11,width+.18,.22,.1,"b39b7b",.065)


def crown(w, count, detail):
    L = w.length
    for z,depth,h,color in [(11.1,.14,.14,sage),(11.24,.1,.56,"888575"),
                            (11.8,.33,.19,sage),(11.99,.46,.13,iron),
                            (12.12,.52,.08,"88897c")]:
        w.box(L/2,z,L,depth,h,color,depth/2)
    for k in range(count):
        x = .19+(L-.38)*k/(count-1)
        w.box(x,11.18,.23,.27,.64,sage,.17)
        if detail:
            w.box(x,11.61,.29,.4,.21,sage,.22)
            for dx in (-.07,.07):
                w.box(x+dx,11.23,.032,.04,.38,"ada68e",.31)
            if k:
                span=(L-.38)/(count-1)
                w.panel(x-span/2,11.34,span-.4,.34,"696959",.12)
                w.panel(x-span/2,11.38,span-.49,.26,"a09b85",.14)


def escape(m):
    for level in range(3):
        z=4.04+level*2.59
        m.box(5.53,-.54,z,3.46,1.08,.085,iron)
        for h in (.16,.88):
            m.box(5.53,-1.06,z+h,3.46,.044,.046,iron)
        for x in (3.84,7.22):
            m.box(x,-.55,z+.88,.045,1.07,.045,iron)
            m.box(x,-1.06,z,.05,.05,.89,iron)
            if m.detail:
                m.beam((x,0,z-.59),(x,-.88,z),.045,iron,4)
        if m.detail:
            for j in range(1,17):
                m.box(3.84+j*.199,-1.06,z+.1,.027,.027,.79,iron)
        if level<2:
            for y in (-.88,-.29):
                m.beam((4.52,y,z),(6.58,y,z+2.59),.055,iron,4)
                if m.detail:
                    m.beam((4.52,y,z+.66),(6.58,y,z+3.25),.024,iron,4)
            if m.detail:
                for j in range(1,12):
                    m.box(4.52+j*2.06/12,-.58,z+j*2.59/12,.18,.63,.04,iron)


def market(w,x,width):
    w.box(x,2.72,width,.41,.13,iron,.2)
    w.box(x,2.5,width,.065,.23,"dfc9a5",.36)
    w.box(x,2.94,width*.78,.11,.56,"ebdbb9",.09)
    w.box(x,2.88,width*.55,.12,.68,"ebdbb9",.1)


def build(m):
    side=m.wall((0,0),(END,0))
    ave=m.wall((0,W),(0,0))
    rear=m.wall((D,0),(D,W))
    m.prism([(0,0),(END,0),(END,N),(STEP,N),(STEP,W),(0,W)],0,3.13,wine,cap=False)
    m.box(D/2,W/2,3.13,D,W,9.07,"e1c390",top=roof,bottom=False)
    m.box(12.164,W/2,3.13,2.208,W,.55,"b19979",top="827973",bottom=False)
    m.prism([(13.268,0),(END,0),(END,N),(STEP,N),(STEP,W),(13.268,W)],
            3.13,6.2,brick("b97558"),cap=roof)
    for i in range(3):
        z=4.16+i*2.59
        for x in (1.38,4,6.63):
            sash(ave,x,z,.97,1.59,m.detail)
        sash(side,5.53,z,.97,1.59,m.detail)
        if i:
            for x in (1.55,4,6.45):
                sash(rear,x,z,.93,1.53,m.detail)
    crown(ave,5,m.detail)
    crown(m.wall((0,0),(D,0)),7,m.detail)
    escape(m)

    ave.panel(.81,0,1.62,3.13,"353539")
    for x,w,z in [(.94,.97,.1),(2.88,1.76,.22),(4.85,.9,.06),(5.78,.9,.06),(7.19,1.34,.22)]:
        ave.panel(x,z,w,2.68-z,"afa699",.055)
        ave.panel(x,z+.065,w-.13,2.55-z,room_window("354751",*ave.pt(x,z)),.09)
        if m.detail:
            ave.panel(x,2.15,w,.056,"b8b6a8",.12)
    side.panel(1.02,.21,1.5,2.42,glass("425364"))
    market(ave,4.82,6.38)
    market(side,1.92,3.8)
    for x in (5.1,9.77,14.13,16.05,17.97):
        side.panel(x,1.19,1.06,1.41,trim)
        side.panel(x,1.27,.93,1.25,"604648",.065)
    for x in (12.21,21.38):
        side.panel(x,0,1.35,2.55,iron)
        side.box(x,2.55,1.48,.33,.18,sage,.14)
    if m.detail:
        for j in range(16):
            side.panel(12.21,.12+j*.147,1.33,.042,"81807c",.07)
        for j in range(10):
            side.box(11.14+j*.225,3.68,.035,.038,.52,iron,-.1)
    side.box(12.17,4.19,2.17,.06,.06,iron,-.1)

    # Recessed round-headed loft opening with two blind flanking arches.
    for x,r in ((13.98,.49),(16.05,1.28),(18.12,.49)):
        side.arch(x,3.44,r*2,2.31,"673e32")
        side.arch(x,3.47,r*2-.16,2.17,"bc805f",.077)
        if m.detail:
            for j in range(15):
                a=pi*(j+.5)/15
                side.box(x+r*cos(a),5.75-r+r*sin(a)-.06,.1,.12,.12,"df9c73",.08)
    side.arch(16.05,3.46,2.18,2.08,room_window("487079",16.05,0,3.46),.11)
    for x in (15.49,16.05,16.61):
        side.panel(x,3.46,.067,1.86,sage,.14)
    side.panel(16.05,4.34,2.18,.07,sage,.15)
    side.box(16.05,3.34,2.64,.21,.12,"999784",.09)
    for x in (19.79,21.76):
        sash(side,x,3.38,.8,1.55,m.detail)
        side.box(x,4.96,1,.14,.16,trim,.05)
    side.panel(20.87,5.53,3.63,.46,iron)
    side.box(18.105,6.06,9.674,.28,.14,sage,.09)

    # Flat membrane roofs, low coping, service rail, hatch and plant.
    for x in (.08,D-.08):
        m.box(x,W/2,12.2,.16,W,.16,"ada797")
    for y in (.08,W-.08):
        m.box(D/2,y,12.2,D-.32,.16,.16,"ada797")
    m.box(2.06,4,12.2,1.29,7.12,.22,iron,top=glass("75848b"))
    for j in range(8):
        m.box(2.8,.5+j,12.2,.05,.05,.86,iron)
        if m.detail:
            m.box(2.06,.5+j,12.42,1.32,.05,.04,iron)
    m.box(2.8,4,13.06,.055,7.1,.05,iron)
    for x,y in ((7.88,6.83),(9.44,6.83),(16.25,6.43),(20.18,4.65)):
        z=12.2 if x<D else 6.2
        m.box(x,y,z,1.28,1.12,.74,"98968a",top="dad7c8")
        m.column(x,y,z+.74,.38,.06,iron,8)
    m.box(16.05,2.6,6.2,2.38,3.26,.18,iron,top=glass("647379"))
    if m.detail:
        for j in range(5):
            m.box(16.05,1+j*.8,6.38,2.4,.055,.05,sage)
        for x in (4.14,8.85):
            m.column(x,7.52,12.2,.1,.76,metal("989890"),8)
