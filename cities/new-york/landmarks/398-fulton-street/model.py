from art import brick, glass, metal, room_window

PLACE = dict(name="400 Fulton Street · Gap Factory", at=[-73.98685358, 40.69098441],
             group="building", angle=-27.69, view=[0, 5, 10, 19.4, 46, -163], frame=320,
             replace=[[0, 0, 2, 2]])

NAVY = metal("1e3356")
STONE = "c4b49d"
ALLOY = metal("d5d6ce")
BLACK = metal("393e46")
ROOF = "585459"
RING = [(-14.805,-15.415), (14.83,-15.408), (14.805,15.414), (-14.83,15.408)]


def shop(m, wall, runs, end):
    # Distances from the corner along either frontage.
    def pos(dist):
        return dist if end > 20 else wall.length-dist

    def strip(a, b, z, h, paint, relief):
        assert b > a and min(h, relief) > 0
        wall.box(pos((a+b)/2), z, b-a, relief+.04, h, paint, (relief-.04)/2)

    strip(.01, end, 0, .29, "716c68", .12)
    strip(.01, end, 4.15, 7.63, NAVY, .21)
    strip(.02, end, 4, .19, NAVY, .54)
    sign = 7.65 if end > 20 else 6.5
    strip(-.46, sign, 4.2, 7.76, metal("223963"), .48 if end > 20 else .46)
    # Ceramic panel grid with wider blue uprights.
    for left, right, count in ([(sign,16,5),(16,22.8,4),(22.8,end,4)]
                                if end > 20 else [(sign,end,2)]):
        width = (right-left-.18)/count
        for i in range(count if m.detail else 1):
            for j in range(5 if m.detail else 1):
                a = left+.09+i*width
                strip(a, a+(width-.04 if m.detail else right-left-.18),
                      4.24+j*1.474, 1.435 if m.detail else 7.33,
                      ("e6e5df","e1e2de","eaebe6")[(i+j*2)%3], .27)
        strip(right-.08, right+.03, 4.2, 7.53, NAVY, .35)
    for a,b,n,door in runs:
        step = (b-a)/n
        assert step > .28
        strip(a,b,.3,3.69,BLACK,.08)
        for i in range(n):
            s = pos(a+step*(i+.5))
            entry = door and i in (1,2)
            z = .09 if entry else .42
            pane = room_window(("547080","63818e","4c606c")[i%3], *wall.pt(s,z))
            wall.panel(s,z,step-.115,3.93-z,pane,.15)
            if m.detail:
                wall.box(s,3.02,step-.09,.19,.09,ALLOY,.15)
                wall.box(s,z-.07,step-.1,.2,.085,ALLOY,.165)
                if entry:
                    wall.box(s+(.43 if i==1 else -.43),.95,.06,.16,.82,ALLOY,.225)
        for i in range(n+1):
            wall.box(pos(a+i*step),.29,.094,.22,3.7,ALLOY,.115)
    for a,b in zip([0]+[r[1]+.06 for r in runs],[r[0]-.06 for r in runs]+[end]):
        strip(a,b,.295,3.695,"dedbd3",.24)
        if m.detail:
            for j in range(1,4):
                wall.panel(pos((a+b)/2),.3+.9*j,b-a,.035,"aba9a3",.265)


def ribbon(m, w, length, count, front):
    def s(x):
        return x if front else w.length-x
    w.box(s(length/2),12.06,length,.25,2.57,BLACK,.085)
    for z in (11.85,14.61):
        w.box(s(length/2),z,length+.1,.45,.2,"e2d9c9",.15)
    step = length/count
    for i in range(count):
        p = s((i+.5)*step)
        w.panel(p,12.14,step-.105,2.38,
                room_window(("526875","697e87","516373","425767")[i%4],*w.pt(p,12.14)),.245)
        if m.detail:
            w.box(s(i*step+.025),12.08,.065,.15,2.51,metal("746e63"),.215)


def build(m):
    m.prism(RING,0,18.5,brick("b89c7e"),ROOF)
    front = m.wall(RING[2],RING[3])
    side = m.wall(RING[1],RING[2])
    front.box(14.815,11.69,29.62,.14,6.99,STONE,.01)
    side.box(26.6,11.69,8.41,.13,6.98,STONE,.008)
    shop(m,front,[(.48,7.43,4,False),(8.3,16,6,False),(16.24,22.65,4,True),
                  (23.08,29.06,4,False)],29.59)
    shop(m,side,[(.53,6.32,3,False)],8.45)
    ribbon(m,front,22.84,14,True)
    ribbon(m,side,7.83,5,False)
    if m.detail:
        for j in range(1,4):
            front.panel(14.8,14.8+.96*j,29.57,.032,"a79682",.1)
        for j in range(1,17):
            front.panel(j*1.73,14.82,.035,3.79,"aa9987",.12)
    # Paired stair lights in the solid end of the stone fascia.
    for w, centers, levels, width, height in [
            (front,[25,26.95],[11.94,13.88,15.82],1.04,1.12),
            (side,[16.65,18.55,20.45],[11.82],1.02,2.24)]:
        for x in centers:
            for z in levels:
                w.box(x,z,width,.21,height,"675749",.035)
                w.panel(x,z+.08,width-.16,height-.15,room_window("45545a",*w.pt(x,z)),.172)
                if m.detail:
                    w.box(x,z-.07,width+.16,.32,.09,"d6c5ab",.11)
                    w.panel(x,z+height*.55,width-.14,.06,BLACK,.198)
    for x in (5,9.4,13.2,18.45):
        side.box(x,8.17,2.45,.15,.99,"d4c2a7",.04)
        side.panel(x,8.24,2.31,.83,glass("495156"),.15)
        if m.detail:
            for i in range(5):
                side.panel(x,8.32+i*.15,2.3,.047,"8e8981",.18)
    side.box(5,.04,3.28,.17,3.51,BLACK,.04)
    for x in (4.23,5.77):
        side.panel(x,.1,1.48,3.33,metal("827c70"),.155)
    # Low perimeter and open guard with stanchions.
    for w in (front,side):
        total = w.length-.3
        w.box(w.length/2,18.47,total,.29,.29,"dbceba",-.15)
        w.box(w.length/2,19.18,total,.105,.115,BLACK,-.14)
        n = 13 if m.detail else 7
        for i in range(n+1):
            w.box(.21+i*(total-.12)/n,18.75,.08,.08,.44,BLACK,-.14)
    # Surveyed L-shaped plant deck and elevated enclosure at the party wall.
    deck = [(-14.77,-15.36),(7.74,-15.36),(7.74,-11.07),(1.7,-11.07),
            (1.7,-5.42),(-14.77,-5.42)]
    m.prism(deck,18.48,22.7,brick("94735f"),"514d50")
    m.box(-12.62,-8.78,22.68,4.16,2.32,2.72,brick("966d56"),top="7c7270")
    m.box(13.32,-12.92,18.47,2.9,4.86,3.43,brick("b6997d"),top="686263")
    for x,y,z in [(13.32,-12.92,21.9),(4.55,-13.34,22.7)]:
        m.box(x,y,z,1.64,2.84,.28,BLACK)
        m.box(x,y,z+.28,1.37,2.55,.12,glass("81999a"))
    for x,y,z in [(-13,13,18.5),(-10.9,14,18.5),(-11,-2,18.5),(-10.6,-3.8,18.5),
                  (13.3,-7,18.5),(13.3,-5.1,18.5),(-1,-10,22.7),(-1,-12,22.7)]:
        m.box(x,y,z,1.48,1.55,.22,BLACK)
        m.box(x,y,z+.22,1.32,1.42,.81,metal("b3b2a8"))
        if m.detail:
            m.column(x,y,z+1.03,.48,.09,BLACK,12)
            m.column(x,y,z+1.12,.16,.07,"94918a",8)
    m.box(-2.8,-2.4,18.5,2.24,1.17,.84,metal("a39e94"))
    if m.detail:
        for i in range(6):
            m.box(-8+i*.81,-13,22.7,.24,3.1,.29,"746556")
