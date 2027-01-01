"""Fitzroy row, 442. Local +Y faces 23rd Street."""
from art import ashlar, brick, glass, leaf, metal, room_window, warm

PLACE = dict(name="442 West 23rd Street · Fitzroy Townhouses",
             at=[-74.00307996, 40.74699438], group="building", angle=-29.06393,
             replace=[[0, 0, 2, 2]], buildingCut=[[-3.58, -.37, .606, 15.93]],
             view=[0, 3.5, 12, 20.20, 41, -164])

F = 8.338
W = 7.772
iron = metal("302c30")
trim = "ead8bf"
shadow = "977b67"
sash = "352d2b"


def build(m):
    b = m.box
    b(0, -.06, 0, W, 2*F-.12, 19.5, brick("965d49"), top="786f67")
    b(0, F-.06, 0, W, .12, 19.5, ashlar("d5beaa"))
    b(0, 5.854, 19.5, W, 4.968, .30, "bcaa98", top="a49383")
    b(0, .26, 19.5, W, 6.22, 3.4, "827871", top="b9b6ab")

    def panel(x, y, z, w, h, paint):
        l, r = x-w/2, x+w/2
        if y > 0:
            l, r = r, l
        m.quad((l,y,z), (r,y,z), (r,y,z+h), (l,y,z+h), paint)

    def rail(x, y, z, w, h, count):
        for dz in (.05, h):
            b(x,y,z+dz,w,.064,.055,iron)
        n = count if m.detail else max(3, count//2)
        for i in range(n+1):
            u = x+w*(i/n-.5)
            b(u,y,z,.038,.046,h,iron)
            if m.detail and i<n:
                u += w/(2*n)
                b(u,y,z+h*.49,.077,.056,.09,iron)
                b(u,y,z+h*.84,w/n,.045,.046,iron)

    def opening(x, z, h, floor):
        w = 1.22 if floor<2 else 1.16
        shade = room_window(["536374","485766","667583"][floor%3],x,F,z)
        panel(x,F+.035,z,w+.16,h,sash)
        panel(x,F+.065,z+.065,w,h-.1,shade)
        for side in (-1,1):
            b(x+side*(w/2+.125),F+.065,z,.105,.145,h,trim)
        b(x,F+.12,z-.115,w+.51,.31,.12,trim)
        if m.detail:
            panel(x,F+.093,z,.045,h,sash)
            panel(x,F+.095,z+h*.47,w,.069,sash)
            if floor==1:
                panel(x,F+.095,z+h*.79,w,.068,sash)
            b(x,F+.09,z-.19,w+.33,.2,.075,shadow)
        # Faceted segmental hood with a recessed dark fan above the sash.
        n = 6 if m.detail else 2
        def arc(i, span, y, rise):
            t = 1-2*i/n
            return x+t*span/2,F+y,z+h+rise+.14*(1-t*t)
        for i in range(n):
            def strip(width,y,base,depth,paint):
                m.quad(arc(i,width,y,base),arc(i+1,width,y,base),
                       arc(i+1,width,y,base+depth),arc(i,width,y,base+depth),paint)
            strip(w+.16,.045,-.16,.22,sash)
            strip(w+.51,.22,.045,.17,trim)
            m.quad(arc(i,w+.51,.22,.215),arc(i+1,w+.51,.22,.215),
                   arc(i+1,w+.51,0,.215),arc(i,w+.51,0,.215),trim)
            if m.detail:
                strip(w+.38,.16,-.01,.065,shadow)
        if floor==1:
            rail(x,F+.285,z,1.35,.83,10)
        if floor==0 and m.detail:
            rail(x,F+.18,z,1.23,h-.14,8)

    b(0,F+.055,2.48,W,.16,.61,"c5ac97")
    for j,(z,h) in enumerate(((.38,1.66),(3.15,3.03),(7.95,2.69),
                              (12.19,2.39),(16.04,1.94))):
        for x in (-2.53,0,2.53):
            if j or x<2:
                opening(x,z,h,j)
    # Low paired entrance and brass kick plates
    b(2.53,F+.115,0,1.95,.25,3.045,trim)
    b(2.53,F+.247,.04,1.59,.08,2.82,"392821")
    for x in (2.15,2.91):
        panel(x,F+.31,.29,.574,1.97,glass("4c5352"))
        panel(x,F+.312,.05,.67,.15,"be9259")
    b(2.53,F+.312,2.39,1.51,.09,.085,iron)
    for x in (1.4,3.66):
        b(x,F+.19,2.64,.18,.23,.28,warm("ffdfac"))
        b(x,F+.19,2.91,.24,.27,.085,iron)
    rail(-1.03,11.25,.095,5.45,1,30)
    b(-1.03,11.25,0,5.55,.17,.12,shadow)
    b(-1.03,9.98,.04,4.78,1.12,.34,brick("89533a"))
    for i in range(7):
        b(-3+i*.66,9.98,.38,.675,.96,.55+.12*(i%3),leaf("52683a"))
    b(1.23,10.74,0,.085,.085,2.07,iron)
    m.column(1.23,10.74,2.07,.15,.4,warm("fff1cc"),8,upper=.21)
    m.column(1.23,10.74,2.47,.26,.18,iron,8,upper=.045)

    for z,d,h,c in [(18.61,.19,.12,"54413a"),(18.73,.26,.55,"413433"),
                    (19.28,.49,.14,"2f2728"),(19.42,.62,.16,"534542"),
                    (19.58,.64,.22,"352f31")]:
        b(0,F+d/2,z,W,d,h,c)
    for i in range(4):
        x = (i-1.5)*2.46
        b(x,F+.24,18.43,.23,.49,.88,iron)
        b(x,F+.28,18.64,.28,.56,.18,"58453e")
        if m.detail:
            for j in range(1,8) if i<3 else ():
                b(x+j*.3075,F+.34,19.09,.111,.21,.19,"281f20")

    # Garden duplex steel glazing, individual upper sashes and terrace doors
    def grid(x,y,z,w,h,n,rows):
        panel(x,y,z,w,h,room_window("536575",x,y,z))
        out = y+(.04 if y>0 else -.04)
        for i in range(n+1):
            panel(x+w*(i/n-.5),out,z,.075,h,iron)
        for i in range(rows+1):
            panel(x,out,z+h*i/rows,w,.085,iron)

    grid(0,-F-.04,.17,5.38,6.12,7,5)
    for x in (-2.43,0,2.43):
        for z in (7.55,11.62,15.57):
            grid(x,-F-.04,z,1.31,2.39,2 if m.detail else 1,2)
            b(x,-F-.08,z-.1,1.55,.22,.11,"baa997")
        grid(x,3.405,19.84,1.87,2.43,2,1)
        grid(x,-2.89,19.58,1.72,2.46,2,1)
    rail(0,7.97,19.8,7.59,.9,28)
    rail(0,-8.12,19.5,7.59,.9,28)
    for s in (-1,1):
        b(3.78*s,5.82,19.8,.18,4.87,.49,"b4a592")
        b(3.78*s,-5.59,19.5,.18,5.44,.5,"998276")
    b(-.46,.68,22.9,1.57,1.49,.105,iron)
    b(-.46,.68,23.005,1.38,1.3,.055,glass("576470"))
    for x in (-2.94,-2.15):
        b(x,-1.83,22.9,.64,.87,.39,"dfd9cd")
        m.column(x,-1.83,23.29,.23,.045,iron,8)
