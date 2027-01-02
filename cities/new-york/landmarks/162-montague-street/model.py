"""Montague Street, south side. The shop fronts the church across the street."""
from math import cos, sin, pi
from art import glass, metal, room_window, window

PLACE = dict(name="162 Montague Street", group="building",
             at=[-73.99281048, 40.69419065], angle=-19.971,
             replace=[[0, 0, 1.2, 1.2]], view=[0, 7.8, 8, 20.72, 48, -173])

PLAN = [(-3.9081,-9.6418), (-.0819,-9.6418), (-.0826,-8.1354),
        (4.0846,-8.1354), (4.0771,8.8884), (-3.9162,8.8884)]
IRON = metal("32333b")
SLATE = metal("475464")
STONE = "a46759"
SHADE = "70463e"


def build(m):
    m.prism(PLAN, 0, 15.97, "986458", cap="706965")
    f = m.wall(PLAN[4], PLAN[5])
    f.panel(4, 0, 7.98, 15.95, "b47d71", .025)
    # Horizontal rustication, with finer joints above the parlor.
    if m.detail:
        for i in range(1, 37):
            f.panel(4, i*.43, 7.97, .042 if i < 14 else .021, SHADE, .04)
    for z,h,d,c in [(5.92,.11,.19,SHADE),(6.03,.13,.26,STONE),
                    (14.56,.10,.13,STONE),(15.84,.13,.18,SLATE)]:
        f.box(4,z,7.98,d,h,c,d*.42)

    def sash(w,s,z,width,h,divisions=False):
        assert width > .4 and h > .5
        pane = room_window("68808c", *w.pt(s,z))
        w.panel(s,z,width,h,"432e2b",.065)
        w.panel(s,z+.1,width-.20,h-.2,pane,.089)
        w.box(s,z-.11,width+.39,.27,.16,STONE,.115)
        if m.detail:
            for side in (-1,1):
                w.box(s+side*(width+.16)/2,z+.05,.16,.14,h-.05,STONE,.06)
            w.box(s,z+h,width+.32,.15,.25,STONE,.064)
            w.panel(s,z+h*(.83 if divisions else .49),width-.14,.09,IRON,.113)
            if divisions:
                for sign in (-1,1):
                    w.panel(s+sign*1.27,z+.09,.115,h-.18,IRON,.121)
    for s in (1.48,4,6.52):
        sash(f,s,10.88,1.21,2.32)
    sash(f,2.78,6.21,3.84,3.28,True)
    sash(f,6.52,6.21,1.19,3.28)
    if m.detail:
        for i in range(2):
            f.panel(6.52,7.23+i*1.08,1.05,.08,IRON,.128)
    # Arched apartment entrance with radiating joints and recessed red leaf.
    f.arch(6.46,.12,1.35,3.09,"392d30",.08)
    f.arch(6.46,.19,1.12,2.87,glass("493e3b"),.10)
    f.panel(6.46,.18,1.06,2.22,"a92c26",.13)
    f.box(6.46,0,1.38,.53,.18,"978479",.24)
    if m.detail:
        for j in range(1,6):
            a = pi*j/6
            m.beam(f.pt(6.46+.68*cos(a),2.535+.68*sin(a),.053),
                   f.pt(6.46+1.11*cos(a),2.535+1.11*sin(a),.053),.025,SHADE)
        for z in (.36,1.31):
            f.panel(6.46,z,.82,.77,"831f22",.15)
        f.box(6.86,1.04,.055,.12,.34,metal("d6b478"),.18)

    # Canted oriel over the lower shop. Split its front from the angled door.
    def outline(inset):
        return [f.xy(s,d) for s,d in [( .78+inset,-.03),(.78+inset,.78),
                (1.42+inset,1.34-inset),(4.09-inset,1.34-inset),
                (4.79-inset,.78),(4.79-inset,-.03)]]
    bay = outline(0)
    m.prism(bay,0,5.01,IRON,cap=False)
    m.prism(bay,5.01,5.18,"242b35",cap=False,roof=outline(-.09))
    m.prism(outline(-.09),5.18,5.74,SLATE,roof=outline(.49))
    for i in range(5):
        w = m.wall(bay[i],bay[i+1])
        mid = w.length/2
        assert w.length > .32
        w.panel(mid,.05,w.length-.13,.94,glass("29222a"),.026)
        w.panel(mid,1.67,w.length-.16,3.12,
                window("776558") if i==2 else glass("504b46"),.033)
        if i == 2:
            # Blank fascia over the lower part of the display, clear of the posts.
            w.box(mid+.38,1.72,1.61,.12,.86,"523e34",.065)
            w.box(mid+.38,1.68,1.69,.18,.08,IRON,.081)
            for sign in (-1,1):
                w.box(mid+sign*.64,0,.08,.10,1.02,SLATE,.03)
            if m.detail:
                w.panel(mid,.08,1.19,.89,glass("46292a"),.057)
                for s in (.28,.53,2.14,2.39):
                    w.panel(s,.06,.043,.91,SLATE,.073)
        if m.detail:
            w.panel(mid,1.08,w.length-.12,.45,"59403a",.027)
            w.box(mid,1.56,w.length,.11,.09,SLATE,.04)
            w.box(mid,4.81,w.length,.12,.09,IRON,.04)
            m.beam((*outline(-.09)[i],5.18),(*outline(.49)[i],5.74),.033,IRON)
    # Short flight up to restaurant and iron guards to either side of areaway.
    f.box(5.14,0,.97,1.01,1.26,"605554",.53)
    for i in range(6):
        f.box(5.14,0,.97,.245,1.08-.18*i,"847874",1.1575+.245*i)
    for s in (4.69,5.59):
        for i in range(7):
            h = 1.26-.18*i
            f.box(s,h-.21,.052,.052,1.09,IRON,1.03+i*.245)
        m.beam(f.pt(s,2.14,1.03),f.pt(s,1.06,2.50),.043,IRON)
    for s in (.86,3.91):
        f.box(s,.91,1.38,.065,.07,IRON,1.64)
        n = 9 if m.detail else 3
        for i in range(n+1):
            f.box(s-.66+1.32*i/n,0,.046,.046,.92,IRON,1.64)

    # Two different rear planes and a quiet slate roof behind the high fascia.
    for a,b in [(0,1),(2,3)]:
        w = m.wall(PLAN[a],PLAN[b])
        for z in (1.2,5.6,9.35,13):
            for s in (1,w.length-1):
                sash(w,s,z,.92,1.87)
    for a,b in zip(PLAN, PLAN[1:]):
        w = m.wall(a,b)
        w.box(w.length/2,15.96,w.length-.05,.17,.27,"855446",-.095)
    m.box(.09,8.77,15.96,7.93,.23,.27,SLATE)
    for x in (-2.36,.08,2.52):
        m.box(x,6.78,15.96,1.3,1.69,.19,IRON)
        for j in range(6):
            def point(k,y):
                return (x+.65*cos(k*pi/6),y,16.15+.31*sin(k*pi/6))
            m.quad(point(j,7.62),point(j+1,7.62),point(j+1,5.94),point(j,5.94),
                   glass("546675"))
            for y in (5.94,7.62):
                m.tri((x,y,16.15),point(j,y),point(j+1,y),SLATE)
    m.box(-1.64,-4.52,15.96,2.24,3.16,.84,"95877e",top="b4aca0")
    m.box(1.14,-5.85,15.96,1.45,1.21,.57,"999894")
    m.column(1.14,-5.85,16.53,.48,.16 if m.detail else .18,IRON,12)
    if m.detail:
        for i in range(5):
            m.box(1.14,-5.85,16.68,.84,.047,.03,SLATE,i*pi/5)
