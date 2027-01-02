"""98 Front. Local grid follows York, with a two-bay neck to Front."""
from art import room_window, glass, clear_glass, metal

PLACE = dict(name="98 Front Street", at=[-73.98890018, 40.70198828],
             group="building", angle=-2.77, replace=[[0, 0, 2, 2]],
             frame=350, view=[0, -12, 17, 18.75, 59, -16])

X = [-17.41, -14.16, -10.9, -7.6, -3.83, .02, 4.1, 8.25, 12.25, 16.2]
Y = [-35.34 + 54.43*j/14 for j in range(15)] + [23, 26.86, 30.6, 34.43,
                                                     38.23, 42.1, 45.95, 49.81]
Z = [0, 4.4] + [8.18 + 3.55*i for i in range(9)]
STONE = "d4cdc1"
FRAME = metal("403e3b")
GUARD = clear_glass("89a8ae")


def plates():
    # Each mask describes the outermost row of rooms. Holes below a
    # cantilever get a wood soffit, exposed floors become terraces.
    york = ["..#...###", "#..#..##.", "#.##..##.", "..#...###",
            ".###..###", ".##.###..", "....###..", ".....##.."]
    adams = ["#####..##..#######", ".####.#..#####.###",
             ".#####..##..######", "###..##.###..#####",
             "###.###..####.####", "..###..###..###.##",
             "...##...##...##...", ".................#"]
    for k in range(10):
        floor = {(i,j) for i in range(9) for j in range(18)
                 if i >= 5 or j < 14}
        floor.update((i,j) for i in (3,4) for j in range(14,22))
        if k >= 2:
            for i, j in list(floor):
                if (5 <= j < 11 and i < (4 if j in (7,8) else 5)
                    or j == 0 and york[k-2][i] == '.'
                    or i == 8 and adams[k-2][j] == '.'
                    or i == 0 and j in (2,3,11,12) and k in (3,6,8)
                    or k >= 7 and i == 0 and j > 0
                    or k >= 8 and (i < 2 or j == 17 or j in (14,15) and i<5)
                    or k == 9 and (i < 3 or i > 6 or j >= 16 or j >= 14 and i < 5)
                    or j >= 20 and i == 3 and k in (3,5,7,9)):
                    floor.remove((i,j))
        yield floor


def runs(values):
    first = last = min(values)
    for n in sorted(values)[1:]:
        if n != last+1:
            yield first, last+1
            first = n
        last = n
    yield first, last+1


def point(i,j):
    x,y = X[i],Y[j]
    if j == 0:
        y += .0043*x
    if j == 18 and i >= 7:
        y = 34.07 + .002*(x-8.25)
    if i == 9:
        x += .05*j/18
    if i == 3 and j >= 14:
        x -= .017*(j-14)
    return x,y


def build(m):
    floors = [*plates(), set()]

    def panel(a,b,z,h,color,d=0,u=0,v=1):
        x,y = a
        dx,dy = b[0]-x,b[1]-y
        length = (dx*dx+dy*dy)**.5
        assert length > .1 and h > 0 and v > u
        def p(t,r):
            return x+t*dx+d*dy/length, y+t*dy-d*dx/length, r
        m.quad(p(u,z),p(v,z),p(v,z+h),p(u,z+h),color)

    def opening(a,b,z,h,i,j,k,side):
        front = side == 2 and j == 21
        if (side == 3 and (j >= 14 or i == 0 and k < 2)
            or side == 2 and j == 13 and i < 3
            or side == 2 and j == 17 and i >= 7 and k < 4
            or side == 1 and j >= 18 and k < 4):
            return
        if k < 2:
            if side == 0 and j == 0:
                if k == 0 and i in (3,4):
                    panel(a,b,1.8,3.58,FRAME,.06)
                    panel(a,b,1.84,3.36,"bf925c",.10,.025,.975)
                    if m.detail:
                        for q in range(1,10):
                            panel(a,b,1.84+q*.34,.04,"816349",.14,.025,.975)
                return
            if side == 1 and j < 5:
                if k == 0 and j == 4:
                    panel(a,b,.05,3.45,glass("253741"),.07,.12,.88)
                return
        shade = ("466378","547083","405c70")[(i+2*j+k//2)%3]
        sill = .12 if k == 0 else .42
        height = h-sill-.44
        margin = .055 if front or k == 0 else .115
        tint = room_window(shade,(a[0]+b[0])/2,(a[1]+b[1])/2,z+sill)
        if m.detail:
            panel(a,b,z+sill-.07,height+.14,FRAME,.045,margin-.02,1.02-margin)
            panel(a,b,z+sill,height,tint,.085,margin,1-margin)
            split = .69 if (i+j)%3 else .48
            panel(a,b,z+sill,height,FRAME,.125,split,split+.021)
            if k == 0:
                panel(a,b,2.86,.09,FRAME,.16,margin,1-margin)
        else:
            panel(a,b,z+sill,height,tint,.075,margin,1-margin)

    for k,cells in enumerate(floors[:-1]):
        above = floors[k+1]
        z,top = Z[k:k+2]
        for layer,level,paint in ((cells-above,top,"c4b8a6"),
                                  (cells-floors[k-1],z,"946b50")):
            if not level:
                continue
            for j in sorted({b for a,b in layer}):
                for l,r in runs({a for a,b in layer if b == j}):
                    ring = [point(i,j) for i in range(l,r+1)]
                    ring += [point(i,j+1) for i in range(r,l-1,-1)]
                    if level == top:
                        m.cap(ring,level,paint)
                    else:
                        for i in range(l,r):
                            m.quad(point3(i,j,level),point3(i,j+1,level),
                                   point3(i+1,j+1,level),point3(i+1,j,level),paint)
        for side,(dx,dy) in enumerate(((0,-1),(1,0),(0,1),(-1,0))):
            groups = {}
            for i,j in sorted(cells):
                if (i+dx,j+dy) in cells:
                    continue
                a,b = edge(i,j,side)
                opening(a,b,z,top-z,i,j,k,side)
                terrace = (i,j) not in above and (i+dx,j+dy) not in above
                line,n = (i,j) if dx else (j,i)
                bend = (j == 17 and side == 2 and i >= 6 and min(i,7)
                        or side == 3 and i == 3 and j >= 14)
                groups.setdefault((line,terrace,bend),set()).add(n)
            for (line,terrace,_),values in groups.items():
                for l,r in runs(values):
                    def ends(n):
                        return edge(line,n,side) if dx else edge(n,line,side)
                    a,b = ends(l)[0],ends(r-1)[1]
                    if side >= 2:
                        a,b = ends(r-1)[0],ends(l)[1]
                    base = z if k else -3.0
                    panel(a,b,base,top-base,STONE if k else "bcb5a9")
                    if m.detail:
                        panel(a,b,top-.04,.04,"938a7d",.022)
                        for n in (range(l,r) if k < 2 else ()):
                            panel(*ends(n),z+.05,top-z-.1,"afa697",.023,.004,.014)
                    if terrace and k >= 1:
                        panel(a,b,top,.98,GUARD)
                        if m.detail:
                            panel(a,b,top+.95,.065,metal("927757"),.03)

    # Perforated canopy above the double-height lobby.
    for x,y,w,d in [(-5.65,51.03,3.85,2.5),(-.37,51.03,.7,2.5),
                    (-2.22,50.03,3,.5),(-2.22,52.03,3,.5)]:
        m.box(x,y,3.87,w,d,.36,STONE)
    for x in (-5.6,-1.95):
        m.box(x,51.99,4.23,3.22,.38,.31,"697557",bottom=False)
    # Court pool and staggered rooftop services.
    m.box(-10,-4,8.18,9,9,.09,glass("40666b"),bottom=False)
    for x,y,w,d,h in [(2,-21,6,5,3.25),(4,10,5,7,2.9),(-4,13,4,4,2.25)]:
        m.box(x,y,Z[-1],w,d,h,"aaa69d",top="e3dfd4",bottom=False)
        if m.detail or h == 3.25:
            for u in (-1,1):
                m.box(x+u*w*.22,y,Z[-1]+h,w*.36,d*.63,.18,FRAME,bottom=False)
                m.column(x+u*w*.22,y,Z[-1]+h+.18,.56,.14,"858883",8)
    for y in (-12,1):
        m.box(5.9,y,Z[-1],3.7,9,.08,"707e58",bottom=False)
    for x in (1,6):
        for y in (-29,-25):
            m.box(x,y,Z[-1],.16,.16,2.45,FRAME,bottom=False)
        m.box(x,-27,Z[-1]+2.45,.21,4.2,.16,FRAME,bottom=False)
    for n in range(9 if m.detail else 4):
        m.box(3.5,-29+n*(.5 if m.detail else 4/3),Z[-1]+2.61,5.4,.21,.12,"98785a",bottom=False)


def edge(i,j,side):
    corners = [(i,j),(i+1,j),(i+1,j+1),(i,j+1)]
    return point(*corners[side]),point(*corners[(side+1)%4])


def point3(i,j,z):
    return (*point(i,j),z)
