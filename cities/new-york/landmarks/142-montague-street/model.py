"""Montague Street faces local north. Distances on the shop run east to west."""
from art import brick, glass, metal, room_window

PLACE = dict(name="142 Montague Street", group="building",
             at=[-73.99366907, 40.69439529], angle=-19.945,
             replace=[[0, 0, 2, 2]], view=[0, 8.6, 9.7, 20.45, 54, -151])

W, F, BACK = 7.97, 12.30, -5.40
sand, shade, edge = "c18d76", "885744", "dea88a"
ivory, putty = "e2ceaa", "b19a7e"
iron, slate = metal("393538"), metal("575159")


def build(m):
    common = brick("976556")
    m.box(0, 0, 0, W, 2*F, 7.1, common, top="998578", bottom=False)
    m.box(0, 3.45, 7.1, W, 17.7, 11, common, top="dedbd2", bottom=False)
    front = m.wall((W/2, F), (-W/2, F))
    rear = m.wall((-W/2, BACK), (W/2, BACK))
    mid = W/2

    def trim(s, z, w, h, reach, color):
        assert min(w, h, reach) > 0
        front.box(s, z, w, reach+.04, h, color, (reach-.04)/2)

    def course(z, h, reach, color):
        trim(mid, z, W-.04, h, reach, color)

    front.panel(mid, 0, W, 7.12, putty, .025)
    front.panel(mid, 7.12, W, 10.98, sand, .025)
    # Twin entrances in the eastern shop bay. The other two have raised stallboards.
    for s in (.82, 1.96):
        trim(s, .02, 1.14, 3.22, .09, iron)
        front.panel(s, .18, .97, 2.35, glass("34414a"), .115)
        if m.detail:
            front.panel(s, 2.67, .96, .47, glass("48515a"), .12)
            trim(s+.37, .92, .045, .46, .19, metal("cfb78c"))
    for s in (mid-2.53, mid, mid+2.53):
        for z,h in ((.49, 2.12), (4.11, 2.37)):
            if z < 1 and s < 2:
                continue
            trim(s, z-.06, 2.2, h+.12, .085, ivory)
            front.panel(s, z, 2.09, h, room_window("526774", *front.pt(s,z)), .11)
            trim(s, z-.12, 2.25, .105, .205, ivory)
            if z > 4:
                trim(s, 6, 2.17, .082, .15, ivory)
                if m.detail:
                    trim(s, 6.09, .048, .39, .14, ivory)
        trim(s, 3.35, 2.16, .51, .125, ivory)
        if m.detail:
            front.panel(s, 3.415, 2.02, .38, "ccb795", .15)
    for s in (.125, 2.72, 5.25, 7.845):
        w = .36 if 1 < s < 7 else .24
        trim(s, 0, w, 6.66, .18, ivory)
        for z in (0, 3.94):
            trim(s, z, w+.01, .25, .24, putty)
            top = 3.25 if z == 0 else 6.58
            trim(s, top-.24, w+.01, .23, .25, ivory)
            if m.detail:
                for i in (-1, 0, 1):
                    front.panel(s+i*.07, z+.32, .029, top-z-.62, putty, .207)
                trim(s, top-.08, w+.01, .08, .31, edge)
    for args in ((3.24,.09,.23,putty),(3.87,.09,.22,ivory),
                 (6.59,.23,.19,ivory),(6.82,.11,.29,putty),(6.93,.17,.4,ivory)):
        course(*args)

    # Segmental sash heads with progressively shallower hoods upstairs.
    for row,(z,h) in enumerate(((7.4,2.66),(11.32,2.27),(14.82,1.86))):
        for i in range(3):
            s = mid+(i-1)*2.36
            pane = room_window("526372", *front.pt(s,z))
            trim(s,z-.09,1.74,h+.19,.09,shade)
            front.panel(s,z,1.29,h-.12,pane,.12)
            for sign in (-1,1):
                t = s+sign*.765
                trim(t,z,.17,h,.16,sand)
                if m.detail:
                    trim(t,z+.08,.065,h-.26,.19,edge)
                    trim(t,z+h-.19,.24,.19,.24,shade)
                    trim(t,z+h-.14,.126,.10,.275,edge)
            for j in range(6):
                def point(k, lift, d):
                    u = (k-3)/3
                    return front.pt(s+.645*u,z+h-.12+.12*(1-u*u)+lift,d)
                m.quad(point(j,0,.12),point(j+1,0,.12),
                       point(j+1,.13,.12),point(j,.13,.12),pane)
                if m.detail:
                    m.quad(point(j,.13,.15),point(j+1,.13,.15),
                           point(j+1,.22,.15),point(j,.22,.15),edge)
            trim(s,z+h*.48,1.32,.075,.157,iron)
            if m.detail or row==0:
                trim(s,z,.046,h,.145,iron)
            trim(s,z-.17,1.87,.16,.28,shade)
            trim(s,z+h+.08,1.87,.21,.27,shade)
            trim(s,z+h+.29,1.99,.12,.39,edge)
            if m.detail:
                trim(s,z-.073,1.92,.065,.34,edge)
                trim(s,z+h+.17,.26,.19,.32,sand)
                for dx in (-.69,.69):
                    trim(s+dx,z-.34,.19,.17,.19,shade)
                if row==0 and i<2:
                    trim(s,z+.04,.68,.37,.4,"bcb5a6")
                    for k in range(4):
                        front.panel(s,z+.095+k*.07,.58,.037,iron,.425)

            t = mid+(i-1)*2.32
            rear.panel(t,z+.06,1.32,h-.25,iron)
            rear.panel(t,z+.14,1.12,h-.43,room_window("53636a",*rear.pt(t,z)),.07)
            if m.detail:
                rear.box(t,z,1.5,.19,.1,"b69d87")
                rear.panel(t,z+h*.5,1.16,.07,iron,.11)

    # Deep dark cornice with paired consoles and recessed panels.
    course(17.27,.19,.23,slate)
    course(17.46,.62,.29,iron)
    course(18.08,.24,.53,slate)
    course(18.32,.16,.66,iron)
    course(18.48,.095,.7,"958a80")
    for i in range(4):
        t = .445+2.36*i
        for dx in (-.13,.13):
            trim(t+dx,17.16,.18,.92,.43,slate)
            trim(t+dx,17.74,.205,.34,.58,iron)
        if i<3 and m.detail:
            trim(t+1.18,17.56,1.58,.4,.32,slate)
            for j in range(7):
                trim(t+.46+j*.24,17.95,.105,.14,.47,"776969")

    for x in (-3.895,3.895):
        m.box(x,3.45,18.1,.18,17.7,.37,"bca796",top="dfd2c3")
        m.box(x,-8.85,7.1,.18,6.9,.86,common,top="ccb69d")
    m.box(0,-12.2,7.1,7.79,.2,.86,common,top="ccb69d")
    # Rear terrace, service stack, roof access and grouped vents.
    m.box(0,-8.77,7.1,6.95,6.18,.08,"b09679")
    if m.detail:
        for i in range(13):
            m.box(0,-11.6+.46*i,7.18,6.9,.032,.023,"846f60")
    m.box(2.53,-3.36,18.1,1.68,2.14,1.16,"927f71",top="d3c9bb")
    m.box(2.53,-3.36,19.26,1.84,2.3,.12,"eee8d9")
    m.box(-1.96,2.8,18.1,2.16,1.82,.16,"857d77")
    for x in (-2.46,-1.46):
        m.box(x,2.8,18.26,.84,1.43,.69,metal("aaa8a0"))
        if m.detail:
            m.column(x,2.8,18.95,.34,.06,iron,12)
            m.column(x,2.8,19.01,.12,.04,slate,8)
    for x,y in ((-3.45,4.21),(3.44,-.8),(-2,-3.8)):
        m.column(x,y,18.1,.21,.72,slate,8)
        m.column(x,y,18.82,.29,.12,"b7aea1",8)
