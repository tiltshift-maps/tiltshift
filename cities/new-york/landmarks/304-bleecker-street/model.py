"""304 Bleecker. Local x runs up Bleecker, local y into the lot."""
from art import brick, glass, metal, room_window

PLACE = dict(name="304 Bleecker Street", at=[-74.00400516, 40.73251038],
             group="building", angle=113.4, replace=[[0, 0, 1, 1]],
             view=[0, -12, 7.3, 20.36, 59, -102], frame=345)

F = -12.87
RED = brick("b74c35")
BACK = brick("965749")
CAP = "dfd7c7"
IRON = metal("344644")
WOOD = "aba192"
LIGHT = "d1c6b4"


def build(m):
    b = m.box

    # Restore the survey alignment of the three CityGML terraces.
    for front, rear, height, paint, roof in [
        (F, -1.05, 13.6, RED, "c8c5ba"),
        (-1.05, 5.18, 7.2, BACK, "a19d96"),
        (5.18, 12.85, 4.7, BACK, "777679"),
    ]:
        right = 2.88 if front == F else 2.9
        m.prism([(-2.9, front), (right, front), (right, rear), (-2.9, rear)],
                0, height, paint, cap=roof)
        for x in (-2.82, right-.08):
            b(x, (front+rear)/2, height, .16, rear-front, .23, BACK, top=CAP)
        b(0, rear-.09, height, 5.44, .18, .23, BACK, top=CAP)

    # The adjoining generated masonry is offset towards Seventh Avenue.
    # Recess this closure behind the front and below both roofs.
    for y, end, left, far, h in [
        (-12.64, -1.05, -3.77, -3.79, 12.76),
        (-1.05, 5.18, -3.79, -3.8, 7.12),
        (5.18, 7.25, -3.8, -3.8, 4.62),
        (7.25, 10.39, -3.8, -3.81, 3.55),
    ]:
        m.prism([(left, y), (-2.9, y), (-2.9, end), (far, end)],
                0, h, BACK, cap="99948b")

    # Crenellated brick crown and recessed header panel.
    b(-.01, F+.17, 13.6, 5.78, .34, .94, RED)
    for x, w, rise in [(-2.68,.44,0), (-1.98,.96,.30), (-.99,1.02,0),
                       (0,.96,.30), (.99,1.02,0), (1.98,.96,.30), (2.67,.42,0)]:
        if rise:
            b(x, F+.17, 14.54, w, .34, rise, RED)
        b(x, F+.17, 14.54+rise, w, .40, .10, CAP)
    b(0, F-.025, 13.53, 4.99, .05, .73, brick("ac412e"))
    b(0, F-.065, 14.23, 5.04, .10, .08, RED)

    def sash(x, y, z, width, height, side=-1, joined=False):
        assert width > .28 and height > .36
        pane = room_window("54707a", x, y, z)
        def layer(dx, dz, w, h, distance, depth, paint):
            b(x+dx, y+distance*side, z+dz, w, depth, h, paint)
        layer(0, 0, width, height, .034, .072, IRON)
        layer(0, .09, width-.17, height-.18, .085, .04, pane)
        layer(0, height*.5, width-.14, .065, .12, .04, LIGHT)
        if not joined:
            layer(0, -.115, width+.2, .115, .10, .22, CAP)
            layer(0, height, width+.13, .105, .07, .16, "895042")
        if m.detail:
            for s in (-1, 1):
                layer(s*(width/2-.06), .035, .045, height-.07, .10, .075, LIGHT)
            layer(0, .055, width-.13, .055, .124, .05, LIGHT)
            layer(0, height-.102, width-.13, .048, .121, .045, LIGHT)

    for z, height in [(4.32, 2.24), (7.83, 1.68)]:
        for x in (-1.94, 0, 1.94):
            sash(x, F, z, 1.02, height)
    for x in (-1.84, -.92, 0, .92, 1.84):
        sash(x, F, 11.16, .92, 2.07, joined=True)
    for z in (11, 13.23):
        b(0, F-.11, z, 4.91, .24, .16, CAP)
    for x in (-1.38, -.46, .46, 1.38):
        b(x, F-.13, 11.16, .085, .10, 2.07, IRON)

    for y, z in [(-1.05, 7.96), (-1.05, 11.14), (5.18, 5.04)]:
        for x in (-1.79, 0, 1.79):
            sash(x, y, z, .97, 1.65, 1)

    # Two forward display cases, double shop door and separate apartment door.
    b(-.01, F-.105, 0, 5.76, .22, 3.22, WOOD)
    for x, w in [(-2.74,.26), (1.49,.23), (2.72,.26)]:
        b(x, F-.205, 0, w, .40, 3.22, LIGHT)
    for x in (-1.94, .71):
        b(x, F-.315, 0, 1.32, .21, 3.22, WOOD)
        b(x, F-.445, .58, 1.17, .06, 2.52, glass("38515a"))
        if m.detail:
            b(x, F-.438, .115, 1.12, .045, .33, "897e71")
            b(x, F-.469, .16, 1.01, .035, .24, WOOD)
            for z in (.49, 3.10):
                b(x, F-.46, z, 1.28, .123, .075, LIGHT)
    for x, w, tint in [(-.62,1.22,"293a42"), (2.09,.91,"758787")]:
        b(x, F-.246, 2.69, w-.08, .06, .40, glass(tint))
        b(x, F-.264, 2.56, w, .10, .1, LIGHT)
        b(x, F-.24, 0, w, .07, .08, "736e67")
        leaves = 2 if x < 0 else 1
        for i in range(leaves):
            center = x+(i-(leaves-1)/2)*w/leaves
            width = w/leaves-.145
            assert width > .2
            b(center, F-.25, .54, width, .07, 1.92, glass(tint))
            if m.detail:
                b(center, F-.25, .15, width, .07, .29, "82786c")
                b(center+(.255 if i == 0 else -.255), F-.30, .95,
                  .045, .10, .45, metal("c0a677"))
    b(-.01, F-.265, 3.22, 5.76, .54, .71, WOOD)
    for z in (3.22, 3.85):
        b(-.01, F-.56, z, 5.76, .09, .08, LIGHT)
    for x in (-2.57, -.86, .86, 2.57):
        if m.detail:
            m.beam((x,F,4.05), (x,F-.41,4.31), .036, CAP)
            m.beam((x,F-.41,4.31), (x,F-.62,4.20), .036, CAP)
            m.column(x,F-.62,4.01,.16,.2,CAP,10,upper=.057)

    # Pale membrane seams, curb lights and small mechanical units.
    if m.detail:
        for x in (-2,-1,0,1,2):
            b(x,-6.88,13.6,.032,11.16,.025,"afada6")
    for x, y, z in [(.53,-6.53,13.6), (-.84,2.18,7.2), (.43,8.2,4.7)]:
        b(x,y,z,1.08,1.41,.23,IRON)
        b(x,y,z+.23,.94,1.27,.09,glass("81959a"))
        if m.detail:
            b(x,y,z+.32,.055,1.27,.05,CAP)
    for x, y, z in [(-1.83,-9.52,13.6), (1.79,-2.8,13.6), (1.78,3.8,7.2)]:
        b(x,y,z,.98,1.18,.16,"666463")
        b(x,y,z+.16,.86,1.06,.54,"afa99c")
        m.column(x,y,z+.70,.32,.065,IRON,12)
        if m.detail:
            for i in range(-3,4):
                b(x,y+i*.07,z+.765,.51,.024,.022,"999889")
