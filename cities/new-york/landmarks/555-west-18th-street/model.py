"""IAC Building. Survey rings run clockwise on the skirt, CCW above."""
from math import dist
from art import along, edges, glass, metal, room_window

PLACE = dict(name="IAC Building", at=[-74.00771309, 40.74558774], angle=0,
             group="building", replace=[[0, 0, 4, 4]], view=[0, 0, 22, 18.93, 53, 65])

PLAN = [
    (2.77, 25.55), (3.69, 24.52), (9.57, 26.41), (23.42, 18.96),
    (15.58, 6.21), (13.92, 3.51), (14.69, 1.27), (9.48, -2.79),
    (8.41, -11.1), (6.56, -12.29), (21.09, -20.26), (12.3, -36.28),
    (-1.52, -28.7), (-2.9, -23.39), (-4.49, -23.24), (-6.07, -23.04),
    (-7.64, -22.77), (-9.2, -22.45), (-10.75, -22.06), (-12.28, -21.62),
    (-13.79, -21.11), (-15.28, -20.55), (-16.75, -19.93), (-18.2, -19.26),
    (-19.61, -18.53), (-19.9, -17.44), (-20.13, -16.33), (-20.3, -15.22),
    (-20.4, -14.1), (-20.44, -12.97), (-20.42, -11.85), (-20.34, -10.73),
    (-17.06, -8.72), (-17.56, -6.35), (-18.0, -3.97), (-18.38, -1.58),
    (-18.69, 0.81), (-15.51, 2.72), (-17.2, 12.42), (-14.03, 14.2),
    (-14.5, 17.4), (-15.04, 20.6), (-15.64, 23.78), (-11.1, 26.59),
    (-11.64, 27.27), (-12.12, 28.0), (-12.54, 28.76), (-12.91, 29.55),
    (-13.22, 30.36), (-13.46, 31.2), (-13.64, 32.05), (-13.76, 32.91),
    (-13.82, 33.78), (-13.8, 34.65), (-12.46, 34.37), (-11.13, 34.03),
    (-9.81, 33.63), (-9.46, 33.5), (-8.52, 33.17), (-7.25, 32.65),
    (-6.0, 32.07), (-4.78, 31.43), (-3.6, 30.75), (-2.44, 30.0),
    (-1.32, 29.21), (-0.23, 28.37), (0.81, 27.47), (1.81, 26.53),
]

# Register CityGML to the footprint using corresponding corners on both streets.
def registered(points):
    return [(x - .12, y + .92) for x, y in points]


CROWN = registered([
    (2.3, 15.58), (-5.58, 19.77), (-11.64, 12.27), (-9.95, 9.27),
    (-13.02, 1.15), (-11.27, -.92), (-14.7, -9.67), (-12.52, -13.73),
    (-10.2, -16.29), (-5.7, -14.6), (.8, -22.92), (2.67, -19.85),
    (6.8, -24.73), (11.17, -20.98), (4.48, -14.54), (8.55, -12.04),
    (9.61, -3.73), (14.8, .33), (14.05, 2.58), (11.3, 12.9)])
WELL = registered([
    (11.55, 5.08), (2.48, 10.27), (-3.89, 9.33), (-3.27, 4.77),
    (4.05, .58), (2.3, -2.54), (2.86, -6.92), (4.8, -7.98),
    (8.42, -1.29), (9.67, -1.92), (10.86, -1.17), (12.61, 2.33)])

# The three central folds continue through the waist, then fan inward.
SHOULDER = PLAN.copy()
for i in range(25, 53):
    drift = min(1, (i-24)/7, (53-i)/11)
    SHOULDER[i] = along(PLAN[i], (PLAN[i][0]+.32, PLAN[i][1]+2.2), drift)

WAIST = [(1, 21), (-8, 23), SHOULDER[42], SHOULDER[39], SHOULDER[38], SHOULDER[37],
         SHOULDER[36], SHOULDER[32], SHOULDER[31], (-13, -16), (-6, -20), (-2, -18),
         (3, -25), (10, -22), SHOULDER[9], SHOULDER[8], SHOULDER[7], SHOULDER[6],
         SHOULDER[5], (11, 15)]
FRIT = metal("f2f5f5")
JOINT = metal("8c9ba5")


def skin(m, start, finish, levels):
    for (a, b), (c, d) in zip(edges(start), edges(finish)):
        n = max(1, round((dist(a, b) + dist(c, d)) / 3.3))
        low, high = levels[0], levels[-1]

        def row(z):
            t = (z-low)/(high-low)
            return (*along(a, c, t), z), (*along(b, d, t), z)

        def band(z, h, paint):
            p, q = row(z)
            r, s = row(h)
            m.quad(p, q, s, r, paint)

        for z, top in zip(levels, levels[1:]):
            sill = z + (.48 if z < 0 else .85)
            head = sill + (2.3 if z < 0 else 1.43)
            fade = .32 if m.detail else 0
            if m.detail:
                band(z, z+.075, JOINT)
                band(sill-fade, sill, "b7c6d1")
                band(head, head+fade, "b7c6d1")
            band(z+(.075 if m.detail else 0), sill-fade, FRIT)
            band(head+fade, top, FRIT)
            p, q = row(sill)
            r, s = row(head)
            left = 0
            for j in range(n):
                u, v = j/n, (j+1)/n
                mat = room_window("617991", *along(p, q, (u+v)/2))
                if m.detail or mat.kind != 66:
                    if left < u:
                        m.quad(along(p,q,left), along(p,q,u), along(r,s,u),
                               along(r,s,left), glass("617991"))
                    m.quad(along(p,q,u), along(p,q,v), along(r,s,v), along(r,s,u), mat)
                    left = v
            if left < 1:
                m.quad(along(p,q,left), q, s, along(r,s,left), glass("617991"))
        if m.detail:
            # Fine unit joints parallel to the local rake of each sail.
            for j in range(n):
                def seam(p, q, z):
                    x, y, _ = along(p, q, j/n)
                    dx, dy = ((q[0]-p[0])/dist(p,q), (q[1]-p[1])/dist(p,q))
                    return [(x+.095*dy+k*dx, y-.095*dx+k*dy, z) for k in (0,.074)]
                cuts = levels if low > 0 else [low, high]
                for bottom, top in zip(cuts, cuts[1:]):
                    p, q = seam(*row(bottom), bottom)
                    r, s = seam(*row(top), top)
                    m.quad(p,q,s,r,"b1bdc6")


def plant(m):
    m.cap(CROWN, 47.4, "c6c6c0", holes=[WELL])
    m.sides(WELL[::-1], 44.6, WELL[::-1], 47.4, "818a91")
    m.cap(WELL, 44.6, "666f77")
    for x, y in [(2.4,7.2), (5.2,5.65), (8,4.1), (5.2,-1.7)]:
        m.box(x,y,44.6,2.45,4.5,2.35,JOINT,-.50)
        if m.detail:
            for k in (-1,1):
                u, v = x+.49*k, y+.9*k
                m.column(u,v,46.95,.94,.14,"59636a",10)
                m.column(u,v,47.09,.24,.08,"abb6bd",8)
    m.box(-7,-9,47.4,2.8,5.5,.21,glass("485869"),-.5)
    if m.detail:
        route = [(9,9),(2,12),(-2,13),(-5,12),(-7,9),(-7,6),(-4,1),
                 (0,-3),(-1,-9),(0,-13),(7,-21)]
        for a,b in zip(route,route[1:]):
            wall = m.wall(a,b)
            wall.box(wall.length/2,47.4,wall.length+.12,1.1,.15,"8d9394")
            wall.box(wall.length/2,47.55,wall.length,.93,.06,"dfe0dc")



def build(m):
    skin(m, PLAN[::-1], SHOULDER[::-1], [-.25,6.2,10.6,15,19.4,23.8])
    # Two exposed terrace arcs between the aligned portions of the facades.
    m.cap((SHOULDER[9:32] + WAIST[9:14])[::-1],23.8,"babbb9")
    m.cap((SHOULDER[42:]+SHOULDER[:6])[::-1] + [WAIST[1],WAIST[0],WAIST[-1]],23.8,"babbb9")
    skin(m, WAIST, CROWN, [23.8,27.85,31.9,35.95,40,47.4])
    plant(m)
    door = m.wall(PLAN[12], PLAN[11])
    door.panel(4.8,0,5,3.6,glass("405260"),.09)
    door.box(4.8,3.58,5.5,1.85,.14,glass("a9c9d3"),.87)
    if m.detail:
        for i in range(5):
            door.box(2.4+1.2*i,0,.09,.13,3.55,JOINT,.15)
        door.box(4.8,2.65,4.9,.15,.1,JOINT,.15)
