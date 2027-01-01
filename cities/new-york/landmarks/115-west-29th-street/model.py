"""West 29th Street loft. Local X runs toward Sixth Avenue."""
from art import ashlar, brick, glass, metal, room_window

W, D = 27.659, 19.469
X, Y = W/2, D/2
PLACE = dict(name="115 West 29th Street", at=[-73.99086887, 40.74719737],
             angle=-28.98183, group="building", detail=65,
             view=[0, -3, 28, 19.22, 36, 52], replace=[[0, 0, 2, 2]],
             buildingCut=[[(-13.829,-9.734),(-13.24,-9.734),
                           (-13.24,5.26),(-13.828,5.26)]])

ivory = ashlar("e7d4b9")
cream = "f7e6cd"
buff = brick("ddc7aa")
soot = metal("413d39")
trim = metal("675b50")
sill = "c4aa8b"
edge = "a28871"
slate = "57555a"


def build(m):
    m.box(0, 0, 0, W, D, 45.75, brick("9d7464"), top=slate)
    f = m.wall((-X,-Y),(X,-Y))
    back = m.wall((X,Y),(-X,Y))
    east = m.wall((X,-Y),(X,Y))
    west = m.wall((-X,Y),(-X,-Y))
    f.panel(X,0,W,45.75,buff,.025)
    # A narrower stair bay beside four broad tripartite loft bays.
    axes = [.54, 5.13, 10.62, 16.11, 21.60, W-.54]
    for j,s in enumerate(axes):
        outer = j in (0,5)
        width = 1.07 if outer else .94
        f.box(s,0,width,.44,8.97,ivory,.2)
        f.box(s,9,width,.32,36.5,buff,.15)
        for z,h,out,c in [(0,.58,.28,edge),(8.58,.22,.32,sill),
                          (8.8,.18,.36,cream),(37.6,.19,.24,ivory),
                          (44.15,.3,.26,ivory),(44.45,.17,.32,cream)]:
            f.box(s,z,width+(.16 if not outer else 0),.26,h,c,out)
        if m.detail:
            for dx in (-.34,.34):
                f.panel(s+dx,9.7,.085,34.4,ivory,.34)
            for z in (37.2,43.6):
                f.box(s,z,.37,.19,.51,ivory,.36)
                f.panel(s,z+.1,.19,.29,sill,.47)
            for z in (.63,4.81,8.4):
                f.panel(s,z,width,.055,sill,.445)

    for j,(left,right) in enumerate(zip(axes,axes[1:])):
        s = (left+right)/2
        w = right-left-1.03
        count = 2 if j == 0 else 3
        # Freight shutter at the west, display glazing and framed lobby at 115.
        f.panel(s,.06,w+.14,8.77,soot,.06)
        f.box(s,4.61,w,.28,.37,sill,.16)
        f.box(s,4.92,w,.34,.14,cream,.17)
        for k in range(count):
            t = s+w*((k+.5)/count-.5)
            f.panel(t,5.19,w/count-.13,3.15,room_window("41525a",*f.pt(t,5.19)),.1)
            if j:
                f.panel(t,.35,w/count-.14,3.2,glass("344752"),.1)
                f.panel(t,3.69,w/count-.14,.71,glass("58717b"),.1)
        if j == 0:
            f.panel(s,.13,w-.35,4.26,trim,.1)
            if m.detail:
                for n in range(15):
                    f.panel(s,.3+.27*n,w-.37,.052,soot,.14)
        if j == 4:
            f.box(s,3.25,3.6,.98,.24,trim,.48)
            f.box(s,3.49,3.75,1.09,.09,soot,.49)
            f.panel(s,.05,2.68,3.2,trim,.15)
            for dx in (-.58,.58):
                f.panel(s+dx,.19,1.06,2.84,glass("846f58"),.19)
                f.panel(s+dx*.33,.98,.06,.78,cream,.23)
        if m.detail:
            f.panel(s,7.49,w,.1,soot,.17)
            f.panel(s,2.96,w,.11,soot,.13)
            for k in range(1,count):
                f.box(s+w*(k/count-.5),5.09,.12,.18,3.49,trim,.16)

        for row in range(10):
            z = 10.09 + row*3.51
            h = 2.53 if row < 9 else 2.38
            f.panel(s,z-.11,w+.07,h+.26,soot,.06)
            if m.detail:
                f.box(s,z-.28,w+.13,.37,.17,ivory,.17)
            else:
                f.panel(s,z-.28,w+.13,.17,ivory,.2)
            for k in range(count):
                t = s+w*((k+.5)/count-.5)
                pane = room_window(("526777","465866","5e7178")[(row+j+k)%3],*f.pt(t,z))
                f.panel(t,z,w/count-.135,h,pane,.102)
                if m.detail:
                    f.panel(t,z+1.27,w/count-.12,.085,soot,.15)
                    if (row*13+j*7+k*19)%17 == 2:
                        f.box(t,z,.79,.54,.46,"b5aea0",.35)
                        f.panel(t,z+.08,.66,.29,trim,.64)
            if m.detail:
                for k in range(1,count):
                    f.box(s+w*(k/count-.5),z-.09,.12,.17,h+.19,trim,.14)
                f.box(s,z+h+.12,w+.06,.23,.13,sill,.12)
                f.panel(s,z-.56,w,.074,edge,.08)
                f.panel(s,z-.47,w,.085,cream,.09)
                if row in (8,9):
                    for dx in (-.38*w,.38*w):
                        f.box(s+dx,z-.7,.26,.15,.39,ivory,.21)

    # Shadowed shop cornice and dentilled upper crown.
    for z,h,d,c in [(8.96,.24,.63,trim),(9.2,.29,.73,soot),(9.49,.14,.89,trim),
                    (44.67,.23,.47,ivory),(44.9,.26,.56,sill),(45.16,.16,.72,cream),
                    (45.32,.43,.75,ivory),(45.75,.39,.8,ivory),
                    (46.14,.22,1.04,cream),(46.36,.14,1.09,trim)]:
        f.box(X,z,W,d,h,c,d/2-.015)
    if m.detail:
        for i in range(54):
            f.box(X+(i-26.5)*.505,44.91,.23,.23,.24,cream,.61)

    def light(wall,s,z,w,h):
        wall.panel(s,z,w,h,room_window("475867",*wall.pt(s,z)),.068)
        if m.detail:
            wall.panel(s,z+h*.51,w,.09,soot,.102)
            wall.box(s,z-.15,w+.17,.2,.14,sill,.085)

    for row in range(11):
        z = 10.09+(row-1)*3.51
        for j in range(4):
            for k in range(3):
                light(back,4.97+j*5.51+k*1.54,z,1.23,2.33)
        for s in (10.14,13.18):
            light(east,s,z+.15,1.12,2.05)
        if row>=5:
            for s in (2.56,5.74,9.2):
                light(west,s,z+.1,1.24,2.19)
    for wall in (east,west):
        wall.panel(1.01 if wall is east else D-1.01,0,2.02,45.74,brick("be9880"))
        wall.box(Y,45.75,D,.25,.75,ivory,-.125)
    back.box(X,45.75,W-.5,.25,.75,ivory,-.125)

    # The old roof survey is displaced east and south relative to BUILDING.
    # Register by the four outside edges and preserve absolute top elevations.
    for x,y,w,d,top in [(-12.23,-6.91,3.19,5.65,50.1),(12.04,-2.77,3.58,5.82,51.5),
                        (12.3,7.2,3.05,5.06,50),(-5.35,.16,5.97,10.91,50.2)]:
        m.box(x,y,45.75,w,d,top-45.9,brick("896658"))
        m.box(x,y,top-.15,w+.08,d+.08,.15,"d7cbbb",top="746f6b" if x!=-5.35 else "d2c6b2")
        if m.detail and x!=-5.35:
            m.box(x,y,top,w-.38,d-.39,.085,slate)
            m.box(x,y-.49,top+.085,1.44,1.53,.31,trim,top="969188")
    for y,r,h in [(-1.94,2.14,3.86),(2.4,1.58,3.26)]:
        x=-5.35
        for i in (-1,1):
            for j in (-1,1):
                m.box(x+i*r*.55,y+j*r*.55,50.2,.21,.21,.94,soot)
        m.column(x,y,51.14,r,h,"966944",16)
        m.column(x,y,51.14+h,r+.14,.85,"bb8d67",16,.06)
        for dz in ([0,.19,.49,.76,.97] if m.detail else [0,.97]):
            m.column(x,y,51.14+dz*h,r+.045,.085,soot,16,cap=False)
    for i in range(2):
        m.box(12.23,1.04+i*1.7,45.75,1.42,1.22,1.09,"b7afa2")
        m.column(12.23,1.04+i*1.7,46.84,.46,.09,soot,10)
    m.box(.2,.42,45.75,4.4,.53,.49,trim)
