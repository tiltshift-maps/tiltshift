"""West Fourth, east portion of the paired tenement frontage."""
from math import atan2, hypot
from art import brick, glass, metal, room_window

PLACE = dict(name="143 West 4th Street", at=[-74.0002013, 40.73157484],
             angle=-32.819765, group="building", replace=[[0, 0, 2, 2]],
             view=[0, -10.6, 9.6, 20.6, 55, -7], frame=320, detail=54)

# Counterclockwise from the street corner next to 145.
PLAN = [(-4.4867,-12.1764), (4.4482,-12.1764), (4.4474,-4.8178),
        (3.2305,-3.8675), (3.2303,-2.0097), (4.4471,-2.0097),
        (4.4469,.5865), (4.4468,.8366), (3.1682,1.8632),
        (3.1681,3.8074), (3.7197,4.5353), (3.7187,13.2191),
        (-3.7117,13.2191), (-3.7108,4.9748), (-3.304,4.1776),
        (-3.3038,1.8632), (-4.4881,.4698), (-4.4878,-1.9056),
        (-3.3979,-1.9056), (-3.3976,-4.4548), (-4.4874,-5.3091)]
IRON = metal("333036")
TRIM = "cc9271"
LIGHT = "e2b28b"
SHADE = "754437"
SASH = "392d2c"


def build(m):
    m.prism(PLAN, 0, 17.71, brick("a46249"), cap="d6d0c2")
    w = m.wall(*PLAN[:2])
    w.panel(4.47, 0, 8.93, 17.1, brick("bf7048"), .026)
    for z, h, d in [(0,1.22,.13),(1.22,.16,.22),(4.12,.22,.26),
                    (7.38,.12,.16),(13.6,.17,.19),(16.47,.15,.23)]:
        w.box(4.47,z,8.93,d,h,TRIM,.05)
    if m.detail:
        for z in (1.83,2.46,3.09,3.72,6.68,8.47,9.81,14.59,15.92):
            w.panel(4.47,z,8.93,.135,TRIM,.046)

    # Romanesque base with raised entry and two basement areaways.
    for s in (1.65,4.66,7.62):
        door = s == 4.66
        z = .9 if door else 1.4
        for width, crown, paint, out in [(2.04,4.09,TRIM,.17),(1.76,3.96,SHADE,.20),
                                         (1.57,3.86,SASH,.23)]:
            w.arch(s,z,width,crown-z,paint,out,12 if m.detail else 6)
        if door:
            w.arch(s,z,1.36,2.85,glass("30363a"),.26)
            w.panel(s,z,1.44,2.15,"553226",.29)
            for side in (-.34,.34):
                w.panel(s+side,1.65,.49,1.22,glass("394344"),.32)
                w.panel(s+side,1.06,.49,.44,"704735",.32)
        else:
            w.arch(s,z,1.4,2.35,room_window("779099",*w.pt(s,z)),.26)
            w.panel(s,2.48,1.43,.07,SASH,.29)
            w.panel(s,.06,1.36,.82,glass("384146"),.16)
            w.box(s,1.28,1.89,.36,.13,LIGHT,.16)
            w.box(s,.93,2.72,.065,.065,IRON,1.26)
            for i in range(-8,9,1 if m.detail else 4):
                x = s+i*.165
                m.wire(w.pt(x,0,1.26),w.pt(x,1.04,1.26),.023,IRON)
    for i in range(5):
        w.box(4.66,i*.18,1.86,1.83-i*.29,.18,TRIM,(1.83-i*.29)/2)
    for s in (3.66,5.66):
        w.box(s,0,.18,1.78,.7,SHADE,.89)
        for h in (.35,.99):
            m.beam(w.pt(s,h,1.76),w.pt(s,h+.7,.36),.044,IRON,4)
        if m.detail:
            for i in range(9):
                m.wire(w.pt(s,.68,1.76-.175*i),w.pt(s,.99+.0875*i,1.76-.175*i),.025,IRON)

    for j in range(4):
        z = 4.66+j*3.11
        for i,s in enumerate((1.06,3.24,5.52,7.74)):
            if j == 2:
                w.arch(s,z,1.86,2.72,LIGHT,.086)
                w.arch(s,z,1.65,2.62,SHADE,.11)
                w.arch(s,z,1.43,2.51,TRIM,.139)
                w.box(s,z+1.89,1.51,.22,.1,SHADE,.13)
            else:
                w.box(s,z+1.91,1.46,.23,.16,TRIM,.08)
                if m.detail and j:
                    w.panel(s,z+2.07,1.27,.33,SHADE,.09)
                    for x in (-.45,-.15,.15,.45):
                        w.panel(s+x,z+2.11,.21,.24,TRIM,.12)
            if m.detail:
                w.panel(s,z-.05,1.34,1.98,SHADE,.155)
            w.panel(s,z,1.15,1.9,SASH,.185)
            w.panel(s,z+.07,1.00,1.76,room_window("526775",*w.pt(s,z)),.214)
            w.box(s,z-.13,1.48,.35,.13,LIGHT,.13)
            if m.detail:
                w.panel(s,z+.93,1.09,.065,SASH,.246)
                for sign in (-1,1):
                    w.box(s+sign*.643,z,.095,.15,1.88,TRIM,.126)
                if j == 1:
                    w.panel(s,z-.59,1.19,.41,TRIM,.083)
                    for k in range(7):
                        w.panel(s-.48+k*.16,z-.55,.08,.32,SHADE,.11)

    # Pressed metal crown and paired bracket courses.
    for z,d,h,c in [(16.62,.4,.42,"433b39"),(17.04,.69,.14,"302f33"),
                    (17.18,.43,.59,"605b57"),(17.77,.56,.13,"353438")]:
        w.box(4.47,z,8.93,d,h,metal(c),d/2-.04)
    for i in range(16):
        s = .27+i*.56
        if m.detail or i % 2 == 0:
            w.box(s,16.69,.21,.49,.35,IRON,.34)
        if m.detail:
            w.panel(s,17.24,.43,.45,"b3aea0",.42)
            w.panel(s,17.31,.28,.31,"504e4c",.45)
    escape(m,w)

    # Yard elevation and open light courts.
    for k,n in [(11,4),(12,3),(10,3),(3,1),(8,1),(14,1),(18,1)]:
        wall = m.wall(PLAN[k],PLAN[k+1])
        for j in range(5):
            z = 1.45+3.11*j
            for i in range(n):
                s = wall.length*(i+.5)/n
                if m.detail:
                    wall.panel(s,z,1.1,1.88,SASH,.041)
                wall.panel(s,z+.08,.92,1.72,room_window("5d7075",*wall.pt(s,z)),.08)
                if m.detail:
                    wall.panel(s,z+.94,1,.06,SASH,.11)
                    wall.box(s,z-.1,1.24,.21,.1,TRIM,.06)
    for (x,y),(u,v) in zip(PLAN[1:],PLAN[2:]+PLAN[:1]):
        dx,dy = u-x,v-y
        length = hypot(dx,dy)
        m.box((x+u)/2-.09*dy/length,(y+v)/2+.09*dx/length,17.71,
              length,.18,.28,"a08470",atan2(dy,dx),top="e0d7c6")
    m.box(1.68,4.85,17.71,2.45,2.48,2.04,brick("94614c"))
    m.box(1.68,4.85,19.75,2.61,2.64,.16,"c6bfb0")
    m.box(1.68,3.56,17.74,.96,.13,1.85,metal("605a55"))
    for x,y in [(-2.5,1.1),(-.85,2.4),(.28,.62),(-.44,7.62),(1.44,10)]:
        m.column(x,y,17.71,.14,.69,metal("7c7469"),7)
        m.column(x,y,18.4,.22,.12,metal("514f49"),7)


def escape(m,w):
    for j in range(4):
        z = 4.38+3.11*j
        w.box(4.33,z,4.17,1.19,.105,IRON,.64)
        w.box(4.33,z+.99,4.17,.065,.065,IRON,1.2)
        for s in (2.28,6.38):
            w.box(s,z+.1,.069,.069,.89,IRON,1.2)
            w.box(s,z+.99,.065,1.25,.065,IRON,.59)
            m.beam(w.pt(s,z-.68,.18),w.pt(s,z,1.07),.058,IRON,4)
        if m.detail:
            for i in range(1,24):
                s = 2.28+i*.171
                m.wire(w.pt(s,z+.1,1.2),w.pt(s,z+.99,1.2),.018,IRON)
            w.box(4.33,z+.37,4.17,.045,.045,IRON,1.2)
        for d in (.47,1.01):
            m.beam(w.pt(3.24,z+.11,d),w.pt(5.46,z+3.11,d),.056,IRON,4)
        if m.detail:
            for i in range(1,13):
                w.box(3.24+2.22*i/13,z+.11+3*i/13,.2,.57,.046,IRON,.74)
    for s in (5.82,6.36):
        w.box(s,2.8,.05,.05,2.58,IRON,1.32)
    for i in range(0,9,1 if m.detail else 2):
        w.box(6.09,2.8+i*.3,.54,.05,.05,IRON,1.32)
