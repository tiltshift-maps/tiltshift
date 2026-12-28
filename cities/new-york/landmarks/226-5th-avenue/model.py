"""226 Fifth Avenue. Local X runs uptown, Y towards Broadway."""
from art import brick, glass, metal, room_window

PLACE = dict(name="226 Fifth Avenue", at=[-73.98826798, 40.74396187],
             angle=61.04, group="building", replace=[[0, 0, 2, 2]],
             frame=340, view=[-.60, -16, 11.9, 20.77, 50, -56], detail=65)

# Tile 3/0_1, command 128 in frontage coordinates. Preserve party-wall kinks.
main = [(-4.2804,-17.544), (3.0771,-17.544), (3.1382,1.0621),
        (3.1159,9.6216), (-4.2963,9.5914), (-4.291,-1.9062)]
tail = [main[4], main[3], (3.1095,13.1183), (-.472,13.1363),
        (-.4381,19.0126), (-4.2442,19.0492)]
iron = metal("444849")
edge = metal("858682")
sash = metal("342f2c")
stone = "d5c9ba"
roof = "b9b6ae"


def build(m):
    party = brick("927365")
    m.prism(tail, 0, 5.2, party, cap="878280")
    m.prism(main, 0, 18.65, party, cap="99938b")
    attic = [(-4.283,-13.6), (3.090,-13.6), *main[2:]]
    m.prism(attic, 18.65, 21.8, brick("98877c"), cap=roof)
    f = m.wall(*main[:2])
    mid = f.length/2
    f.panel(mid, 7.88, f.length, 10.55, stone, .025)

    # Recessed-looking showroom, narrow separate office entrance at right.
    f.panel(mid, 0, f.length, 7.95, iron)
    for x,w,z,h in [(1.48,2.34,.22,2.96), (4.15,2.72,.10,3.08),
                    (6.32,1.28,.08,3.10)]:
        f.panel(x,z,w,h,room_window("66808a", *f.pt(x,z)),.09)
        if m.detail:
            f.box(x,z,w,.10,.09,edge,.11)
            if x > 3:
                f.panel(x,2.42,w,.08,edge,.15)
                f.box(x+.42,1.0,.045,.12,.56,"d2b27b",.18)
            if w > 2.6:
                f.panel(x,z,.07,h,edge,.15)
    f.box(mid,3.18,6.94,.24,.85,"ccbeae",.13)
    f.box(mid,4.03,7.16,.32,.14,edge,.15)
    for x in (.15,7.20):
        f.box(x,0,.27,.32,7.75,edge,.12)
        if m.detail:
            f.box(x,.36,.105,.12,6.86,iron,.30)
            for z,h in [(0,.38),(4.08,.16),(7.05,.42)]:
                f.box(x,z,.30,.44,h,edge,.19)

    # Wide central second-floor light with narrower sidelights and transoms.
    for x,w in [(1.16,1.64),(mid,3.15),(6.20,1.64)]:
        f.panel(x,4.26,w,2.83,room_window("526975", *f.pt(x,4.26)),.09)
        f.box(x,6.10,w,.15,.12,edge,.13)
        if m.detail:
            f.panel(x,6.29,w,.045,iron,.14)
            f.panel(x,6.21,.055,.86,iron,.14)
    for x in (2.04,5.32):
        f.box(x,4.16,.13,.24,2.96,edge,.16)
        if m.detail:
            f.box(x,4.22,.07,.12,1.81,iron,.29)
    f.box(mid,7.1,7.31,.30,.66,iron,.13)
    f.box(mid,7.76,7.35,.59,.16,edge,.24)
    if m.detail:
        for x in (.41,mid,6.95):
            m.column(*f.pt(x,7.43,.32),.18,.10,edge,10)
            f.box(x,7.25,.24,.16,.41,edge,.35)
        for x in (1.99,5.36):
            for j in range(8):
                def knot(i):
                    return f.pt(x+(i-4)*.348,7.27+.021*(i-4)**2,.33)
                m.beam(knot(j),knot(j+1),.044,edge,5)

    # Shallow segmental heads. Continuous material through each sash and arch.
    for row,(z,h,w) in enumerate([(8.14,2.89,1.78),(11.98,2.38,1.73),
                                  (15.67,1.52,1.66)]):
        for x in (1.61,5.75):
            pane = room_window(("48606e","59717a","3f515d")[row],*f.pt(x,z))
            for width,base,top,out,tint in [
                    (w+.18,z-.08,z+h,.062,"88796b"),
                    (w,z,z+h-.07,.092,sash),
                    (w-.17,z+.08,z+h-.15,.126,pane)]:
                f.panel(x,base,width,top-base,tint,out)
                n = 6 if m.detail else 2
                for j in range(n):
                    a,b = 2*j/n-1,2*(j+1)/n-1
                    def pt(t,up):
                        return f.pt(x+width*t/2,top+up*(.04+.117*(1-t*t)),out)
                    m.quad(pt(a,0),pt(b,0),pt(b,1),pt(a,1),tint)
            f.box(x,z+h*.58,w,.075,.103,sash,.155)
            f.box(x,z-.11,w+.29,.29,.11,"b6a794",.12)
            if m.detail:
                f.panel(x-.37,z+.12,.048,h*.54,"97a4a0",.16)

    # Deep wood crown with a single surviving heavy end console.
    for z,d,h,t in [(17.53,.28,.14,edge),(17.67,.39,.61,iron),
                    (18.28,.75,.14,sash),(18.42,.95,.23,iron),
                    (18.65,1.0,.09,edge)]:
        f.box(mid,z,7.35,d,h,t,d/2-.025)
    f.box(7.06,17.18,.39,.72,1.31,iron,.33)
    if m.detail:
        for j in range(19):
            x = .23+.36*j
            f.box(x,17.96,.105,.34,.31,edge,.45)
            f.box(x,18.19,.16,.51,.09,iron,.52)
        f.box(7.06,17.36,.24,.31,.41,edge,.57)

    for wall,rows,count in [(m.wall(*attic[:2]),[19.18],3),
                            (m.wall(main[3],main[4]),[5.95,9.35,12.75,16.15,19.4],3)]:
        for z in rows:
            for i in range(count):
                x = wall.length*(i+.5)/count
                wall.panel(x,z,1.48,1.86,sash)
                wall.panel(x,z+.09,1.30,1.68,room_window("4e6470",*wall.pt(x,z)),.08)
                if m.detail:
                    wall.box(x,z-.08,1.64,.2,.09,"b3a597",.08)
                    wall.panel(x,z+.96,1.35,.075,iron,.12)

    for ring,z in [(attic,21.8),(tail,5.2)]:
        for w in m.walls(ring):
            w.box(w.length/2,z,.99*w.length,.16,.28,"cbc3b6",-.095)
    for x,y,w,d,h in [(-2.78,-11.45,1.65,2.36,1.15),
                      (1.25,-9.4,1.37,1.59,.62),(.86,4.78,2.63,3.57,1.52)]:
        m.box(x,y,21.8,w,d,h,metal("807c74"))
        m.box(x,y,21.8+h,w+.12,d+.12,.1,metal("c3c2b8"))
        if m.detail and h<1.5:
            m.column(x,y,21.91+h,.51,.08,iron,12)
            m.column(x,y,21.99+h,.19,.05,edge,8)
    if m.detail:
        m.box(-2.6,12.8,5.21,1.44,3.3,.23,iron)
        for j in range(4):
            m.box(-2.6,11.6+j*.8,5.44,1.3,.71,.06,glass("728893"))
