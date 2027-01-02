"""The paired Dixon houses. Local south is the 22nd Street front."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window

PLACE = dict(name="473–475 West 22nd Street", group="building",
             at=[-74.00388358, 40.74690795], angle=-29.09,
             view=[0, -5, 9.1, 20.25, 61, 18],
             replace=[[0, 0, 2, 2]])

W, F = 4.948, 7.981
lime = brick("eee5d6")
brown, joint, trim = "996c5b", "644039", "ab8971"
iron, slate = metal("292933"), metal("49434a")
roof = "bcb8af"


def build(m):
    box = m.box
    fine = m.detail
    # Three distinct surveyed roofs, with the fifth storey behind the cornice.
    # Registered west wall of command 333. Return to the surveyed width
    # beyond its rear corner. Keep the two roof breaks on this same edge.
    west = -4.394
    bend = (-4.376, -3.535)
    shoulder = (-4.385, .466)
    split = (-4.379, -2.3)
    base = [(west,-F), (W,-F), (W,F), (-W,F), (-W,7.234),
            (-4.431,7.234), shoulder, bend]
    m.prism(base, 0, 4.35, joint, cap=False, bottom=True)
    m.prism(base, 4.35, 16, lime, cap=roof)
    m.prism([(west,-F),(W,-F),(W,-2.3),split,bend], 16, 16.8, lime, cap=roof)
    m.prism([split,(W,-2.3),(W,F),(-.39,F),(-.39,3.46),(-4.405,3.46),shoulder],
            16, 19.3, brick("c5b6a2"), cap="d2cec3")

    def front(x, y, z, width, *args):
        # Stop only the west ends of horizontal courses and surrounds.
        left, right = max(west, x-width/2), x+width/2
        assert right > left
        box((left+right)/2, y, z, right-left, *args)

    def arch_face(a, b, c, d, paint):
        # Clip voussoirs to the party line without moving the glass.
        if min(a[0], b[0], c[0], d[0]) >= west:
            m.quad(a, b, c, d, paint)
            return
        poly = []
        prev = d
        for point in (a, b, c, d):
            if (prev[0] < west) != (point[0] < west):
                t = (west-prev[0])/(point[0]-prev[0])
                poly.append(tuple(u+t*(v-u) for u,v in zip(prev,point)))
            if point[0] >= west:
                poly.append(point)
            prev = point
        for k in range(2, len(poly)):
            m.tri(poly[0], poly[k-1], poly[k], paint)

    def rail(x, y, z, width, depth, direction):
        if direction < 0 and x-width/2 < west:
            width = x+width/2-west
            x = west+width/2
        edge = y + direction*depth
        box(x, (y+edge)/2, z, width, depth, .12, slate)
        for j in range(2):
            box(x, edge, z+.22+j*.79, width, .055, .055, iron)
            side = x + (j-.5)*(width-.06)
            box(side, (edge+y)/2, z+1, .06, depth, .075, iron)
        count = int(width/.14) if fine else 3
        for j in range(count+1):
            box(x+(width-.06)*(j/count-.5), edge, z+.1, .04, .04, .94, iron)

    def sash(x, y, z, w, h, side=1, formal=False):
        # Each bay owns one night material, including behind the glazing bars.
        assert w > .17 and h > .18
        pane = room_window("567081", x, y, z)
        if not fine:
            box(x, y-.07*side, z+.09, w-.17, .15, h-.18, pane)
        else:
            box(x, y-.05*side, z, w, .11, h, iron)
            box(x, y-.12*side, z+.09, w-.17, .05, h-.18, pane)
            box(x, y-.15*side, z+.07, .043, .04, h-.14, iron)
            box(x, y-.17*side, z+h*.5, w-.12, .06, .081, iron)
        if formal:
            front(x, y-.10, z-.105, w+.21, .25, .105, trim)
            front(x, y-.08, z+h, w+.23, .19, .19, "886b59")
            if x > 0:
                box(x, y-.12, z+h+.19, w+.33, .27, .075, trim)

    # Rustication and radiating joints above the two doors and two windows.
    if fine:
        for j in range(10):
            front(0, -F-.042, .43*j, 9.88, .09, .404, brown)
    else:
        front(0, -F-.042, 0, 9.88, .09, 4.25, brown)
    front(0, -F-.105, 4.25, 9.89, .23, .18, trim)

    def opening(x, door):
        s = 3.02
        z = .86 if door else 1.29
        panel = "492c25" if door else room_window("526569", x, -F, z)
        front(x, -F-.098, z, 1.54, .05, s-z, iron)
        box(x, -F-.14, z+.06, 1.36, .06, s-z-.06, panel)
        n = 14 if fine else 8

        def arc(a, r, d):
            return (x+r*cos(a), -F-d, s+r*sin(a))

        for k in range(n):
            a, b = pi*k/n, pi*(k+1)/n
            m.tri((x,-F-.17,s), arc(a,.68,.17), arc(b,.68,.17), panel)
            arch_face(arc(a,.68,.17), arc(a,.78,.12), arc(b,.78,.12), arc(b,.68,.17), iron)
            arch_face(arc(a,.78,.12), arc(a,1.16,.10), arc(b,1.16,.10), arc(b,.78,.12), brown)
            if fine and k%2:
                arch_face(arc(a,.78,.12), arc(a,1.16,.10),
                       arc(a+.03,1.16,.115), arc(a+.03,.78,.133), joint)
        box(x,-F-.18,z, .068,.06,3.69-z, iron)
        front(x,-F-.19,s-.06,1.39,.06,.075,iron)
        if not door:
            front(x,-F-.13,z-.13,1.71,.29,.13,trim)
            front(x,-F-.19,2.02,1.39,.055,.07,iron)
            if fine:
                for j in range(8):
                    box(x+(j-3.5)*.18,-F-.215,z,.03,.046,1.74,iron)
            return
        for sign in (-1,1):
            u = x+sign*.34
            if fine:
                box(u,-F-.18,1.12,.45,.05,.57,"6c4532")
            box(u,-F-.18,1.91,.45,.05,.88,glass("3c4447"))
            for k in range(2):
                box(x+sign*.86,-F-.4-1.36*k,0,.095,.095,1.78-.69*k,iron)
            m.beam((x+sign*.86,-F-.4,1.76),(x+sign*.86,-F-1.76,1.05),.05,iron)
        for j in range(5):
            box(x,-F-.18-.36*j,0,1.85,.36,.18*(5-j),brown,top=trim)

    for j,x in enumerate((-3.71,-1.24,1.24,3.71)):
        opening(x,j%2)
        for z,h in [(4.56,3.24),(8.93,2.28),(12.62,2.04)]:
            sash(x,-F,z,1.28,h,formal=True)
        rail(x,-F,4.43,1.44,.41,-1)
        for z in (1.18,4.91,8.74,12.44):
            sash(x,F,z,1.22,2.13,-1)
        sash(x,-2.3,17.01,1.22,1.92)
        if j >= 2:
            sash(x,F,16.54,1.21,2,-1)
    rail(-1.06,F,8.27,6.7,1.27,1)

    # Seven recessed fields between eight paired console ends.
    front(0,-F-.09,15.47,9.89,.19,1.05,slate)
    stops = [-4.235,-2.91,-2.35,-.28,.28,2.35,2.91,4.8]
    for j,x in enumerate(stops):
        box(x,-F-.26,15.43,.22,.54,1.13,iron)
        box(x,-F-.33,16.18,.31,.69,.29,slate)
        if fine:
            box(x,-F-.27,15.52,.29,.57,.19,slate)
            if j:
                left = stops[j-1]
                box((left+x)/2,-F-.2,15.73,x-left-.36,.07,.49,"625456")
    for z,d,h,c in [(15.38,.29,.105,iron),(16.45,.72,.19,iron),(16.64,.81,.16,slate)]:
        front(0,-F-d/2,z,9.89,d,h,c)

    # Low curbed roof lights and vents on the upper membrane.
    for x,y in [(-2.41,1.52),(2.48,4.62)]:
        box(x,y,19.3,1.67,1.91,.18,slate)
        box(x,y,19.48,1.42,1.68,.14,glass("879399"))
        box(x,y,19.62,.07,1.7,.05,iron)
    sides = 8 if fine else 5
    for x,y in [(3.62,.16),(-3.69,-.31),(.25,6.42)]:
        m.column(x,y,19.3,.19,.58,slate,sides)
        m.column(x,y,19.88,.25,.09,metal("ded5c5"),sides)
