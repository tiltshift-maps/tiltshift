"""Franklin Street loft with an east shaft and a west escape."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

F = -12.427
PLACE = dict(name="144–146 Franklin Street", at=[-74.00756952, 40.7194],
             group="building", angle=-7.351083, view=[0, -11, 16.6, 20.20, 46, 16], frame=350,
             detail=52, replace=[[0, 0, 3, 3]])

IRON = metal("383639")
EDGE = metal("555354")
SAND = "d8bb99"
WALL = brick("ac5440")
RED = brick("963f32")


def build(m):
    outline = [(-6.249, F), (-4.904, F), (6.251, F), (6.25, 3.123),
               (6.2495, 11.503), (6.249, 12.426), (-6.251, 12.426)]
    m.prism(outline, 0, 26.4, WALL, cap="c5bab0")

    def strip(x, z, w, h, depth, paint):
        m.box(x, F-depth/2+.01, z, w, depth+.02, h, paint)

    def face(x, z, w, h, out, paint, back=False):
        y = -F+out if back else F-out
        a = -w/2 if back else w/2
        m.quad((x-a,y,z), (x+a,y,z), (x+a,y,z+h), (x-a,y,z+h), paint)

    # Four cast-iron storefront divisions and a blind arched shaftway.
    strip(-1.55, .76, 9.34, 4.09, .055, IRON)
    strip(-1.55, 4.85, 9.34, .47, .27, EDGE)
    for i, x in enumerate((-4.79, -2.63, -.47, 1.69)):
        pane = room_window("5e7177", x, F, 1.6)
        face(x, 3.75, 1.79, .93, .085, pane)
        if i == 2:
            face(x, 1.51, 1.79, 2.15, .085, glass("a7b2ae"))
        else:
            for dx in (-.44, .44):
                face(x+dx, 1.64, .73, 1.83, .085, pane)
                if m.detail:
                    for j in (-.18, .18):
                        strip(x+dx+j, .97, .27, .52, .083, EDGE)
        if m.detail:
            strip(x, 3.75, .052, .93, .11, IRON)
            strip(x, 3.62, 1.81, .09, .14, EDGE)
            if i != 2:
                m.column(x, F-.33, 4.46, .18, .19, EDGE, 10, .04)
                m.column(x, F-.33, 4.65, .03, .22, IRON, 6)
    for x in (-3.71, -1.55, .61):
        m.column(x, F-.14, .82, .195, 4.03, EDGE, 12 if m.detail else 6)
        for z, r, h in ((.8,.28,.16), (1.88,.226,.11), (4.59,.24,.26)):
            m.column(x, F-.14, z, r, h, IRON, 8)
        if m.detail:
            for dx in (-.13,-.065,0,.065,.13):
                y = F-.14-(.195**2-dx**2)**.5
                m.wire((x+dx,y,2.65), (x+dx,y,4.58), .013, "29272a")
    strip(-5.89, .78, .68, 4.07, .32, EDGE)
    strip(2.89, .78, .31, 4.07, .28, EDGE)
    strip(4.67, 0, 3.12, 3.81, .07, IRON)
    for x in (3.52, 5.82):
        strip(x, 0, .75, 3.81, .25, EDGE)
        for z in (.82, 1.57, 2.26, 2.95, 3.61):
            strip(x, z, .81, .105, .34, "686060")
    strip(4.67, 3.49, 1.48, .29, .21, EDGE)
    for i in range(16):
        def point(j, r, d):
            return (4.67+r*cos(j*pi/16), F-d, 3.81+r*sin(j*pi/16))
        m.tri(point(i,0,.09), point(i,.8,.09), point(i+1,.8,.09), IRON)
        for r, s, d, color in ((.8,1.16,.11,RED),(1.16,1.24,.17,"c0694d")):
            m.quad(point(i,r,d), point(i,s,d), point(i+1,s,d), point(i+1,r,d), color)
        if m.detail and i%2:
            m.wire(point(i,0,.12),point(i,.76,.12),.022,"988875")

    # Raised loading platform, stair and rails.
    m.box(-1.24,F-.79,0,10,1.64,.76,IRON)
    m.box(-1.24,F-.8,.76,10,1.68,.08,"baaaa0")
    for i in range(5):
        m.box(3.92+.27*i,F-.81,0,.27,1.4,.84-.168*i,EDGE)
    for y in (F-.17,F-1.48):
        for x, z in ((3.22,.84),(3.92,.84),(5.0,.168)):
            m.box(x,y,z,.05,.05,.95,IRON)
        for h in (.48,.95):
            m.wire((3.22,y,.84+h),(3.92,y,.84+h),.029,"322e30")
            m.wire((3.92,y,.84+h),(5,y,.168+h),.029,"322e30")

    strip(0,5.32,12.49,.16,.31,IRON)
    strip(0,5.48,12.49,.31,.39,SAND)
    strip(4.69,5.79,3.08,20.61,.092,brick("b45943"))
    for k,z in enumerate((6.14,9.65,13.08,16.43,19.68,22.84)):
        h = (2.42,2.35,2.29,2.18,2.07,2.02)[k]
        if k%2 == 0:
            strip(0,z-.13,12.49,.13,.135,SAND)
        else:
            strip(-1.56,z+h-.35,9.32,.075,.058,"853e33")
        for j,x in enumerate((-4.45,-1.87,-.62,1.98,4.66)):
            shaft = j == 4
            w = .57 if shaft else 1.14
            d = .135 if shaft else .061
            paint = EDGE if shaft else room_window(("52606a","6a777e","596873")[(k+j)%3],x,F,z+h/2)
            face(x,z,w,h,d,IRON)
            face(x,z+.09,w-.15,h-.18,d+.023,paint)
            face(x,z+h*.48,w,.085,d+.05,IRON)
            if m.detail and not shaft:
                for dx in (-.17,.17):
                    face(x+dx,z+.09,.026,h-.18,d+.044,EDGE)
                for t in (.26,.74):
                    face(x,z+t*h,w-.15,.028,d+.044,EDGE)
                strip(x,z+h-.08,w,.08,.12,IRON)
            if j != 2:
                cx, span = (-1.245,2.52) if j == 1 else (x,w+.18)
                strip(cx,z+h,span,.27,.184,SAND)
                if k%2:
                    strip(cx,z-.117,span-.06,.117,.19,SAND)
                if m.detail and k in (1,3,5):
                    for sign in (-1,1):
                        strip(cx+sign*(span/2+.115),z+h-.02,.23,.17,.124,"ceaa89")
        for x in (-4.32,-1.44,1.44,4.32):
            face(x,z,1.68,h,.035,IRON,True)
            face(x,z+.1,1.5,h-.2,.061,room_window("607078",x,-F,z),True)
            face(x,z+h*.5,1.55,.08,.09,EDGE,True)
            if m.detail:
                m.box(x,-F+.08,z-.12,1.85,.21,.12,"ba9680")
                face(x,z,.07,h,.118,EDGE,True)
        if m.detail and k in (1,3,5):
            for x in (-3.25,.68):
                strip(x,z-.56,.21,.21,.106,IRON)
        if m.detail and k == 2:
            m.box(-.62,F-.31,z,.71,.62,.52,"958981")
            for n in range(5):
                face(-.62,z+.07+.09*n,.61,.052,.64,IRON)
        escape(m,k,z-.22)

    strip(0,25.42,12.49,.16,.15,"793c32")
    strip(0,25.58,12.49,.59,.08,RED)
    if m.detail:
        for i in range(38):
            strip(-5.92+i*.32,25.74,.145,.26,.154,"bc7259")
    strip(0,26.17,12.49,.23,.24,EDGE)
    roof(m)


def escape(m,k,z):
    # Landings extend across the dwelling bays at the top.
    a, b = -6.19, 2.77 if k >= 4 else -3.11
    y = F-1.35
    m.box((a+b)/2,F-.65,z-.09,b-a,1.4,.09,IRON)
    for t in (.13,.91):
        m.box((a+b)/2,y,z+t,b-a,.065,.062,IRON)
        for x in (a+.035,b-.035):
            if m.detail:
                m.box(x,F-.675,z+t,.065,1.29,.062,IRON)
            else:
                m.wire((x,F,z+t+.03),(x,y,z+t+.03),.039,"332c2e")
    count = round((b-a)/(.164 if m.detail else .5))
    for i in range(count+1):
        x = a+.04+(b-a-.08)*i/count
        m.wire((x,y,z),(x,y,z+.95),.02 if m.detail else .033,"30292a")
    for x in (a+.035,b-.035):
        for t in (.23,.51,.79,1.07):
            m.wire((x,F-t,z),(x,F-t,z+.94),.024,"30292a")
        m.wire((x,F,z-.77),(x,y,z-.08),.048,"332c2e")
    if k:
        rise = (0,3.51,3.43,3.35,3.25,3.16)[k]
        for t in (.41,1.17):
            m.beam((-6.15,F-t,z-rise),(-4.69,F-t,z),.067,IRON,4)
        if not m.detail:
            m.quad((-6.15,F-1.17,z-rise),(-4.69,F-1.17,z),
                   (-4.69,F-.41,z),(-6.15,F-.41,z-rise),IRON)
            return
        for i in range(1,13):
            m.box(-6.15+1.46*i/13,F-.79,z-rise+rise*i/13,.17,.78,.049,EDGE)
    elif m.detail:
        for x in (-5.3,-4.86):
            m.wire((x,y,4.41),(x,y,z+.92),.03,"363234")
        for i in range(8):
            m.wire((-5.3,y,4.41+i*.32),(-4.86,y,4.41+i*.32),.022,"363234")


def roof(m):
    for x in (-6.14,6.14):
        m.box(x,1.5,26.4,.19,21.8,.32,"9b7967")
    m.box(0,12.29,26.4,12.04,.24,.32,"a28474")
    # Survey headhouse above the narrow shaft windows.
    m.box(4.7,-10.87,26.4,3.1,3.11,5.21,RED)
    m.box(4.65,-10.87,31.61,3.2,3.34,.19,EDGE)
    for x,y in ((4.7,F-.04),(4.7,-9.26)):
        m.box(x,y,28.08,1.17,.12,1.75,IRON)
        if m.detail:
            for i in range(8):
                m.box(x,y,28.2+i*.2,1.05,.19,.057,EDGE)
    for x,y,w,d in ((-3.87,10.31,2.1,2.32),(-2.8,3.21,1.44,1.32),
                    (2.9,8.92,1.7,2.1),(3.43,-2.51,.91,.9),(-1.68,-3.3,.88,.87)):
        m.box(x,y,26.4,w,d,.33,EDGE)
        m.box(x,y,26.73,w-.14,d-.14,.26,metal("948e84"))
        if m.detail:
            m.column(x,y,26.99,min(w,d)*.32,.066,IRON,10)
    if m.detail:
        for x in (-5.29,-4.98,5.52):
            m.box(x,1.28,26.4,.085,19,.085,EDGE)
        for y in (-7,-.51,6.1):
            m.box(-3.2,y,26.48,4.27,.082,.08,"786b63")
