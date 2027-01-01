"""South Village tenement. Local X increases towards Sixth Avenue."""
from math import sin, cos, pi
from art import brick, metal, glass, room_window, window

PLACE = dict(name="142–144 West 4th Street", at=[-74.0005203, 40.73124442],
             angle=146.92541, group="building", view=[0,-12,10.6,20.35,52,-156],
             frame=320, detail=52, replace=[[0,0,2,2]],
             buildingCut=[[(4.25,-11.0),(4.904,-11.0),(4.904,-8.612),(4.25,-7.90)],
                          [(4.25,7.9),(4.903,8.445),(4.903,14.828),(4.25,14.828)]])

plan = [(-4.956,-14.784),(4.905,-14.785),(4.905,-11.664),(4.905,-8.611),
        (3.514,-7.064),(3.514,-1.06),(1.853,-1.06),(1.853,3.472),
        (3.514,3.472),(3.514,7.271),(4.904,8.444),(4.904,14.829),
        (-4.956,14.83),(-4.956,10.714),(-3.668,10.714),(-3.667,-10.903),
        (-4.956,-10.903)]
red = brick("a35241")
trim = "e1bc8d"
iron = metal("373437")
sash = "392e2a"
rows = [2.56,5.98,9.24,12.4,15.56,18.94]


def build(m):
    m.prism(plan,0,21.84,brick("925645"),"c8c4b8")
    f = m.wall(*plan[:2])
    c = f.length/2
    def block(x,z,w,d,h,color,out=0):
        f.box(c+x,z,w,d,h,color,out)
    def pane(x,z,w,h,color,out):
        f.panel(c+x,z,w,h,color,out)

    def arc(x,z,r,t,paint,out,rise):
        def p(i,a):
            return f.pt(c+x+(r+a)*cos(i*pi/12),z+(rise+a)*sin(i*pi/12),out)
        for i in range(12):
            m.quad(p(i,0),p(i,t),p(i+1,t),p(i+1,0),paint)

    pane(0,0,9.85,21.8,red,.018)
    pane(0,0,9.85,2.28,"c6a782",.04)
    for z,d,h in [(5.19,.31,.13),(5.62,.43,.2),(7.57,.08,.115),
                  (8.54,.44,.18),(18.45,.44,.18),(21.05,.38,.15),
                  (21.49,.74,.2),(21.71,1.0,.13)]:
        block(0,z,9.85,d,h,trim if z<21 else "745544",.06)
    for z in (2.49,3.04,3.59,4.14,4.69):
        pane(0,z,9.79,.1,trim,.048)
    if m.detail:
        for i in range(29):
            x=(i-14)*.334
            block(x,21.19,.14,.32,.32,"5a4036",.16)
            pane(x,5.3,.08,.34,trim,.075)
            block(x,18.27,.16,.18,.19,trim,.1)
        for i in range(60):
            pane((i-29.5)*.163,7.44,.075,.14,trim,.07)

    # Five tall recessed bays, with a continuous arcade over the middle floors.
    for j in range(-2,3):
        x=j*1.91
        pane(x,8.72,1.36,8.47,"733c32",.055)
        for i,z in enumerate(rows[1:],1):
            h=1.89 if i==5 else 2.14
            paint=room_window("526169",*f.pt(c+x,z))
            if i==4:
                f.arch(c+x,z-.06,1.28,h+.28,sash,.09)
                f.arch(c+x,z,1.04,h+.12,paint,.12)
                arc(x,z+1.74,.65,.16,"c8825b",.145,.65)
            else:
                pane(x,z-.07,1.25,h+.14,sash,.09)
                pane(x,z,1.045,h,paint,.12)
            if i==1:
                arc(x,z+h,.6,.15,trim,.145,.18)
                block(x,z+h+.07,.21,.21,.34,trim,.1)
            if m.detail:
                pane(x,z+h*.49,1.06,.08,sash,.15)
                block(x,z-.15,1.33,.29,.115,trim,.1)
                if i in (2,3,5):
                    pane(x,z+h+.06,1.29,.16,trim,.105)
                if i in (2,3):
                    pane(x,z+h+.32,1.11,.43,"b06046",.093)
                    pane(x,z+h+.39,.94,.29,"904235",.113)
                for side in (-1,1):
                    pane(x+side*.655,z,.055,h,"c18e65",.115)

    # Two basement shops, paired parlor windows and a high fanlight portal.
    for side,awning in [(-1,"503b32"),(1,"22263f")]:
        x=side*3.05
        pane(x,0,3.25,2.04,sash,.065)
        for k in (-1,0,1):
            pane(x+k*.99,.13,.89,1.62,window("936843") if k==side else glass("53433b"),.1)
        block(x,1.86,3.64,1.39,.51,awning,.7)
        block(x,2.34,3.66,1.43,.06,"ab9880",.7)
        pane(x,2.44,2.49,2.02,sash,.08)
        arc(x,4.47,1.23,.15,trim,.14,.28)
        block(x,4.55,.22,.23,.41,trim,.12)
        for k in (-1,1):
            pane(x+k*.57,2.53,1.02,1.85,room_window("645954",*f.pt(c+x,2.53)),.12)
        pane(x,3.45,2.31,.08,sash,.15)
        for k in (-1,1):
            block(x+k*1.29,2.39,.13,.2,2.17,trim,.08)
        block(side*1.01,1.17,.31,.55,2.54,trim,.2)
        block(side*1.01,3.57,.41,.63,.18,"b6926a",.21)
        block(side*1.01,1.2,.41,.62,.52,"cfae88",.22)
        if m.detail:
            for k in range(10):
                pane(side*1.01,1.8+k*.17,.14,.09,"99775d",.49)
    f.arch(c,1.19,1.8,3.4,sash,.14)
    f.arch(c,3.37,1.51,.99,window("93805c"),.18)
    arc(0,3.69,.91,.34,trim,.36,.91)
    arc(0,3.69,.94,.09,"84614b",.39,.94)
    block(0,4.56,.28,.56,.41,"c79d73",.18)
    block(0,4.93,2.47,.7,.22,trim,.27)
    for k in range(-3,4):
        block(k*.32,4.78,.13,.4,.2,"856449",.32)
    for x in (-.39,.39):
        pane(x,1.39,.63,1.94,glass("463e34"),.2)
        if m.detail:
            pane(x,1.39,.04,1.94,sash,.24)
            for k in range(5):
                pane(x,1.65+.34*k,.63,.05,sash,.24)
    for i in range(7):
        block(0,i*.18,2.56,.32,.18,"995748",2.03-i*.305)
    for x in (-1.17,1.17):
        m.beam(f.pt(c+x,.25,2.08),f.pt(c+x,1.3,.22),.135,"955448",6)
        m.beam(f.pt(c+x,1.04,2.08),f.pt(c+x,2.09,.22),.04,iron,5)
        for k in range(7):
            block(x,.21+k*.175,.051,.051,.85,iron,2.08-k*.31)

    for side in (-1,1):
        x=side*3.38
        for i,z in enumerate([5.59,8.85,12.01,15.17,18.55]):
            block(x,z,2.76,1.12,.105,iron,.6)
            block(x,z+.98,2.76,.058,.069,iron,1.14)
            for k in range(-6,7,1 if m.detail else 3):
                block(x+k*.225,z+.1,.036,.04,.89,iron,1.14)
            for end in (-1,1):
                block(x+end*1.35,z+.98,.06,1.11,.069,iron,.59)
            if i<4:
                dz=[3.26,3.16,3.16,3.38][i]
                for d in (.4,1.03):
                    m.beam(f.pt(c+x-.82,z,d),f.pt(c+x+.82,z+dz,d),.063,iron,4)
                if m.detail:
                    for k in range(1,13):
                        block(x-.82+1.64*k/13,z+k*dz/13,.18,.68,.046,iron,.72)
            elif m.detail:
                for dx in (-.26,.26):
                    block(x+dx,z,.05,.05,3.59,iron,.79)
                for k in range(10):
                    block(x,z+.32*k,.52,.05,.04,iron,.79)

    for edge,count in [(4,2),(6,2),(8,2),(11,5),(14,8)]:
        wall=m.wall(plan[edge],plan[edge+1])
        for i,z in enumerate(rows):
            for j in range(count):
                s=wall.length*(j+.5)/count
                wall.panel(s,z,1,1.88,room_window("49565b",*wall.pt(s,z)))
                if m.detail:
                    wall.panel(s,z+.9,1,.075,sash,.08)
                    wall.box(s,z-.1,1.15,.15,.1,"b49579",.04)

    for w in m.walls(plan):
        w.box(w.length/2,21.84,w.length,.16,.28,"9e725e",-.08)
    for y,n in [(-12.62,4),(-5.42,3),(11.86,4)]:
        for i in range(n):
            x=-3.45+2.2*i if n==4 else -2.43+2.22*i
            m.box(x,y,21.84,2.05,3.18,.25,"827e76",top=metal("656361"))
            if m.detail:
                for dy in (-.6,.6):
                    m.box(x,y+dy,22.09,2,.049,.04,"aaa79b")
    m.box(-1.6,2,21.84,3.23,4.51,2.12,brick("905345"),top="ded6c7")
    for y in (-8.73,8.27):
        m.box(.23,y,21.84,3.52,1.98,.59,"8a8581",top=metal("576069"))
        m.box(.23,y,22.43,.15,1.98,.09,"bfc2ba")
