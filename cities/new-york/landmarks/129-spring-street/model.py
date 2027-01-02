"""Spring Street Federal house. Local +Y runs from shop to rear court."""
from math import pi, sin, cos
from art import brick, glass, metal, room_window

PLACE = dict(name="129 Spring Street", at=[-74.00041616, 40.72406191],
             group="building", angle=-32.3813, frame=340, view=[0,-13,7,21.12,61,35],
             replace=[[0,0,2,2]])

W, F, R = 3.6922, -14.29, -2.06
red = brick("aa5944")
iron = metal("383b43")
edge = metal("67717a")
black = metal("21232a")
slate = "575861"


# Registered 296 runs right up to this line, then ends before our rear wall.
stop = 13.57152


def west(y):
    return -3.12369 + .01127 * (y + 15.00274) / 28.57426


def build(m):
    b = m.box
    def strip(y, end, right=W):
        return [(west(y),y),(right,y),(right,end),(west(end),end)]

    # Leave the entrance behind the display plane. Keep the west jamb and
    # display within the narrower opening, retaining the original room seeds.
    m.prism(strip(F+1,R),0,3.64,red,cap=False)
    m.prism(strip(F,F+1,-2.88),0,3.64,red,cap=False)
    b(W-.16,F+.5,0,.32,1,3.64,red)
    m.prism(strip(F,R),3.64,11.11,red,cap=False)
    rear = strip(R,stop)
    rear[2:3] = [(W,-F),(-W,-F),(-W,stop)]
    m.prism(rear,0,4.4,brick("945748"),cap="848185")
    b(-.585,F+.53,0,4.59,.94,3.37,black)
    b(.245,F+.43,3.37,6.25,1.14,.27,black)
    for x,w,seed in [(-2.48,.50,-2.79),(-.23,3.47,-.23)]:
        b(x,F+.035,.45,w,.09,2.83,room_window("9ba6ab",seed,F,.45))
    for x in (-2.81,-2.125,1.61,3.29):
        b(x,F+.43,0,.16,.99,3.37,black)
    b(2.45,F+.46,0,1.51,1.15,.11,"99938c")
    for x in (2.08,2.83):
        b(x,F+.95,.12,.71,.13,2.73,glass("506272"))
        if m.detail:
            b(x,F+.86,1.17,.68,.07,.06,edge)
            b(x+(.24 if x<2.4 else -.24),F+.83,.94,.05,.11,.65,iron)
    b(2.45,F+.955,2.89,1.48,.13,.42,glass("627582"))
    if m.detail:
        b(-.58,F+.01,.38,4.48,.08,.06,iron)
        b(.245,F-.13,3.61,6.29,.1,.06,iron)
        for x in (-2.99,3.49):
            b(x,F-.03,3.37,.26,.11,.3,"cfba9d")
        b(-3.046,F-.075,0,.105,.18,10.99,edge)
        for z in (.3,3.78,7.47,10.7):
            b(-3.046,F-.08,z,.14,.23,.07,iron)
        b(-2.90,F-.48,3.97,.065,1.04,.065,iron)
        b(-2.90,F-.65,3.35,.08,.57,.62,"c5c2b7")

    # Double hung windows with projecting, stepped heads and corbelled sills.
    for z,h in [(4.19,2.74),(8.05,2.03)]:
        for x in (-2.24,0,2.24):
            b(x,F-.025,z,1.39,.12,h,iron)
            b(x,F-.085,z+.09,1.2,.08,h-.18,room_window("627583",x,F-.085,z+.09))
            b(x,F-.13,z+h*.5,1.25,.065,.09,black)
            b(x,F-.08,z-.14,1.54,.29,.14,edge)
            b(x,F-.06,z+h,1.53,.22,.24,iron)
            b(x,F-.1,z+h+.24,1.58 if x<0 else 1.77,.33,.09,edge)
            if m.detail:
                b(x,F-.139,z+.08,.04,.045,h-.16,edge)
                b(x,F-.09,z+h+.12,1.55 if x<0 else 1.64,.26,.058,edge)
                for s in (-1,1):
                    b(x+s*.62,F-.09,z-.26,.115,.19,.12,iron)
                    b(x+s*.65,F-.09,z,.068,.125,h,edge)
    for z,d,h,c in [(10.69,.23,.12,iron),(10.81,.36,.09,edge),
                    (10.9,.52,.21,iron),(11.11,.57,.065,edge)]:
        # Stop projecting trim at the corner building's street return.
        b(.245,F+.065-d/2,z,6.73,d,h,c)

    # Street pitch rising to a level back deck.
    ridge = F+4.65
    m.prism(strip(ridge,R),11.11,14.2,red,cap=slate)
    def pitch(x,y):
        return x,y,11.11+(y-F)*3.09/4.65
    m.quad(pitch(west(F),F),pitch(W,F),pitch(W,ridge),pitch(west(ridge),ridge),slate)
    for x,end in [(west(F),west(ridge)),(W,W)]:
        m.tri(pitch(x,F),(end,ridge,11.11),pitch(end,ridge),red)
    if m.detail:
        for i in range(-5,7):
            x=i*.54
            m.beam(pitch(x,F),pitch(x,ridge-.08),.026,iron,5)

    # Paired pedimented dormers, curved heads and a continuous sash below.
    for x in (-1.68,1.68):
        y=F+.69
        b(x,y+1.76,11.53,1.62,3.52,1.9,edge)
        m.tri((x-.81,y,13.43),(x+.81,y,13.43),(x,y,13.86),iron)
        m.tri((x+.92,y+3.51,13.42),(x-.92,y+3.51,13.42),(x,y+3.51,13.91),iron)
        for s in (-1,1):
            m.quad((x,y-.11,13.91),(x+s*.92,y-.11,13.42),
                   (x+s*.92,y+3.51,13.42),(x,y+3.51,13.91),iron)
            m.quad((x,y,13.43),(x+s*.81,y,13.43),(x+s*.81,y+3.5,13.43),(x,y+3.5,13.43),iron)
            m.beam((x,y-.12,13.89),(x+s*.92,y-.12,13.4),.075,black,5)
            if m.detail:
                for i in range(8):
                    b(x+s*.81,y+1.4,11.8+.2*i,.055,2.72,.045,iron)
        pane=room_window("798d99",x,y-.078,11.73)
        for radius,off,c in ((.62,.025,iron),(.51,.06,pane)):
            b(x,y-off+.012,11.73,2*radius,.06,1.02,c)
            n=12 if m.detail else 6
            def arch(i):
                a=pi*i/n
                return x+radius*cos(a),y-off-.018,12.75+radius*sin(a)
            for i in range(n):
                m.tri((x,y-off-.018,12.75),arch(i),arch(i+1),c)
        b(x,y-.086,12.4,1.13,.07,.08,black)
        if m.detail:
            b(x,y-.094,11.72,.045,.055,1.56,iron)
    for z in (5,8.37,11.64):
        for x in (-2.13,0,2.13):
            b(x,R+.02,z,1.21,.1,1.81,iron)
            b(x,R+.07,z+.08,1.04,.07,1.63,room_window("566471",x,R,z))
            if m.detail:
                b(x,R+.105,z+.89,1.09,.06,.085,black)
                b(x,R+.06,z-.11,1.39,.25,.11,"a79787")

    # Rear shop skylight, perimeter coping and compact mechanical plant.
    m.prism([(west(R),R),(west(R)+.2,R),(west(stop)+.2,stop+.2),
             (-W+.2,stop+.2),(-W+.2,-F),(-W,-F),(-W,stop),
             (west(stop),stop)],4.4,4.72,slate)
    b(W-.1,6.115,4.4,.2,16.35,.32,slate)
    b(0,14.19,4.4,2*W-.4,.2,.32,slate)
    b(0,4,4.4,2.13,7.18,.21,iron)
    for s in (-1,1):
        m.quad((0,.45,5.04),(s,.45,4.61),(s,7.55,4.61),(0,7.55,5.04),glass("728996"))
        for i in range(11 if m.detail else 3):
            y=.45+i*(.71 if m.detail else 3.55)
            m.beam((0,y,5.04),(s,y,4.61),.047,iron,5)
    for y in (.45,7.55):
        m.tri((-1,y,4.61),(1,y,4.61),(0,y,5.04),glass("647887"))
    b(0,4,5,.09,7.13,.095,edge)
    for x,y in ((-1.8,11.33),(.52,12.24)):
        b(x,y,4.4,1.77,1.56,.83,"a4a099")
        m.column(x,y,5.23,.58,.09,iron,12)
        if m.detail:
            m.column(x,y,5.32,.19,.06,edge,8)
            for i in range(5):
                b(x,y-.78,4.54+i*.13,1.52,.055,.05,slate)
