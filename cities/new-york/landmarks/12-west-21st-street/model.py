"""Buchman & Fox loft front. The street is at positive local Y."""
from art import circle, ashlar, brick, metal, glass, room_window

PLACE = dict(name="12 West 21st Street", at=[-73.99165452, 40.7405209],
             angle=-28.95, group="building", replace=[[0, 0, 3, 3]],
             view=[0, 12, 24, 19.38, 20, -152], frame=340)

stone = ashlar("d4c1a6")
pale = "ead9bc"
buff = brick("cfb899")
iron = metal("504745")
bronze = metal("8e7860")
shadow = "60534a"
rim = metal("8f9493")
deck = "dedbd0"


def build(m):
    # Preserve the two survey edges, closing the centimetre seam against No. 4.
    m.prism([(-7.57,-12.72),(7.60,-12.71),(7.61,12.72),(-7.57,12.71)],
            0,45.93,brick("a66d56"),cap=deck)
    f = m.wall((0,12.72),(-1,12.72))
    back = m.wall((0,-12.72),(1,-12.72))
    west = m.wall((-7.57,0),(-7.57,-1))

    def strip(s,z,w,h,c,out=.2):
        assert min(w,h,out) > 0
        f.box(s,z,w,out+.04,h,c,out/2-.02)

    def pane(w,s,z,b,h,idx,depth,split=True):
        assert min(b,h) > .25
        tint = room_window(("526876","465967","627581","455563")[idx%4],
                           *w.pt(s,z))
        w.panel(s,z,b,h,tint,depth)
        if m.detail:
            w.panel(s,z+h*.54,b,.078,iron,depth+.035)
            if split:
                w.panel(s,z,.068,h,iron,depth+.063)

    # The stone facing and brick pilasters stand proud of the dark sash.
    strip(0,0,15.13,9.52,stone,.09)
    strip(0,9.52,15.12,37.37,buff,.10)
    for z,h,d in [(5.24,.25,.38),(9.23,.22,.37),(9.45,.17,.54),
                  (34.32,.26,.36),(37.96,.17,.27),(46.69,.21,.33)]:
        strip(0,z,15.15,h,pale,d)
        if m.detail:
            strip(0,z-.095,15.08,.095,bronze,d-.054)

    # Recessed central shop, glazed lobby on the left, louvered service entry.
    strip(0,0,6.24,4.48,iron,.15)
    for i,s in enumerate((-2.44,-1.02,1.02,2.44)):
        b = .97 if i in (0,3) else 1.69
        f.panel(s,.14,b,4.19,glass("394e57"),.18)
        if m.detail:
            f.panel(s,.17,b,.19,bronze,.21)
    strip(0,3.29,6.18,.18,iron,.24)
    for s in (-5.4,5.4):
        strip(s,0,2.17,3.75,iron,.16)
        f.panel(s,.06,1.96,3.54,glass("64808b") if s<0 else shadow,.195)
        strip(s,3.04,2.22,.14,pale,.29)
        strip(s,.05,.09,2.98,iron,.24)
        for j in (-1,1):
            strip(s+j*1.17,0,.18,3.61,pale,.30)
            strip(s+j*1.47,4,.29,1.21,stone,.34)
            if m.detail:
                strip(s+j*1.47,4.87,.41,.32,pale,.45)
        for j in range(6):
            a,b = (s-1.22+j*2.44/6,s-1.22+(j+1)*2.44/6)
            m.beam(f.pt(a,3.95-.23*(a-s)**2,.255),
                   f.pt(b,3.95-.23*(b-s)**2,.255),.124,pale,5)
        strip(s,3.79,.32,.53,stone,.37)
    if m.detail:
        for i in range(12):
            strip(5.4,.28+i*.224,1.98,.081,rim,.27)
        for s in (-.23,.23):
            strip(s,1.13,.065,.85,bronze,.31)
    for i,s in enumerate((-5.6,-3,0,3,5.6)):
        b = (1.94,1.92,3.84,1.92,1.94)[i]
        pane(f,s,5.59,b,3.36,i,.15,False)
        strip(s,8.17,b,.115,iron,.23)
    for s in (-2,2):
        strip(s,5.49,.15,3.58,bronze,.29)

    # Seven loft floors. Four linked center lights with ironwork from floor 4.
    strip(0,9.68,7.92,24.12,iron,.142)
    for j in range(7):
        z = 9.85+j*3.51
        for i,s in enumerate((-5.6,-2.91,-.97,.97,2.91,5.6)):
            end = i in (0,5)
            sill = z+(.27 if end and j else 0)
            pane(f,s,sill,1.79 if end else 1.78,2.45 if end else 2.83,
                 i+j*3,.18,False)
            if end:
                strip(s,sill-.14,2.02,.14,pale,.36)
                if m.detail:
                    for k in (-.84,.84):
                        strip(s+k,sill-.3,.2,.16,stone,.32)
                    for k in (-.94,.94):
                        strip(s+k,sill,.094,2.49,buff,.255)
            elif m.detail:
                strip(s+.93,z,.088,2.88,bronze,.226)
        if j:
            strip(0,z-.19,7.87,.19,bronze,.31)
            strip(0,z+.52,7.85,.065,bronze,.34)
            for k in range(9):
                strip((k-4)*.964,z,.055,.54,bronze,.32)
            if m.detail:
                for k in range(8):
                    x=(k-3.5)*.964
                    pts=[(x-.42,.25),(x,.485),(x+.42,.25),(x,.04),(x-.42,.25)]
                    for (s,h),(t,u) in zip(pts,pts[1:]):
                        m.beam(f.pt(s,z+h,.303),f.pt(t,z+u,.303),.033,pale,4)
    for s in (-5.6,5.6):
        strip(s,12.31,.36,.51,pale,.35)
    for k in range(-3,4):
        strip(k*.43,33.84,.32,.45,stone,.29)
    for sign in (-1,1):
        m.beam(f.pt(0,34.77,.41),f.pt(sign*.58,34.26,.41),.13,pale)
        m.beam(f.pt(0,33.68,.41),f.pt(sign*.58,34.26,.41),.13,pale)
    strip(0,33.89,.45,.63,bronze,.39)

    # Five narrower bays in the crown, scroll consoles and peaked lintels.
    for i in range(5):
        s=(i-2)*2.82
        for j,z in enumerate((34.96,38.56,42.35)):
            pane(f,s,z,1.93,2.21,i+j,.16,False)
            strip(s,z-.15,2.12,.15,pale,.31)
        for sign in (-1,1):
            m.beam(f.pt(s,41.62,.32),f.pt(s+sign*1.17,40.99,.32),.125,pale,5)
        strip(s,40.8,2.31,.19,pale,.37)
        if m.detail:
            m.tri(f.pt(s-1,40.99,.22),f.pt(s+1,40.99,.22),f.pt(s,41.55,.22),stone)
    for i in range(6):
        s=(i-2.5)*2.82
        strip(s,35.56,.47,2.37,stone,.33)
        strip(s,37.25,.68,.55,pale,.54)
        if m.detail:
            strip(s,35.46,.54,.21,bronze,.39)
            strip(s,36.05,.22,1.13,pale,.41)
            for dx in (-.21,0,.21):
                strip(s+dx,37.18,.095,.55,stone,.61)

    for j in range(11):
        z=6.02+j*3.7
        for i in range(6):
            s=(i-2.5)*2.34
            pane(back,s,z,1.39,2.22,i+j,.065)
            if m.detail:
                back.box(s,z-.13,1.63,.25,.13,stone,.084)
        for s in (8.3,10.78):
            pane(west,s,z,1.27,2.13,j,.055)
    roof(m)


def roof(m):
    for x in (-7.46,7.48):
        m.box(x,0,45.93,.21,25.4,.68,stone)
    m.box(0,-12.57,45.93,14.7,.26,.68,stone)
    # L-shaped elevator house, with pale flashing around its upper edge.
    ring=[(4.51,-.39),(7.55,-.39),(7.55,9.8),(2.54,9.8),(2.54,3.74),(4.51,3.74)]
    m.prism(ring,45.93,50.5,brick("ae8165"))
    m.prism(ring,50.5,50.7,rim,cap="c1c1b7")
    m.box(4.94,7.7,50.7,3.5,3.14,.48,deck)
    m.box(1.22,-6.4,45.93,4.86,2.05,.48,rim)
    m.box(1.22,-6.4,46.41,4.52,1.8,.22,glass("819399"))
    if m.detail:
        for i in range(6):
            m.box(i*.85-.9,-6.4,46.6,.08,1.86,.09,deck)
        for j in range(3):
            m.box(2.51,6.6,47+j*.37,.15,2.4,.18,iron)
    for x,y,r,h in [(1.9,-2.56,1.95,4.33),(6,-2.3,1.27,3.02)]:
        n=16 if m.detail else 10
        for a in (-1,1):
            for b in (-1,1):
                m.box(x+a*r*.55,y+b*r*.55,45.93,.2,.2,2.07,iron)
            m.box(x+a*r*.55,y,48,.25,r*1.68,.23,iron)
        m.prism(circle(x,y,r,n),48.23,48.42,iron,bottom=True)
        m.column(x,y,48.42,r,h,"ac805c",n)
        if m.detail:
            for j in range(5):
                m.column(x,y,48.56+j*h*.22,r+.036,.078,iron,n)
        m.column(x,y,48.42+h,r+.07,.85,metal("94745b"),n,upper=.1)
