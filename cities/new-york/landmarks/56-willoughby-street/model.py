"""Willoughby storefront. Local north is out toward the street."""
from art import brick, metal, glass, room_window

PLACE = dict(name="56 Willoughby Street", group="building",
             at=[-73.98663222, 40.69201096], angle=-2.127,
             replace=[[0, 0, 2, 3]], frame=320, view=[0, 11.8, 6.4, 20.83, 30, -159])

F, B, R = 13.22, .055, 3.095
red = brick("b56148")
side = brick("975d49")
iron = metal("353638")
edge = metal("595556")
sand = "dfc197"
roof = "d3cfc4"


def build(m):
    # West edge follows the quantized adjacent facade up to the back step.
    m.prism([(-3.08, B), (R, B), (R, F), (-3.102, F)],
            0, 12.2, red, roof)
    m.prism([(-R, -F), (R, -F), (R, B), (-3.08, B)],
            0, 6.5, side, "c6bfb2")
    front = m.wall((R, F), (-R, F))

    def relief(s, z, w, h, tint, depth=.12):
        front.box(s, z, w, depth+.02, h, tint, depth/2-.01)

    def sash(wall, s, z, w, h, hue, out=.04):
        assert w > .2 and h > .24
        wall.panel(s, z, w, h, iron, out)
        pane = room_window(hue, *wall.pt(s, z))
        wall.panel(s, z+.08, w-.14, h-.16, pane, out+.04)
        if m.detail:
            wall.panel(s, z+h*.49, w-.1, .065, edge, out+.075)
            wall.panel(s, z+h-.18, w-.14, .06, glass("91a1a2"), out+.07)

    # Two storeys of black metal shopfront with separate stair entry.
    relief(R, .03, 6.07, 6.55, iron, .065)
    for z,h,d in [(2.96,.65,.34), (5.94,.54,.3)]:
        relief(R,z,6.13,h,iron,d)
        relief(R,z+h,6.16,.09,edge,d+.06)
        if m.detail:
            relief(R,z-.07,6.09,.07,edge,d-.04)
    for s in (.29,5.9):
        relief(s,.04,.42,2.85,edge,.26)
        relief(s,3.7,.44,2.17,edge,.24)
        if m.detail:
            for z,h in ((.46,1.94),(3.82,.56),(4.49,.56),(5.16,.56)):
                front.panel(s,z,.32,h,iron,.29)
                front.panel(s,z+.06,.23,h-.12,edge,.315)
            for z in (.08,2.49):
                relief(s,z,.46,.32,iron,.32)
                for k in range(-3,4):
                    front.panel(s+.05*k,z,.022,.32,edge,.35)
    for s,w in [(1,.9),(2.07,.99),(3,.76),(3.76,.76),(4.52,.76),(5.28,.76)]:
        door = s < 2.5
        front.panel(s,.19,w-.09,2.53,room_window("405761" if door else "587480",
                    *front.pt(s,.19)),.112)
        if m.detail:
            front.panel(s,2.32,w-.09,.06,edge,.15)
            if door:
                front.panel(s,.19,.045,2.13,iron,.16)
                for z in (.75,1.29,1.83):
                    front.panel(s,z,w-.09,.045,iron,.17)
                relief(s+.31,1,.035,.42,sand,.21)
    relief(1.51,.04,.105,2.83,edge,.27)
    for i in range(6):
        sash(front, R+(i-2.5)*.85, 3.71, .846, 2.12, "768d95", .1)
    if m.detail:
        relief(R+.85,3.72,.095,2.1,edge,.235)
        relief(R+1.275,3.74,.62,.36,"aea999",.43)
        for j in range(4):
            front.panel(R+1.275,3.8+.067*j,.52,.035,iron,.46)

    # Continuous stone sills, soldier courses and recessed brick squares.
    for z in (6.68,9.36):
        relief(R,z-.11,5.64,.11,sand,.18)
        for s in (1.14,R,5.05):
            sash(front,s,z,.99,1.78,"667c88")
            relief(s,z+1.78,1.13,.23,side,.06)
            for sign in (-1,1):
                relief(s+sign*.68,z+1.78,.23,.23,sand,.095)
            if m.detail:
                for j in range(-5,6):
                    front.panel(s+j*.098,z+1.79,.074,.21,red,.09)
                if z < 8:
                    for w,h,d,c in [(1.28,.58,.04,side),(1.09,.45,.07,red),
                                    (.77,.32,.10,side),(.61,.21,.13,red)]:
                        front.panel(s,8.96-h/2,w,h,c,d)
    for s in (.16,6.03):
        relief(s,6.64,.22,5.78,side,.075)
    for s,w,h in [(R,6.18,.24),(R,4.64,.4),(R,3.12,.55)]:
        relief(s,12.2,w,h,red,.1+h*.22)
    relief(R,11.89,6.04,.105,side,.11)
    if m.detail:
        for i in range(31):
            front.panel(.395+i*.18,11.62,.105,.23,side,.04)

    back = m.wall((-3.08,B),(R,B))
    for z in (6.9,9.58):
        for s in (1,3.08,5.16):
            sash(back,s,z,.96,1.57,"516974")
            if m.detail:
                back.box(s,z-.1,1.12,.19,.1,"c2ac90",.065)
    yard = m.wall((-R,-F),(R,-F))
    for s in (1.02,3.1,5.18):
        sash(yard,s,3.99,.97,1.58,"5b7179")
    yard.panel(1.23,.02,1.18,2.35,iron)
    for x in (-2.99,2.99):
        for a,b,z in ((-F,B,6.5),(B,F,12.2)):
            m.box(x,(a+b)/2,z,.15,b-a,.23,side,top="aea399")
    m.box(0,-13.13,6.5,5.83,.17,.26,side)
    m.box(0,.15,12.2,5.83,.16,.21,side)

    # Rear service roof and sparse vents above the upper rooms.
    for x,y,w,d,h in [(.71,-7.12,2.29,1.72,1.22),(-1.64,-10.4,1.26,1.52,.86),
                      (1.78,-11.36,1.39,1.21,.91),(2.24,-2.12,.94,1.2,.63)]:
        m.box(x,y,6.5,w,d,.21,iron)
        m.box(x,y,6.71,w-.1,d-.1,h,metal("889291"),top="abb5b1")
        if m.detail:
            m.column(x,y,6.71+h,.33,.065,iron,12)
            for k in range(4):
                m.box(x,y-d/2+.04,6.82+k*.115,w-.24,.05,.045,edge)
    m.box(-.95,-5.95,6.5,.58,5.22,.49,metal("afb3ad"))
    for x,y,z in ((.09,5.6,12.2),(.43,6.09,12.2),(-2.33,10.6,12.2),
                  (2.48,1.13,12.2),(-2.32,-2.55,6.5)):
        m.column(x,y,z,.17,.39,edge,8)
        if m.detail:
            m.column(x,y,z+.39,.22,.08,"bfb9af",8)
