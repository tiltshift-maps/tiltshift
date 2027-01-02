from art import brick, glass, metal, room_window

PLACE = dict(name="69 Washington Place", at=[-73.99940997, 40.73202324],
             group="building", angle=-32.84, replace=[[0, 0, 2, 2]],
             view=[0.22, -11.85, 8, 21.17, 28, 42], frame=320)


def build(m):
    b = m.box
    front = -13.395
    half = 3.245
    face = m.wall((-half, front), (half, front))
    stone, edge, shade = "755345", "946e59", "543c37"
    sash, iron = "eee4cf", metal("29282b")
    roof = "938e86"
    clay = brick("af6249")
    # The three survey roof runs, with the raised front roof edge
    # and access bulkhead distinguished from the habitable floors.
    for y, end, h, color in [(front, 0, 15.84, clay), (0, 4.73, 14, brick("985e48")),
                              (4.73, 13.395, 5.9, brick("87604e"))]:
        m.prism([(-half, y), (half, y), (half, end), (-half, end)], 0, h, color, cap=roof)
    b(3.5375, 3.524, 0, .585, 8.408, 5, "947660")
    for x in (-3.155, 3.155):
        b(x, -6.6, 15.84, .18, 13.2, .34, stone)
        b(x, 2.365, 14, .18, 4.73, .28, stone)
        b(x, 9.06, 5.9, .18, 8.66, .31, stone)
    b(0, -.09, 15.84, 6.13, .18, .34, stone)
    b(-1.46, -2.08, 15.84, 2.52, 3.05, 1.42, brick("925840"))
    b(-1.46, -2.08, 17.26, 2.68, 3.21, .14, "c3baaa")
    b(2.46, -6.48, 15.84, .77, 1.3, 1.1, clay)
    b(2.46, -6.48, 16.94, .91, 1.44, .16, "d9c7aa")
    for x, y, z in [(1.34, -3, 15.84), (-1.58, 2.47, 14), (1.3, 10.67, 5.9)]:
        b(x, y, z, 1.57, 1.95, .24, "655c53")
        b(x, y, z+.24, 1.43, 1.82, .09, glass("789090"))
        if m.detail:
            b(x, y, z+.33, .055, 1.83, .045, sash)
    for x in (.65, 1.71):
        b(x, 1.39, 14, .87, .95, .68, "c2bbae")
        if m.detail:
            m.column(x, 1.39, 14.68, .32, .05, "565853", 10)
    # Painted cornice, with a deep fascia and small brackets.
    for z, h, out, tint in [(15.03,.12,.15,stone), (15.15,.47,.21,"d0bca3"),
                             (15.62,.16,.42,sash), (15.78,.22,.49,"dbcbb5"),
                             (16,.18,.54,sash)]:
        b(0, front+.09-out/2, z, 6.45, out+.18, h, tint)
    if m.detail:
        for i in range(17):
            b((i-8)*.383, front-.29, 15.36, .133, .22, .26, sash)

    def railing(x, y, z, w, depth, h, count):
        for level in (.12, h):
            b(x, y, z+level, w, .055, .055, iron)
            for side in (-1, 1):
                b(x+side*w/2, y+depth/2, z+level, .045, depth, .045, iron)
        for i in range(count+1):
            px = x-w/2+i*w/count
            size = .068 if i in (0,count) else .036
            b(px, y, z, size, size, h+.11, iron)
            if m.detail and i%2 == 0:
                b(px, y, z+h+.065, .075, .075, .07, iron)
        if m.detail:
            for side in (-1,1):
                for i in range(1, int(depth/.15)):
                    b(x+side*w/2, y+.15*i, z, .035, .035, h+.06, iron)

    def opening(wall, x, z, w, h, street=False):
        assert w > .24 and h > .32
        s = x+half
        pane = room_window("536874", *wall.pt(s, z))
        wall.panel(s, z, w, h, sash if street else "52443c", .042)
        wall.panel(s, z+.076, w-.15, h-.152, pane, .066)
        wall.box(s, z-.13, w+.2, .23, .13, stone, .078)
        if street:
            wall.box(s, z+h, w+.23, .21, .15, stone, .071)
            wall.box(s, z+h+.15, w+.36, .31, .094, shade, .12)
            if m.detail:
                wall.box(s, z+h+.244, w+.44, .37, .057, edge, .15)
                for side in (-1,1):
                    wall.box(s+side*(w/2-.025), z-.255, .115, .16, .125, shade, .068)
        if m.detail:
            wall.panel(s, z+h/2-.033, w-.13, .066, sash, .091)
            wall.panel(s, z+.07, .039, h-.14, sash, .107)
            if street:
                for frac in (.25, .75):
                    wall.panel(s, z+h*frac, w-.14, .029, sash, .087)
    for x in (-2.05, .04, 2.11):
        for z,h in [(6.14,2.24), (9.46,1.83), (12.48,1.67)]:
            opening(face, x, z, 1.045, h, True)
        if x < 0:
            opening(face, x, 3.59, 1.045, 1.13, True)
        else:
            opening(face, x, 1.88, 1.045, 2.84, True)
            railing(x, front-.256, 1.75, 1.16, .26, .45, 8 if m.detail else 4)
            face.panel(x+half, .13, 1.09, 1.02, glass("34404a"), .154)
            if m.detail:
                for j in range(-3,4):
                    b(x+j*.145, front-.19, .1, .034, .04, 1.09, iron)
    # Rusticated basement and recessed panel effect on the left entrance.
    for row in range(3):
        for left,right in [(-half,-2.86),(-1.24,half)]:
            b((left+right)/2, front-.045, .557*row, right-left, .17, .536, "bf9680")
    b(1.0025, front-.088, 1.65, 4.485, .25, .1, edge)
    b(-2.05, front-.065, 0, 1.62, .18, 3.05, shade)
    face.panel(1.195, .06, 1.21, 2.16, "303d41", .18)
    face.panel(1.195, 2.42, 1.22, .47, glass("454041"), .18)
    for x in (-2.77,-1.33):
        b(x, front-.17, 0, .19, .18, 3.02, stone)
    for i in range(3):
        b(-2.05, front-.13, 3.05+i*.104, 1.75+i*.17, .35+i*.1, .104, (stone,shade,edge)[i])
    if m.detail:
        for x in (.88,1.51):
            for z in (.26,1.27):
                face.panel(x,z,.425,.78,"596064",.204)
                face.panel(x,z+.04,.35,.69,"263336",.226)
        face.box(1.195,1.12,.34,.056,.067,metal("d9ad64"),.213)
        face.box(.66,1.03,.065,.085,.21,metal("d9ad64"),.22)
    b(1.06, front-.69, 0, 4.16, 1.38, .105, "ad8c72")
    railing(1.06, front-1.29, .105, 4.04, 1.29, .92, 26 if m.detail else 12)
    for y, levels in [(4.73, (6.66,10.14)), (13.395,(.82,3.59))]:
        rear = m.wall((half,y),(-half,y))
        for z in levels:
            for x in (-1.98,0,1.98):
                opening(rear,x,z,1.12,1.72)
