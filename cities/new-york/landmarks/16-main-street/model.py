"""The Stable Building. Local east is Main Street, south is Water."""
from art import glass, metal, window

PLACE = dict(name="Stable Building", at=[-73.99100484, 40.70340695],
             angle=-2.707495, group="building", frame=320, view=[2, -1, 5.1, 20.43, 54, -47],
             replace=[[0, 0, 3, 3]],
             buildingCut=[ [(-13.129, 6.84), (-13.06, 6.84),
                            (-13.06, 7.766), (-13.129, 7.766)] ])

X, Y = 13.1295, 7.7658
cream, sand, shadow = "eddbc0", "d7c1a5", "ae957c"
iron, bronze = metal("332e2e"), metal("645249")
zinc, lead = metal("bcbab1"), metal("817d76")


def build(m):
    # The long run of the ridge terminates against the higher brick party wall.
    m.box(0, 0, 0, 2*X, 2*Y, 8.18, sand, top=False, bottom=False)
    for x, sign in ((X, 1), (-X, -1)):
        m.tri((x, -sign*Y, 8.18), (x, sign*Y, 8.18), (x, 0, 11.2), sand)

    def slope(x, y, lift=0):
        return (x, y, 11.2 - 3.02*abs(y)/Y + lift)

    def sheet(a, b, c, d, lift, paint):
        m.quad(slope(a,c,lift), slope(b,c,lift), slope(b,d,lift), slope(a,d,lift), paint)

    for side in (-1, 1):
        a,b = sorted((0, side*Y))
        sheet(-X, X, a, b, 0, zinc)
        if m.detail:
            for i in range(1, 35):
                x = -X + i*2*X/35
                sheet(x-.018, x+.018, a, b, .027, "a29d93")
        m.box(0, side*(Y-.11), 8.15, 2*X, .22, .46, cream)
        m.box(0, side*(Y-.12), 8.61, 2*X, .24, .065, lead)
    m.box(0, 0, 11.14, 2*X, .32, .15, "d2cabe")
    # Staggered roof lights on both pitches, with raised perimeter flashings.
    for y, xs in ((-5.2, (-7,-1,5)), (-.94, (-10,-4,2,8)), (4.65, (-7,-1,5))):
        for x in xs:
            a,b,c,d = x-.88,x+.88,y-.65,y+.65
            ring = [(a,c),(b,c),(b,d),(a,d)]
            for u,v in zip(ring,ring[1:]+ring[:1]):
                m.quad(slope(*u),slope(*v),slope(*v,.18),slope(*u,.18),lead)
            sheet(a,b,c,d,.18,bronze)
            sheet(a+.09,b-.09,c+.08,d-.08,.21,glass("607782"))
            if m.detail:
                sheet(x-.03,x+.03,c,d,.24,zinc)

    main = m.wall((X,-Y),(X,Y))
    south = m.wall((-X,-Y),(X,-Y))

    # One occupancy decision per opening, stable through the detail switch.
    def sash(w, s, z, width, h, cols, rows, occupied=False, door=False):
        paint = (window if occupied else glass)("51616a" if door else "64757c")
        w.panel(s,z,width,h,iron,.04)
        w.panel(s,z+.085,width-.17,h-.17,paint,.067)
        for j in range(1,cols):
            x = s+width*(j/cols-.5)
            w.panel(x,z,.088 if door else .053,h,iron,.102)
        for j in range(1,rows):
            t = z+h*j/rows
            w.panel(s,t-.03,width,.06,iron,.103)
        if m.detail:
            w.box(s,z+h,width+.09,.14,.092,shadow,.089)
            w.box(s,z-.065,width+.06,.18,.065,bronze,.095)
            if door:
                for k in (-1,1):
                    w.box(s+k*.13,z+.82,.036,.09,.55,metal("c3ab87"),.16)

    # Water Street blind upper panels, industrial lights and deep tooth course.
    spacing = (2*X-1.44)/5
    for j in range(5):
        s = .72+(j+.5)*spacing
        width = spacing-1.04
        south.panel(s, .14, width, 6.55, "cbb599", .022)
        sash(south,s,.18,width,4.03,6,5,j==3)
        if m.detail:
            south.box(s,6.58,width,.15,.13,shadow,.12)
    for j in range(6):
        s = .72+j*spacing
        w = 1.04 if 0<j<5 else 1.44
        south.box(s,0,w,.28,7.14,cream,.14)
        if m.detail and 0<j<5:
            south.panel(s,1.5,.19,4.85,shadow,.302)
            south.panel(s,1.54,.12,4.73,sand,.325)
    south.box(X,6.7,2*X,.29,.5,cream,.145)
    south.box(X,7.21,2*X,.07,.77,"997e64",.04)
    for j in range(26):
        south.box(.52+j*(2*X-1.04)/25,7.19,.54,.32,.82,cream,.16)
    south.box(X,7.98,2*X,.34,.62,cream,.17)
    south.box(X,8.6,2*X,.41,.09,"bcaa95",.18)
    # Main Street: deep central reveal, two flanking grids, high casement.
    for k in (-1,1):
        sash(main,Y+k*4.8,.32,3.48,4.04,6,5,k==1)
        main.box(Y+k*2.56,0,1,.14,8.8,cream,.07)
        main.box(Y+k*(Y-.61),0,1.22,.14,7.52,cream,.07)
        if m.detail:
            main.box(Y+k*1.84,2.28,.14,.21,.71,iron,.15)
            main.panel(Y+k*1.84,2.36,.08,.54,"f6deb6",.28)
    sash(main,Y,.09,3.27,3.47,4,1,door=True)
    main.panel(Y,2.49,3.27,.095,iron,.11)
    sash(main,Y,5.68,2.99,1.65,4,5)
    main.box(Y,3.41,6.38,1.46,.16,iron,.79)
    main.box(Y,3.55,6.44,1.52,.07,bronze,.79)
    if m.detail:
        for j in (-2,-1,0,1,2):
            main.box(Y+j*1.45,3.34,.06,1.45,.07,iron,.79)
        main.panel(Y,4.47,3.38,.51,shadow,.04)
        main.panel(Y,4.51,3.29,.43,"e6d1b6",.07)
    main.panel(Y,7.65,1.24,1.2,iron,.07)
    m.tri(main.pt(Y-.62,8.85,.07),main.pt(Y+.62,8.85,.07),main.pt(Y,9.14,.07),iron)
    if m.detail:
        for j in range(12):
            main.panel(Y,7.69+j*.099,1.2,.032,lead,.103)

    # Raking cornice with stepped lower edge and gabled inset fields.
    def rake(a,b,za,zb,h,out,tint):
        p,q = main.pt(Y+a,za,out), main.pt(Y+b,zb,out)
        r,t = main.pt(Y+a,za+h,out), main.pt(Y+b,zb+h,out)
        m.quad(p,q,t,r,tint)
        if out == .38 or h == .75:
            m.quad((X-.18,*p[1:]), (X-.18,*r[1:]),
                   (X-.18,*t[1:]), (X-.18,*q[1:]), tint)
        for u,v in ((p,r),(r,t),(t,q),(q,p)):
            m.quad(u,v,(X-.18,*v[1:]),(X-.18,*u[1:]),tint)
    for k in (-1,1):
        def band(a,b,base,h,out,color):
            l,r=sorted((k*a,k*b))
            rake(l,r,base-.389*abs(l),base-.389*abs(r),h,out,color)
        band(0,Y,9.53,1.96,.14,cream)
        band(0,Y,10.76,.75,.32,"e4cdb0")
        band(0,Y,11.51,.10,.38,"aa9582")
        for j in range(5):
            band(j*1.56,min(Y,j*1.56+.61),10.34,.42,.32,"e4cdb0")
