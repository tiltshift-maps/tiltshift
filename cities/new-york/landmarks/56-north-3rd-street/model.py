"""North Third. Positive x runs toward Kent, y into the block."""
from art import brick, glass, metal, room_window

PLACE = dict(name="52–56 North 3rd Street", at=[-73.96364917, 40.71754117],
             group="building", angle=143.61758, replace=[[0, 0, 3, 3]],
             frame=345, view=[0, -9.7, 5.15, 21.17, 34, -141])

red = brick("a35c49")
iron = metal("292f36")
alloy = metal("c4c7bc")
rim = metal("858982")
A, B = (-7.618, -12.234), (7.574, -12.691)
C, D = (7.574, 12.462), (-7.622, 12.469)
E, F = (7.574, 5.35), (-7.621, 5.35)


def frontage(m, w):
    # Full-depth reveals on the two commercial openings and end doors.
    edge = 0
    for x, span, h, depth, kind in [(.82, 1.02, 2.92, .32, 'door'),
                                     (4.77, 3.84, 4.12, .37, 'studio'),
                                     (10.45, 3.84, 4.12, .28, 'shutter'),
                                     (14.36, 1.04, 2.92, .44, 'door')]:
        l, r = x-span/2, x+span/2
        w.panel((edge+l)/2, 0, l-edge, 9.1, red, 0)
        w.panel(x, h, span, 9.1-h, red, 0)
        edge = r
        for s, t in [(l, r), (r, l)]:
            a, b = (0, -depth) if s == l else (-depth, 0)
            m.quad(w.pt(s,0,a), w.pt(s,0,b), w.pt(s,h,b), w.pt(s,h,a), "76645a")
        m.quad(w.pt(l,h,0), w.pt(l,h,-depth), w.pt(r,h,-depth), w.pt(r,h,0), iron)
        w.panel(x, 0, span, h, iron, -depth)
        if kind == 'shutter':
            w.box(x, .07, span-.14, .08, h-.18, metal("a7aaa7"), -depth+.035)
            if m.detail:
                for i in range(20):
                    w.box(x, .17+i*.193, span-.16, .062, .036, "858b8b", -depth+.092)
            w.box(x, 4.24, 2.15, .11, .45, "dbd7ca", .05)
        else:
            n = 4 if kind == 'studio' else 1
            top = 3.54 if n == 4 else 2.82
            for i in range(n):
                s = l+span*(i+.5)/n
                paint = room_window("45616a", *w.pt(s,.14))
                w.box(s, .14, span/n-.083, .07, top-.14, paint, -depth+.03)
                for z in ([2.09] if i == 0 else [.79,1.46,2.09]):
                    w.box(s, z, span/n-.065, .065, .068, iron, -depth+.087)
            if m.detail:
                w.box(l+span/n-.15, .84, .04, .105, .49, alloy, -depth+.105)
                if n == 4:
                    for i in range(7):
                        w.box(x, 3.59+i*.071, span-.06, .09, .027, "505459", -depth+.04)
            if n == 4:
                for s in (l, r):
                    w.box(s, 0, .072, .14, h, iron, .035)
                w.box(x, h, span+.08, .16, .085, iron, .04)
    w.panel((edge+w.length)/2, 0, w.length-edge, 9.1, red, 0)

    # White paired casements with lower lights, flanked by dark slots.
    for x, span, z, h, count in [(1.65,.92,5.25,2.09,2), (4.2,2.62,4.93,2.45,3),
                                 (6.68,.87,5.14,2.54,1), (8.52,.87,5.14,2.54,1),
                                 (11,2.62,4.93,2.45,3), (13.55,.92,5.25,2.09,2)]:
        frame = alloy if count > 1 else metal("62574e")
        w.box(x,z,span,.09,h,frame,.038)
        tint = room_window("66838a", *w.pt(x,z))
        for i in range(count):
            s = x+span*((i+.5)/count-.5)
            w.box(s,z+.07,span/count-.092,.055,h-.14,tint,.105)
            if m.detail and count == 3 and i != 1:
                w.box(s,z+.73,.049,.06,h-.79,frame,.155)
        w.box(x,z+.64,span,.065,.09,frame,.15)
        if m.detail:
            w.box(x,z-.075,span+.1,.22,.074,rim,.09)
            if count == 3:
                for dz in (.19,.45):
                    w.box(x,z+dz,span,.056,.037,alloy,.156)
            if count == 1:
                w.box(x,z+h,span+.12,.11,.115,brick("834733"),.035)
    if m.detail:
        for s in (1.57,7.66,13.63):
            w.box(s,3.8,.17,.19,.48,alloy,.09)
        for s in (2.53,7.02):
            m.beam(w.pt(s,4.57),w.pt(s,4.75,.54),.033,iron)
            m.column(*w.xy(s,.54),4.6,.16,.16,alloy,8,upper=.055)
        w.box(7.63,3,.08,.74,.48,"e2e0d7",.36)


def garden(m):
    # Two terraces separated by a long glazed roof light and service spine.
    m.box(-3.69,-3.55,9.1,7.24,16.86,.065,"718258")
    m.box(4.4,-3.55,9.1,5.65,16.86,.07,"535c51")
    m.box(.66,-8.13,9.1,2.7,6.1,1.34,"aaa79b",top="c2bfb2")
    for y in (-9.6,-7.1):
        m.box(.66,y,10.44,1.07,1.16,.25,rim,top="505657")
    m.box(.65,-2.03,9.1,2.69,6.1,.94,metal("686f69"),top=glass("61747a"))
    for i in range(7):
        m.box(.65,-5.02+i,10.04,2.69,.075,.075,alloy)
    if m.detail:
        for x in (-.58,.65,1.88):
            m.box(x,-2.03,10.04,.066,6.1,.08,alloy)
    for i in range(9):
        y = -10.8+i*1.8
        m.box(2.4,y,9.16,.52,1.72,.45,"796354")
        m.column(2.4,y,9.61,.42,.78+.21*(i%3),"405939",7,upper=.25)
    m.box(-6.26,-9.55,9.16,1.8,3.65,.34,"cfcaba")
    for x in (-6.67,-5.86):
        m.box(x,-6.7,9.16,.65,1.45,.36,"898880")
    for x in (-7.48,7.43):
        m.box(x,-3.48,9.1,.23,17.54,.42,"8f8275",top=alloy)
    m.box(-.02,5.19,9.1,15.12,.27,.43,"988777",top=alloy)
    # Set back from the coping, with supports at both ends.
    for i in range(11):
        m.box(-7+i*1.4,-11.75,9.1,.065,.065,1.04,rim)
    for z in (9.69,10.14):
        m.box(0,-11.75,z,14.08,.056,.055,alloy)
    for i in range(6):
        x = -6.35+i*1.12
        m.box(x,-11.12,9.16,.95,.54,.4,"817266")
        m.column(x,-11.12,9.56,.34,.69+i%2*.25,"586b41",6,upper=.19)


def build(m):
    for a,b in ((B,E),(F,A)):
        side = m.wall(a,b)
        side.panel(side.length/2,0,side.length,9.1,red,0)
    m.cap([A,B,E,F],9.1,"939284")
    front = m.wall(A,B)
    frontage(m, front)
    front.box(front.length/2,9.1,front.length,.28,.085,alloy,-.095)
    m.prism([E,C,D,F],0,5.4,brick("8e6152"),cap="9b9788")
    back = m.wall(E,F)
    back.panel(back.length/2,5.4,back.length,3.7,red,0)
    for x in (1.55,3.49,6.4,8.8,11.71,13.65):
        back.box(x,5.54,1.49,.1,2.57,iron,.04)
        back.box(x,5.65,1.32,.08,2.37,room_window("587580",*back.pt(x,5.65)),.12)
        if m.detail:
            back.box(x,6.42,1.38,.07,.064,alloy,.18)
    garden(m)
    m.box(-4.72,8.85,5.4,5.31,6.42,.09,"6b7850")
    for x in (-7.48,7.43):
        m.box(x,8.9,5.4,.24,7.09,.48,"947966",top=alloy)
    m.box(-.01,12.32,5.4,14.65,.24,.48,"947966",top=alloy)
    for i in range(3):
        m.box(4.92,6.89+i*1.74,5.4,1.38,1.35,.78,rim,top="c8c7bf")
        if m.detail:
            m.column(4.92,6.89+i*1.74,6.18,.49,.06,iron,10)
    if m.detail:
        for i in range(13):
            m.box(.2,5.9+i*.47,5.4,3.98,.436,.06,"ac9377")
