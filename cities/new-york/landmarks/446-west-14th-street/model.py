"""John Morrell market building. Local north faces West 14th."""
from art import brick, glass, metal, room_window

PLACE = dict(name="446–448 West 14th Street", group="building",
             at=[-74.00759107, 40.74157909], angle=-28.968,
             replace=[[0, 0, 4, 5]], view=[0, 11.8, 6.5, 20.53, 32, -153], frame=420)

# Footprint in block axes. The covered joint behind the front corner
# reaches the High Line's lower wall. Its projecting trim starts higher.
SURVEY = [(-7.684,-15.5), (7.678,-15.5), (7.684,15.5), (-7.678,15.5)]
IRON = metal("393939")
BRASS = metal("b3946d")
VERDIGRIS = metal("345750")


def build(m):
    west = [(-7.678,15.34), (-7.865,15.34), (-7.88,-15.5)]
    m.prism(SURVEY + west, 0, 13.12, brick("907264"), cap="777575")
    m.box(0,15.39,0,15.35,.24,4.84,"292729")
    m.box(0,15.37,4.84,15.35,.3,8.97,"dec5a4")
    m.box(0,15.37,13.81,15.36,.36,.08,"aa967e")

    def face(x,z,w,h,paint,y=15.58):
        assert min(w,h)>0
        a,b=x-w/2,x+w/2
        m.quad((b,y,z),(a,y,z),(a,y,z+h),(b,y,z+h),paint)

    # Recessed steel lights in three groups, the upper row taller.
    centers = [-5.72,-3.125,-1.875,-.625,.625,1.875,3.125,5.72]
    for z,h in [(4.93,.61),(6.68,1.42),(9.23,2.04)]:
        for x in centers:
            w = 1.25 if abs(x)<4 else 1.36
            m.box(x,15.525,z,w,.07,h,IRON)
            paint = room_window("526469" if x<0 else "495865",x,15.56,z)
            face(x,z+.065,w-.09,h-.13,paint)
            if m.detail and h>1:
                for dx in (-.29,.29):
                    m.box(x+dx,15.585,z+.04,.033,.064,h-.08,metal("83776c"))
                for f in ([.23] if h<2 else [.19,.8]):
                    m.box(x,15.60,z+h*f,w,.06,.042,metal("948270"))
        for x,w in [(-5.72,1.42),(0,7.56),(5.72,1.42)]:
            m.box(x,15.565,z-.1,w,.21,.1,"bba489")
    for sign in (-1,1):
        for x,w in [(4.4,1.28),(7.04,1.23)]:
            m.box(sign*x,15.56,4.84,w,.18,8.98,"ecd5b6")
            if m.detail:
                for i in range(1,8):
                    face(sign*x,4.84+1.13*i,w,.021,"b69e83",15.665)
        x=sign*5.72
        m.box(x,15.53,12.22,.72,.104,.66,"c2a384")
        # Plain faceted escutcheons without insignia.
        for y,r,col in [(15.55,.49,"b49778"),(15.59,.43,"d0b08a")]:
            path=[(x-r,y,12.95),(x+r,y,12.95),(x+.8*r,y,12.28),
                  (x,y,11.88),(x-.8*r,y,12.28)]
            for i in range(1,4):
                m.tri(path[0],path[i],path[i+1],col)
        if m.detail:
            for j in range(4):
                m.beam((x-.51+.34*j,15.5,13.4),(x-.51+.34*j,15.65,13.4),
                       .081,"c3a480",8)
    if m.detail:
        for z in (12.1,12.94):
            face(0,z,7.5,.024,"c1aa90",15.54)
        for i in range(3):
            for x in (-2.6,-.1,2.4):
                face(x+.63*(i%2),11.28+.84*i,.023,.8,"c7b094",15.54)

    # Bronze shopfront, wide display panes and two narrower side doors.
    for x,w in [(-5.55,2.05),(0,7.42),(5.55,2.05)]:
        m.box(x,15.53,.06,w,.1,3.05,BRASS)
        widths = [w/2,w/2] if x else [2.65,1.06,1.06,2.65]
        a=x-w/2
        for span in widths:
            mid=a+span/2
            face(mid,.17,span-.088,2.8,room_window("35454c",mid,15.6,.17),15.6)
            if m.detail:
                m.box(mid,15.61,.67,span-.08,.07,.056,BRASS)
                if span<1.2:
                    m.box(mid,15.63,1.05,.055,.12,.68,BRASS)
            a+=span
        if m.detail:
            m.box(x,15.61,3.07,w+.12,.19,.13,metal("d4be93"))
    if m.detail:
        for x in (-4.09,4.11):
            m.box(x,15.59,1.26,.56,.18,.82,BRASS)
            face(x,1.32,.46,.69,"444040",15.7)

    # Suspended loading canopy with stepped fascia and five radial ties.
    m.box(0,17.22,4.22,15.24,3.62,.23,VERDIGRIS)
    m.box(0,17.24,4.45,15.32,3.72,.11,metal("53746a"))
    for x in (-7,-4.4,0,4.4,7):
        m.beam((x,15.56,5.91),(x,18.9,4.48),.043,IRON,6)
        m.beam((x,15.49,5.91),(x,15.77,5.91),.164,IRON,8)
        if m.detail:
            m.box(x,17.23,4.06,.13,3.54,.18,IRON)
    if m.detail:
        for i in range(16):
            m.box(-7.2+i*.96,17.27,4.56,.044,3.56,.048,metal("66857a"))
        for i in range(3):
            m.box(0,19.037,4.25+.068*i,15.23,.047,.026,metal("213d39"))

    roof(m)


def roof(m):
    # Open terrace at the street end, covered spine down the middle.
    for x in (-7.54,7.54):
        m.box(x,-.16,13.12,.24,30.67,.74,"a49385")
    m.box(0,-15.37,13.12,14.84,.24,.76,"998b7d")
    for x,y,w,d,h in [(-6.02,2.46,3,7.4,20),(5.19,-10.45,3.34,6.3,19.1),
                      (5.62,.04,3.8,4.7,18.3)]:
        m.box(x,y,13.12,w,d,h-13.36,metal("827e74"))
        m.box(x,y,h-.24,w+.08,d+.08,.24,"b6b1a6")
        if m.detail:
            m.box(x,y+d/2,h-1.56,w*.69,.1,1.08,IRON)
            for i in range(6):
                m.box(x,y+d/2+.055,h-1.5+.16*i,w*.66,.04,.056,metal("918f87"))

    # Two shallow glass pitches and a raised ridge, dark structural ribs.
    left,right=-4.41,3.39
    ridge=(left+right)/2
    m.box(ridge,-2,13.12,7.8,23,2.56,glass("405257"))
    for x in (left,right):
        a,b=sorted((x,ridge))
        za,zb=(15.68,16.4) if x==left else (16.4,15.68)
        m.quad((a,-13.5,za),(b,-13.5,zb),(b,9.5,zb),(a,9.5,za),glass("536a71"))
        for i in range(11 if m.detail else 6):
            y=-13.5+i*(2.3 if m.detail else 4.6)
            m.beam((x,y,15.68),(ridge,y,16.4),.065,IRON,4)
        m.box(x,-2,15.59,.13,23,.16,IRON)
        if m.detail:
            for f in (.33,.66):
                m.box(x+(ridge-x)*f,-2,15.67+.72*f,.056,23,.053,IRON)
    for y in (-13.5,9.5):
        m.tri((left,y,15.68),(right,y,15.68),(ridge,y,16.4),glass("405257"))
    m.box(ridge,-2,16.35,.16,23.12,.13,IRON)

    # Terrace furniture and flagstaff.
    m.column(0,15.06,13.12,.047,6.48,metal("978771"),6)
    for i in range(5):
        x=-5.4+i*2.7
        m.column(x,12.45,13.12,.13,.71,IRON,6)
        m.column(x,12.45,13.83,.52,.09,"d1b894",8)
        for s in (-1,1):
            m.box(x+s*.88,12.45,13.12,.49,.65,.5,"aa5544")
            if m.detail:
                m.box(x+s*1.08,12.45,13.62,.09,.65,.4,"954531")
