"""The former Main dwelling, looking up from West 23rd."""
from math import sin, cos, pi, hypot, atan2
from art import brick, glass, metal, room_window, window

PLACE = dict(name="23 West 23rd Street", group="building",
             at=[-73.99036958, 40.74218026], angle=-28.92046,
             replace=[[0, 0, 2, 2]], view=[0, -12.8, 9, 20.85, 65, 23])

F = -13.865
iron = metal("594b43")
edge = metal("aa9478")
sand = "d9c7ac"
cream = "f2e3c7"
recess = "867361"
bronze = metal("3b3030")


def build(m):
    def block(x,y,z,w,d,h,color,angle=0):
        assert min(w,d,h) > .018
        m.box(x,y,z,w,d,h,color,angle)

    def front(x,z,w,h,out,color,start=0):
        block(x,F-(start+out)/2,z,w,out-start,h,color)

    # The party walls follow the registered survey at both heights.
    wall = brick("967361")
    block(-.001,-3.88,0,7.646,19.97,18.45,wall)
    block(-.001,9.985,0,7.646,7.76,6.58,wall)
    for y,d,z in [(-3.88,19.97,18.45),(9.985,7.76,6.58)]:
        block(0,y,z,7.6,d,.12,"d5d2c6")
        for x in (-3.70,3.70):
            block(x,y,z+.12,.19,d,.23,recess)
        block(0,y+d/2-.1,z+.12,7.3,.2,.23,recess)
    # Narrow pale front roof with regular seams, shadowed service end.
    if m.detail:
        for i in range(7):
            block(i-3,-3.93,18.57,.035,19.5,.035,"bcb9ae")
    for x,y,w,d in [(-2.7,4.6,1.1,1.25),(1.95,4.75,1.45,1.1),
                    (-1.2,10,1.3,1.65),(1.25,11,1,1)]:
        z = 18.57 if y<6 else 6.70
        block(x,y,z,w,d,.15,iron)
        block(x,y,z+.15,w-.12,d-.12,.05,"aaa99f")
        if m.detail:
            for j in range(5):
                block(x,y+(j-2)*d*.145,z+.20,w-.27,.055,.025,iron)

    # Ground floor, bronze doors and flanking display windows.
    front(0,0,7.52,4.95,.065,bronze)
    for x,w in [(-2.62,1.76),(-1.23,.42),(-.49,.90),(.49,.90),(1.23,.42),(2.62,1.76)]:
        sill = .18 if abs(x)<1 else .34
        front(x,sill,w,3.02-sill,.104,glass("486070"),.065)
        front(x,3.15,w,.73,.104,glass("293847"),.065)
        if m.detail:
            front(x,sill-.07,w,.07,.16,edge,.065)
    for x in [-3.65,-1.58,1.58,3.65]:
        front(x,0,.19,3.97,.23,iron,.065)
    if m.detail:
        for x in [-.15,.15]:
            front(x,1.05,.045,.54,.193,edge,.1)
    front(0,3.97,7.53,.98,.22,sand,.065)
    front(0,3.84,7.48,.27,.78,"23344a",.21)
    front(0,4.85,7.55,.10,.32,cream,.22)

    # Faceted bow with shared mullions and a separate head above each pane.
    depths = [.09,.36,.45,.36,.09]
    for i in range(4):
        x = (i-1.5)*1.76
        y = F-(depths[i]+depths[i+1])/2
        dy = depths[i]-depths[i+1]
        angle = atan2(dy,1.76)
        length = hypot(1.76,dy)
        pane = (window if i == 2 else glass)("577180")
        block(x,y,5.22,length,.095,3.45,pane,angle)
        for z,h in [(4.95,.27),(8.67,.31)]:
            block(x,y,z,length,.19,h,iron,angle)
        if m.detail:
            block(x,y-.055,8.14,length-.12,.1,.075,edge,angle)
            block(x,y-.11,5.08,length-.14,.06,.065,edge,angle)
    for i,out in enumerate(depths):
        front((i-2)*1.76,4.95,.16,4.03,out+.13,iron)
        if m.detail:
            front((i-2)*1.76,5.15,.06,3.64,out+.18,edge,out+.13)
    for x in [-3.66,3.66]:
        front(x,4.95,.2,4.03,.16,sand)

    # Two storeys of four broad sash windows with a panelled apron.
    front(0,8.98,7.54,8.59,.08,sand)
    for z,h in [(9.96,2.53),(13.86,2.42)]:
        for i in range(4):
            x = (i-1.5)*1.77
            front(x,z,1.71,h,.14,iron,.08)
            front(x,z+.09,1.55,h-.18,.18,
                  room_window("597584",x,F,z+h/2),.14)
            front(x,z+h*.5,1.6,.085,.235,bronze,.18)
        for i in range(5):
            x=(i-2)*1.77
            front(x,z,.13,h,.255,edge,.08)
            if m.detail:
                front(x,z,.055,h,.29,cream,.255)
        for level in (z-.105,z+h):
            front(0,level,7.29,.105,.30,cream,.08)

    for z,count,h in [(9.38,4,.47),(12.99,12,.76)]:
        front(0,z,7.37,h,.24,recess,.08)
        for i in range(count):
            width=7.26/count
            x=(i+.5-count/2)*width
            front(x,z+.035,width-.055,h-.07,.28,sand,.24)
            if m.detail:
                front(x,z+.09,width-.16,h-.18,.32,cream,.28)
        front(0,z-.15,7.48,.15,.46,edge,.08)
        if m.detail:
            for j in range(21):
                front((j-10)*.35,z-.26,.14,.11,.39,iron,.08)
    front(0,8.98,7.5,.25,.61,iron,.08)
    front(0,9.23,7.52,.08,.7,cream,.46)

    # Twelve small blind arches under a deeply projecting five-console cornice.
    front(0,17.57,7.54,.83,.25,iron)
    front(0,17.45,7.5,.12,.36,edge,.08)
    for j in range(5):
        x=(j-2)*1.76
        front(x,17.28,.27,1.12,.55,edge,.08)
        front(x,18.1,.36,.30,.79,sand,.55)
        if m.detail:
            front(x,17.57,.17,.53,.66,recess,.55)
            front(x,17.39,.33,.16,.63,cream,.55)
    if m.detail:
        for j in range(12):
            x=(j//3-1.5)*1.76+(j%3-1)*.47
            for k in range(7):
                def point(t,r):
                    return (x+r*cos(t*pi/7),F-.31,17.87+r*sin(t*pi/7))
                a,b,c,d = point(k,.22),point(k+1,.22),point(k+1,.15),point(k,.15)
                m.quad(a,b,c,d,sand)
                for u,v in [(a,b),(c,d)]:
                    m.quad(v,u,(u[0],F-.25,u[2]),(v[0],F-.25,v[2]),edge)
            front(x,17.65,.15,.15,.37,edge,.25)
    front(0,18.4,7.52,.20,.9,edge)
    block(0,F-.34,18.60,7.54,1.26,.20,cream)

    # Rear windows above the one-storey extension.
    for z in (7.18,10.33,14.2):
        for x in (-2.28,0,2.28):
            block(x,6.16,z,1.23,.11,2.14,iron)
            block(x,6.25,z+.1,1.06,.07,1.94,room_window("465967",x,6.285,z+.1))
            if m.detail:
                block(x,6.32,z+1,.99,.07,.08,edge)
                block(x,6.23,z-.13,1.43,.25,.13,sand)
