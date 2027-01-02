"""Montague Street faces local north. The viewer sees positive x on the left."""
from art import ashlar, brick, glass, metal, room_window, lit

PLACE = dict(name="156 Montague Street", at=[-73.99308111, 40.69421571],
             angle=-20, group="building", replace=[[0, 0, 2, 2]],
             frame=330, view=[0, 14.2, 9.7, 20.76, 49, -115])

stone = ashlar("a77960")
trim, edge, shadow = "93634c", "c29371", "684838"
sash = metal("302d30")
lead = metal("504b49")
roof = "dedbd1"
wall = brick("986858")


def build(m):
    # Survey corners include the small shear in the local map projection.
    step = -2.71
    a, b = (-3.982, step), (3.987, step)
    m.prism([(-3.972, -14.082), (3.998, -14.078), b, a], 0, 8.1, wall, "978e80")
    m.prism([a, b, (3.971, 14.082), (-3.998, 14.078)], 0, 17, wall, roof)
    box = m.box

    def front(x, z, w, h, material, out, start=0):
        assert w > 0 and h > 0 and out > start
        box(x, 14.08+(out+start)/2, z, w, out-start, h, material)

    front(0, 0, 7.92, 16.9, stone, .05, -.04)

    def pane(x, z, w, h, paint, depth=.14):
        assert w > .22 and h > .22
        front(x, z, w, h, sash, depth, .04)
        front(x, z+.1, w-.2, h-.2, paint, depth+.035, depth)

    # Shop display and offset private entry with rusticated piers.
    pane(1.98, .12, 2.18, 3.23, glass("50707a"))
    pane(.065, .06, 1.65, 3.29, glass("354754"))
    pane(-2.38, .08, 1.68, 2.96, glass("423f3b"))
    for x in (.31, -2.38):
        front(x, .12, .085, 2.9, sash, .21, .17)
    for x in (-3.52, -1.1, 3.52):
        front(x, 0, .78, 3.38, trim, .2, .04)
        if m.detail:
            for j in range(9):
                front(x, j*.37, .76, .34, "b08267", .25, .19)
            front(x, 2.34, .17, .33, sash, .39, .24)
            front(x, 2.4, .105, .2, lit("ffd399"), .425, .39)
    for x in (-3.32, -1.44):
        front(x, 0, .19, 3.22, edge, .285, .05)
    front(-2.38, 3.05, 2.06, .19, trim, .29, .04)
    if m.detail:
        for x in (.19, .43, -2.26, -2.5):
            front(x, 1, .04, .45, metal("b18c62"), .24, .17)
        front(1.98, .12, 2.15, .34, sash, .22, .16)
    for z, h, out, mat in [(3.36,.15,.3,shadow),(3.51,.4,.23,trim),
                           (3.91,.12,.36,edge),(4.03,.16,.45,trim)]:
        front(0, z, 7.94, h, mat, out, .04)
    if m.detail:
        for j in range(39):
            front((j-19)*.2, 3.8, .105, .11, edge, .32, .22)

    # Three-part former display window with broad undivided center light.
    for x, w in [(-2.44,1.87),(0,2.34),(2.44,1.87)]:
        pane(x, 4.33, w, 2.94, room_window("48616a", x, 14.08, 4.50), .19)
        if x:
            front(x, 5.76, w, .075, sash, .265, .22)
    front(0, 4.19, 7.42, .14, edge, .32, .04)
    for x in (-3.54,-1.34,1.34,3.54):
        front(x, 4.33, .31, 2.94, trim, .285, .04)
        if m.detail:
            front(x, 4.62, .18, 2.36, shadow, .315, .28)
            for z in (4.33,7.07):
                front(x, z, .375, .2, edge, .35, .04)
    front(0, 7.27, 7.38, .39, trim, .27, .04)
    front(0, 7.66, 7.56, .135, shadow, .36, .04)
    front(0, 7.795, 7.62, .11, edge, .43, .04)

    # Upper sashes, carved sill blocks and low segmental pediments.
    for z, h in [(8.28,2.59),(12.71,2.13)]:
        for x in (-2.45,0,2.45):
            pane(x, z, 1.4, h, room_window("456071", x, 14.08, z))
            front(x, z+h*.49, 1.4, .08, sash, .22, .17)
            front(x, z-.15, 1.89, .15, edge, .39, .04)
            for sign in (-1,1):
                front(x+sign*.79, z, .18, h, trim, .23, .04)
                if m.detail:
                    front(x+sign*.68, z-.32, .24, .17, trim, .29, .04)
                    front(x+sign*.85, z, .055, h, edge, .265, .22)
            if m.detail:
                front(x, z+h*.49+.08, .042, h*.51-.17, sash, .215, .17)
            t = z+h
            front(x, t, 1.82, .19, trim, .28, .04)
            if z < 10:
                for sign in (-1,1):
                    front(x+sign*.82, t-.29, .24, .39, edge, .335, .215)
                for i in range(-4,5):
                    rise = .20-.011*i*i
                    front(x+i*.22, t+.19, .22, rise+.09, edge, .42, .04)
            else:
                front(x, t+.19, 1.99, .15, edge, .37, .04)

    front(0, 15.59, 7.94, .17, shadow, .25, .04)
    front(0, 15.76, 7.94, .76, lead, .22, .04)
    for i in range(-5,6):
        x = i*.737
        front(x, 15.78, .23, .73, trim, .445, .215)
        if m.detail:
            front(x, 16.16, .26, .35, edge, .555, .44)
            front(x, 15.85, .12, .26, shadow, .48, .44)
    front(0, 16.52, 7.95, .21, shadow, .62, .04)
    front(0, 16.73, 7.95, .27, trim, .7, .04)
    front(0, 17, 7.95, .33, lead, .76, -.28)

    for y, z in [(-14.08,.67),(-14.08,4.64),(step,8.42),(step,12.68)]:
        for x in (-2.42,0,2.42):
            h = 2.64 if z == 8.42 and x == 0 else 2.04
            box(x,y-.05,z,1.41,.14,h,sash)
            box(x,y-.14,z+.09,1.23,.05,h-.18,room_window("536673",x,y,z))
            if m.detail:
                box(x,y-.18,z+h*.5,1.34,.055,.075,sash)
                box(x,y-.12,z-.12,1.58,.3,.12,"c0a389")

    # Rear terrace and ribbed covering, separated from the pale upper roof.
    for x in (-3.84,3.84):
        box(x,5.55,17,.2,16.5,.33,"afa398")
        box(x,-8.38,8.1,.19,11.32,.39,wall)
    box(0,-2.59,17,7.45,.2,.33,"afa398")
    box(0,-13.92,8.1,7.47,.22,.39,wall)
    box(-1.22,-6.08,8.1,4.66,5.88,.15,"92735a")
    box(1.61,-10.84,8.1,3.76,5.4,.21,lead)
    box(1.61,-10.84,8.31,3.58,5.22,.09,glass("72858a"))
    for i in range(-3,4):
        box(1.61+.53*i,-10.84,8.4,.085,5.23,.07,"cbc7bb")
    for x,y,w,d in [(1.25,10.2,1.96,4.75),(-1.29,3.35,1.24,2.42)]:
        box(x,y,17,w,d,.43,"b8b3a6")
        box(x,y,17.43,w+.13,d+.13,.16,"f7f3e8")
        if m.detail:
            box(x,y,17.59,w-.29,d-.35,.08,"cad4d0")
    for x,y in [(-2.85,10.8),(-2.85,8.84),(2.75,-.45)]:
        box(x,y,17,1,1.34,.61,"a5a19a")
        box(x,y,17.61,1.07,1.4,.12,"e2e0d8")
        m.column(x,y,17.73,.34,.055 if m.detail else .09,lead,12 if m.detail else 8)
        if m.detail:
            for i in range(-2,3):
                box(x+.1*i,y,17.785,.035,.47,.035,"bbb8ae")
