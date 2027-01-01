"""Robert T. Lyons' through-block loft at Broadway and East 20th."""
from math import cos, sin, pi
from art import brick, metal, room_window

PLACE = dict(name="902 Broadway", at=[-73.98935190126, 40.73932743746],
             angle=-28.932956, group="building", replace=[[0, 0, 4, 4]],
             view=[-2, -4, 43, 18.25, 54, 48], detail=52)

# Local x follows East 20th. Keep the small intermediate survey vertices.
SW = (-14.589, -21.899)
SE = (19.921, -21.899)
NW = (-22.702, 6.014)
heel = (-8.771, 6.014)
west = (-8.771, 33.043)
east = (6.313, 33.043)
joint = (6.312, 8.287)
elbow = (6.312, -4.84)
end = (19.921, -4.84)
front = [SW, (.197, -21.899), SE, (19.921, 1.175), (19.921, 2.474),
         (14.83, 2.474), (14.83, 8.287), (14.057, 8.287), joint]
back = [east, west, heel, NW, (-16.671, -14.738), (-14.616, -21.81)]
tower = front[:3] + [end, elbow, joint] + back
# Fit the two independent square-ended returns of 920 Broadway. Keep
# the square metre between their ends, and resume the survey above them.
seam = 66.75
party = [(-7.787, 33.043), (-7.779, 6.018), (-8.775, 6.018),
         (-8.775, 5.021), (-20.542, 4.973), (-20.545, 5.974)]
lower = [east] + party + [NW] + back[4:]
stone = "e4d4ba"
trim = "f4e4cf"
buff = brick("bca88e")
iron = metal("473f3c")
tar = "48464a"
pitch = 4


def arch(w, s, z, width, rise, paint):
    # Shallow segment above a rectangular transom.
    for i in range(8):
        def point(j):
            return w.pt(s + width*.5*cos(j*pi/8), z + rise*sin(j*pi/8), .09)
        w.model.tri(w.pt(s, z, .09), point(i), point(i+1), paint)


def shops(w, broad, rear):
    step = w.length / (3 if rear else 5)
    for i in range(3 if rear else 5):
        s = (i+.5)*step
        door = broad and i in (0, 4)
        width = step*.74
        for j, (z, h) in enumerate(((.12, 4.83), (6, 3.4), (10.92, 2.94))):
            pane = room_window("35434b", *w.pt(s, z))
            a = width*.78 if door and not j else width
            w.panel(s, z, a, h, pane, .09)
            if j == 1 or (door and not j):
                arch(w, s, z+h, a, .58, pane)
            if w.model.detail:
                for k in (-1, 1):
                    w.panel(s+k*a*.26, z, .105, h, iron, .16)
                w.panel(s, z+h-.84, a, .13, iron, .16)
                w.box(s, z-.14, a+.25, .32, .14, stone, .11)
        if door:
            for k in (-1, 1):
                w.box(s+k*width*.46, 0, .35, .48, 5.55, trim, .17)
            w.box(s, 5.56, width+.5, .7, .3, trim, .21)
            if w.model.detail:
                for k in range(-4, 5):
                    w.panel(s+k*.32, 2.6, .065, 2.35, iron, .2)
                w.panel(s, 2.5, width*.78, .18, iron, .21)
        elif not rear:
            def corner(side, out, h):
                return w.pt(s+side*width*.51, h, out)
            w.model.quad(corner(-1, 1.18, 3.19), corner(1, 1.18, 3.19),
                         corner(1, .12, 4.02), corner(-1, .12, 4.02), "ae3530")
            w.panel(s, 2.97, width*1.02, .22, "90282a", 1.18)


def facade(w, broad=False, rear=False):
    def molding(s, z, width, depth, h, paint, out):
        # Keep the exposed face and projection at the East 21st joint.
        if not rear or z >= seam or s + width/2 <= w.length-1:
            w.box(s, z, width, depth, h, paint, out)
            return
        left, right = s-width/2, s+width/2
        cut = w.length-1
        inner, outer = out-depth/2, out+depth/2
        if left < cut:
            ring = [(left, inner), (left, outer), (right, outer),
                    (right, .007), (cut, .007), (cut, inner)]
            w.model.prism([w.xy(*p) for p in ring], z, z+h, paint, bottom=True)
        else:
            w.box(s, z, width, outer-.007, h, paint, (outer+.007)/2)
            if z+h > seam:
                w.box(s, seam, width, .007-inner, z+h-seam, paint, (inner+.007)/2)

    step = w.length/5
    shops(w, broad, rear)
    for z, depth, h in [(14.18, .64, .45), (18.3, .46, .31),
                        (62.22, .7, .44), (78.45, .5, .28), (83.22, .69, .37)]:
        molding(w.length/2, z, w.length+.22, depth, h, trim, .1)
    for i in range(5):
        s = (i+.5)*step
        inner = i in (1, 2, 3)
        n = 1 if rear else 2 if broad and not inner else 3
        width = step*(.65 if n == 2 else .72 if n == 3 else .5)
        if inner:
            w.panel(s, 66.6, width+.18, 11.8, iron, .04)
        if w.model.detail:
            for k in (-1, 1):
                molding(s+k*(width/2+.18), 18.6, .27, .3, 43.6, buff, .06)
                molding(s+k*(width/2+.18), 62.7, .34, .45, 20.5, stone, .1)
            w.box(s, 82.5, width*.68, .32, .42, stone, .15)
        for floor in range(4, 21):
            z = 15.38 + pitch*(floor-4)
            pane = room_window("465360", *w.pt(s, z))
            if inner and floor in range(5, 15) and not rear and w.model.detail:
                w.panel(s, z+2.86, width, .81, "a7876d", .06)
                for k in range(5):
                    x = s + (k-2)*width/5
                    w.model.quad(w.pt(x, z+2.91, .1), w.pt(x+.34, z+3.26, .1),
                                 w.pt(x, z+3.61, .1), w.pt(x-.34, z+3.26, .1), stone)
            if w.model.detail:
                w.panel(s, z-.13, width+.18, .15, trim, .14)
            for k in range(n):
                x = s + (k-(n-1)/2)*width/n
                a = width/n-.29
                w.panel(x, z, a, 2.61, pane, .12)
                if w.model.detail:
                    w.panel(x, z+1.4, a, .099, iron, .19)
                    w.panel(x, z+2.53, a, .13, iron, .19)


def secondary(w, count, first, red=False):
    if red:
        w.panel(w.length/2, 22, w.length-.08, 59.9, brick("995e49"), .04)
    for i in range(count):
        s = (i+.5)*w.length/count
        for floor in range(first, 21):
            z = 15.38 + pitch*(floor-4)
            w.panel(s, z, 1.33, 2.48, room_window("414b50", *w.pt(s, z)), .11)
            if w.model.detail:
                w.panel(s, z-.14, 1.57, .15, stone, .15)


def roof(m):
    # Roof survey translated to the footprint datum at the SE corner.
    m.prism([(-15.24, -.64), (4.87, -.64), (4.87, 9.9), (-6.44, 9.9),
             (-6.44, 6.01), (-15.24, 6.01)], 82.2, 87.4, "96887d", "c0bbb2")
    m.box(-6.3, -7.88, 82.2, 12.25, 3.84, 2, "555055", top="666167")
    m.box(18.17, -19.37, 82.2, 3.46, 5.04, 2.2, "86766a", top="aaa092")
    m.box(-2.97, 22.14, 82.2, 11.48, 12.83, 2.3, "9d9286", top="c9c3b6")
    m.box(-5.6, 22.14, 84.5, 6.24, 12.83, 2.8, "8b827b", top="b6aea2")
    m.box(-6.98, 22.53, 87.3, 3.45, 5.14, 2.1, "928679", top=stone)
    m.box(-7.3, 13.54, 82.2, 2.78, 4.3, 2.6, "93877e")
    m.column(.1, 3.45, 87.4, 1.89, 4.2, "9b8773", 16)
    m.column(.1, 3.45, 91.6, 2.04, .73, metal("c3c1ba"), 16, .18)
    if m.detail:
        for z in (87.8, 89.35, 91.1):
            m.column(.1, 3.45, z, 1.95, .13, iron, 16, cap=False)
        for x in (-12, -9.8, -7.6):
            m.box(x, 4, 87.4, 1.8, 1.6, .8, "ccc6be")
            m.column(x, 4, 88.2, .59, .13, iron, 8)
    for a, b in zip(tower, tower[1:]+tower[:1]):
        w = m.wall(a, b)
        w.box(w.length/2, 82.2, w.length, .24, 1.04, stone, -.12)


def build(m):
    m.prism(front+lower, 0, 14.5, stone, cap=False)
    m.prism(front+lower, 14.5, 22, buff, cap=False)
    m.cap([elbow, end]+front[3:], 22, tar)
    m.prism(tower[:-len(back)]+lower, 22, seam, buff, cap=False)
    m.prism(tower, seam, 82.2, buff, cap=tar)
    facade(m.wall(NW, SW), broad=True)
    facade(m.wall(SW, SE))
    facade(m.wall(east, west), rear=True)
    secondary(m.wall(SE, end), 6, 9, True)
    secondary(m.wall(end, elbow), 5, 6, True)
    secondary(m.wall(elbow, east), 13, 8)
    secondary(m.wall(west, heel), 8, 17)
    secondary(m.wall(heel, NW), 4, 17)
    roof(m)
