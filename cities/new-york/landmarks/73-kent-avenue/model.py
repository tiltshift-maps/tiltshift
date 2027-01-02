"""Factory at the corner of Kent Avenue and North Ninth. X follows Ninth inland."""
from art import brick, metal, room_window

X, Y = 14.841, 15.197
PLACE = dict(name="73 Kent Avenue", at=[-73.96012475, 40.72146355],
             angle=-39.253, group="building", view=[-2, -2, 4.4, 19.99, 56, 95],
             detail=52, replace=[[0, 0, 4, 4]],
             buildingCut=[[.32, 14.86, 29.03, .67]])

block = brick("88624b")
iron = metal("45423c")
zinc = metal("a09e90")
trim = metal("343330")
roof = "dbd9cf"


def opening(m, wall, s, z, w, h, finish, inset=.16):
    # The returns meet the edges of a gap left in the blockwork.
    corners = [(s-w/2,z), (s+w/2,z), (s+w/2,z+h), (s-w/2,z+h)]
    for a,b in zip(corners, corners[1:]+corners[:1]):
        m.quad(wall.pt(*a), wall.pt(*b), wall.pt(*b,-inset), wall.pt(*a,-inset), "57483e")
    wall.panel(s,z,w,h,finish,-inset)


def frontage(m, wall, windows, doors):
    holes = [(s,z,w,h) for s,z,w,h,_ in windows] + [(s,0,w,h) for s,w,h in doors]
    # Course changes and openings partition the face without overpaint.
    for low,high,tint in [(0,.28,"504947"),(.28,3.1,brick("716c67")),
                          (3.1,5.2,brick("918578")),(5.2,9.17,block)]:
        levels = sorted({low,high} | {k for _,z,_,h in holes for k in (z,z+h) if low<k<high})
        for a,b in zip(levels,levels[1:]):
            start = 0
            for s,z,w,h in sorted(holes):
                if z < (a+b)/2 < z+h:
                    wall.panel((start+s-w/2)/2,a,s-w/2-start,b-a,tint,0)
                    start = s+w/2
            wall.panel((start+wall.length)/2,a,wall.length-start,b-a,tint,0)

    for s,z,w,h,fan in windows:
        pane = room_window("688081", *wall.pt(s,z))
        opening(m,wall,s,z,w,h,pane,.10)
        wall.box(s,z-.075,w+.14,.24,.075,iron)
        wall.box(s,z+h,w+.14,.17,.09,trim)
        if m.detail:
            n = round(w/.28)
            for i in range(1,n):
                wall.panel(s+w*(i/n-.5),z,.032,h,"a4aca0",-.068)
            for i in range(1,5):
                wall.panel(s,z+i*h/5,w,.032,"a4aca0",-.044)
        if fan:
            # Projecting exhaust cases with split louvre banks.
            q = s+.17
            wall.box(q,z+.08,.88,.66,h-.14,trim,.23)
            wall.panel(q,z+.16,.73,h-.31,zinc,.575)
            if m.detail:
                for i in range(6):
                    wall.box(q,z+.2+i*.125,.76,.09,.05,iron,.61)
                for side in (-.39,.39):
                    m.wire(wall.pt(q+side,z-.27),wall.pt(q+side,z+.11,.53),.032,iron)

    for s,w,h in doors:
        large = w>2
        opening(m,wall,s,0,w,h,metal("555250") if large else trim,.22)
        if large:
            wall.box(s,h,w+.24,.36,.24,iron,.035)
            for sign in (-1,1):
                wall.box(s+sign*(w/2-.065),0,.13,.20,h,trim,-.095)
            if m.detail:
                for i in range(1,24):
                    wall.panel(s,h*i/24,w-.26,.037,"373738",-.185)
                wall.box(s,.04,w-.26,.13,.10,iron,-.16)
        elif m.detail:
            wall.panel(s,.07,w-.14,h-.15,iron,-.19)
            wall.box(s+w*.31,.91,.09,.13,.23,zinc,-.14)
            wall.box(s,h,w+.16,.24,.09,trim)
    if m.detail:
        for s in (1.05,wall.length-1.05):
            wall.box(s,8.43,.34,.31,.16,iron,.1)
            wall.panel(s,8.44,.25,.085,"ded8c0",.28)


def build(m):
    ninth = m.wall((-X,-Y),(X,-Y))
    kent = m.wall((-X,Y),(-X,-Y))
    frontage(m,ninth,[(s,6.50,1.26,1.13,i>0) for i,s in enumerate(
        [5.45,10.44,15.47,20.47,25.55])] + [(8.9,3.43,2.46,1.19,False)],
        [(2.14,1.15,2.46),(16.0,3.97,4.48),(21.21,3.96,4.48),(28.39,1.06,2.42)])
    frontage(m,kent,[(s,6.34,1.44,1.13,i<4) for i,s in enumerate(
        [3.14,9.2,15.2,21.2,27.21])] + [(s,3.43,1.97,1.19,False)
        for s in (3.14,9.2,15.2,21.2,27.21)],[])
    m.wall((X,-Y),(X,Y)).panel(Y,0,2*Y,9.17,block,0)
    m.wall((X,Y),(-X,Y)).panel(X,0,2*X,9.17,block,0)
    # White membrane below the parapet. The stair meets both perimeter faces.
    bx, by = X-2.51, -Y+6.09
    m.cap([(-X,-Y),(bx,-Y),(bx,by),(X,by),(X,Y),(-X,Y)],8.75,roof)
    for xx,yy,w,d in [(0,Y-.12,2*X,.24),(-X+.12,-.12,.24,2*Y-.24),
                      (X-.12,(Y+by-.24)/2,.24,Y-by-.24),(.12-1.255,-Y+.12,2*X-2.75,.24)]:
        m.box(xx,yy,8.75,w,d,.42,block,top=False,bottom=False)
        m.box(xx,yy,9.17,w,d,.13,zinc,bottom=False)
    for a,b,z in [((bx,-Y),(X,-Y),9.17),((X,-Y),(X,by),9.17),
                  ((X,by),(bx,by),8.75),((bx,by),(bx,-Y),8.75)]:
        side = m.wall(a,b)
        side.panel(side.length/2,z,side.length,12.36-z,brick("825c49"),0)
    m.box(X-1.255,-Y+3.045,12.36,2.51,6.09,.14,iron,top=roof,bottom=False)
    stair = m.wall((bx,by),(bx,-Y))
    stair.panel(1.24,8.75,1.15,2.25,iron,.04)
    stair.box(1.24,11,1.38,.43,.11,zinc,.15)
    # Slim safety rails continue around the exposed edges to the stair.
    for a,b,count in [((-X+.13,-Y+.13),(bx,-Y+.13),10),
                      ((-X+.13,Y-.15),(-X+.13,-Y+.13),11),
                      ((X-.14,by),(X-.14,Y-.15),9)]:
        rail = m.wall(a,b)
        for i in range(count if a[0]<0 and a[1]>0 else count+1):
            s = rail.length*i/count
            m.wire(rail.pt(s,9.28),rail.pt(s,10.39),.038,iron)
            if m.detail and i%3==1:
                m.wire(rail.pt(s,10.07),rail.pt(s,8.75,-.77),.024,iron)
        for z in (9.78,10.38):
            m.wire(rail.pt(0,z),rail.pt(rail.length,z),.033,iron)
    if m.detail:
        for i in range(1,20):
            x = -X+1.48*i
            m.wire((x,by if x>=bx else -Y+.24,8.76),(x,Y-.24,8.76),.016,"bbb9af")
        for y in (-8,0,8):
            m.box(-10,y,8.75,.58,.58,.07,"bcbab1",bottom=False)
            m.column(-10,y,8.82,.12,.21,iron,8)
            m.column(-10,y,9.03,.18,.055,zinc,8)
