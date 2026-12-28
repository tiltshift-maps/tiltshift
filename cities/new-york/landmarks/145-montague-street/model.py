"""Montague Street, looking up the lot from the south-southwest."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="145 Montague Street", at=[-73.99347622, 40.69481004],
             group="building", angle=-19.6, view=[0, -10, 9, 20.75, 59, 10],
             replace=[[0, 0, 1.4, 1.4]],
             buildingCut=[[(-3.789, -13.81), (-3.30, -13.81),
                           (-3.30, 13.01), (-3.789, 13.01)]])

F = -13.813
BACK = 4.19
iron = metal("303338")
rim = metal("51545a")
stone = "ad7660"
edge = "ca9578"
shade = "734b40"
zinc = metal("878888")


def build(m):
    # Two survey planes. Leave the roof membrane below its coping.
    m.prism([(-3.794, F), (3.789, F), (3.792, BACK), (-3.791, BACK)],
            0, 17.4, brick("91604e"), cap="c9c6be")
    m.prism([(-3.791, BACK), (3.792, BACK), (3.794, 13.811), (-3.79, 13.815)],
            0, 3.2, brick("846151"), cap="818283")
    # Close the registration seam only alongside the standing east survey wall.
    m.prism([(3.78, F+.03), (4.219, F+.03), (4.221, 2.89), (3.78, 2.89)],
            0, 17.36, "826358", cap="aaa49a")

    def front(x, z, w, h, paint, depth=.12, out=.12):
        m.box(x, F-out+depth/2, z, w, depth, h, paint)

    def pane(x, z, w, h, paint, out=.21, rear=False):
        y = BACK+out if rear else F-out
        l, r = x-w/2, x+w/2
        if rear:
            l, r = r, l
        m.quad((l,y,z), (r,y,z), (r,y,z+h), (l,y,z+h), paint)

    front(0, 0, 7.57, 17.1, ashlar("986353"), .07, .06)
    # Lower and upper shops share the iron surround. Recessed access at left.
    front(.72, .04, 5.34, 6.85, iron, .13, .18)
    front(-2.82, .05, 1.36, 6.9, shade, .1, .13)
    for i in range(3):
        m.box(-2.81, F-.47+i*.13, i*.11, 1.36, .27, .11, "a59a8a")
    front(-2.81, .33, 1.12, 2.56, iron, .09, .19)
    pane(-2.81, 1.03, .85, 1.66, glass("45515a"), .22)
    pane(-2.81, 3.14, .92, 3.05, room_window("52616b",-2.81,F,3.14))
    for x in (-3.5,-2.12):
        front(x, .3, .16, 6.34, stone, .22, .27)
        front(x, 6.41, .29, .19, edge, .27, .32)
    front(-2.81, 6.6, 1.61, .2, stone, .3, .35)
    front(-2.81, 2.85, 1.36, .19, stone, .24, .32)
    pane(-1.2, .21, 1.03, 2.4, glass("526974"))
    pane(1.36, .47, 3.65, 2.14, glass("657982"))
    front(1.36, .36, 3.72, .1, rim, .14, .28)
    front(-.81, .99, .055, .49, "c0a378", .09, .3)
    for x,w in ((-1.30,.63),(.72,3.12),(2.74,.63)):
        paint = room_window("526672",x,F,3.27)
        pane(x, 3.27, w, 2.41, paint)
        pane(x, 5.8, w, .61, glass("96a6ad"))
        if m.detail:
            for side in (-1,1):
                front(x+side*w/2, 3.21, .065, 3.26, rim, .1, .29)
    front(.72, 6.51, 5.65, .64, iron, .21, .28)
    front(.72, 7.14, 5.77, .095, rim, .29, .35)
    front(.72, 3.06, 5.62, .14, rim, .34, .43)
    # Pitched canvas and short drop valance.
    for z,shift in ((3.1,0),(3.03,.01)):
        a,b = F-1.14, F-.25
        pts = [(-1.93,a,z-.42),(3.37,a,z-.42),(3.37,b,z),(-1.93,b,z)]
        m.quad(*(pts[::-1] if shift else pts), "686970")
    front(.72, 2.39, 5.3, .29, "46434b", .085, 1.15)
    if m.detail:
        for x in (-1.88,3.32):
            m.beam((x,F-.25,2.47),(x,F-1.11,2.64),.033,iron)
        for x in (-2.54,-3.08):
            front(x,.48,.43,.42,rim,.06,.24)
        for z in (.12,.29,2.63,5.7,6.62,7.01):
            front(.72,z,5.21,.048,rim,.075,.26 if z<6.5 else .34)

    # Broad paired sash groups with stepped ears and bracketed stone stools.
    for floor,(sill,h) in enumerate(((7.94,2.47),(11.35,2.14),(14.37,1.81))):
        for x in (-1.62,1.62):
            paint = room_window("526573",x,F,sill)
            front(x,sill-.07,2.4,h+.18,shade,.09,.15)
            front(x,sill,2.18,h,iron,.11,.22)
            for sign in (-1,1):
                u = x+sign*.525
                pane(u,sill+.08,.93,h-.16,paint,.25)
                front(x+sign*1.16,sill,.15,h+.06,stone,.19,.27)
                if m.detail:
                    front(u,sill+h*.47,.96,.063,iron,.085,.31)
                    front(x+sign*1.27,sill,.052,h+.07,edge,.16,.24)
                    for k in range(2):
                        front(x+sign*.91,sill-.41+.12*k,.24+.08*k,.12,
                              stone,.22+k*.06,.28+k*.06)
            front(x,sill-.18,2.67,.15,stone,.3,.38)
            front(x,sill+h+.03,2.56,.16,stone,.21,.28)
            if m.detail:
                front(x,sill-.06,2.73,.07,edge,.33,.43)
                front(x,sill+h+.18,2.68,.07,edge,.31,.38)
                front(x,sill+h+.25,2.47,.055,shade,.23,.3)
    # Corbelled dark cornice.
    for z,d,h,c in ((16.49,.24,.12,rim),(16.61,.17,.48,iron),
                    (17.09,.54,.18,iron),(17.27,.64,.17,rim),(17.44,.69,.09,zinc)):
        front(0,z,7.56,h,c,d+.025,d)
    for x in (-3.55,-.24,.24,3.55):
        front(x,16.36,.25,.75,iron,.34,.44)
        front(x,16.79,.32,.3,rim,.46,.56)
        if m.detail:
            front(x,16.43,.14,.54,rim,.27,.48)
            front(x,16.28,.29,.1,rim,.32,.46)
    if m.detail:
        for i in range(20):
            front(-3.17+i*.3337,16.93,.12,.16,rim,.2,.35)

    for z in (4.03,7.78,11.18,14.25):
        for x in (-2.35,0,2.35):
            m.box(x,BACK+.035,z,1.27,.11,1.95,shade)
            pane(x,z+.08,1.1,1.75,room_window("586876",x,BACK,z),.12,True)
            if m.detail:
                m.box(x,BACK+.13,z+.91,1.13,.06,.07,iron)
                m.box(x,BACK+.1,z-.08,1.39,.23,.11,"ab9684")
    for x in (-3.68,3.68):
        m.box(x,-4.81,17.4,.2,18,.23,"a39686",top="ddd5c6")
        m.box(x,9,3.2,.2,9.62,.17,"a49889")
    m.box(0,4.09,17.4,7.13,.18,.17,"bbb4ab")
    m.box(0,13.7,3.2,7.13,.2,.18,"a49789")
    for x,y,z,w,d,h in ((-2.64,-8,17.4,1.45,1.77,.53),
                        (2.62,-4.9,17.4,.93,1.24,.44),
                        (.38,10,3.2,3.18,1.65,.37)):
        m.box(x,y,z,w,d,h,zinc,top="535962")
        if m.detail:
            for i in range(6):
                m.box(x,y+(i-2.5)*d/6,z+h,w*.92,.054,.052,"a5a7a4")
    for y in (-6.2,-5.3,1.72):
        m.column(3.28,y,17.4,.143,.68,zinc,8)
        m.column(3.28,y,18.08,.19,.085,iron,8)
    m.box(-1.72,8.04,3.2,1.33,1.59,.23,zinc,top=glass("789197"))
