"""The limestone townhouse between One Madison's lobby and number 27."""
from art import ashlar, brick, glass, metal, room_window, warm

PLACE = dict(name="25 East 22nd Street", at=[-73.98804885, 40.74029051],
             angle=-28.93051, group="building", replace=[[0, 0, 3, 4]],
             view=[0, -9, 15, 20.07, 36, 33], frame=320, detail=52)

L, R, F = -5.003, 5.116, -13.382
stone, trim, shade = ashlar("e7ddcb"), "f4ead7", "b9aa95"
iron, sash = metal("292b32"), "302d2a"
brickwork = brick("aa9482")
deck = "b4a593"


def frontage(m):
    wall = m.wall((0, F), (1, F))
    box, panel = wall.box, wall.panel
    # The left pavilion projects slightly ahead of the paired narrow bays.
    box(-2.78, 0, 4.44, .16, 21.26, stone, .08)
    for x, w, d in [(-2.78, 4.44, .16), (2.28, 5.67, 0)]:
        box(x, 0, w, .12, 1.6, ashlar("cdbfaa"), d)
        box(x, 1.58, w, .24, .16, trim, d)
    for i, (x, w, d) in enumerate([(-2.78, 1.95, .16), (.91, 1.36, 0), (3.69, 1.36, 0)]):
        for k, (z, h) in enumerate([(1.96, 3.16), (6.48, 2.33), (10.68, 2.26),
                                    (14.62, 1.88), (18.65, 1.85)]):
            if not i and not k:
                continue
            pane = room_window("4a5b67", x, F, z)
            panel(x, z-.08, w+.22, h+.22, shade, d+.04)
            panel(x, z, w, h, sash, d+.08)
            panel(x, z+.11, w-.19, h-.21, pane, d+.12)
            box(x, z-.13, w+.28, .32, .13, trim, d+.09)
            box(x, z+h+.18, w+.39, .31, .14, trim, d+.08)
            if m.detail:
                box(x, z+h+.05, w+.21, .23, .13, shade, d+.065)
                box(x, z+h+.32, w+.46, .39, .06, trim, d+.09)
                n = 3 if not i and k in (1, 2) else 2
                for j in range(1, n):
                    panel(x+w*(j/n-.5), z, .085, h, sash, d+.16)
                panel(x, z+h*(.73 if k<3 else .42), w, .095, sash, d+.17)
                for sign in (-1, 1):
                    box(x+sign*(w/2+.06), z, .09, .18, h+.07, trim, d+.08)
                    box(x+sign*w*.47, z-.23, .13, .21, .1, shade, d+.07)
            if k < 2:
                wall.model.quad(wall.pt(x-w*.55,z+h,d+.14), wall.pt(x+w*.55,z+h,d+.14),
                                wall.pt(x+w*.55,z+h-.29,d+.71), wall.pt(x-w*.55,z+h-.29,d+.71), iron)
                if m.detail:
                    for s in (-1, 1):
                        m.beam(wall.pt(x+s*w*.54,z+h-.75,d+.14),
                               wall.pt(x+s*w*.54,z+h-.29,d+.71), .025, iron)
        if i:
            wall.arch(x, .02, 1.44, 1.26, iron, .11)
            if m.detail:
                for j in range(-5, 6):
                    box(x+j*.125, 1.86, .035, .04, 1, iron, .35)
                box(x, 2.85, 1.5, .055, .055, iron, .35)

    # Raised entrance and the sunken area beside it.
    x = -2.78
    panel(x, 1.62, 2.62, 3.78, "19191b", .23)
    for s in (-1, 1):
        box(x+s*1.37, 1.61, .25, .39, 3.82, trim, .29)
        box(x+s*1.37, 5.07, .36, .55, .38, shade, .38)
        if m.detail:
            for z,h in ((1.83,.83),(2.78,1.74)):
                panel(x+s*.49,z,.88,h,"423936",.28)
                panel(x+s*.49,z+.07,.75,h-.14,"211f20",.32)
            box(x+s*.1,2.45,.055,.07,.33,metal("c49b51"),.38)
            u=x+s*1.72
            box(u,3.26,.29,.34,.55,iron,.42)
            box(u,3.34,.23,.36,.39,warm("ffce88"),.46)
            box(u,3.81,.39,.42,.09,iron,.42)
    box(x,5.4,3.13,.61,.28,shade,.37)
    box(x,5.68,3.38,.78,.16,trim,.39)
    box(x,4.96,2.55,1.06,.11,iron,.69)
    for j in range(10):
        box(x,0,3.06,.25,(j+1)*.167,"645f5d",2.55-j*.25)
        if m.detail:
            for s in (-1,1):
                box(x+s*1.65,0,.26,.25,.78+j*.167,stone,2.55-j*.25)
    if m.detail:
        m.beam(wall.pt(x,1.12,2.65),wall.pt(x,2.61,.38),.045,iron)
        for out,z in ((2.52,.23),(.52,1.65)):
            box(x,z,.06,.06,.96,iron,out)
        for j in range(41):
            box(-.94+j*.15,0,.033,.045,1.64,iron,2.22)
    for z in (.41,1.41,1.56):
        box(2.06,z,6.02,.06,.06,iron,2.22)
    for u in (-.94,1.31,2.35,5.05):
        box(u,0,.09,.09,1.79,iron,2.22)
    # Deep black fascia with eight corbels and an upper drip edge.
    for z,h,d in ((21.22,.14,.36),(21.36,.66,.22),(22.02,.23,.92),(22.25,.13,1.02)):
        box(.055,z,10.11,d,h,iron,d/2)
    for j in range(8):
        u=-4.47+j*1.29
        box(u,21.51,.31,.57,.53,iron,.4)
        if m.detail:
            box(u,21.86,.43,.73,.16,"474448",.5)
            box(u,21.43,.38,.39,.09,"534e4a",.35)


def build(m):
    plan = [(L,F),(R,F),(R,12.673),(.739,12.673),(.739,13.899),(L,13.899)]
    m.prism(plan,0,22.38,brickwork,cap=deck)
    # Fill only the seam below the adjoining custom wing's roof.
    m.prism([(-5.307,F),(L,F),(L,13.899),(-5.203,13.899)],0,17.65,brickwork)
    m.wall((0,F),(1,F)).panel(.056,0,10.119,22.36,stone,.018)
    frontage(m)
    for a,b in zip(plan,plan[1:]+plan[:1]):
        w=m.wall(a,b)
        w.box(w.length/2,22.38,w.length,.18,.52 if a==plan[0] else .82,stone,-.09)
    # Rear two planes straddle the shallow return at the lot corner.
    for x,y in [(-3.65,13.899),(-1.04,13.899),(1.89,12.673),(4,12.673)]:
        w=m.wall((x,y),(x-1,y))
        for j in range(5):
            z=1.97+j*4.12
            w.panel(0,z,1.53,2.51,sash,.045)
            w.panel(0,z+.1,1.34,2.3,room_window("536570",x,y,z),.09)
            if m.detail:
                w.panel(0,z,.09,2.5,iron,.13)
                w.box(0,z-.1,1.7,.26,.12,shade,.07)
    # Set-back top floor, front screen and west service stack.
    pent=[(L,-8.46),(R,-8.46),(R,5.19),(1.26,5.19),(1.26,6.05),(-1.31,6.05),(-1.31,5.25),(L,5.25)]
    m.prism(pent,22.38,26.4,"a49786",cap="858078")
    for a,b in [(pent[0],pent[1]),(pent[2],pent[3]),(pent[4],pent[5]),(pent[6],pent[7])]:
        w=m.wall(a,b)
        n=round(w.length/1.33)
        for i in range(n):
            u=w.length*(i+.5)/n
            w.panel(u,22.65,w.length/n-.11,3.17,room_window("465966",*w.pt(u,22.65)),.06)
        w.box(w.length/2,26.11,w.length,.29,.22,iron,.08)
    for x,y,z,w,d,h in [(3.04,-9.46,22.38,4.14,2,25.3),(-3.45,-5.84,26.4,3.08,2,27.6),
                        (-3.97,-1.69,26.4,2.06,6.29,28.2),(-1.92,-.95,26.4,2,4.8,29.5),
                        (-3.15,6.18,22.38,3.69,1.85,24.6)]:
        m.box(x,y,z,w,d,h-z,"928b80",top="c8c3b6",bottom=False)
        if m.detail:
            for j in range(4):
                m.box(x,y-d/2-.04,h-.78+j*.14,w*.73,.1,.07,iron)
    # Rear terrace arbor, planters and mechanical grilles.
    for x in (-4.42,-.23,4.47):
        m.box(x,11.35,22.38,.19,.2,2.52,"816650")
    m.box(.04,11.35,24.9,9.47,.21,.22,"916f54")
    for i in range(12):
        m.box(-4.47+i*.82,11.3,25.12,.11,1.64,.16,"ad8e6d")
    for x,y,w,d in [(-4.39,9.41,.64,3.93),(4.49,8.46,.65,5.51),(-2.2,12.68,4.64,.58),(-2.59,-12.4,3.98,.55)]:
        m.box(x,y,22.38,w,d,.53,shade)
        m.box(x,y,22.91,w-.09,d-.08,.46,"536540")
    for y in (-4.92,-2.89):
        m.box(2.41,y,26.4,2.22,1.64,.67,metal("aea99e"))
        for x in (1.89,2.94):
            m.column(x,y,27.07,.43,.09,iron,10)
            if m.detail:
                m.column(x,y,27.16,.13,.05,"929594",8)
