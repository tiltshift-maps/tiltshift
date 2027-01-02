"""North member of the Provot pair. Local -Y faces Mercer."""
from math import sin, cos, pi
from art import brick, glass, metal, room_window

F = -12.7026
R = 12.7033
plan = [(-3.7151, F), (3.71, F), (3.7149, R), (-3.71, R)]
PLACE = dict(name="119 Mercer Street", at=[-73.99930137, 40.7241348],
             group="building", angle=57.32154, frame=320, view=[0, -9.75, 12.45, 21.16, 26, -55],
             replace=[[0, 0, 2, 2]])


def build(m):
    red = brick("af5647")
    stone = "d7c5ac"
    band = "aa8271"
    iron = metal("a8aaa0")
    rail = metal("69777b")
    dark = metal("342f30")
    box = m.box
    m.prism(plan, 0, 22.25, red, "d4cfc2")

    def trim(x, z, w, h, depth, paint, start=-.02):
        box(x, F-(depth+start)/2, z, w, depth-start, h, paint)

    # Rusticated shop piers and the narrow cast supports between the doors.
    for x, w in [(-3.21, .97), (3.35, .69)]:
        trim(x, 0, w, 5.31, .19, stone)
        if m.detail:
            for j in range(9):
                trim(x, .04+j*.58, w-.02, .54, .245, "e1d1bc", .17)
    for i,(x,w) in enumerate([(-2,1.39), (.0,2.33), (2.14,1.56)]):
        trim(x, .08, w, 5.16, .06, dark)
        trim(x, .52, w-.15, 3.47, .09, room_window("453f40", x, F, .52), .04)
        trim(x, 4.13, w-.15, .94, .09, glass("68625e"), .04)
        if m.detail:
            trim(x, .12, w-.04, .29, .15, "201f24", .05)
            if i != 1:
                trim(x, .43, .075, 3.62, .14, dark, .07)
                for d in (-.13,.13):
                    trim(x+d, 1, .04, .55, .19, "b49a67", .08)
    for x in (-1.235,1.26):
        trim(x, 0, .14, 5.3, .18, iron)
        for z in (0,4.95):
            trim(x,z,.235,.34,.23,stone)
    for z,h,d,c in [(5.25,.44,.31,stone),(5.69,.16,.46,"e4d7bf"),
                    (17.52,.38,.3,band),(17.9,.18,.46,"d3ab91"),
                    (21.13,.15,.24,band),(22,.28,.35,iron),
                    (22.28,.36,.52,"88877c"),(22.64,.26,.66,"d7d1bf")]:
        trim(0,z,7.4,h,d,c)

    # Triple-height iron window grid beside a single bay at the party line.
    bays = [-2.72,-.80,.79,2.38]
    for x in (-3.51,-1.78,3.43):
        trim(x,5.85,.38,11.67,.17,red)
        for z in (8.79,12.69,16.59):
            trim(x,z,.39,.16,.22,band)
            trim(x,z+.73,.39,.2,.26,band)
    for x in (-1.55,0,1.59,3.15):
        trim(x,5.85,.115,11.67,.205,iron)
        if m.detail:
            for z in (5.85,8.78,9.69,12.68,13.59,16.58,17.27):
                trim(x,z,.19,.14,.245,"c3bda7",.14)
    for i,x in enumerate(bays):
        for j in range(3):
            z=5.94+3.9*j
            trim(x,z-.07,1.45,3.02,.063,"453b39")
            trim(x,z,1.32,2.8,.09,room_window("425565",x,F,z),.045)
            trim(x,z+1.46,1.36,.084,.133,iron,.08)
            if m.detail:
                for s in (-1,1):
                    trim(x+s*.68,z,.06,2.84,.147,iron,.05)
            if j<2 or i:
                trim(x,z+2.96,1.44,.81,.135,iron)
                if m.detail:
                    trim(x,z+3.025,1.32,.68,.158,"878479",.1)
                    # Abstract swag relief, with a central pendant.
                    for k in range(9):
                        t=(k-4)/4
                        trim(x+.13*(k-4),z+3.13+.32*t*t,.122,.135,.21,stone,.13)
                    trim(x,z+3.36,.18,.23,.23,stone,.15)

        # Round heads with separate inner arch mouldings.
        z=19.95
        pane=room_window("475665",x,F,18.23)
        trim(x,18.23,1.32,z-18.23,.082,pane)
        for k in range(12):
            a,b=k*pi/12,(k+1)*pi/12
            def pt(t,r,d):
                return x+r*cos(t),F-d,z+r*sin(t)
            m.tri((x,F-.082,z),pt(a,.66,.082),pt(b,.66,.082),pane)
            m.quad(pt(a,.66,.082),pt(a,.78,.082),pt(b,.78,.082),pt(b,.66,.082),"bf6b57")
            m.quad(pt(a,.78,.082),pt(a,.78,-.01),pt(b,.78,-.01),pt(b,.78,.082),red)
        trim(x,19.67,1.34,.08,.13,iron,.06)
    for k in range(9):
        x=-3.36+.84*k
        trim(x,21.51,.165,.49,.31,iron)
        if m.detail:
            trim(x,21.79,.23,.2,.43,"ccc8b5",.22)
    if m.detail:
        for k in range(34):
            trim(-3.47+.21*k,20.96,.105,.17,.145,"d7896c")

    # Right half of the linked fire escape, stopping at the survey seam.
    for j in range(4):
        z=5.83+j*3.9
        trim(-2.01,z,3.38,.115,1.32,rail)
        trim(-2.01,z+1.06,3.38,.068,1.33,iron,1.24)
        box(-.37,F-.73,z+1.06,.075,1.14,.068,iron)
        count=18 if m.detail else 5
        for k in range(count+1):
            box(-3.65+3.28*k/count,F-1.28,z+.1,.047,.047,.98,iron)
        for k in range(5 if m.detail else 1):
            box(-.37,F-.19-.21*k,z+.1,.047,.047,.98,iron)
        for x in (-3.39,-.56):
            m.beam((x,F,z-.83),(x,F-1.2,z+.02),.055,rail,4)
        if j<3:
            for y in (.53,1.08):
                m.beam((-1.24,F-y,z+.07),(-3.69,F-y,z+3.93),.072,iron,4)
            if m.detail:
                for k in range(13):
                    box(-1.29-.19*k,F-.805,z+.15+.3*k,.21,.59,.055,rail)
    for x in (-1.17,-.66):
        box(x,F-.97,17.6,.052,.055,5.85,rail)
        box(x,F-.46,23.39,.05,1.01,.06,rail)
        box(x,F+.04,22.24,.05,.05,1.18,rail)
    for k in range(16 if m.detail else 8):
        box(-.915,F-.97,17.83+k*(.35 if m.detail else .7),.51,.04,.036,iron)

    # Rear court and light roof membrane bounded by coping.
    for x in (-2.29,0,2.29):
        for j in range(5):
            z=1.2+4.15*j
            box(x,R,z,1.32,.12,2.52,room_window("495158",x,R,z))
            if m.detail:
                box(x,R+.02,z-.14,1.58,.32,.14,band)
                box(x,R+.066,z+1.24,1.34,.065,.08,iron)
    for x in (-3.59,3.59):
        box(x,0,22.25,.22,25.39,.45,"a78a79")
    box(0,12.57,22.25,6.96,.24,.45,band)
    for x,y in [(-1.62,-8.55),(1.22,-2.6),(1.22,2.93)]:
        box(x,y,22.25,2.34,2.45,.3,"948d80")
        box(x,y,22.55,2.15,2.26,.09,glass("525864"))
        if m.detail:
            for d in (-.53,0,.53):
                box(x+d,y,22.64,.05,2.23,.05,iron)
    for y in (5.7,9.8):
        box(-2.77,y,22.25,.8,.88,.68,"a39382")
        box(-2.77,y,22.93,.89,.98,.14,rail)
