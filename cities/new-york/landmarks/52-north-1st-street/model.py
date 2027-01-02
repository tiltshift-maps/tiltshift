"""North First, in street axes. North First is along the high-Y edge."""
from art import brick, clear_glass, glass, metal, room_window, warm

PLACE = dict(name="50 North 1st Street", at=[-73.96490668, 40.71659576],
             angle=-32.95, group="building", replace=[[0, 0, 4, 4]],
             view=[0, 5, 11, 19.35, 57, -133])

clay = brick("aa6652")
side = brick("ae7963")
ink = metal("383435")
cap = metal("827870")
deck = "c7b399"
tar = "928988"
rail = clear_glass("92b7be")


def build(m):
    # Fold the wall behind the balconies. The outside of the slabs
    # keeps the photogrammetric envelope.
    front = [(-16.14,4.93),(-9.06,4.95),(-9.16,3.86),(-4.73,3.89),
             (2.58,3.89),(2.58,4.2),(9.61,4.2),(9.61,5.88),
             (14.70,5.88),(15.63,16.57),(9.66,16.44),(9.66,17.47),
             (8.66,17.47),(8.66,16.26),(2.84,16.26),(2.84,17.45),
             (-3.35,17.43),(-3.35,16.24),(-9.11,16.24),(-9.11,17.41),
             (-12.27,17.40),(-12.21,16.69),(-15.39,16.66)]
    lower = front.copy()
    lower[0], lower[-1] = (-15.46,4.93), (-14.70,16.66)
    grade = lower[:-4] + [(-9.11,16.68),lower[-1]]
    m.prism(grade,0,3.15,clay,cap=False)
    m.prism(lower,3.15,13.55,clay,cap=False,bottom=True)
    m.prism(front,13.55,18.75,clay,deck,bottom=True)
    rear = [(-16.84,-17.98),(-13.26,-17.98),(-13.27,-17.09),
            (-9.37,-17.09),(-9.37,-18.99),(-3.86,-18.99),
            (-3.86,-17.98),(6.44,-17.98),(6.44,-15.45),(13.67,-15.45),
            (13.66,-7.12),(7.98,-7.12),(7.98,-5.25),(-11.53,-5.25),
            (-11.52,-7.27),(-16.84,-7.27)]
    m.prism(rear,0,18.85,side,deck)
    link = [(-4.73,-5.25),(7.98,-5.25),(7.98,-7.12),(13.66,-7.12),
            (13.66,5.88),(9.61,5.88),(9.61,4.2),(2.58,4.2),
            (2.58,3.89),(-4.73,3.89)]
    m.prism(link,0,3.7,side,tar)
    # Seventh floor wraps the two terrace cuts.
    pent = [(-15.34,5.99),(-9.34,5.99),(-9.34,3.95),(-3.02,3.95),
            (-3.02,5.85),(2.57,5.85),(2.57,4.25),(9.57,4.25),
            (9.57,5.9),(14.64,5.9),(14.69,11.82),(12.30,11.82),
            (12.30,16.43),(9.61,16.4),(9.61,17.4),(8.70,17.4),
            (8.70,11.34),(-9.12,11.34),(-9.12,17.38),(-12.21,17.36),
            (-12.18,16.35),(-14.55,16.35),(-14.55,11.7),(-15.34,11.7)]
    back = [(-16.82,-15.68),(-13.8,-15.68),(-13.8,-17.06),
            (-9.37,-17.06),(-9.37,-14.36),(-3.86,-14.36),
            (-3.86,-17.95),(.44,-17.95),(.44,-13.96),(5.49,-13.96),
            (5.49,-15.42),(9.13,-15.42),(9.13,-12.82),(13.63,-12.82),
            (13.63,-7.14),(7.95,-7.14),(7.95,-5.27),(-11.49,-5.27),
            (-11.49,-7.3),(-16.82,-7.3)]
    m.prism(pent,18.75,22,clay,tar)
    m.prism(back,18.85,22.2,side,tar)
    tower = [(-3.35,11.31),(-1.8,11.31),(-1.8,7.25),(1.47,7.25),
             (1.47,11.31),(2.84,11.31),(2.84,17.45),(-3.35,17.43)]
    m.prism(tower,18.75,24.9,clay,tar)
    m.box(-1.05,-14.04,18.85,2.94,7.83,6.25,side,top=tar)
    m.box(-.3,-6.59,22.2,5.03,2.55,3.6,side,top=tar)

    def pane(w,s,z,width,h,frontage=False):
        assert .24 < width <= w.length and h > .3
        tint = room_window(("527080","65818a","496270")[round(s*7+z)%3],*w.pt(s,z))
        if m.detail or frontage:
            w.panel(s,z,width,h,ink,.036)
        w.panel(s,z+.08,width-.14,h-.16,tint,.08)
        if m.detail:
            w.panel(s,z+.48,width-.14,.047,ink,.11)
            w.box(s,z,width+.04,.15,.07,ink,.055)

    def guard(w,z):
        length = w.length
        assert length > .2
        w.panel(length/2,z,length,.98,rail,0)
        w.box(length/2,z+.97,length,.055,.05,ink)
        for s in (.045,length-.045):
            w.box(s,z,.05,.055,.97,ink)
        if m.detail:
            for j in range(1, int(length/1.3)+1):
                w.panel(j*length/(int(length/1.3)+1),z,.032,.97,cap,.025)

    # Viewed from the street the garage is at right, the lobby by its side.
    for a,b in ((-14.38,-9.43),(-8.96,-3.52),(3.12,8.38)):
        y = 16.24 if b<0 else 16.26
        if a < -10:
            y = 16.68
        w=m.wall((b,y),(a,y))
        width=b-a
        w.panel(width/2,0,width,3.24,ink,.07)
        w.panel(width/2,.06,width-.32,2.94,glass("202731"),.12)
        w.box(width/2,3.16,width+.16,.46,.14,ink,.16)
        if a > -10:
            for j in range(1,5):
                w.box(j*width/5,.08,.09,.19,2.92,ink,.09)
            if a < 0:
                w.panel(width*.80,.02,width*.39,3.05,metal("484044"),.215)
                w.panel(width*.70,2.1,.25,.12,warm("ffd7a1"),.235)
                w.panel(width*.70,1.16,.22,.43,cap,.24)
                w.panel(width*.30,.15,width*.56,2.18,glass("45585a"),.13)
                w.box(width*.30,.15,.08,.13,2.18,ink,.17)
            if m.detail:
                w.panel(width/2,2.38,width-.2,.12,ink,.16)
                w.box(width*.4+.13,.94,.047,.12,.64,cap,.18)
        elif m.detail:
            for j in range(10):
                w.panel(width/2,.25+j*.26,width-.4,.03,ink,.15)

    for sign in (-1,1):
        center,y = (-6.23,16.24) if sign<0 else (5.75,16.26)
        w=m.wall((center+2.86,y),(center-2.86,y))
        for k in range(5):
            z=3.3+3.08*k
            for s in (.91,2.86,4.81):
                pane(w,s,z+.08,1.12,2.78,True)
            depth=.28 if k==0 else 1.16
            m.box(center,y+depth/2,z-.18,5.69,depth,.24,clay,top=cap)
            if k or sign<0:
                guard(m.wall((center+2.84,y+depth),(center-2.84,y+depth)),z+.06)
            if m.detail and k:
                w.panel(2.86,z-.18,5.69,.07,ink,depth+.025)
        m.box(center,y+.58,18.42,5.7,1.16,.33,clay,top=deck)
        guard(m.wall((center+2.84,y+1.16),(center-2.84,y+1.16)),18.75)
        for x,face,levels in [(-13.48,16.68,5),(-11.47,17.4,6),(-9.79,17.41,6)] if sign<0 else [(9.13,17.47,6),(10.95,16.47,6),(13.42,16.53,5)]:
            width=.89 if x==9.13 else 1.19
            for k in range(levels):
                yy=face if k<5 else (17.36 if x<0 else 17.4 if x<10 else 16.42)
                w=m.wall((x+1,yy),(x-1,yy))
                z=3.27+k*3.08
                w.panel(1,z-.23,width,3.08,ink,.027)
                pane(w,1,z+.06,width-.05,2.74,True)

    # Garden elevations and the sheltered faces of the penthouses.
    for ring,indices,n,z in [(front,[0,2,3,5,7],5,3.7),
                             (rear,[0,2,4,6,8,10,12,14],5,3.7),
                             (pent,[0,2,4,6,8,16],1,19),
                             (back,[0,2,4,6,8,10,12,14,16,18],1,19)]:
        for i in indices:
            w=m.wall(ring[i],ring[i+1])
            count=max(1,round(w.length/2.22))
            for j in range(count):
                s=(j+.5)*w.length/count
                if ring is pent and i==16 and abs(w.xy(s)[0])<3.8:
                    continue
                if ring is back and i==6 and w.xy(s)[0]>-2.95:
                    continue
                for k in range(n):
                    pane(w,s,z+3.05*k,1.17,2.39)
    for i in (0,4,8):
        guard(m.wall(rear[i],rear[i+1]),18.85)

    # Condenser banks on the end terraces, with dark fan grilles.
    for x,y,z,n in [(-13.19,8.36,22,3),(13.13,8.4,22,3),
                    (-14.23,-10,22.2,3),(11.28,-9.61,22.2,3),
                    (-.34,14.34,24.9,2)]:
        m.box(x,y,z,2.59,1.25*n,.15,ink)
        for i in range(n):
            for dx in (-.6,.6):
                cy=y+(i-(n-1)/2)*1.25
                m.box(x+dx,cy,z+.15,1.02,1.05,.74,cap,top="c7c6bc")
                if m.detail:
                    m.column(x+dx,cy,z+.89,.38,.06,ink,10)
                    m.column(x+dx,cy,z+.95,.1,.045,cap,6)
                elif z == 24.9:
                    m.box(x+dx,cy,z+.89,.54,.54,.105,ink)
    for x,y,z in [(-7,8.4,22),(6.2,8,22),(-7,-10,22.2),(4,-10,22.2)]:
        m.box(x,y,z,1.1,2.2,.23,cap,top=glass("637178"))
