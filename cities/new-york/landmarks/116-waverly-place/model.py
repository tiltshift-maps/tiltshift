"""116 Waverly. Local north faces the street, east is the entrance side."""
from math import cos, sin, pi
from art import brick, metal, room_window, glass

PLACE = dict(name="116 Waverly Place", at=[-73.99945956, 40.73240935],
             angle=-32.84, group="building", replace=[[0, 0, 2, 2]],
             view=[0, 5.5, 10.4, 20.22, 54, -159])

W, E, F = -3.506, 3.255, 11.995
red = brick("b96750")
stone, band, edge = "966e60", "b78e78", "d0ab8d"
iron, slate = metal("24303a"), metal("42515a")
tile, coping = "c6b6a5", "dfcbb0"


def build(m):
    box = m.box
    # Keep the west light court at its surveyed depth, below the main deck.
    outline = [(W,-12.03),(E,-12.03),(E,F),(W,F),(W,3.866),
               (-2.604,2.616),(-2.604,-3.418),(W,-4.835)]
    m.prism(outline, 0, 15.6, brick("96594a"), tile)
    upper = [(W,-9.81),(E,-9.81),(E,F),(W,F),(W,3.866),
             (-2.604,2.616),(-.34,2.616),(-.34,-4.835),(W,-4.835)]
    m.prism(upper, 15.6, 19.16, brick("9d604f"), tile)
    box(-.1255,-10.92,15.6,E-W,2.22,.8,stone,top=tile,bottom=False)

    def panel(x,y,z,w,h,c):
        # North-facing sheet
        m.quad((x+w/2,y,z),(x-w/2,y,z),(x-w/2,y,z+h),(x+w/2,y,z+h),c)

    def trim(x,z,w,h,d,c):
        box(x,F+d/2,z,w,d,h,c)

    bays = [-2.31,-.22,2.05]
    door = bays[2]
    panel(-.1255,F+.012,0,6.761,5.88,stone)
    panel(-.1255,F+.014,5.88,6.761,12.01,red)
    trim(door,5.88,2.32,12.01,.11,red)
    for z,h,d in [(1.06,.12,.10),(1.7,.13,.16),(5.11,.15,.17),(5.71,.17,.23),
                  (14.75,.17,.22),(17.03,.25,.23)]:
        trim(-.125,z,6.74,h,d,band)
    if m.detail:
        for z in [6.95,8.31,9.88,10.95,12.01,13.06,15.93]:
            for a,b in [(W,-2.82),(-1.8,-.73),(.29,1.54),(2.56,E)]:
                trim((a+b)/2,z,b-a,.105,.145,band)

    def sash(x,z,w,h,y,round_top=False):
        pane = room_window("476477",x,F,z)
        panel(x,y,z,w,h,iron)
        panel(x,y+.026,z+.075,w-.17,h-.075 if round_top else h-.15,pane)
        panel(x,y+.052,z+h*.51,w-.12,.073,iron)
        if m.detail:
            for side in [-1,1]:
                trim(x+side*(w/2+.025),z,.05,h,y-F+.03,iron)
        if round_top:
            n = 18 if m.detail else 9
            def arc(i,r,depth):
                return (x+r*cos(pi*i/n),y+depth,z+h+r*sin(pi*i/n))
            for i in range(n):
                m.tri((x,y+.026,z+h),arc(i+1,.43,.026),arc(i,.43,.026),pane)
                for a,b,d,c in [(.43,.56,.04,iron),(.56,.81,.065,band),
                                (.81,.91,.09,stone),(.91,1.01,.115,edge)]:
                    m.quad(arc(i,a,d),arc(i+1,a,d),arc(i+1,b,d),arc(i,b,d),c)
                if m.detail:
                    m.quad(arc(i,1.01,.115),arc(i+1,1.01,.115),
                           arc(i+1,1.01,-.11),arc(i,1.01,-.11),stone)

    for x in bays[:2]:
        sash(x,.04,.99,.99,F+.09)
        sash(x,1.83,1.12,2.15,F+.115,True)
        if m.detail:
            trim(x,1.25,1.1,.35,.09,band)
            panel(x,F+.12,1.31,.96,.23,stone)
            for k in range(-3,4):
                trim(x+k*.13,.05,.027,.96,.17,iron)
    for x in [-3.185,-1.265,.66]:
        trim(x,1.83,.57,2.15,.095,stone)
        trim(x,3.86,.7,.12,.225,band)
        if m.detail:
            for i in range(3):
                trim(x,.04+i*.34,.55,.30,.135,band)

    # Portico on the projecting bay, with a solid stair and sloping stone cheeks.
    trim(door,1.39,1.52,3.12,.15,iron)
    panel(door,F+.18,3.96,1.24,.38,glass("66808a"))
    for side in [-1,1]:
        x=door+side*.88
        box(x,F+.55,0,.30,1.1,1.87,band)
        m.column(x,F+.88,1.87,.125,2.47,edge,10)
        box(x,F+.88,4.34,.32,.33,.17,band)
        if m.detail:
            for z,h in [(1.62,.69),(2.46,1.27)]:
                panel(door+side*.31,F+.19,z,.5,h,slate)
    for i in range(7):
        y=F+1.125+i*.255
        box(door,y,0,1.49,.255,1.4-i*.2,band,top=edge)
        for s in [-1,1]:
            box(door+s*.88,y,0,.27,.255,1.84-i*.2,stone)
    box(door,F+.5,0,1.49,1,1.4,band)
    for s in [-1,1]:
        x=door+s*.88
        m.beam((x,F+1,1.89),(x,F+2.78,.51),.144,band,8)
    trim(door,4.51,2.13,.57,1.125,band)
    trim(door,5.08,2.22,.14,1.2,edge)
    if m.detail:
        panel(door,F+1.15,4.65,1.9,.27,stone)

    def rail(x,y,z,w,h,count):
        for i in range(count+1):
            box(x-w/2+i*w/count,y,z,.047,.048,h,iron)
        box(x,y,z+h,w+.07,.075,.065,iron)
    rail(door,F+1.12,5.22,1.94,.51,12 if m.detail else 4)
    rail(-1.2,F+2.38,0,4.46,1,26 if m.detail else 8)
    for s in [-1,1]:
        box(door+s*.97,F+.6,5.73,.06,1.05,.066,iron)
        box(door+s*.97,F+.13,5.22,.06,.06,.51,iron)

    for row,(z,h) in enumerate([(5.89,2.35),(9.04,1.96),(12.13,1.99),(14.94,2.09)]):
        for x in bays:
            sash(x,z,1.02,h,F+.19)
            trim(x,z-.105,1.29,.105,.272,band)
            if row!=3:
                trim(x,z+h,1.34,.24,.25,band)
            if row in (0,3):
                for s in [-1,1]:
                    trim(x+s*.615,z,.18,h,.205,band)
            if row==2:
                trim(x,z-.71,.88,.51,.162,"a54f40")
                if m.detail:
                    panel(x,F+.187,z-.64,.75,.37,"c87255")
            if row==3:
                trim(x,17.03,.235,.34,.31,edge)
            if m.detail and row in (0,2):
                trim(x,z+h+.24,1.45,.084,.32,edge)
                if x==door:
                    base=z+h+.324
                    for i in range(8):
                        def point(t):
                            return (x+.7*t,F+.245,base+.31*(1-abs(t) if row==0 else 1-t*t))
                        a,b=point(i/4-1),point((i+1)/4-1)
                        m.tri((x,F+.245,base),a,b,band)
                        m.beam(a,b,.046,edge,5)

    # Projecting console cornice, two returns of unequal depth.
    for x,w,p,n in [(-1.31,4.39,0,9),(door,2.33,.135,6)]:
        for z,h,d,c in [(17.89,.45,.21,iron),(18.34,.13,.33,slate),
                        (18.47,.39,.25,iron),(18.86,.13,.54,slate),(18.99,.17,.65,iron)]:
            trim(x,z,w,h,d+p,c)
        for i in range(n):
            u=x-w/2+w*(i+.5)/n
            trim(u,18.49,.126,.37,.47+p,slate)
            if m.detail:
                trim(u,18.08,.35,.17,.26+p,slate)
                trim(u,18.72,.19,.11,.52+p,iron)
                for dx in [-.12,0,.12]:
                    trim(u+dx,18.28,.06,.1,.36+p,slate)

    # Garden glazing, high recessed terrace and lower rear deck.
    for row,z in enumerate([.38,2.95,6.08,9.31,12.53,16.65]):
        y=-12.03 if row<5 else -9.81
        for x in [-2.22,-.125,1.97]:
            box(x,y-.04,z,1.79,.08,2.14,iron)
            box(x,y-.101,z+.09,1.61,.044,1.96,room_window("567380",x,y,z))
            if m.detail:
                box(x,y-.14,z+.075,.05,.04,2,iron)
                box(x,y-.14,z+1.6,1.64,.04,.05,iron)
    rail(-.125,-11.91,16.4,6.46,.91,14 if m.detail else 6)
    for y in [-4.71,2.49]:
        rail(-1.46,y,15.6,2.12,.85,5)
    for i in range(9):
        box(-2.52,-4.71+.9*i,15.6,.048,.048,.85,iron)
    box(-2.52,-1.11,16.45,.075,7.27,.065,iron)
    for y in [-3.48,-1.15,1.18]:
        box(-.4,y,15.84,.12,1.88,2.72,room_window("506878",-.34,y,15.84))
    for x in [W+.09,E-.09]:
        length=8.13 if x<0 else 21.8
        box(x,F-length/2,19.16,.18,length,.32,stone,top=coping)
    # Covered lap pool, eastern service strip, rear lift house and fan.
    box(-1.42,6.99,19.16,2.85,6.03,.31,coping)
    box(-1.42,6.99,19.47,2.49,5.67,.05,"394b54")
    rail(-.125,11.62,19.16,6.39,.83,16 if m.detail else 6)
    box(1.99,4.44,19.16,1.49,5.93,.61,slate,top="aca9a1")
    for i in range(4):
        y=2.24+i*1.44
        box(1.99,y,19.77,1.07,1.19,.28,"cec8bc")
        if m.detail:
            m.column(1.99,y,20.05,.39,.04,iron,12)
    for x in [-3.34,3.09]:
        for y in [-11.21,-10.51,-9.83]:
            box(x,y,16.4,.047,.048,.91,iron)
        box(x,-10.87,17.31,.074,2.12,.065,iron)
    box(-1.05,-6.97,19.16,3.68,3.86,1.74,stone,top=coping)
    m.column(-1.05,-6.97,20.9,1.02,.105,slate,16)
    if m.detail:
        m.column(-1.05,-6.97,21.005,.81,.012,iron,16)
        for i in range(6):
            box(-1.05,-7.54+i*.219,21.017,1.09,.055,.023,slate)
    else:
        m.column(-1.05,-6.97,21.005,.81,.035,iron,10)
