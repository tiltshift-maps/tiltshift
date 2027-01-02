"""20 East 14th. Local +Y points across 14th Street."""
from art import brick, glass, metal, room_window

PLACE = dict(name="20 East 14th Street", group="building",
             at=[-73.992763231718, 40.735270315668], angle=-28.88751,
             view=[0, 16, 12.3, 20.53, 43, -144], frame=320,
             replace=[[0, 0, 2, 2]])

iron = metal("33343e")
zinc = metal("909599")
cream = "e7dbc2"
stone = "c4ae90"
joint = "ab9c87"
red = "b82f43"


def build(m):
    b = m.box
    masonry = brick("987666")
    # Registered survey terraces. Split the shell at the returns to avoid
    # covering the low roof beneath the raised southern volume.
    w = 8.264
    b(0, -8.165, 0, w, 27.17, 12.7, masonry, top="686667")
    b(0, 11.305, 0, w, 11.77, 24.56, masonry, top="aaaba7")
    b(0, 19.47, 0, w, 4.56, 20, cream, top="887e72")
    m.prism([(-2.7,-19.18), (4.132,-19.18), (4.132,-10.14),
             (.91,-10.14), (.91,-11.08), (-2.7,-11.08)],
            12.7, 17.1, masonry, cap="8b8983")

    def pane(x, y, z, width, height, tint, side=1):
        left, right = x+side*width/2, x-side*width/2
        m.quad((left,y,z), (right,y,z), (right,y,z+height),
               (left,y,z+height), tint)

    # The shopfront has a separate narrow residential entrance.
    b(0, 21.79, 0, 7.78, .12, 4.88, iron)
    for x, width in [(-3.03,1.34),(-1.42,1.67),(.34,1.67),(2.46,2.36)]:
        sill = .12 if x in (-3.03, .34) else .45
        pane(x, 21.89, sill, width, 3.3-sill, glass("486073"))
        if m.detail:
            b(x, 21.94, 2.52, width, .09, .09, zinc)
            b(x, 21.94, sill, .06, .08, 2.52-sill, iron)
            if sill < .2:
                b(x+.16, 22, .96, .045, .1, .56, zinc)
    b(.7, 21.93, 3.31, 6.23, .28, 1.54, red)
    b(.7, 22.48, 3.12, 6.31, 1.52, .27, "872936")
    b(.7, 23.26, 3.13, 6.36, .11, .45, red)
    b(-3.09, 21.91, 3.4, 1.31, .11, 1.12, metal("626069"))
    if m.detail:
        for i in range(6):
            b(-3.09, 22, 3.52+i*.16, 1.18, .1, .05, iron)

    # Cream rainscreen with narrow reveals and double-hung pairs.
    for row, sill in enumerate((6.2, 10.4, 14.8)):
        for x in (-2.55, 0, 2.55):
            b(x, 21.79, sill-.08, 2.32, .11, 2.27, iron)
            paint = room_window(("516478","536884","465d78")[row], x, 21.75, sill)
            pane(x, 21.88, sill, 2.17, 2.11, paint)
            b(x, 21.92, sill, .093, .09, 2.12, iron)
            b(x, 21.92, sill+1.01, 2.2, .09, .077, iron)
            b(x, 21.89, sill-.16, 2.39, .31, .1, stone)
        b(0, 21.84, sill+2.37, 7.49, .21, .11, stone)
        if m.detail:
            b(0, 21.86, sill+2.49, 7.5, .24, .07, "f3ebd5")
            for i in range(-3,4):
                b(i*1.275, 21.79, sill+2.56, .026, .03, 1.46, joint)
            b(0, 21.81, sill+3.27, 8.17, .035, .03, joint)
    b(0, 21.85, 19.65, 8, .28, .22, stone)
    b(0, 21.88, 19.87, 8, .34, .15, "f5ebd6")
    if m.detail:
        for x,z in [(2.05,14.8),(.53,6.2)]:
            b(x, 22.08, z, .69, .52, .42, zinc)
            for i in range(4):
                b(x, 22.36, z+.07+i*.082, .56, .04, .038, iron)

    def railing(y,z):
        for dz in (.12, .92, 1.1):
            b(0,y,z+dz,8.04,.067,.059,iron)
        n = 48 if m.detail else 10
        for i in range(n+1):
            b(-4+8*i/n,y,z,.038 if i%6 else .071,.06,1.1,iron)

    railing(21.54,20)
    b(0,17.24,20,8.2,.15,4.56,metal("4c4951"))
    for i in range(5):
        x = (i-2)*1.18+.33
        pane(x,17.36,20.3,1.06,3.09,room_window("81909c",x,17.36,20.3))
        b(x,17.39,22.5,1.08,.07,.086,iron)
    railing(17.02,24.56)
    for x in (-4,4):
        b(x,11.31,24.56,.19,11.74,.39,stone)
        b(x,-8.15,12.7,.17,27.1,.36,masonry)
    b(0,5.55,24.56,8,.22,.39,stone)
    # Rear-facing openings above the lower connecting roof.
    for y, levels, xs in [(5.42,(13.73,17.6,21.4),(-2.73,-.97,.97,2.73)),
                          (-19.18,(13.57,),(-1.48,.64,2.75)),
                          (-21.75,(3.2,8.05),(-2.63,0,2.63))]:
        for z in levels:
            for x in xs:
                pane(x,y-.04,z,1.1,1.95,room_window("495d68",x,y,z),-1)
                if m.detail:
                    b(x,y-.1,z+.94,1.12,.09,.07,iron)
                    b(x,y-.12,z-.11,1.34,.28,.12,stone)
                    b(x,y-.08,z+1.96,1.31,.16,.23,"b09078")
    # Raised curb, small plant and vents. Preserve the peak in both meshes.
    b(-1.76,10.7,24.56,2.88,3.56,1.34,metal("777678"))
    b(-1.76,10.7,25.9,3.05,3.69,.1,"bcbab4")
    for x,y,z in [(2.33,7.68,24.56), (-1.25,-4.3,12.7), (2,-14,17.1)]:
        b(x,y,z,1.66,2.63,.75,zinc)
        for dy in (-.58,.58):
            m.column(x,y+dy,z+.75,.49,.08,iron,10)
            if m.detail:
                for i in range(-2,3):
                    b(x+i*.16,y+dy,z+.84,.04,.72,.04,zinc)
    for x,y in [(2.6,12), (2.6,13.3),(-3,7.13)]:
        m.column(x,y,24.56,.18,.69,zinc,8)
        m.column(x,y,25.25,.26,.11,iron,8)
