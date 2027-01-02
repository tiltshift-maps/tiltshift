"""Broome Street iron front. Local +X runs toward Greene, +Y into the lot."""
from art import brick, glass, metal, room_window

PLACE = dict(name="457–459 Broome Street", at=[-74.00112663, 40.72215226],
             angle=147.208376, group="building", replace=[[0, 0, 1.6, 1.6]],
             view=[-.3, -11.5, 16.4, 19.47, 47, -156], frame=350)

ivory, shade, highlight = "ead9b9", "b1997c", "fff0cf"
sash, flashing = metal("383434"), metal("44444a")
stairs = metal("b79672")
front = -14.508
center = -.30


def build(m):
    fine = m.detail
    # Western edge fitted to the separate generated roof planes of no. 461.
    west = [(7.081, -13.808), (7.065, -9.283), (7.057, 10.117)]
    back = 9.42
    foot = [(-7.66, front), (7.668, front), *west, (7.065, 14.508),
            (-7.667, 14.508), (-7.666, 12.156)]
    masonry = brick("9e7260")
    m.prism(foot, 0, 4.6, masonry, "8a8277")
    wall = [(-7.66, front+.36), (7.08, front+.36), *west[:2],
            (7.057, back), (-7.665, back)]
    m.prism(wall, 4.6, 23.8, masonry, "827b70")
    m.prism([(-7.661, -13.55), (7.08, -13.55), west[1],
             (7.057, back), (-7.665, back)], 23.8, 27.7, brick("ab8069"), "c4bcb1")

    # The dimensions of face pieces are given to the outer surface.
    def face(x, z, w, h, out, paint, d=.12):
        assert min(w, h, d) > 0
        m.box(center+x, front-out+d/2, z, w, d, h, paint)

    def pane(x, z, w, h, out, paint):
        assert min(w,h) > 0
        a, b, y = center+x-w/2, center+x+w/2, front-out
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), paint)

    bays = [(i-2.5)*2.23 for i in range(6)]
    face(7.65,0,.6,4.6,.055,ivory,.13)
    face(0, 0, 14.7, 4.6, .02, "756655", .46)
    face(0, 4.6, 14.7, 19.2, .035, ivory, .47)
    face(0, 23.8, 14.68, 3.9, -.84, "ac9580", .25)
    for i,x in enumerate(bays):
        door = i in (0,2,3,5)
        face(x, .06, 2.08, 4.41, .09, sash)
        if i == 5:
            pane(x, .13, 1.94, 2.65, .12, "757273")
        else:
            pane(x, .57 if door else .94, 1.84, 2.54 if door else 2.28,
                 .115, room_window("40515a",x,front,.7))
        pane(x, 3.4, 1.85, .96, .116, glass("465057"))
        if fine and door:
            face(x, .13, .09, 3.15, .17, sash)
            for dx in (-.46,.46):
                face(x+dx, .18, .74, .29, .15, "595047")
        pane(x, 24.25, 1.47, 2.58, -.8, room_window("425461",x,-13.7,24.25))
        if fine:
            face(x,25.48,1.51,.09,-.74,sash)
            face(x,26.83,1.76,.17,-.65,ivory,.22)

    for j in range(7):
        x = (j-3)*2.23
        face(x,0,.54,.38,.46,shade,.59)
        m.column(center+x,front-.235,.38,.23,4.04,"bea88c",10 if fine else 6,upper=.17)
        face(x,4.4,.55,.2,.5,ivory,.63)
        if fine:
            for z,r in ((.4,.27),(1.52,.24),(4.19,.23),(4.32,.27)):
                m.column(center+x,front-.235,z,r,.08,highlight,10)
            for dx in (-.14,-.07,0,.07,.14):
                m.wire((center+x+dx,front-.46,.46),(center+x+dx,front-.45,1.53),.019,shade)
        for k in range(4):
            z = 5.8+k*4.35
            if fine:
                m.column(center+x,front-.13,z,.16,3.19,highlight,8,upper=.135)
                face(x,z+3.08,.44,.17,.37,ivory,.4)
                face(x,z,.42,.16,.34,shade,.36)
            else:
                face(x,z,.28,3.2,.26,highlight,.32)
    for sign in (-1,1):
        x = sign*7
        face(x,0,.67,23.78,.235,ivory,.43)
        if fine:
            for n in range(30):
                face(x,.12+.78*n,.68,.687,.31,"e1cdac")
    for k in range(4):
        z = 5.8+k*4.35
        face(0,z-.21,14.74,.21,.41,shade,.5)
        face(0,z-.08,14.78,.09,.48,flashing,.5)
        for i,x in enumerate(bays):
            face(x,z,1.83,3.16,.105,"8b755e")
            pane(x,z+.065,1.52,2.94,.13,room_window(
                ("3a5365","516373","384e5a")[(i+k)%3],x,front,z))
            face(x,z+1.38,1.61,.095,.195,sash,.09)
            if fine:
                face(x,z+.05,.047,2.99,.158,sash,.06)
                for s in (-1,1):
                    face(x+s*.796,z,.087,3.06,.21,sash)
                    # Clipped corners beneath the broad iron lintel
                    a = center+x+s*.91
                    y = front-.25
                    m.tri((a,y,z+2.87),(a,y,z+3.19),(a-s*.27,y,z+3.19),ivory)
                face(x,z+3.16,2.03,.17,.27,highlight,.31)
        if fine and k==0:
            for n in range(52):
                face((n-25.5)*.25,5.2,.12,.37,.26,highlight,.25)

    # Two ranks of modillions, bracket blocks and the projecting pediment.
    for z in (4.6,22.57):
        face(0,z,14.78,.54,.39,ivory,.55)
        face(0,z+.46,14.86,.14,.64,highlight,.78)
        face(0,z+.6,14.87,.08,.68,flashing,.83)
        if fine:
            for j in range(35):
                face((j-17)*.41,z+.13,.17,.32,.57,"d4b991",.25)
    for j in range(7):
        face((j-3)*2.28,22.09,.43,.93,.64,highlight,.66)
    face(0,23.29,14.7,.54,.17,ivory,.68)
    face(0,23.83,14.76,.14,.28,highlight,.82)
    for h,w,out,col in ((0,5.46,.4,ivory),(.27,5.56,.51,flashing)):
        for s in (-1,1):
            a=(center+s*w, front-out, 23.25+h)
            b=(center,front-out,25.43+h)
            c=(center,front+.32,25.43+h)
            d=(center+s*w,front+.32,23.25+h)
            m.quad(a,b,c,d,col)
            m.quad(a,b,(b[0],b[1],b[2]-.26),(a[0],a[1],a[2]-.26),col)
    m.tri((center-5.43,front-.36,23.18),(center+5.43,front-.36,23.18),
          (center,front-.36,25.39),ivory)
    if fine:
        for j in range(21):
            x = (j-10)*.46
            face(x,24.89-abs(x)*.39,.19,.24,.49,highlight,.19)
    face(0,27.26,14.69,.44,-.59,ivory,.46)
    face(0,27.68,14.7,.14,-.49,flashing,.57)

    def rail(x,y,z,u,v,t,r=.035):
        m.wire((x+center,front-y,z),(u+center,front-v,t),r,stairs)

    for k in range(5):
        z = 5.97+4.35*k
        face(0,z-.12,5.75,.14,1.51,stairs,1.56)
        for x in (-2.83,2.83):
            rail(x,.2,z,x,1.48,z-.01,.055)
            rail(x,.2,z-.82,x,1.48,z,.05)
            rail(x,.2,z+1,x,1.48,z+1)
            rail(x,.2,z,x,.2,z+1)
        posts = 22 if fine else 6
        for j in range(posts+1):
            x = 2.83*(2*j/posts-1)
            rail(x,1.48,z,x,1.48,z+1)
        rail(-2.83,1.48,z+1,2.83,1.48,z+1,.046)
        if k==4:
            break
        for y in (.62,1.39):
            for h in (0,.94):
                rail(2.36,y,z+h,-2.36,y,z+4.35+h,.056)
            count = 16 if fine else 4
            for j in range(count+1):
                x,t = 2.36-4.72*j/count,z+4.35*j/count
                rail(x,y,t,x,y,t+.94,.024)
        for j in range(1,16):
            rail(2.36-.295*j,.62,z+.271875*j,2.36-.295*j,1.39,z+.271875*j,.065)
    # Last flight reverses over the pediment and returns to the roof.
    for y in (.68,1.39):
        for h in (0,.95):
            rail(-2.32,y,23.37+h,1.22,y,27.86+h,.05)
        for j in range(10):
            x,z = -2.32+3.54*j/9,23.37+4.49*j/9
            rail(x,y,z,x,y,z+.95,.027)
    for j in range(1,16):
        x,z = -2.32+3.54*j/16,23.37+4.49*j/16
        rail(x,.68,z,x,1.39,z,.068)
    face(1.58,27.75,.89,.11,1.49,stairs,2.64)
    for x in (1.16,2):
        rail(x,1.43,28.81,x,-1.1,28.81)
        for y in (-1.1,.16,1.43):
            rail(x,y,27.86,x,y,28.81)
    for x in (2.57,2.89):
        rail(x,1.45,3.72,x,1.45,6.7)
    for i in range(10):
        rail(2.57,1.45,3.72+i*.3,2.89,1.45,3.72+i*.3)

    # Rear light court above the low shop extension.
    for k in range(5):
        z = 5.62+k*4.45
        for x in bays:
            a,b = x-1,x+.4
            m.quad((b,9.46,z),(a,9.46,z),(a,9.46,z+2.76),(b,9.46,z+2.76),
                   room_window("42555c",x,back,z))
            if fine:
                m.box(x-.3,9.49,z,1.58,.22,.12,shade)
                m.box(x-.3,9.48,z+1.37,1.43,.1,.09,sash)
    m.box(0,11.82,4.6,4,2,.32,"686460",top=glass("4a5961"))
    m.box(5.52,-12.55,27.7,3.04,3.85,4.3,brick("907362"),top="948c80")
    for x in (-7.52,6.92):
        m.box(x,-2.07,27.7,.25,22.95,.66,"baa791")
    m.box(-.3,9.26,27.7,14.37,.28,.46,"9e8b79")
    for x,y,w,d in ((-2.7,-5.2,2.2,3.05),(2.7,2.15,2.2,3.05),(4.9,-7,1.22,1.3),(5.2,-2,1.22,.95)):
        m.box(x,y,27.7,w,d,.37,"75695f")
        m.box(x,y,28.07,w-.17,d-.17,.13,glass("46535c"))
        if fine:
            for dx in (-.23,0,.23):
                m.box(x+dx*w,y,28.2,.055,d,.065,flashing)

    # Braced timber cistern toward Mercer.
    x,y = -5.16,6.95
    for s in (-1,1):
        for t in (-1,1):
            a,b = x+s*1.17,y+t*1.17
            m.box(a,b,27.7,.19,.19,3.32,flashing)
            m.wire((a,b,27.74),(x-s*1.17,b,31),.056,flashing)
            m.wire((a,b,27.74),(a,y-t*1.17,31),.056,flashing)
    m.box(x,y,31,3.48,3.48,.24,flashing)
    n = 16 if fine else 10
    m.column(x,y,31.24,1.71,3.64,"997154",n)
    for z in (31.29,32.28,33.6,34.72):
        m.column(x,y,z,1.76,.095,flashing,n)
    m.column(x,y,34.88,1.71,.78,"7a685b",n,upper=.06)
