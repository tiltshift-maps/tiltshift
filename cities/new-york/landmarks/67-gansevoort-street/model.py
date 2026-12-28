"""Maison du KREWE, south face on Gansevoort."""
from art import brick, glass, metal, room_window

PLACE = dict(name="Maison du KREWE – 67 Gansevoort Street",
             at=[-74.00746872, 40.73960343], angle=.377, group="building",
             replace=[[0, 0, 1, 1]], buildingCut=[[0, 0, 7.638, 23.326]],
             view=[0, -6, 5.8, 20.55, 64, -21])

W, F, B, R = 3.82, -11.664, 6.54, 11.663
iron = metal("302e31")
trim = "efe2ca"
sash = "392f2a"


def build(m):
    # The rear one-storey return is continuous with the shop.
    buff = brick("b6a387")
    m.box(0, (R+F)/2, 0, 2*W, R-F, 4.1, buff, top=False, bottom=False)
    m.cap([(-W,B),(W,B),(W,R),(-W,R)], 4.1, "696360")
    m.box(0, (B+F)/2, 4.1, 2*W, B-F, 6.38, buff, top="a39f96", bottom=False)
    front = m.wall((-W,F),(W,F))
    front.panel(W, 3.91, 2*W, 7.19, brick("b65138"), .012)
    for side in (-1, 1):
        m.box(side*3.715, (B+F)/2, 10.48, .21, B-F, .39, buff, top="766859")
        m.box(side*3.72, (B+R)/2, 4.1, .2, R-B, .28, buff)
        wall = m.wall((side*W,F),(side*W,B)) if side == 1 else m.wall((-W,B),(-W,F))
        for y in (-1.45, 2.3):
            window(m, wall, y-F if side == 1 else B-y, 7.85, .96, 1.82, False)
        for y in (-5.8, -.55):
            m.box(side*3.57, y, 10.48, .47, .89, .78, buff, top="665449")
    m.box(0,B-.11,10.48,7.22,.22,.36,buff)
    rear = m.wall((W,B),(-W,B))
    for z in (4.94,7.93):
        for s in (1.41,3.82,6.23):
            window(m, rear, s, z, 1.08, 1.76, False)
    for s in (1.04,2.89,4.75,6.60):
        for z in (4.57,7.84):
            window(m, front, s, z, .94, 1.94, True)
    # Paneled frieze and paired returns under the oversailing cornice.
    for z,d,h,c in [(10.21,.22,.12,iron),(10.33,.16,.54,"50483f"),
                    (10.87,.53,.23,iron),(11.10,.64,.16,"494039"),(11.26,.72,.10,iron)]:
        front.box(W,z,7.64,d,h,c,d/2-.07)
    for i in range(5):
        s=.22+1.8*i
        front.box(s,10.31,.18,.41,.56,iron,.19)
        if m.detail:
            front.box(s,10.68,.25,.53,.18,"665c4d",.21)
            if i<4:
                front.panel(s+.9,10.41,1.48,.36,"29292a",.116)
                front.panel(s+.9,10.46,1.37,.26,"665d52",.14)
    shop(m, front)
    rooftop(m)


def window(m, wall, s, z, w, h, street):
    sample = h/2 if street or wall.a[0] == wall.b[0] == -W else 0
    pane = room_window("435460", *wall.pt(s, z+sample))
    wall.panel(s,z,w+.13,h+.08,sash,.038)
    wall.panel(s,z+.08,w-.08,h-.08,pane,.064)
    wall.panel(s,z+h*.49,w,.08,sash,.092)
    if street or m.detail:
        color = trim if street else "867461"
        wall.box(s,z-.10,w+.25,.22,.12,color,.082)
        wall.box(s,z+h,w+.23,.17,.21,color,.063)
    if street:
        # Short pitched fabric hoods, with a dark valance.
        wall.model.quad(wall.pt(s-.53,z+h-.25,.55),wall.pt(s+.53,z+h-.25,.55),
                        wall.pt(s+.53,z+h,.14),wall.pt(s-.53,z+h,.14),"595345")
        wall.box(s,z+h-.34,1.06,.05,.10,iron,.55)
        if m.detail:
            for dx in (-.49,.49):
                wall.box(s+dx,z,.06,.11,h,sash,.066)
                wall.model.beam(wall.pt(s+dx,z+h-.61,.1),
                                wall.pt(s+dx,z+h-.26,.54),.018,iron,4)


def shop(m, f):
    ivory = "f4ead6"
    f.panel(W,0,7.64,4.12,"292426",.03)
    f.panel(1,0,1.08,3.65,"463933",.06)
    for z,h in ((.25,.66),(1.06,1.46),(2.7,.8)):
        f.panel(1,z,.86,h,"211f21",.09)
    for s in (.23,1.77,7.47):
        f.box(s,0,.32,.29,3.98,iron,.14)
        for z in (.14,3.53,3.74):
            f.box(s,z,.39,.34,.14,"443d38",.16)
    f.box(W,3.82,7.64,.37,.36,iron,.18)
    for i,s in enumerate((2.84,4.61,6.38)):
        door = i==1
        z=.12 if door else .55
        pane=room_window("6e8285",*f.pt(s,z))
        f.panel(s,z,1.76,3.65-z,pane,.08)
        f.box(s,0,1.78,.2,z,ivory,.105)
        f.panel(s, .12 if door else 2.69, .064, 3.53 if door else .96, ivory,.17)
        if m.detail and not door:
            for dx in (-.41,.41):
                f.panel(s+dx,.12,.72,.31,"c8bba7",.226)
    for s in (1.955,3.725,5.495,7.265):
        f.box(s,0,.13,.2,3.72,ivory,.13)
    for z in (2.57,3.61):
        f.box(4.61,z,5.41,.21,.14,ivory,.14)
    if m.detail:
        for s in (4.49,4.73):
            f.box(s,.94,.045,.07,.52,metal("bd9260"),.23)
        f.box(1.32,1.03,.08,.1,.16,"ceaa73",.16)
    # Open market canopy. Outer beam held from the masonry by four ties.
    for i in range(5):
        s=.12+1.85*i
        f.box(s,4.03,.13,3.95,.18,iron,2.09)
        if i<4:
            a=.28+2.36*i
            m.beam(f.pt(a,10.04,.06),f.pt(a,4.28,4),.033,iron,5)
            f.box(a,9.93,.14,.16,.22,iron,.09)
    for out in (1.36,2.67,4.02):
        f.box(W,4.05,7.57,.14,.26 if out>4 else .12,iron,out)
    if m.detail:
        for i in range(1,12):
            f.box(W,4.21,7.48,.044,.044,metal("544e47"),i*.33)
        for s in (4.11,5.19):
            f.box(s,3.43,.04,.05,.62,iron,3.94)
        f.box(4.65,3.18,1.31,.09,.54,ivory,3.94)


def rooftop(m):
    for x in (-2.73,2.73):
        m.box(x,-3.7,10.48,1.12,1.29,.21,"dfd6c1")
        m.box(x,-3.7,10.69,.78,.9,.12,glass("525b5c"))
    for x,y,z,w,d in ((.7,1.05,10.48,2.14,1.48),(2.62,4.82,10.48,1.31,1.7),
                       (-1.51,9.49,4.1,1.68,1.19)):
        m.box(x,y,z,w+.26,d+.26,.14,"59544e")
        m.box(x,y,z+.14,w,d,.66,metal("c6bcab"),top="777873")
        if m.detail:
            m.column(x,y,z+.8,.47,.06,iron,12)
            for i in range(-3,4):
                m.box(x,y+i*.11,z+.86,.78,.038,.034,"97988f")
    m.box(1.77,2.94,10.48,.5,2.56,.29,"c9c2b4")
    if m.detail:
        for i in range(11):
            m.box(0,F+.54+1.53*i,10.48,7.22,.034,.022,"88857f")
