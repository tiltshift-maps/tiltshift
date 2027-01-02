"""159 West 23rd. Local x runs along the storefront toward Sixth Avenue."""
from art import brick, glass, metal, room_window

PLACE = dict(name="159 West 23rd Street", group="building",
             at=[-73.9946849, 40.74403765], angle=-28.98,
             replace=[[0, 0, 1.6, 1.6]], anchor=[-2.405, -9, 17.6],
             frame=320, view=[-2.405, -16.9, 8.55, 20.65, 37, 33])


def build(m):
    west, east, front, back = -6.575, 1.765, -17.612, .22
    mid = (east + west) / 2
    iron, edge = metal("333238"), metal("58565a")
    dark, chalk = "24252a", "d9c6aa"
    roof = "726e69"
    # The long cross arm behind 155 steps in at Hyatt Place.
    arm = [(west, back), (east, back), (east, 9.403), (19.48, 9.403),
           (19.48, 12.30), (9.07, 12.29), (9.07, 12.626), (west, 12.626)]
    m.prism(arm, 0, 7.2, brick("967562"), cap="827e77")
    m.box(mid, (front+back)/2, 0, 8.34, back-front, 17,
          brick("a57c68"), top=roof, bottom=False)

    def face(x, z, w, h, paint, reach, start=0, rear=False):
        assert w > 0 and h > 0 and reach > start
        y = back + (reach+start)/2 if rear else front - (reach+start)/2
        m.box(x, y, z, w, reach-start, h, paint)

    face(mid, 7.12, 8.33, 9.88, chalk, .05)
    face(mid, 0, 8.33, 7.12, brick("363439"), .06)
    # Two different storefront spans above and below the tiled fascia.
    for i, (x, w, z, h) in enumerate([
            (-5.07, 2.30, .14, 2.94), (-2.79, 2.18, .14, 2.94),
            (-.95, 1.36, .08, 3), (.68, 1.32, .08, 3),
            (-5.24, 1.91, 4.19, 2.32), (-3.28, 1.91, 4.19, 2.32),
            (-1.32, 1.91, 4.19, 2.32), (.64, 1.91, 4.19, 2.32)]):
        face(x, z, w, h, dark, .102, .06)
        face(x, z+.06, w-.10, h-.12, room_window("344551", x, front, z), .127, .102)
        if m.detail:
            face(x, z+.03, w-.02, .08, edge, .15, .102)
            if i in (2, 3):
                face(x, 2.52, w-.03, .08, iron, .17, .102)
                face(x-.44, .91, .055, .69, metal("ceb89b"), .215, .127)
    face(mid, 3.15, 8.25, .96, iron, .13, .06)
    face(mid, 3.31, 7.24, .63, "aba8a1", .16, .13)
    face(mid, 3.19, 2.08, .88, dark, .22, .16)
    face(mid, 6.58, 8.29, .49, iron, .145, .06)
    for z in (6.3, 7.45):
        face(1.18, z, .07, .07, iron, .97, .05)
    face(1.18, 6.32, .16, 1.18, dark, 1.05, .37)

    for rear in (False, True):
        def sash(x, z, w, h, paint, reach, start):
            face(x, z, w, h, paint, reach, start, rear)
        for row, z in enumerate((7.61, 10.69, 13.77)):
            for col, x in enumerate((mid-2.68, mid, mid+2.68)):
                pane = room_window(("51606b", "64727b", "465362")[(row+2*col)%3],
                                   x, back if rear else front, z)
                sash(x, z, 1.36, 2.22, iron, .114, 0 if rear else .05)
                sash(x, z+.11, 1.12, 1.99, pane, .14, .114)
                sash(x, z-.09, 1.53, .13, edge, .245, 0 if rear else .05)
                if m.detail:
                    sash(x, z+1.09, 1.17, .065, dark, .182, .114)
                    for dx in (-.596, .596):
                        sash(x+dx, z+.075, .065, 2.09, edge, .164, .114)
                    sash(x, z+2.13, 1.29, .07, dark, .183, .114)
                if not rear and row == 1 and col != 1:
                    sash(x, z+.12, .76, .4, "bbb9ae", .51, .14)
                    if m.detail:
                        for j in range(4):
                            sash(x-.055, z+.19+j*.075, .51, .038, iron, .536, .51)
    # Stacked iron mouldings with pendant, stepped cast ornaments.
    for z, h, depth, tint in [(16.55,.09,.24,edge), (16.64,.15,.41,iron),
                               (16.79,.10,.32,edge), (16.89,.11,.48,dark),
                               (17,.42,.30,edge), (17.42,.13,.46,iron)]:
        face(mid, z, 7.73, h, tint, depth, -.13)
    for i in range(10):
        x = mid + (i-4.5)*.784
        face(x, 16.37, .29, .18, iron, .223, .05)
        face(x, 16.26, .12, .11, edge, .174, .05)
        if m.detail:
            for dx in (-.22,.22):
                face(x+dx, 16.45, .13, .1, edge, .192, .05)
            face(x, 16.76, .18, .16, edge, .455, .32)
            face(x, 17.09, .68, .25, iron, .327, .30)

    # Flat roofs. Keep the shadowed service roof low and clear.
    for x in (west+.12, east-.12):
        m.box(x, -8.696, 17, .23, 17.832, .46, "ae9987", top="c5b5a0")
    m.box(west+.12, 6.41, 7.2, .19, 12.36, .24, "ab9681")
    m.box(mid, .11, 17, 7.86, .20, .35, "aa9382")
    m.box(east-.11, 4.81, 7.2, .2, 9.18, .24, "ab9681")
    m.box(1.3, 12.505, 7.2, 15.46, .21, .24, "ab9681")
    m.box(-4.71, -2.16, 17, 1.43, 2.04, .32, iron, top="afa99b")
    for x,y,z in [(-5.71,-7,17),(-5.71,-12,17),(-.4,5,7.2), (4,11,7.2)]:
        m.column(x,y,z,.17,.39,edge,8)
        if m.detail:
            m.column(x,y,z+.39,.22,.07,"b4b1a6",8)
