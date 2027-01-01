"""Former Union Square Savings Bank and integral DR2 wing. X follows 15th."""
from math import cos, sin, tau
from art import ashlar, metal, glass, window, room_window

PLACE = dict(name="Daryl Roth Theatre", at=[-73.98937365, 40.7353154],
             group="building", angle=-28.45, replace=[[0, 0, 2, 2]],
             view=[-4, -4, 9, 19.47, 56, 99])

stone = ashlar("ded6c5")
light = "f2e9d7"
shade = "b4a997"
trim = "d1c6b2"
bronze = metal("493e36")
deck = "938f89"
slate = metal("626762")


def build(m):
    fine = m.detail
    # Keep the CityGML street corners. Step behind the portico to meet
    # the two perpendicular faces of 32 Union Square East at both scales.
    corner = (12.73,6.125)
    start = (-22.095,6.125)
    bank = [(-22.31,-10.16), (-22.34,-11.03), (13.3,-11.02),
            (13.29,5.35), (12.73,5.35), corner, start,
            (start[0],5.37), (-22.32,5.37)]
    porch = [(-25.39,-10.13), bank[0], bank[-1], (-25.39,5.37)]
    m.prism(bank, 0, 16.95, stone, cap=deck)
    m.prism(porch, 13.68, 16.95, stone, cap=deck, bottom=True)
    m.prism([bank[2], (21.24,-11.02), (21.23,5.39), bank[3]],
            0, 18.8, ashlar("b3a692"), cap="bab5aa")
    m.prism([bank[4], bank[3], (21.23,5.39), (21.19,20.765),
             (corner[0],20.765)],
            0, 7.9, "a59683", cap=deck)
    front = m.wall(porch[-1], porch[0])
    side = m.wall(bank[1], bank[2])
    mid = front.length/2
    for i in range(5):
        front.box(mid, i*.17, 15.49, 3.05-i*.27, .17, trim, -1.53-i*.135, top=light)
    # Four tapered shafts with layered bases and spreading capitals.
    for j in range(4):
        x,y = front.xy(mid+(j-1.5)*4.32, -1.04)
        m.box(x,y,.85,1.98,1.98,.26,trim)
        m.lathe(x,y,[(.96,1.11),(.96,1.26),(.8,1.44),(.71,1.53),
                     (.61,12.11),(.72,12.23),(.71,12.42),(.99,13.43)],light,16 if fine else 8)
        m.box(x,y,13.43,2.12,2.12,.25,trim)
        if fine:
            for k in range(16):
                a = k*tau/16
                def flute(r,z):
                    return (x+r*cos(a),y+r*sin(a),z)
                m.beam(flute(.707,1.53),flute(.611,12.11),.049,trim)
                m.beam(flute(.74,12.34),flute(1.02,13.16+.17*(k%2)),.18,light)
            for z,r in [(1.29,.93),(1.49,.81),(12.02,.68),(12.33,.76)]:
                m.column(x,y,z,r,.1,trim,16)

    entry = m.wall(bank[-1],bank[0])
    entry.box(mid,.84,5.42,.33,9.35,trim)
    entry.panel(mid,1,4.61,8.74,bronze,.19)
    entry.panel(mid,3.24,4.33,6.17,window("c5d2d0"),.23)
    for j in range(4):
        entry.panel(mid+(j-1.5)*1.09,1.05,1,1.98,glass("464448"),.24)
    for j in range(1,5):
        entry.panel(mid,3.24+1.23*j,4.36,.088,bronze,.28)
        if j<4:
            entry.panel(mid+(j-2)*1.083,3.24,.084,6.2,bronze,.28)
    entry.box(mid,10.17,6.08,.64,.32,light)
    # Rusticated ends and pilasters frame five banking hall lights.
    side.box(17.82,0,35.62,.28,.78,shade)
    for s in (1.14,34.5):
        side.box(s,.78,2.23,.48,12.9,trim)
        if fine:
            for j in range(20):
                side.panel(s,.82+j*.64,2.22,.587,stone,.26)
    for j in range(6):
        s = 2.92+j*5.96
        side.box(s,.77,1.21,.42,11.55,stone)
        side.box(s,12.32,1.54,.58,1.36,shade)
        side.box(s,13.4,2.02,.84,.28,light)
        if fine:
            for k in range(-3,4):
                m.beam(side.pt(s+k*.17,12.35,.29),
                       side.pt(s+k*.28,13.35,.47),.155,light)
    for j in range(5):
        s = 5.9+5.96*j
        side.panel(s,2.96,4.11,7.8,shade,.05)
        side.panel(s,3.15,3.65,7.42,bronze,.085)
        pane = room_window("809293" if j<4 else "485863", *side.pt(s,3.15))
        side.panel(s,3.32,3.41,7.08,pane,.13)
        for k in (-1,0,1):
            side.panel(s+.85*k,3.3,.098,7.13,bronze,.18)
        for z in (3.32,5.53,7.74,9.95):
            side.panel(s,z,3.43,.095,bronze,.19)
            if fine:
                side.panel(s,z+.42,3.43,.075,bronze,.19)
                for k in range(4):
                    def loop(a):
                        return side.pt(s+(k-1.5)*.85+.29*cos(a),z+.25+.208*sin(a),.2)
                    for i in range(8):
                        a,b=i*tau/8,(i+1)*tau/8
                        m.quad(loop(a),loop(b),
                               side.pt(s+(k-1.5)*.85+.22*cos(b),z+.25+.15*sin(b),.2),
                               side.pt(s+(k-1.5)*.85+.22*cos(a),z+.25+.15*sin(a),.2),bronze)
        for z in (2.76,10.76):
            side.box(s,z,4.4,.63,.29,trim)
            side.box(s,z+.29,4.63,.8,.13,light)
        side.panel(s,11.66,2.89,1.44,shade if j<4 else glass("41505a"),.08)
        if j<4:
            side.box(s,11.8,2.58,.26,1.16,trim)
            if fine:
                for k in range(-2,3):
                    side.box(s+k*.46,12.13-abs(k)*.11,.27,.37,.53,light)
        else:
            side.panel(s,.12,2.14,2.64,bronze,.21)
            side.panel(s,2.2,1.88,.43,glass("aca478"),.24)

    # Wrapped entablature, dentils and pierced attic.
    for wall,n in ((front,3),(side,5),(m.wall(porch[0],porch[1]),1)):
        w = wall.length
        for z,h,d,c in [(13.68,.29,.36,trim),(14.16,.18,.41,light),
                        (15.48,.19,.39,trim),(16.04,.32,.71,light),
                        (16.36,.3,.54,shade),(16.66,.29,.85,light)]:
            wall.box(w/2,z,w+d,d,h,c)
        if fine:
            for k in range(int(w/.39)):
                wall.box(.2+k*.39,15.68,.2,.53,.36,light)
        wall.box(w/2,16.95,w,.61,.42,trim,-.33)
        wall.box(w/2,18.5,w,.65,.3,light,-.33)
        for i in range(n):
            step = w/n
            s = (i+.5)*step
            if wall is front and i==1:
                wall.box(s,17.37,step,.71,1.13,stone,-.33)
            else:
                for k in range(7):
                    x,y = wall.xy(s+(k-3)*(step-1.1)/7,-.33)
                    if fine:
                        m.lathe(x,y,[(.2,17.37),(.12,17.61),(.23,17.91),(.13,18.36),(.2,18.5)],light,6)
                    else:
                        wall.panel(s+(k-3)*(step-1.1)/7,17.37,.31,1.13,light,-.17)
        for i in range(n+1):
            wall.box(.54+i*(w-1.08)/n,17.37,1.06,.77,1.13,stone,-.33)

    annex = m.wall(bank[2],(21.24,-11.02))
    for row in range(4):
        z = 1.05+4.48*row
        for k in range(3):
            s = 1.66+2.3*k
            annex.panel(s,z,2.13,2.94,bronze,.06)
            annex.panel(s,z+.12,1.93,2.68,room_window("536574",*annex.pt(s,z)),.12)
            if fine:
                annex.panel(s,z+2,2,.1,bronze,.16)
        annex.box(3.96,z+2.99,7.83,.25,.14,trim)
    annex.box(3.96,3.66,6.94,1.44,.36,slate,.61)
    for i in range(5):
        annex.box(3.96,.18*i,5.97,1.55-i*.29,.18,trim,.78-i*.145)

    # Long dark skylight and the L-shaped raised service room.
    m.box(-6,-2.68,16.95,14,8,.38,slate)
    m.box(-6,-2.68,17.33,13.58,7.58,.14,glass("394852"))
    if fine:
        for j in range(11):
            m.box(-12+j*1.2,-2.68,17.47,.064,7.64,.07,slate)
    m.prism([(10.62,1.49),(5.16,1.45),(5.19,-4.37),(7.26,-4.38),
             (7.25,-1.47),(10.63,-1.42)],16.95,21.3,"aea594",cap="d6cfc2")
    m.wall(corner,start).box(17.4125,16.95,34.825,.38,1.85,trim,-.19)
    for x,y,z in [(-19,3,16.95),(-18,-8,16.95),(9,-7,16.95),(16,-6,18.8),(18,2,18.8),(17,13,7.9)]:
        m.box(x,y,z,2.38,2.83,1.21,"adafa9")
        m.column(x,y,z+1.21,.84,.11,slate,10)
        if fine:
            for k in range(6):
                m.box(x,y-1.42,z+.22+k*.15,1.89,.07,.075,slate)
    # Patinated hoods and low runs around the front of the roof light.
    for y in (-8.45,3.09):
        m.box(-21.55,y,16.95,1.8,1.32,.86,metal("799987"))
        m.box(-21.55,y,17.81,1.96,1.45,.15,metal("92ad98"))
        m.box(-19.14,y,16.96,2.94,.58,.47,slate)
    if fine:
        for x in (-16,-15.34):
            m.box(x,-2.62,16.96,.36,12,.35,"bdb5a7")
        for x in (8.17,8.56,8.95,9.34,9.73):
            m.box(x,-1.52,18.4,.23,.15,1.95,slate)
