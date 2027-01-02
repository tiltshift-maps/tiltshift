from art import glass, metal, rectangle, room_window

SW, SE = (-18.568, -44.643), (18.619, -44.643)
NW, NE = (-18.619, 44.643), (18.568, 44.643)
# Command 43, from the end of its low Fulton wing to Livingston.
# Return to the original frontage along the wing's north face.
party = [(-18.61855, 43.86181), (-18.09959, 43.85713),
         (-18.04479, 23.50666), (-18.08313, -2.60425)]
heel = (-18.02162, SW[1])
rear_loss = heel[0] - SW[0]

PLACE = dict(name="486–496 Fulton Street", group="building",
             at=[-73.98356627, 40.68937279], angle=-27.585,
             replace=[[0, 0, 3, 3]],
             view=[3, 9, 8, 18.89, 54, -122])

slate = "8995a1"
edge = metal("52616b")
trim = "bac4ca"
dark = "344452"
roof = "e6e4dd"


def build(m):
    # Shallow service terrace along Bond stops at the modern corner.
    foot = [heel, SE, NE, NW, *party]
    upper = [heel, (16.5, -44.643), (16.5, 39), (18.571, 39), NE, NW, *party]
    courts = [rectangle(-1, y, 14, d)[::-1] for y, d in [(-14, 16), (13, 13)]]
    m.prism(foot, 0, 5.5, "b4bbc2", False)
    m.cap([upper[1], SE, upper[3], upper[2]], 5.5, edge)
    m.prism(upper, 5.5, 24.5, slate, False)
    m.cap(upper, 24.5, roof, courts)
    for path in courts:
        m.cap(path[::-1], 10, "908b80")
        m.sides(path, 10, path, 24.5, "c9bfb1")
        for w in m.walls(path):
            for z in (11.3, 15.5, 19.7):
                for i in range(5):
                    s = (i+.5)*w.length/5
                    w.panel(s, z, 1.48, 2.6, room_window("465460", *w.pt(s, z)), .07)
            w.box(w.length/2, 24.44, w.length, .22, .35, trim)
    for w in m.walls(upper):
        w.box(w.length/2, 24.46, w.length-.12, .16, .26, trim,
              -.14 if w.a in party else -.08)

    front = m.wall(NE, NW)
    bond = m.wall(upper[1], upper[2])
    side = m.wall(SE, NE)
    # Keep the original bay datum so all rear lights stay put.
    rear = m.wall(SW, upper[1])

    # Narrow first pair, then triplets with individual lower ventilators.
    for w, counts, start, pitch in [(front, [2]+[3]*6, 1.3, 1.53),
                                    (m.wall(upper[3], NE), [3], .82, 1.31)]:
        for z in (11.8, 16, 20.2):
            x = start
            for j, count in enumerate(counts):
                span = pitch*count
                if m.detail:
                    w.panel(x+span/2, z-.09, span+.14, 2.55, dark, .05)
                    w.box(x+span/2, z-.16, span+.18, .24, .11, edge, .09)
                for i in range(count):
                    s = x+(i+.5)*pitch
                    w.panel(s, z, pitch-.105, 2.35,
                            room_window(("526878", "77929e", "657887")[(j+i)%3], *w.pt(s,z)), .105)
                    if m.detail:
                        w.panel(s, z+.79, pitch-.11, .09, edge, .15)
                        w.panel(s, z+1.68, pitch-.11, .62, "75818b", .15)
                    if count == 3 and (w == front or i == 1):
                        w.panel(s, z-1.06, .95, .37, edge, .065)
                x += span+.8

    # Older return, alternating broad rusticated piers and triple bays.
    for w, groups in [(bond, 11), (rear, 5)]:
        step = w.length/groups
        for j in range(groups):
            for i in range(3):
                s = step*(j+(i+1)/4)
                for k, z in enumerate([6.12, 10.42, 14.72, 19.02]):
                    tint = room_window("405666" if i != 1 else "607987", *w.pt(s, z))
                    if k == 3:
                        w.arch(s, z, 1.34, 3.56, tint, .11, 7 if m.detail else 3)
                    else:
                        w.panel(s, z, 1.34, 3.13, tint, .11)
                    if m.detail:
                        w.panel(s, z+.82, 1.34, .09, edge, .16)
                        w.panel(s, z-.46, .94, .32, dark, .075)
                        for sign in (-1, 1):
                            w.panel(s+sign*.716, z, .09, 3, trim, .08)
                        if k == 3:
                            w.panel(s, z+2.8, 1.32, .1, edge, .16)
            if j:
                w.box(step*j, 5.48, .78, .32, 17.66, "a1acb6", .09)
                if m.detail:
                    for k in range(24):
                        w.panel(step*j, 6+k*.7, .78, .065, edge, .3)
        start = rear_loss + .02 if w is rear else 0
        for z in [9.45, 13.75, 18.05, 22.89]:
            w.box((w.length+start)/2, z, w.length-start, .42, .17, trim, .18)

    def shop(w, a, b, n, base, h, door=-1):
        step = (b-a)/n
        for i in range(n):
            s = a+(i+.5)*step
            w.panel(s, base, step-.09, h, room_window("548394", *w.pt(s, base)), .115)
            if m.detail:
                w.panel(s, base+h-.82, step-.1, .08, trim, .17)
                if i == door:
                    for offset in [-.46, 0, .46]:
                        w.panel(s+offset*step, base, .085, 2.8, dark, .21)
                    w.panel(s, base+2.8, step-.09, .13, dark, .21)
                    for offset in [-.15, .15]:
                        w.panel(s+offset, base+.9, .055, .57, trim, .25)

    shop(front, 0, 29.6, 17, 5.2, 4.5)
    for a, b, n, color in [(0, 15, 8, "394f69"), (15, 29.6, 7, "323941"),
                           (29.6, 34, 2, "bb8964"), (34, 37.1, 2, "984642")]:
        shop(front, a, b, n, .12, 3.71, n//2)
        front.box((a+b)/2, 3.87, b-a-.04, .34, 1.24 if a < 29 else 5.8, color, .16)
    if m.detail:
        for j in range(17):
            front.panel(31.8, 4.1+j*.31, 4.34, .041, "8c604a", .385)
    front.box(14.8, 9.77, 29.6, .35, .18, trim, .13)
    shop(side, 70, 89.25, 11, .12, 3.71, 10)
    side.box(79.62, 3.89, 19.24, .35, 1.22, "394f69", .17)
    shop(side, 83.8, 89.25, 3, 5.6, 2.12)
    side.panel(86.5, 7.9, 5.28, 1.86, "a84955", .1)
    # Projecting diagonal entrance and folded canopy at the bank.
    entry = m.wall((20, 42.8), (16.72, 46.08))
    m.prism([entry.a, entry.b, (16.72,42.8)], 0, 3.33, trim, False)
    shop(entry, .18, 4.45, 2, .08, 3, 0)
    for w in m.walls([entry.a, entry.b, (16.72,42.8)]):
        m.tri(w.pt(0,3.33), w.pt(w.length,3.33), (*NE,4.95), metal("a9cbd3"))

    for s in (7, 17, 41, 49, 65):
        side.panel(s, 3.2, 3.1, .91, edge, .08)
        if m.detail:
            for k in range(5):
                side.panel(s, 3.26+k*.17, 3, .055, trim, .14)
    for s in (21, 23, 55, 57):
        side.panel(s, .08, 1.88, 3, dark, .07)
    shop(rear, 8, 34.9, 14, .1, 4.3, 9)
    rear.box(21.45, 4.5, 26.9, .45, .8, edge, .18)
    for left, right in [(rear_loss+.1, 3.775), (4.025, 7.575)]:
        s, width = (left+right)/2, right-left
        rear.panel(s, .08, width, 4.68, "5c6872", .08)
        if m.detail:
            for k in range(18):
                rear.panel(s, .2+k*.24, width, .052, "87959c", .14)
    for i in range(36):
        y = -42+i*2.25
        m.box(17.57, y, 5.48, 1.23, 1.47, .94, "adb3b4", top=edge)
        if m.detail:
            m.column(17.57, y, 6.42, .46, .08, dark, 8)

    for x,y,b,d,h in [(-13.15,-35.2,3.43,7.74,3), (-15.32,19.2,2.7,7.18,2.9)]:
        m.box(x,y,24.48,b,d,h+.02, "80898c", top=edge)
        if m.detail:
            m.box(x,y+1,24.5,b+.16,1.3,h-.46,"9ba5a8")
    for x,y,n in [(-12,35,3),(-6,28,4),(3,28,5),(11,8,3),
                  (-15,-12,4),(-6,-32,4),(3,-30,3),(12,-26,2)]:
        for i in range(n):
            u,v = x+(i%3)*1.56,y+(i//3)*1.62
            m.box(u,v,24.47,1.24,1.34,.83,"a0a3a1",top="717b7c")
            if m.detail:
                m.column(u,v,25.3,.44,.1,edge,8)
