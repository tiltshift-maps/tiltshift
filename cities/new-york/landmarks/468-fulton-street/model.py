"""Fulton Mall, south side. Local north faces across the mall."""
from math import cos, pi, sin
from art import brick, metal, glass, room_window

plan = [(-5.818,-10.836),(5.814,-10.845),(5.818,10.836),(-5.814,10.845)]
PLACE = dict(name="468–470 Fulton Street", at=[-73.9844443,40.6900718],
             group="building", angle=-26.56505, view=[0,5,11,20.13,56,-136],
             replace=[[0,0,3,3]])

chalk = "f1e9da"
stone = "d0c6b6"
shade = "998f85"
zinc = metal("838789")
white = metal("e4e3dc")
iron = metal("45474b")


def build(m):
    m.prism(plan,0,21.6,brick("a17965"),"b5b2aa")
    # Projection is measured from the front plane, with backs set into the wall.
    def face(x,z,w,h,d,paint):
        m.box(x,10.81+d/2,z,w,d+.06,h,paint)

    face(0,0,11.60,4.55,.105,"ada9a1")
    # Pale cladding joints around the two deep display openings.
    for col in range(11):
        x=(col-5)*1.05
        face(x,3.42,1.026,1.1,.16,"d6d3cb")
    for x,w in [(-5.17,1.2),(0,.84),(5.17,1.2)]:
        face(x,0,w,.23,.18,zinc)
        for j in range(3):
            face(x,.23+1.06*j,w,1.035,.16,"d8d5cb")
    for x in (-2.49,2.49):
        face(x,.01,4.14,3.40,.13,iron)
        for j in range(4):
            a=x+(j-1.5)*1.01
            door=x<0 and j in (1,2)
            sill=.09 if door else .26
            face(a,sill,.95,2.57-sill,.165,
                 room_window("496271" if door else "364855",a,10.84,sill))
            face(a,2.64,.95,.70,.17,glass("93aeb4"))
            if m.detail and door:
                face(a+(.32 if j==1 else -.32),.87,.052,.66,.24,white)
                face(a,.085,.96,.085,.215,zinc)
        face(x,2.57,4.11,.07,.19,white)
        if m.detail:
            for j in range(5):
                face(x+(j-2)*1.01,.03,.045,3.37,.205,zinc)
            if x>0:
                for j in range(14):
                    face(x,.32+j*.164,4.05,.027,.22,iron)
        face(x,3.36,4.14,.065,.25,white)

    face(0,4.55,11.59,5.8,.28,brick("eeeae2"))
    face(0,4.53,11.61,.075,.32,white)
    face(0,10.31,11.61,.095,.35,chalk)
    face(0,10.4,11.59,10.95,.07,brick("dfd6c9"))
    for x in (-5.375,0,5.375):
        face(x,10.4,.77,2.84,.25,stone)
        face(x,13.05,.87,.21,.33,chalk)
        face(x,13.26,.88,.10,.38,stone)
        if m.detail:
            for s in (-.22,.22):
                face(x+s,12.81,.14,.16,.31,chalk)

    # Paired blind arcades with concentric raised masonry bands.
    for x in (-2.69,2.69):
        face(x,10.41,4.57,2.81,.10,shade)
        for i in (-1,0,1):
            face(x+i*1.50,10.42,1.44,1.98,.141,"c4bdb3")
        face(x,12.45,4.58,.59,.18,stone)
        face(x,12.99,4.62,.11,.24,chalk)
        if m.detail:
            face(x,12.49,4.59,.09,.215,chalk)
            for t in (-.75,.75):
                face(x+t,10.41,.05,2.02,.18,chalk)
                face(x+t,12.45,.19,.73,.26,stone)
        n=24 if m.detail else 12
        def arc(r,i,d):
            a=pi*i/n
            return (x+r*cos(a),10.84+d,13.26+r*sin(a))
        for i in range(n):
            m.tri(arc(0,0,.11),arc(2.25,i+1,.11),arc(2.25,i,.11),"bdb5aa")
            for ri,ro,d,paint in [(2.23,2.36,.28,chalk),(2.36,2.58,.22,stone),
                                  (2.58,2.67,.32,chalk)]:
                a,b=arc(ri,i,d),arc(ri,i+1,d)
                c,e=arc(ro,i+1,d),arc(ro,i,d)
                m.quad(a,b,c,e,paint)
                m.quad(a,arc(ri,i,.05),arc(ri,i+1,.05),b,shade)
                m.quad(e,c,arc(ro,i+1,.05),arc(ro,i,.05),paint)
        face(x,16.22,4.77,.14,.29,chalk)
        for t in (-1.56,0,1.56):
            a=x+t
            face(a,16.36,1.03,2.19,.115,"796e63")
            face(a,16.42,.88,2.02,.14,"aea699")
            if m.detail:
                for s in (-.53,.53):
                    face(a+s,16.37,.075,2.12,.22,stone)
                for j in range(4):
                    face(a+(j-1.5)*.23,18.57,.16,.19,.315,chalk)
            face(a,18.51,1.12,.32,.245,stone)

    for z,h,d,p in [(18.84,.12,.26,chalk),(18.96,.34,.18,stone),
                    (19.30,.12,.38,chalk),(19.42,.31,.31,shade),
                    (19.73,.12,.46,stone),(19.85,.86,.28,stone),
                    (20.71,.21,.77,chalk),(20.92,.22,.84,stone),
                    (21.14,.25,.94,chalk),(21.39,.21,.99,white)]:
        face(0,z,11.62,h,d,p)
    for i in range(26):
        x=(i-12.5)*.44
        large=i in (0,11,13,24)
        face(x,19.46 if large else 19.95,.24 if large else .18,
             1.25 if large else .76,.69 if large else .56,chalk)
        if m.detail:
            face(x,20.49,.27,.21,.72,stone)
            face(x,19.88 if large else 20.03,.13,.24,.74,stone)
    if m.detail:
        for i in range(57):
            face((i-28)*.20,19.49,.112,.22,.41,chalk)

    # Rear service elevation. Both flank walls are shared, with exposed brick above.
    back=m.wall(plan[0],plan[1])
    for floor,z in enumerate((1.1,5.6,9.7,13.72,17.66)):
        for i in range(5):
            s=1.35+2.22*i
            back.box(s,z,1.26,.13,2.33,"624e43")
            back.box(s,z+.09,1.07,.19,2.12,room_window("485966",*back.pt(s,z)))
            back.box(s,z-.11,1.42,.34,.12,stone)
            if m.detail:
                back.box(s,z+1.23,1.12,.24,.08,iron)
                back.box(s,z+.09,.055,.25,2.12,iron)
                back.box(s,z+2.33,1.4,.22,.18,"bc997e")

    for x in (-5.72,5.72):
        m.box(x,0,21.59,.18,21.64,.32,zinc)
    m.box(0,-10.74,21.59,11.25,.17,.32,stone)
    m.box(0,10.66,21.59,11.26,.30,.47,chalk)
    # Translated survey roof return on the east side, with its narrow rear toe.
    core=[(4.98,-.46),(.93,-.46),(.90,-2.78),(3.64,-2.81),
          (3.66,-3.42),(5.815,-3.39),(5.816,-.88),(4.98,-.88)]
    m.prism(core,21.6,24,brick("907060"),"ded9cd")
    for x,y,w,d in [(-3.34,.43,2.63,2.25),(3.92,6.55,1.72,1.93),
                    (-3.58,-7.58,2.72,1.36),(-1.35,-8.31,1.19,1.12)]:
        m.box(x,y,21.59,w,d,.22,zinc)
        m.box(x,y,21.81,w-.22,d-.22,.18,"d7d4c9")
        if m.detail:
            m.box(x,y,21.99,w-.38,d-.39,.038,metal("979ea0"))
            for j in range(5):
                m.box(x,y+(j-2)*(d-.45)/5,22.028,w-.4,.045,.04,white)
    if m.detail:
        for i in range(16):
            y=-10+i*1.33
            m.box(0,y,21.6,11.21,.028,.014,"a59f96")
        m.box(2.19,-.45,21.61,1.01,.12,2.08,iron)
        m.box(2.19,-.38,21.65,.88,.07,1.98,zinc)
