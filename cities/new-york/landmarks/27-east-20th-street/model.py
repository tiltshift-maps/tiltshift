"""The red house with the canted shop bay, north side of East 20th."""
from art import brick, metal, glass, room_window, window

PLACE = dict(name="27 East 20th Street", group="building",
             at=[-73.98903255, 40.73910492], angle=-28.93267,
             replace=[[0, 0, 2, 3]], view=[0, -12.7, 7.7, 21.12, 34, 30],
             frame=320)

F = -12.64
red = brick("b95f50")
stone = "ca7661"
iron = metal("29272b")
edge = metal("534648")
sash = "352e30"
roof = "c9c5b9"


def build(m):
    box = m.box
    fine = m.detail
    box(0, -5.645, 0, 7.087, 13.99, 14.36, red, top=roof)
    box(0, 6.995, 0, 7.087, 11.29, 5.4, brick("896459"), top="898581")
    front = m.wall((-3.5435, F), (3.5435, F))
    rear = m.wall((3.5435, 1.35), (-3.5435, 1.35))

    def pane(w, x, z, width, h, paint, trim=sash, bars=True):
        assert width > .24 and h > .32
        w.panel(x, z, width, h, trim, .032)
        w.panel(x, z+.09, width-.18, h-.18, paint, .06)
        if bars:
            w.box(x, z+h*.49, width-.12, .065, .075, trim, .085)
        if fine:
            for i in (-1, 1):
                w.box(x+i*(width/2-.044), z, .088, .12, h, trim, .075)
            w.box(x, z-.045, width+.07, .18, .064, trim, .08)

    # Three lintels over the shop, a single surviving opening beside it.
    for w, rows in [(front, [(7.95, [5.83]), (11.18, [1.32, 3.55, 5.83])]),
                    (rear, [(7.95, [1.2, 3.55, 5.89]), (11.18, [1.2, 3.55, 5.89])])]:
        for z, xs in rows:
            for x in xs:
                pane(w, x, z, 1.17, 1.98, room_window("5b6268", *w.pt(x, z)))
                w.box(x, z+1.98, 1.39, .19, .21, stone, .07)
                w.box(x, z-.15, 1.32, .27, .14, stone, .11)
                if fine:
                    w.box(x, z+2.16, 1.43, .23, .052, "da8973", .1)
    # Stacked wood cornice and closely spaced dentils.
    for z, h, d, color in [(13.6,.45,.14,"924539"), (14.05,.16,.46,"713b35"),
                            (14.21,.19,.57,"ac5747"), (14.4,.1,.65,edge)]:
        box(0, F-d/2, z, 7.08, d, h, color)
    if fine:
        for i in range(34):
            box(-3.33+i*.202, F-.245, 13.82, .086, .23, .23, "854435")
        box(-3.28, F-.11, 0, .105, .16, 13.6, "894637")

    # The west bay has three real faces and a wider central sash.
    def canted(e):
        return [(-3.07-e,F), (-2.36-e*.5,F-1.17-e),
                (-.19+e*.5,F-1.17-e), (.56+e,F)]
    ring = canted(0)
    m.prism(ring, 0, 6.91, iron)
    m.prism(ring, 6.91, 10.66, "9d4f46")
    for z, height, width, color in [(2.34,.2,.09,edge), (2.54,.11,.17,iron),
                                    (6.67,.16,.09,edge), (6.83,.13,.16,iron),
                                    (10.32,.25,.09,"b66253"), (10.57,.16,.19,iron)]:
        m.prism(canted(width), z, z+height, color, bottom=True)
    for j in range(3):
        w = m.wall(ring[j], ring[j+1])
        mid = w.length/2
        for z,h,c in [(2.83,3.63,iron), (7.19,2.96,"773e39")]:
            pane(w, mid, z, w.length-.22, h, room_window("65747a", -1.27,F,z), c)
            if fine:
                for s in (.055, w.length-.055):
                    w.box(s,z-.1,.08,.16,h+.2,c,.068)
                w.box(mid,z+h,w.length-.1,.17,.086,c,.08)
        if j != 1:
            pane(w,mid,.2,w.length-.23,1.99,glass("4a4540"),iron,False)
    # Seasonal cobalt vestibule below the bay. No lettering.
    box(-1.275,F-1.88,0,1.85,1.46,2.37,"234e99")
    hood = m.wall((-2.2,F-2.61),(-.35,F-2.61))
    pane(hood,.925,.8,1.08,1.49,window("85694d"),"305bad",False)
    for s in (.19,1.66):
        hood.panel(s,.84,.26,1.37,glass("455974"),.055)
    for x in (-2.2,-.35):
        w = m.wall((x,F-1.17),(x,F-2.61)) if x< -1 else m.wall((x,F-2.61),(x,F-1.17))
        w.panel(.72,.85,1.22,1.39,glass("516577"),.035)
    box(-1.275,F-1.88,2.37,1.93,1.55,.085,"3564af")

    # Elevated right doorway, side lights, transom and paired iron stair rails.
    box(2.04,F-.08,2.22,2.45,.16,3.86,iron)
    box(2.04,F-.19,2.22,1.23,.1,2.89,"9a3029")
    for x in (1.19,2.89):
        box(x,F-.19,2.46,.34,.09,2.62,glass("615448"))
    box(2.04,F-.2,5.24,2.11,.1,.65,glass("504748"))
    for x in (.755,3.325):
        box(x,F-.2,2.22,.24,.4,3.87,edge)
        box(x,F-.255,5.91,.34,.51,.18,iron)
    box(2.04,F-.26,6.09,2.85,.52,.36,iron)
    box(2.04,F-.31,6.45,2.95,.62,.13,edge)
    if fine:
        for x in (1.76,2.32):
            for z,h in [(2.5,.71),(3.4,1.42)]:
                box(x,F-.26,z,.43,.05,h,"bc3b31")
        box(2.48,F-.32,3.4,.07,.1,.32,"c49856")
    box(2.04,F-.49,0,2.42,.98,2.22,"403b3a")
    for i in range(11):
        y = F-1.1-i*.24
        box(2.04,y,0,2.42,.24,2.035-i*.185,"373439")
        if fine:
            box(2.04,y-.02,2.035-i*.185,2.45,.28,.035,"625956")
    for x in (.93,3.15):
        for i in range(11):
            if fine or i%2 == 0:
                box(x,F-1.10-i*.24,2.025-i*.185,.085,.085,1.02,iron)
        m.beam((x,F-1.1,3.02),(x,F-3.5,1.17),.069,iron,6)
        m.beam((x,F-.2,3.02),(x,F-1.1,3.02),.069,iron,6)
        if fine:
            m.beam((x,F-1.1,2.38),(x,F-3.5,.53),.037,iron)
        box(x,F-3.5,.145,.145,.145,1.12,iron)
        m.column(x,F-3.5,1.265,.115,.17,edge,8,upper=.045)

    # Low parapet around the pale membrane and vent group on the back wing.
    for x in (-3.43,3.43):
        box(x,-5.645,14.36,.22,13.99,.34,"958479")
        box(x,6.995,5.4,.22,11.29,.21,"78675f")
    for y in (-12.51,1.22):
        box(0,y,14.36,6.64,.25,.34,"958479")
    box(0,12.51,5.4,6.64,.25,.21,"78675f")
    box(.15,-7.75,14.36,1.42,1.09,.22,edge)
    box(.15,-7.75,14.58,1.21,.9,.1,glass("779299"))
    if fine:
        for x in (-.06,.36):
            box(x,-7.75,14.68,.046,.92,.02,edge)
    for x,y in [(-2.16,-6.75),(-2.16,-5.81),(2.4,-4.4)]:
        m.column(x,y,14.36,.29,.29,edge,8)
        m.column(x,y,14.65,.35,.05,"827770",8)
    for x,y in [(-1.95,3.3),(1.79,8.3)]:
        box(x,y,5.4,1.4,1.95,.67,"9b9994")
        m.column(x,y,6.07,.5,.11,edge,10)
        if fine:
            for j in range(5):
                box(x,y-1,5.52+.1*j,1.1,.075,.044,edge)
