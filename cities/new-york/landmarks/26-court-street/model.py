"""Court and Remsen, Brooklyn. Local axes follow Remsen and Court."""
from math import cos, sin, pi
from art import ashlar, brick, glass, metal, room_window, standing_seam

W, E, S, N = -22.861, 19.105, -12.043, 15.456
SITE = [(W,S),(E,S),(19.093,N),(-1.803,N),(-1.799,7.121),(-22.870,7.121)]
PLACE = dict(name="Court and Remsen Building", at=[-73.99099121,40.69335573],
             angle=-20.21175, group="building", detail=85,
             view=[0,0,57,17.91,61,-41], anchor=[-1,0,111.2],
             replace=[[0,0,3,3]],
             buildingCut=[[(W,S),(-22.39,S),(-22.39,7.120),(-22.869,7.120)]])

stone = ashlar("e1cba8")
buff = brick("a48869")
trim = "d6b994"
shadow = "75584a"
bronze = metal("574640")
coping = metal("84ac98")
deck = "847971"


def arch(m, wall, x, z, r, rise, pane, rim):
    """Elliptical fanlight and projecting archivolt."""
    def pt(i, d, out):
        a = i*pi/segments
        return wall.pt(x+(r+d)*cos(a), z+(rise+d)*sin(a), out)
    segments = 10 if r>2 else 6
    for i in range(segments):
        m.tri(wall.pt(x,z,.103), pt(i,0,.103), pt(i+1,0,.103), pane)
        m.quad(pt(i,0,.15), pt(i,rim,.15), pt(i+1,rim,.15), pt(i+1,0,.15), trim)


def shops(m, wall, n):
    span = wall.length/n
    for i in range(n):
        x = (i+.5)*span
        w = span-1.4
        door = n == 3 and i == 1
        pane = glass("35474a")
        wall.panel(x,.18,w,5.38,pane,.095)
        arch(m,wall,x,5.56,w/2,1.48,pane,.35)
        wall.box(x,3.58,w+.2,.74,.46,bronze,.29)
        if m.detail:
            for j in range(-3,4):
                wall.panel(x+j*w/8,.18,.10,5.38,bronze,.17)
            for j in (-1,1):
                wall.panel(x+j*w/2,.12,.2,5.46,trim,.16)
            wall.panel(x,5.46,w,.14,bronze,.18)
            wall.box(x,6.85,.52,.32,.66,stone,.12)
        if door or (n == 5 and i == 0):
            wall.box(x,3.38,4.2,1.36,.24,shadow,.67)
            for j in (-1,1):
                wall.panel(x+j*.8,.08,1.47,3.28,glass("668183"),.21)
                wall.panel(x+j*.8,1.25,1.46,.12,trim,.24)


def cornice(m, wall, z, rich=False, stop=0):
    l = wall.length-stop
    wall.box(l/2,z-.36,l,.58,.36,trim,.04)
    if m.detail:
        wall.panel(l/2,z-.59,l,.23,shadow,.055)
        if rich and l>6:
            count = round(l/1.48)
            for i in range(count):
                x = l*(i+.5)/count
                wall.panel(x,z-.97,.41,.61,trim,.13)
                wall.panel(x,z-.75,.57,.22,stone,.15)


def lights(m, wall, bays, z, h, linked=False, curved=False):
    for x,w in bays:
        paint = room_window("425664",*wall.pt(x,z))
        if linked and z<19:
            wall.panel(x,18.4,w,46.27,bronze,.065)
        wall.panel(x,z,w,h,paint,.1)
        if m.detail:
            wall.panel(x,z+.55*h,w,.095,bronze,.15)
            if w>1.58:
                wall.panel(x,z,w*.054,h,bronze,.16)
            if curved:
                arch(m,wall,x,z+h,w/2,.64,paint,.22)
            elif not linked:
                if z<65:
                    wall.panel(x,z-.13,w+.19,.13,trim,.14)


# Survey terrace profiles from south-west round the two street fronts.
# The two rear returns terminate against the same light court until 99.8 m.
def profile(low, east, west=W, north=N):
    return low + east + [(-1.8,north),(-1.8,7.121),(west,7.121)]


def lower_shell(m):
    """Fit the north return to the installed Montague–Court relief.

    Runs go west to east. Each stores its right edge and wall depth.
    Join successive sections only over the change in depth, never with
    a second full slab. Leave one 5 mm mesh unit behind applied panels.
    """
    left, right = SITE[3][0], SITE[2][0]
    plane = 15.45
    previous = []

    def course(z, top, runs, upper=None):
        nonlocal previous
        paint = stone if z < 18.4 else buff
        upper = runs if upper is None else upper
        # Horizontal reveals, split at the ends of both sets of bays.
        a = left
        i = j = 0
        while i < len(previous) and j < len(runs):
            x, y = previous[i]
            u, v = runs[j]
            b = min(x, u)
            if b > a and y != v:
                m.quad((a,v,z),(b,v,z),(b,y,z),(a,y,z),paint)
            a = b
            i += x <= u
            j += u <= x
        previous = upper
        # Side walls end exactly on the first and last north runs.
        ring = SITE.copy()
        ring[2], ring[3] = (right,runs[-1][1]), (left,runs[0][1])
        for k in (1,3):
            p, q = ring[k], ring[(k+1)%6]
            m.quad((*p,z),(*q,z),(*q,top),(*p,top),paint)
        a = b = left
        for k, ((x,y),(u,_)) in enumerate(zip(runs,upper)):
            if x > a or u > b:
                m.quad((x,y,z),(a,y,z),(b,y,top),(u,y,top),paint)
            if k+1 < len(runs):
                v = runs[k+1][1]
                if v != y:
                    m.quad((x,v,z),(x,y,z),(u,y,top),(u,v,top),paint)
            a, b = x, u

    def arcade(radius, rail=False):
        runs = []
        for i in range(4):
            c = -.81 + 5.7*i
            if c-radius > left:
                runs.append((c-radius,plane))
            if m.detail and not rail:
                runs.extend([(c-.07,15.375),(c+.07,15.325)])
            runs.append((c+radius,15.285 if rail else 15.375))
            if i < 3 and m.detail:
                runs.extend([(c+2.255,plane),(c+3.445,15.20)])
        return runs + [(right,plane)]

    # Unbroken faces need no seams at the north trim heights.
    for k in (0,4,5):
        p, q = SITE[k], SITE[(k+1)%6]
        for z, top, paint in ((-.45,18.4,stone),(18.4,65.3,buff)):
            m.quad((*p,z),(*q,z),(*q,top),(*p,top),paint)
    plain = [(right,plane)]
    course(-.45,.345,plain)
    bays = arcade(2.055)
    if m.detail:
        course(.345,7.715,bays)
        course(7.715,7.885,arcade(2.055,True))
        course(7.885,10.73,bays)
        heads = [(11.43,1.935),(12.045,1.575),(12.505,1.03),(12.755,.36)]
    else:
        course(.345,10.73,bays)
        heads = [(12.18,1.455),(12.785,0)]
    # Clip the first fanlight where it crosses the light court return.
    z, r = 10.73, 2.055
    for top, radius in heads:
        edge = -.81-left
        if radius < edge < r:
            split = z+(top-z)*(r-edge)/(r-radius)
            end = arcade(edge)
            course(z,split,arcade(r),end)
            z, r = split, edge
        start = arcade(r)
        if r == edge:
            start.insert(0,(left,plane))
        course(z,top,start,arcade(radius))
        z, r = top, radius
    if m.detail:
        # Narrow mullions continue just above the glazing.
        runs = []
        for i,c in enumerate((-.81,4.89,10.59,16.29)):
            runs.extend([(c-.07,plane),(c+.07,15.325)])
            if i < 3:
                runs.extend([(c+2.255,plane),(c+3.445,15.20)])
        course(z,12.785,runs+[(right,plane)])
    course(12.785,12.975,plain)
    course(12.975,13.315,[(right,15.15)])
    course(13.315,13.495,plain)
    strips = []
    if m.detail:
        for x in (.78,5.215,9.655,14.09):
            strips.extend([(x-.005,plane),(x+.615,15.31)])
    strips.extend([(18.525,plane),(right,15.31)])
    course(13.495,18.4,strips)
    course(18.4,61.145,strips)
    course(61.145,61.715,[(right,14.905)])
    course(61.715,62.075,strips)
    course(62.075,62.805,[(right,15.24)])
    course(62.805,65.3,[(right,N)])
    m.cap(SITE,65.3,deck)


def build(m):
    lower_shell(m)
    for k, n in [(0,5),(1,3)]:
        wall = m.wall(SITE[k],SITE[k+1])
        shops(m,wall,n)
        l = wall.length
        for z in (14.95,18.4):
            cornice(m,wall,z,stop=.146 if k else 0)
        if m.detail:
            for z in (7.84,11.34):
                span = l-.006 if k else l
                wall.panel(span/2,z,span,.15,shadow)
        # Paired outer lights flank individual steel-sash window columns.
        bays = [(x,1.19) for x in (2.2,3.91,l-3.91,l-2.2)]
        count = 5 if k else 10
        middle = [(7.12+j*(l-14.24)/(count-1),1.88) for j in range(count)]
        for z in (8.46,11.89,15.52):
            lights(m,wall,bays+middle,z,2.11)
        for i in range(14):
            z = 18.96+i*3.35
            lights(m,wall,bays,z,2.04 if i==12 else 2.17)
            lights(m,wall,middle,z,2.22,linked=True,curved=i==13)
        if m.detail:
            for x in (3.055,l-3.055):
                wall.box(x,54.87,4,.56,.28,trim,.16)
                for sign in (-1,1):
                    wall.panel(x+sign*1.68,55.15,.29,6.05,trim,.14)
                arch(m,wall,x,61.2,1.53,1.10,glass("435360"),.34)
                wall.panel(x,61.2,.11,1.10,bronze,.19)
            for x,w in middle:
                for sign in (-1,1):
                    wall.panel(x+sign*1.05,18.41,.16,46.14,"b39978",.055)
            for x,w in bays+middle:
                wall.panel(x,15.2,w+.48,2.8,trim,.045)
    # Only the clear part above the party wall receives west windows.
    for j in (3,4,5):
        wall=m.wall(SITE[j],SITE[(j+1)%6])
        count=(3,8,6)[j-3]
        for i in range(7 if j==5 else 0,14):
            lights(m,wall,[((k+.5)*wall.length/count,1.34) for k in range(count)],18.96+3.35*i,2.14)
        if j!=5:
            for z in (4.7,8.46,11.89,15.52):
                lights(m,wall,[((k+.5)*wall.length/count,1.3) for k in range(count)],z,2)
    # Each floor changes only where the survey shows another terrace.
    for i in range(12):
        z = 65.3+3.42*i
        west = W if i<10 else -13.73
        a,b,c,d = ([(S,S,S,S), (S,S,S,-11.5), (S,S,S,-11.5),
                    (-10.27,S,S,-9.7),(-10.27,S,-10.8,-9.7),
                    (-8.47,-8.94,-8.94,-8.16),(-8.47,-8.94,-8.94,-8.16),
                    (-5.9,-8.94,-8.94,-6.9)] + [(-5.9,-8.17,-8.17,-6.9)]*4)[i]
        if i>=7:
            south = ([(west,a),(-13.73,a)] if i<10 else []) + [
                (-13.73,-7.3),(-8.8,-7.3),(-8.8,b),(4.4,b),(4.4,d),(9.32,d),(9.32,-6.17)]
        elif i>=5:
            south = [(west,a),(-12.82,a),(-12.82,b),(8.44,b),(8.44,d)]
        elif i>=3:
            south = [(west,a),(-13,a),(-13,c),(-8.5,c),(-8.5,b),(4.1,b),(4.1,c),
                     (9.64,c),(9.64,d)]
        else:
            south = [(west,S),(10.21,S),(10.21,d)] if i else [(west,S)]
        x = [18.28,16.36,16.36,14.61,14.61,12.77,12.77,11.32,11.32,11.32,11.32,11.32][i]
        mid = [19.10,19.10,18.2,16.6,16.6,14.8,14.8,13.2,12.15,12.15,12.15,12.15][i]
        end = [18,16.32,16.32,14.86,14.86,13.2,13.2,10.3,10.3,10.3,11.68,11.68][i]
        north = N if i<10 else 10.77
        east = [(x,south[-1][1]),(x,-3.12),(mid,-3.12),(mid,7.5),(end,7.5),(end,north)]
        if 7<=i<10:
            east[4:5] = [(11.68,7.5),(11.68,10.77),(end,10.77)]
        south = [p for j,p in enumerate(south) if not j or p!=south[j-1]]
        ring = profile(south,east,west,north)
        top=z+3.42
        # Combine identical consecutive shells, omitting the buried slab.
        if i not in (6,9,11):
            m.prism(ring,z,top+(3.42 if i in (5,8,10) else 0),buff,cap=deck)
        for j,p in enumerate(ring):
            q=ring[(j+1)%len(ring)]
            wall=m.wall(p,q)
            l=wall.length
            if l<2.35 or (p[1]==q[1]==N and i==0):
                continue
            front = q[0]>p[0]+2 or q[1]>p[1]+2
            if not front and j<len(ring)-3:
                continue
            count=max(1,round(l/3.22))
            if front and 10<l<11:
                count=3
            bays=[((k+.5)*l/count,min(1.78,l/count*.56)) for k in range(count)]
            lights(m,wall,bays,z+.39,1.86,linked=False,curved=front and i in (2,6,11))
            if m.detail and i==11 and 10<l<11 and front:
                for x,w in bays:
                    wall.panel(x,z-.56,w,.94,bronze,.08)
                    wall.panel(x,z-.25,w,.15,shadow,.12)
                    for sign in (-1,1):
                        wall.panel(x+sign*(w/2+.12),z+.25,.24,2,trim,.16)
                        wall.box(x+sign*(w/2+.12),z+1.93,.44,.36,.33,stone,.13)
            if front and i in (0,2,4,6,7,9,11) and l>4:
                cornice(m,wall,top,i in (0,2,6,11))
            elif not front and i in (6,9,11):
                wall.panel(l/2,top-.32,l,.32,trim)
    # Truncated hip with standing seams and a flat mechanical well.
    eave=[(-13.86,-7.45),(-8.95,-7.45),(-8.95,-8.33),(4.58,-8.33),
          (4.58,-7.45),(12.36,-7.45),(12.36,10.89),(-1.97,10.89),
          (-1.97,7.3),(-13.86,7.3)]
    ridge=[(-7.2,-1.92),(-5,-1.92),(-5,-2.32),(2.4,-2.32),(2.4,-1.92),
           (6.29,-1.92),(6.29,4.26),(.65,4.26),(.65,2.58),(-7.2,2.58)]
    m.prism(eave,106.34,106.72,coping,cap=False,bottom=True)
    m.prism(eave,106.72,110.34,standing_seam("548778"),roof=ridge,cap="514948")
    m.box(-.45,-1,110.34,8.35,1.55,.86,stone)
    m.box(-5.9,.87,110.34,1.47,2.03,.54,metal("aaa696"))
    m.box(-5.9,.87,110.88,1.14,1.69,.08,glass("384146"))
    for j in range(3):
        m.box(1.5+j*1.54,2,110.34,1.25,1.25,.44,metal("756e63"))
