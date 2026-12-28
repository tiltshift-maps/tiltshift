"""Fernbach's corner loft at Spring and Greene. Local +Y faces Spring."""
from art import brick, glass, metal, room_window

PLACE = dict(name="122–124 Spring Street", at=[-74.00030119, 40.72360157],
             angle=-32.73847, group="building", replace=[[0, 0, 2, 2]],
             view=[-1, 1, 13, 19.85, 57, 172], detail=58)

PLAN = [(-9.4221, -7.6726), (-3.3089, -7.6723), (7.3962, -7.672),
        (7.3957, -5.4262), (9.8511, -4.1378), (9.8486, 7.3694),
        (-9.4253, 7.3694), (-9.4239, 1.1315)]
SILLS = [6.12, 10.34, 14.37, 18.22, 21.95]
IRON = metal("c3bba7")
RAIL = metal("9b9c97")
SHADE = "343039"
STONE = "d6b895"
RED = brick("9b493a")


def escape(m, w, s, spring):
    width = 4.7 if spring else 5.15
    for i, sill in enumerate(SILLS):
        z = sill - .39
        w.box(s, z, width, 1.03, .12, RAIL, .55)
        w.box(s, z+1.05, width, .065, .065, RAIL, 1.05)
        for k in range(5):
            x = s + width*(k/4-.5)
            w.box(x, z+.1, .05, .05, .96, RAIL, 1.05)
            if m.detail and k < 4:
                for a,b in ((.14,1.03),(1.03,.14)):
                    m.wire(w.pt(x,z+a,1.05), w.pt(x+width/4,z+b,1.05), .016, RAIL)
        if m.detail:
            for sign in (-1,1):
                x = s + sign*width/2
                w.box(x, z+1.05, .055, 1, .06, RAIL, .55)
                m.beam(w.pt(x,z-.64,.05), w.pt(x,z,.94), .043, RAIL, 4)
        if i:
            rise = sill-SILLS[i-1]
            x = s + (1.31 if spring else -1.31)
            for d in (.27,.91):
                m.beam(w.pt(x,z,d), w.pt(2*s-x,z-rise,d), .068, RAIL, 4)
            if m.detail:
                for k in range(1,14):
                    w.box(x+2*(s-x)*k/14,z-rise*k/14,.22,.68,.046,RAIL,.59)
    if m.detail:
        x = s + (-1.96 if spring else 2.15)
        for dx in (-.22,.22):
            w.box(x+dx,3.28,.048,.06,3.6,RAIL,1.12)
        for k in range(11):
            w.box(x,3.38+k*.32,.47,.045,.04,RAIL,1.12)


def frontage(m, w, n):
    spring = n == 7
    L = w.length
    step = L/n
    # Two outer vertical recesses and a broad central field.
    for x in (.29, step+.12, L-step-.12, L-.29):
        w.box(x,5.61,.57,.2,19.58,RED,.055)
    for z in (1.31,2.53,3.75,4.89):
        w.panel(L/2,z,L,.17,STONE,.026)
    w.panel(L/2,0,L,.72,"a79b88",.028)
    for i,z in enumerate(SILLS):
        h = [3.06,2.89,2.73,2.61,2.44][i]
        for y in (z+h*.49,z+h-.07):
            w.panel(L/2,y,L,.104,"bc9674",.03)
        for j in range(n):
            x = (j+.5)*step
            end = j in (0,n-1)
            b = 1.48 if end else 1.57
            tint = room_window(("46535a","54646b","425159")[(i+2*j)%3],*w.pt(x,z))
            w.panel(x,z-.04,b+.19,h+.12,SHADE,.055)
            w.panel(x,z,b,h,tint,.083)
            w.panel(x,z+h*.48,b,.095,SHADE,.115)
            if m.detail:
                w.panel(x,z,.042,h,SHADE,.112)
                w.box(x,z-.17,b+.32,.25,.15,"51413b",.105)
                for k in range(9):
                    w.panel(x+(k-4)*.18,z-.31,.077,.14,"68362e",.061)
                if (i,j) in ((1,2),(3,1)):
                    w.box(x,z,.83,.43,.43,"afa898",.28)
                    w.panel(x,z+.07,.69,.28,"525253",.507)
            if i < 4:
                w.panel(x,z+h,b+.36,.29,STONE,.119)
            else:
                # Shallow segmental caps and central keystones.
                count = 6 if m.detail else 4
                for k in range(count):
                    a,c = 2*k/count-1,2*(k+1)/count-1
                    def arc(t,dy):
                        return w.pt(x+t*(b/2+.09),z+h+.27*(1-t*t)+dy,.124)
                    m.quad(w.pt(x+a*b/2,z+h-.01,.095),w.pt(x+c*b/2,z+h-.01,.095),
                           arc(c,0),arc(a,0),tint)
                    m.quad(arc(a,0),arc(c,0),arc(c,.24),arc(a,.24),STONE)
                w.box(x,z+h+.15,.24,.17,.45,"ecceaa",.134)
    for j in range(n):
        x = step*(j+.5)
        end = j in (0,n-1)
        door = end or (not spring and j in (2,3))
        b = (1.48 if not end else 1.76) if spring else (1.64 if end else step-.3)
        z = .32 if door else (1.48 if spring else .72)
        w.panel(x,z-.1,b+.2,4.91-z,"292329",.062)
        w.panel(x,z+.13,b,3.61-z,room_window("47434a",*w.pt(x,.5)),.092)
        w.panel(x,3.94,b,.7,glass("483536" if spring else "8e3333"),.09)
        if door:
            w.panel(x,z,.065,3.6-z,"211f24",.116)
            w.box(x,.02,b+.31,.56,.16,"635951",.29)
            w.box(x,.18,b+.22,.34,.14,"958674",.18)
        elif spring:
            w.box(x,1.34,b+.22,.24,.14,STONE,.085)
            w.panel(x,.11,b+.11,.53,SHADE,.074)
        if m.detail:
            w.box(x,4.78,b+.29,.23,.13,IRON,.1)
            if door:
                w.box(x+.1,1.32,.047,.06,.61,IRON,.15)
        if not spring and 1 <= j <= 3:
            u = x+step/2
            w.box(u,0,.33,.27,4.92,IRON,.094)
            if m.detail:
                w.panel(u,1,.095,3.4,"817867",.25)
                w.box(u,4.57,.44,.38,.31,IRON,.12)
    for z,d,h,col in ((4.84,.24,.53,IRON),(5.37,.54,.18,"897e6f"),
                      (5.55,.63,.095,IRON),(25.12,.32,.16,IRON),
                      (25.28,.24,.75,metal("818484")),(26.03,.69,.22,IRON),
                      (26.25,.79,.15,metal("a6a9a4"))):
        extension = d if spring else 0
        w.box((L+extension)/2 if spring else L/2,z,L+extension,d,h,col,d/2)
    for k in range(n+1):
        x = .26+(L-.52)*k/n
        w.box(x,25.25,.34,.51,.8,IRON,.26)
        w.box(x,26.4,.47,.69,.29,IRON,.29)
        if m.detail:
            w.box(x,25.83,.43,.65,.21,"dbd5c5",.33)
            for j in range(5):
                u = x+j*step/5
                if u<L-.11:
                    w.box(u,5.17,.19,.47,.2,IRON,.235)
    escape(m,w,L/2 if spring else L*.63,spring)


def build(m):
    m.prism(PLAN,0,25.75,RED,cap="e1ddd0")
    for w in m.walls(PLAN):
        w.box(w.length/2,25.75,w.length,.2,.95,"aea69a",-.103)
    frontage(m,m.wall(PLAN[5],PLAN[6]),7)
    frontage(m,m.wall(PLAN[6],PLAN[0]),6)
    # Exposed upper wall above the low two-storey Spring infill.
    east = m.wall(PLAN[4],PLAN[5])
    for z in SILLS[1:]:
        for x in (1.9,4.1):
            east.panel(x,z,.96,2.1,room_window("494f51",*east.pt(x,z)))
            east.panel(x,z+1,.97,.09,SHADE,.06)
    m.box(8.52,3.55,25.75,2.5,5.51,3.12,"aaa294")
    m.box(8.52,3.55,28.87,2.62,5.67,.13,"d7d4c9")
    m.wall((7.27,6.3),(7.27,.8)).panel(2,25.76,1.12,2.12,"736e65")
    for x,y in ((8.86,-.53),(8.86,-2.14),(8.86,-3.56),(1,-4.74),(-1.84,-4.91)):
        m.box(x,y,25.75,1.09,1.08,.63,"998f80",top="797974")
        if m.detail:
            m.column(x,y,26.38,.39,.08,metal("4c5353"),8)
    if m.detail:
        for x in (-6.38,-6.16):
            m.box(x,-.15,25.78,.077,14.5,.092,"ada89b")
        for x,y in ((2.2,-2.3),(2.4,-3.7),(-2,2.1)):
            m.column(x,y,25.75,.145,.7,"80766a",8)
