"""20 East 22nd Street. Local north points toward the street."""
from art import brick, glass, metal, room_window

PLACE = dict(name="20 East 22nd Street", at=[-73.98848934, 40.73999443],
             angle=-29.48, group="building", replace=[[0, 0, 3, 4]],
             view=[0, 3, 12, 20.19, 35, -144], detail=52)

# NYC photogrammetric ring in the pack's metric frame, including rear dogleg.
PLAN = [(4.072, 10.475), (3.566, 10.474), (-3.881, 10.469),
        (-3.867, -9.751), (-3.865, -11.903), (-.979, -11.901),
        (-.981, -9.563), (4.086, -9.559), (4.072, 9.649)]
IRON = metal("403c38")
TRIM = metal("705346")
TERRA = brick("bd805a")
ROOF = "e0dcd0"


def street(m):
    w = m.wall((4.1, 10.48), (-3.9, 10.48))
    # Projecting brick piers and shallow header course around paired ribbons.
    w.panel(4, 0, 7.94, 21.33, TERRA)
    for s, width in ((.36, .64), (4, .86), (7.64, .64)):
        w.box(s, 0, width, .21, 21.6, brick("ca9069"), .09)
    w.box(4, 20.32, 7.94, .28, 1.28, brick("cb946d"), .08)
    w.box(4, 20.23, 7.9, .3, .09, TRIM, .09)
    w.box(4, 21.6, 7.99, .43, .12, "816657", .04)
    for i in range(6):
        z = 3.05 + 3.04*i
        for j, s in enumerate((1.99, 6.01)):
            pane = room_window(("71868b", "506973", "889798")[(i+j*2)%3], *w.pt(s,z))
            w.panel(s, z-.09, 3.14, 1.97, IRON, .075)
            w.panel(s, z, 2.99, 1.79, pane, .11)
            for dx in (-.5, .5):
                w.panel(s+dx, z, .075, 1.79, TRIM, .15)
            w.box(s, z-.13, 3.16, .31, .1, TRIM, .15)
            if m.detail:
                w.panel(s, z+1.69, 2.99, .07, IRON, .145)
                w.box(s, z+1.88, 3.16, .17, .105, brick("945e44"), .09)
            if (i,j) not in ((3,1), (5,1)):
                ac = s + (.99 if j else -.99)
                w.box(ac, z-.64, .81, .53, .52, metal("afa99b"), .27)
                if m.detail:
                    w.panel(ac, z-.58, .7, .38, "514f49", .56)
                    for n in range(4):
                        w.panel(ac, z-.54+n*.083, .69, .032, "99968a", .59)

    w.panel(2, .1, 2.97, 1.96, glass("304750"), .08)
    w.panel(6, 0, 2.23, 2.35, IRON, .08)
    for s in (5.51, 6.49):
        w.panel(s, .17, .86, 2, glass("46555a"), .13)
    if m.detail:
        for k in range(14):
            w.panel(.6+k*.214, .12, .045, 1.93, IRON, .16)
        w.box(6, 2.35, 2.5, .74, .16, "26433e", .38)


def garden(m):
    # Private areaway. Gate is on the west, against the metal-front neighbor.
    m.box(1.17, 12.94, 0, 5.65, .32, .49, brick("85533f"))
    m.box(1.17, 12.94, .49, 5.7, .36, .09, "a77655")
    m.box(1.17, 12.54, .37, 5.48, .54, .54, "41572e")
    if m.detail:
        for k in range(13):
            m.column(-1.31+k*.41, 12.53, .79, .3, .19+.06*(k%3),
                     ("587535","66803e","4c6c3a")[k%3], 6, .17)
    for z in (.6, 2.15):
        m.box(.08, 13, z, 7.87, .07, .065, IRON)
    for x in (-3.77, -2.71, -1.65, 1.16, 3.97):
        m.box(x, 13, 0, .092, .09, 2.36, IRON)
    if m.detail:
        for i in range(43):
            x = -3.69+i*.18
            m.box(x, 13, .04 if x < -1.65 else .58, .04, .04,
                  2.27 if x < -1.65 else 1.73, IRON)
        m.box(-2.4, 13.06, 1.06, .3, .11, .6, metal("aea797"))
    vault = [(-1.08, 2.33), (-1.08, 2.58), (-.88, 2.84), (-.53, 3.01),
             (0, 3.08), (.53, 3.01), (.88, 2.84), (1.08, 2.58), (1.08, 2.33)]
    def edge(i,y):
        x,z = vault[i]
        return (x-2.67,y,z)
    for i in range(8):
        m.quad(edge(i,10.51), edge(i+1,10.51), edge(i+1,13.43),
               edge(i,13.43), "154a41")
        m.tri(edge(i,13.43), edge(i+1,13.43), (-2.67,13.43,2.32), "123e37")


def build(m):
    m.prism(PLAN, 0, 21.35, brick("915b45"), cap=ROOF)
    street(m)
    garden(m)
    for a,b,slots in ((PLAN[4], PLAN[5], (.81,2.03)),
                      (PLAN[6], PLAN[7], (.91,2.53,4.15))):
        w = m.wall(a,b)
        for i in range(6):
            for s in slots:
                z = 3.04*i+3.1
                w.panel(s,z,.97,1.68,room_window("566b70",*w.pt(s,z)),.06)
                if m.detail:
                    w.panel(s,z+.81,.99,.07,IRON,.1)
                    w.box(s,z-.1,1.11,.24,.1,"ad8c73",.08)
    for x in (-3.76,3.96):
        m.box(x,.44,21.35,.19,19.98,.28,"996f58")
    # Transverse change in roof level and small vent cluster on rear field.
    m.box(.1,1.23,21.35,7.35,2.29,1.57,"897669",top=ROOF)
    m.box(.1,1.23,22.92,7.51,2.44,.12,"cbc8bc")
    for x,y,r in ((-.64,-3,.52),(1.94,-3.15,.34),(-2.54,-8.1,.31)):
        m.box(x,y,21.35,2*r,2*r,.24,"a5a198")
        m.column(x,y,21.59,r*.66,.53,metal("777773"),8)
        m.column(x,y,22.12,r*.85,.12,"bdb7ac",8)
    if m.detail:
        for x in (-2.8,2.8):
            m.box(x,-5.27,21.35,.095,7.9,.08,"bdb9ae")
        for y in (-8.74,8.75):
            m.box(.12,y,21.35,7.46,.17,.12,"c9c5b9")
