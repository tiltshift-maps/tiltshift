"""No. 5, West Sixteenth. Local Y runs from the stoop to the back court."""
from art import brick, glass, metal, room_window

PLACE = dict(name="5 West 16th Street", group="building",
             at=[-73.99334219, 40.73785498], angle=-29.09214,
             view=[0, -9.2, 8, 20.34, 24, 36], frame=320,
             replace=[[0, 0, 2, 2]])

L, R, F = -5.066, 5.067, -11.171
red, common = brick("b56248"), brick("915945")
stone, ivory, shade = "eee7d7", "fff6e4", "c5bdad"
iron, slate = metal("303037"), "555259"


def build(m):
    # Flat entrance bay beside a faceted swell. Long chords carry the sashes.
    bow = [(L,F), (-4.64,F-.21), (-3.16,F-.66), (-2.55,F-.74),
           (-1.57,F-.74), (-.09,F-.29), (.53,F-.08), (.95,F), (R,F)]
    front = [m.wall(a,b) for a,b in zip(bow,bow[1:])]
    m.prism(bow+[(R,-9.8),(L,-9.8)], 0, 16.22, red, slate)

    # Registered CityGML steps. The upper street wall stands behind the cornice.
    tiers = [(-9.8,-6.38,20.9,"e1ded0"), (-6.38,2.94,18.3,"928e87"),
             (2.94,6.05,17.3,"aaa59a"), (6.05,9.37,11.5,"ded9cd"),
             (9.37,11.171,9.4,"c1bcb3")]
    for i,(a,b,h,tint) in enumerate(tiers):
        m.prism([(L,a),(R,a),(R,b),(L,b)],0,h,red if not i else common,tint)
        for x in (L+.08,R-.08):
            m.box(x,(a+b)/2,h,.16,b-a,.15,shade)
        m.box(0,b-.09,h,9.8,.18,.14,shade)
    m.box(0,-9.83,20.62,10.13,.33,.25,stone)
    for x in (-2.6,2.6):
        m.box(x,-8.07,20.9,4.6,2.9,.04,"ebe7d9")
    for x,y,w,d in [(-2.7,-2,2.1,2.3),(.15,-2,1.85,2.3),(2.5,1.2,1.6,1.7)]:
        m.box(x,y,18.3,w,d,.53,slate)
        m.box(x,y,18.83,w+.1,d+.1,.11,shade)
        m.column(x,y,18.94,.56,.09,iron,10)
        if m.detail:
            for j in range(-3,4):
                m.box(x,y+.13*j,19.03,.73,.042,.035,shade)
    for x,y,h in [(-3.8,4,17.3),(3.45,-7,20.9),(-2,7,11.5)]:
        m.box(x,y,h,.52,.66,.69,common)
        m.box(x,y,h+.69,.65,.8,.12,stone)

    def sash(w,s,z,width,height,parts=1,fine=False):
        assert width > .24 and height > .3
        w.panel(s,z,width,height,stone,.04)
        pane = room_window("526471",*w.pt(s,z))
        w.panel(s,z+.09,width-.18,height-.18,pane,.068)
        w.box(s,z-.11,width+.23,.26,.13,stone,.09)
        w.box(s,z+height,width+.24,.16,.27,stone,.055)
        w.panel(s,z+height*.5,width-.13,.07,ivory,.095)
        if parts == 3:
            for sign in (-1,1):
                w.box(s+sign*width*.245,z,.12,.13,height,stone,.083)
        if m.detail:
            for sign in (-1,1):
                w.box(s+sign*(width/2-.047),z,.085,.1,height,shade,.05)
                if fine:
                    w.panel(s+sign*width/(12 if parts==3 else 6),z+.07,.034,height-.14,ivory,.106)
            if fine:
                for j in (1,3):
                    w.panel(s,z+j*height/4,width-.15,.035,stone,.107)
            w.panel(s,z+height-.05,width,.055,shade,.105)

    upper=m.wall((L,-9.8),(R,-9.8))
    for s in (2.57,7.55):
        sash(upper,s,16.94,3.36,2.91,3)
    for j,(z,h) in enumerate([(7.35,3.04),(11.86,2.61)]):
        for i in (1,4):
            w=front[i]
            sash(w,w.length/2,z,1.32,h,fine=True)
            if not j and m.detail:
                w.box(.78,z+.06,.66,.4,.39,shade,.22)
                w.panel(.78,z+.12,.56,.28,iron,.43)
        sash(front[-1],2.18,z,2.49,h,3,True)

    # Modillions under the curved fascia and a projecting metal drip.
    for w in front:
        s=w.length/2
        w.box(s,15.29,w.length+.04,.32,.68,shade,.12)
        w.box(s,15.94,w.length+.06,.57,.28,stone,.25)
        if m.detail:
            w.box(s,16.22,w.length+.07,.63,.07,slate,.28)
            w.box(s,15.23,w.length+.05,.38,.095,stone,.14)
            n=max(1,round(w.length/.43))
            for j in range(n):
                w.box((j+.5)*w.length/n,15.54,.154,.41,.4,ivory,.305)

    # Three angled shop lights, recessed lower double door and gridded transoms.
    shop=[(L,F-.08),(-3.22,F-.91),(-.96,F-.91),(.94,F-.08)]
    m.prism(shop+[(.94,F+.05),(L,F+.05)],0,6.25,stone,shade)
    for i,(a,b) in enumerate(zip(shop,shop[1:])):
        w=m.wall(a,b)
        s=w.length/2
        width=w.length-.24
        assert width>1
        w.panel(s,2.85,width,2.04,room_window("405859",*w.pt(s,2.85)))
        w.panel(s,5.03,width,.84,glass("353d40"))
        w.box(s,2.75,w.length,.18,.1,ivory,.06)
        w.box(s,5.96,w.length,.29,.31,stone,.095)
        w.box(s,6.27,w.length+.02,.34,.1,ivory,.12)
        if i==1:
            w.box(s,6.37,width,.24,.17,stone,.1)
            w.panel(s,0,width,2.29,shade)
            for side in (-1,1):
                u=s+side*.456
                w.panel(u,.02,.89,2.2,ivory,.06)
                w.panel(u,.26,.59,1.66,glass("374247"),.09)
        else:
            w.panel(s,.45,width-.16,1.77,glass("779391"))
            w.box(s,.36,width,.15,.095,shade,.06)
        if m.detail:
            for j in range(1,11):
                w.panel(.12+j*width/11,5.03,.027,.84,stone,.062)
            for j in range(1,5):
                w.panel(s,5.03+j*.168,width,.026,stone,.064)
            w.panel(s,2.38,1.14,.27,shade,.05)
    for x,y in shop:
        m.box(x,y,.05,.22,.26,5.8,ivory)
        m.box(x,y,5.85,.29,.31,.11,shade)
        if m.detail:
            m.box(x,y,.1,.29,.31,.31,shade)
            m.box(x,y-.14,.52,.11,.045,5.2,stone)
            for dx in (-.093,.093):
                m.beam((x+dx,y-.11,5.86),(x+dx,y-.21,5.86),.064,ivory,8)

    # Broad eared stone surround, paired timber leaves and sidelights.
    w=front[-1]
    u=2.18
    w.panel(.49,.15,.72,1.26,glass("39444a"))
    w.panel(u,1.82,2.27,3.74,iron)
    for sign in (-1,1):
        s=u+sign*1.29
        w.box(s,1.75,.36,.35,4.02,stone,.15)
        w.box(s+sign*.066,5.14,.48,.4,.61,stone,.17)
        leaf=u+sign*.35
        w.panel(leaf,1.86,.68,2.87,"82472d",.09)
        w.panel(leaf,2.55,.48,1.98,glass("413c39"),.12)
        if m.detail:
            w.box(s+sign*.09,1.78,.064,.1,3.91,ivory,.34)
            w.box(u+sign*1.08,4.06,.16,.22,.29,"d7bc87",.19)
            w.panel(leaf,1.95,.53,.45,"663e30",.13)
    for z,width,d,h in [(5.56,2.93,.4,.48),(6.04,3.35,.65,.15),(6.19,2.98,.44,.16)]:
        w.box(u,z,width,d,h,stone,d/2-.02)
    m.box(3.13,F-.63,0,3,1.28,1.86,shade)
    for j in range(9):
        m.box(3.13,F-1.42-j*.29,0,3.04,.29,1.674-.186*j,"b6a999")
    for x in (1.76,4.5):
        def rail(y,z):
            return (x,F-y,z)
        m.beam(rail(.25,2.73),rail(1.27,2.73),.05,iron)
        m.beam(rail(1.27,2.73),rail(3.88,1.056),.05,iron)
        n=18 if m.detail else 6
        for j in range(n+1):
            y=1.27+2.61*j/n
            m.beam(rail(y,max(.03,1.55-1.674*j/n)),rail(y,2.73-1.674*j/n),.033,iron,4)
        for y in (.27,.78):
            m.beam(rail(y,1.84),rail(y,2.73),.04,iron,4)
        m.column(x,F-3.88,.13,.083,1.04,iron,8)
    # Court-facing sashes on the exposed rear steps.
    for y,levels in [(11.171,[1.3,4.55,7.33]),(6.05,[12.13,14.83])]:
        back=m.wall((R,y),(L,y))
        for z in levels:
            for s in (1.38,3.81,6.32,8.75):
                sash(back,s,z,1.12,1.76)
