"""150 West 30th. Street runs along local +X with the entrance at the west end."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="150 West 30th Street", at=[-73.99199169, 40.74804123],
             angle=-28.98089, group="building", replace=[[0, 0, 4, 4]],
             view=[0, 3, 36, 18.65, 26, -157], detail=100)

buff = brick("bd865c")
pier = brick("cb9769")
stone = ashlar("dfcdb1")
trim = "e6cba2"
sill = "966344"
roof = "aaa395"
iron = metal("45444a")
west, east = -20.28, 21.54
# Register tiled roof planes to footprint corners (+0.74 north, -0.55 east).
split = 8.39
# Front limits from west to east. Each successive row gives the top of a tier.
tiers = [
    (7.4, -12.65, -8.73, [(east, 14.05)]),
    (24.5, -12.65, -8.73, [(east, 14.05)]),
    (35.0, -11.67, -7.17, [(east, 14.05)]),
    (41.8, -10.47, -6.25, [(east, 14.05)]),
    (48.3, -9.10, -5.24, [(-4.32, 14.05), (east, 13.1)]),
    (55.5, -7.81, -4.09, [(-4.32, 14.05), (east, 11.12)]),
    (61.2, -6.96, -2.78, [(-12.59, 14.05), (-4.32, 13.1), (east, 9.3)]),
    (62.5, -4.68, -.42, [(-12.59, 14.05), (-4.32, 13.1), (east, 9.3)]),
    (66.1, -4.68, -.42, [(-12.59, 11.94), (.73, 11.12), (east, 7.51)]),
    (69.3, -4.68, -.42, [(-12.59, 11.94), (-3.66, 9.3), (east, 7.51)]),
    (72.4, -4.68, -.42, [(-12.59, 11.94), (east, 7.51)]),
]


def build(m):
    base = 0
    for top, back, wing, front in tiers:
        # 345 Seventh recedes around its own court. Keep this wall on
        # the common survey line until each tier's rear setback.
        ring = [(west, back)]
        if base == 0:
            ring.extend([(-16.84, back), (-16.84, -15.58), (7.69, -15.58),
                         (9.64, -11.56), (18.88, -11.09), (18.88, wing)])
        else:
            ring.extend([(split, back), (split, wing)])
        ring.append((east, wing))
        for i in reversed(range(len(front))):
            x, y = front[i]
            ring.extend([(x, y), (front[i-1][0] if i else west, y)])
        m.prism(ring, base, top, buff, cap=roof)
        base = top

    def pane(w, x, z, width, height, fine=False, room=None):
        if m.detail:
            w.panel(x, z-.09, width+.21, height+.22, "624739", .055)
        w.panel(x, z, width, height, room_window("668092", *(room or w.pt(x, z))), .11)
        if m.detail and fine:
            w.panel(x, z+height*.49, width, .085, iron, .17)
            w.panel(x, z-.14, width+.25, .12, trim, .17)

    # Stone storefronts, central triples above the shops, taller framed portal.
    facade = m.wall((east, 14.05), (west, 14.05))
    facade.panel(20.91, 0, 41.82, 13.13, stone, .04)
    facade.box(20.91, 12.98, 41.95, .48, .31, trim, .15)
    for j in range(6):
        center = 3.485+6.97*j
        entry = j == 5
        width = 3.95 if entry else 5.86
        facade.panel(center, .1, width, 5.05, glass("374c55"), .12)
        for k in range(1, 3 if entry else 6):
            facade.panel(center-width/2+k*width/(3 if entry else 6), .1, .11, 5.05, iron, .18)
        facade.panel(center, 3.22, width, .26, iron, .18)
        if entry:
            for dx in (-2.21, 2.21):
                facade.box(center+dx, .12, .43, .34, 9.32, trim, .2)
                if m.detail:
                    for h in range(20):
                        facade.panel(center+dx, .36+h*.44, .21, .24, sill, .44)
            facade.box(center, 9.24, 4.86, .53, .41, trim, .2)
        for level in range(2):
            count = (2+2*level) if entry else 3
            for k in range(count):
                pitch = width/count
                x = center+(k-(count-1)/2)*pitch
                z = 5.73+3.8*level
                facade.panel(x, z, pitch-.23, 2.84, room_window("79909d", *facade.pt(x,z)), .15)
                if m.detail:
                    facade.panel(x, z+1.62, pitch-.23, .1, trim, .22)
                    if not entry:
                        facade.panel(x, z, .08, 2.84, trim, .22)
        if m.detail:
            for dx in (-3, 3):
                facade.box(center+dx, 11.72, .36, .55, 2.3, stone, .18)
                facade.box(center+dx, 11.55, .47, .6, .23, sill, .19)

    # Ten pairs below the setbacks. The west shoulders step later than the east.
    for j in range(10):
        x = -18.19+j*4.182
        # Group floors by setback, splitting the piers where a return narrows a bay.
        # In particular the .73 m shoulder carries pair 4 for one extra floor.
        runs = []
        lo = 13.3
        for hi, _, _, front in tiers:
            if hi <= lo:
                continue
            left = west
            for right, y in front:
                if x < right:
                    break
                left = right
            left, right = max(left, x-2.09), min(right, x+2.09)
            if runs and runs[-1][2:] == (y,left,right):
                start = runs.pop()[0]
            else:
                start = lo
            runs.append((start,hi,y,left,right))
            lo = hi

        for i, (lo, hi, y, left, right) in enumerate(runs):
            center = (left+right)/2
            width = right-left
            w = m.wall((center,y),(center-1,y))
            # Keep the original floor grid and occupancy keys across changes
            # in bay width and the extra setback of the fifth pair.
            start = runs[i-1][0] if i and runs[i-1][2] == y else lo
            continues = i+1 < len(runs) and runs[i+1][2] == y
            end = runs[i+1][1] if continues else hi
            key_y = y
            if j == 4 and lo >= 62.5:
                start, end, key_y = 62.5, 72.4, 7.51
            floors = round((end-start)/3.48)
            for f in range(floors):
                z = start+(f+.17)*(end-start)/floors
                if not lo <= z < hi:
                    continue
                for dx in (-.87,.87):
                    pane(w, dx, z, 1.31, 2.12, True, (x-dx,key_y,z))
                if m.detail and f and z-.74 >= lo:
                    w.panel(0,z-.74,2.94,.38,sill,.06)
                    w.panel(0,z-.68,2.6,.23,pier,.13)
            edge = width/2-.22
            if m.detail:
                for dx in (-edge,edge):
                    w.box(dx,lo,.4,.26,hi-lo+(0 if continues else .32),pier,.09)
            if continues:
                continue
            w.box(0,hi-.28,width,.47,.31,trim,.15)
            if m.detail:
                for dx in (-edge,edge):
                    w.box(dx,hi-.78,.46,.43,.56,stone,.16)
                    w.box(dx,hi+.29,.49,.43,.17,trim,.13)
                w.box(0,hi-1.02,min(width,3.45),.31,.16,sill,.09)

    # Fit rear openings within each terrace interval, including the shallow
    # parapet at 61.2. Continue the upper rear wall across that front step.
    for i, count in [(1,4),(2,3),(3,2),(4,2),(5,2),(6,2),(8,1),(9,1),(10,1)]:
        hi, b, e, _ = tiers[i]
        lo = tiers[i-1][0]
        for start, end, y, n in [(west,split,b,14),(split,east,e,6)]:
            w = m.wall((start,y),(end,y))
            for f in range(count):
                z = lo+(f+.5)*(hi-lo)/count-1
                for k in range(n):
                    pane(w, (k+.5)*(end-start)/n,z,1.17,2)
    # The exposed eastern return has windows clustered toward the street.
    for side, sign, rows in [(east,1,3),(west,-1,2)]:
        w = m.wall((side,0),(side,sign))
        for f in range(4,20):
            y = next(t[3][-1 if sign==1 else 0][1] for t in tiers if t[0]>4+f*3.48)
            for k in range(rows if f%4==2 else 2):
                pane(w, sign*(y-1.5-k*1.85), 9.8+(f-2)*3.5,1.25,2.08)
        for y in (0, 6.9, 13.48):
            h = 41.8 if sign==1 and y>10 else 62.5 if y>10 else 72.4
            w.panel(sign*y,13,.27,h-13,sill,.07)
            w.panel(sign*y+.25,13,.13,h-13,trim,.08)
        for z in (24,35,41.3,48,55,61.9):
            w.panel(sign*3.5,z,6.7,.22,pier,.065)

    # West tank platform, east lift house and recessed central plant.
    m.box(-16.43,3.7,72.4,7.7,11,1.9,pier,top=roof)
    m.box(-16.43,-3.21,72.4,6.2,2.78,2.4,buff,top=roof)
    m.box(-10.28,2.05,72.4,4.36,9.9,3.7,buff,top="ccc4b6")
    m.box(18.94,3.55,72.4,5.2,7.91,4.6,pier,top="dcd2bf")
    m.box(14.93,1.24,72.4,2.8,3.31,4.6,buff,top="dcd2bf")
    if m.detail:
        for x,y,z in [(18.94,3.55,77),(-10.28,2.05,76.1)]:
            m.box(x,y,z,2.4,4.8,.26,metal("897f75"))
            for dy in (-1.45,0,1.45):
                m.box(x,y+dy,z+.26,2,1.12,.32,metal("cbc8bb"))
            m.box(x,y+(3.98 if x>0 else 4.97),z-1.6,2.2,.12,.95,iron)
    for x,y in [(-18.15,1.87),(-14.73,1.87),(-16.45,5.02)]:
        m.column(x,y,74.3,1.25,.86,iron,12)
        m.column(x,y,75.16,1.61,3.22,"956e52",16)
        m.column(x,y,78.38,1.72,.72,"c6976c",16,.09)
        if m.detail:
            for z in (75.43,76.27,77.1,78.12):
                m.column(x,y,z,1.64,.09,iron,16)
    for x,y in [(1,1),(4,1),(9,4),(-5,3)]:
        m.box(x,y,72.4,2.1,2.6,1.1,metal("c7c5bb"))
        m.column(x,y,73.5,.81,.16,iron,10)
