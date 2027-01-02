"""The single and double Venetian bays of the former Ambler dwelling."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window, window

PLACE = dict(name="25 West 23rd Street", at=[-73.99044565, 40.74221914],
             angle=-28.936, group="building", view=[.28, -13.7, 8.6, 20.65, 54, 34],
             replace=[[0, 0, 2, 2]])

F, E, STEP = -14.537, 3.889, 5.44
iron = metal("453b3b")
frame = metal("343742")
stone = "dfceb5"
ivory = "fff0d6"
trim = "876c60"
roof = "cdc9c0"


def build(m):
    # The generated western wall ends partway along the back extension.
    west = [(-3.345, STEP), (-3.323, -1.936), (-3.324, -13.434)]
    back = [(E, F), (E, STEP)] + west
    notch = [(-3.312, F), (-.93, F), (-.55, F+.76), (1.45, F+.76), (1.83, F)]
    m.prism(notch+back, 0, 3.34, frame, cap=False)
    m.prism([notch[0]]+back, 3.34, 17.1, brick("bb5941"), cap=roof)
    m.box(.45, F+.38, 3.34, 2.76, .76, .12, "977151", top=False)
    m.prism([west[0], (E, STEP), (E, 14.537), (-3.889, 14.537),
             (-3.889, 8.833), (-3.348, 8.833)], 0, 6.7, brick("998075"), cap="928882")

    def bar(x, z, w, h, d, paint, start=0):
        assert min(w, h, d-start) > 0
        m.box(x, F-(d+start)/2, z, w, d-start, h, paint)

    def pane(x, z, w, h, d, paint):
        assert w > 0 and h > 0
        y = F-d
        a, b = x-w/2, x+w/2
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), paint)

    def curve(x, z, rx, rz, width, d, paint, full=False):
        n = 16 if m.detail else 8
        def point(i, inset):
            t = i*pi*(2 if full else 1)/n
            return x+(rx-inset)*cos(t), F-d, z+(rz-inset)*sin(t)
        for i in range(n):
            m.quad(point(i,0), point(i+1,0), point(i+1,width), point(i,width), paint)

    # Angled shop reveals, recessed pair of doors and separate west entry.
    for x, w, d, tint in [(-2.59, 1.02, .025, glass("425261")),
                          (-1.52, .88, .025, glass("67818a")),
                          (-.025, .84, -.73, window("986744")),
                          (.925, .84, -.73, window("986744")),
                          (2.33, .82, .025, glass("786358")),
                          (3.28, .83, .025, glass("526775"))]:
        pane(x, .17, w, 2.16, d, tint)
        pane(x, 2.46, w, .73, d, glass("b58a58"))
        if m.detail:
            bar(x, .08, w, .08, d+.05, trim, d-.04)
    for x, s in [(-.93, 1), (1.83, -1)]:
        for z,h in [(.17,2.16), (2.46,.73)]:
            a,b = (x+s*.03,F+.01), (x+s*.37,F+.69)
            if s < 0:
                a,b = b,a
            m.quad((*a,z), (*b,z), (*b,z+h), (*a,z+h), glass("916e50"))
    if m.detail:
        for x in (.32, .58):
            bar(x, .88, .045, .63, -.62, metal("d1ae77"), -.76)
    bar(.29, 3.34, 7.16, 1.15, .12, frame)
    bar(.29, 4.49, 7.19, .1, .19, iron)
    bar(.29, 4.59, 7.15, 3.07, .055, frame)
    for i in range(5):
        x = .29+(i-2)*1.33
        tint = room_window("688091", x, F, 4.7)
        pane(x, 4.72, 1.2, 2.05, .08, tint)
        pane(x, 6.91, 1.2, .61, .08, tint)
        if m.detail:
            for j in (-1,1):
                bar(x+j*.614, 4.68, .036, 2.89, .137, "85878b", .055)
    for z,h,d,c in [(6.78,.11,.17,frame),(7.62,.19,.25,stone),
                    (8.24,.13,.22,iron),(8.37,.07,.29,trim)]:
        bar(.29,z,7.17,h,d,c)

    # Alternating quoin courses at both ends and the off-centre division.
    for x in (-3.055,-.94,3.62):
        bar(x,8.44,.31,7.2,.057,"ab9076")
        for k in range(12):
            bar(x,8.46+k*.6,.45,.28,.104,trim,.055)

    for x,w in [(-2,1.22),(1.36,2.34)]:
        bar(x,8.44,w,4.34,.05,iron)
        bar(x,11.26,w,.13,.21,iron)
        bar(x,11.71,w,.09,.17,trim)
        bar(x,11.8,w,1.24,.072,iron)
        # Dark tympanum under the upper hood.
        for i in range(12):
            def edge(j):
                t = pi*j/12
                return x+(w/2+.11)*cos(t), F-.073, 13.04+.83*sin(t)
            m.tri((x,F-.073,13.04),edge(i),edge(i+1),iron)
        curve(x,13.04,w/2+.22,.96,.136,.18,trim)
        if m.detail:
            curve(x,13.04,w/2+.25,1,.048,.21,stone)
            for s in (-1,1):
                bar(x+s*(w/2+.16),12.73,.19,.33,.24,trim)
            bar(x,14.02,.12,.31,.16,trim)
        bar(x,13.81,.23,.31,.275,trim)
        # Recessed cream panels with three and five linked roundels.
        bar(x,14.64,w,.68,.09,stone)
        if m.detail:
            count = 3 if x < 0 else 5
            for i in range(count):
                curve(x+(i-count//2)*(w-.16)/count,14.98,.207,.218,.047,.12,ivory,True)
            for z in (14.61,15.29):
                bar(x,z,w+.08,.075,.16,ivory,.08)

    for i,x in enumerate((-2,.80,1.92)):
        for z,spring in [(8.49,10.59),(11.86,13.04)]:
            tint = room_window(("879a99","405060","566575")[i], x, F, z)
            pane(x,z,.9,spring-z,.101,tint)
            for j in range(10):
                def head(k):
                    t = pi*k/10
                    return x+.45*cos(t), F-.101, spring+.45*sin(t)
                m.tri((x,F-.101,spring),head(j),head(j+1),tint)
            curve(x,spring,.598,.598,.09,.20,ivory)
            bar(x,z+(spring-z)*.58, .94,.075,.16,iron,.09)
            if m.detail:
                bar(x,z,.034,spring+.44-z,.17,iron,.10)
                curve(x,spring,.50,.50,.048,.14,trim)
            if z < 10:
                bar(x,11.05,.17,.21,.245,ivory)
                if m.detail:
                    curve(x,11.55,.117,.117,.043,.146,trim,True)
    for x in (-2.55,-1.45,.25,1.36,2.47):
        for z,h in [(8.44,2.15),(11.8,1.24)]:
            bar(x,z,.089,h,.21,stone,.04)
            if m.detail:
                for level in (z,z+h-.075):
                    bar(x,level,.126,.075,.242,ivory,.1)

    # Scalloped apron and deep, paired corbels.
    for z,h,d in [(15.69,.14,.18),(15.83,.78,.145),(16.61,.15,.46),(16.76,.21,.59),(16.97,.13,.63)]:
        bar(.29,z,7.175,h,d,iron)
    if m.detail:
        for i in range(17):
            curve(-3.075+i*.42,15.59,.21,.18,.054,.16,iron)
    for x in (-3.05,-.94,1.12,1.60,3.62):
        bar(x,15.62,.27,.99,.37,iron,.13)
        if m.detail:
            for z,d in [(15.74,.42),(16.36,.49)]:
                bar(x,z,.31,.145,d,metal("60504b"),.32)

    # Rear sash and low roof service details.
    for z in (8.53,12.02):
        for x in (-1.93,.28,2.49):
            m.box(x,STEP+.035,z,1.14,.07,2.18,room_window("546773",x,STEP,z))
            if m.detail:
                m.box(x,STEP+.071,z+1.15,1.16,.09,.08,frame)
                m.box(x,STEP+.08,z-.12,1.34,.16,.12,stone)
    for y,d,z,x in [(-4.55,19.98,17.1,.29),(9.98,9.08,6.7,.29)]:
        for side in (-1,1):
            m.box(x+side*3.49,y,z,.17,d,.23,trim)
    for x,y,w,d,z in [(-1.44,-4,1.3,1.55,17.1),(1.68,.6,1.46,1.95,17.1),
                      (.1,10.3,3.3,3.9,6.7)]:
        m.box(x,y,z,w,d,.34,metal("857f76"))
        m.box(x,y,z+.34,w-.19,d-.19,.09,glass("799198"))
        for s in (-1,1):
            m.box(x+s*w*.15,y,z+.43,.056,d-.14,.06,stone)
    m.box(.25,-7.48,17.1,6.79,.24,.21,"aaa499")
    if m.detail:
        for x in (-2.4,2.5):
            m.column(x,-6.7,17.1,.16,.35,iron,8)
            m.column(x,-6.7,17.45,.22,.08,stone,8)
