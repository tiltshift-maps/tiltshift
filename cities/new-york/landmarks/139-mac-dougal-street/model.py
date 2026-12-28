"""Wilf Hall. Local x runs from the Playhouse to the law school entrance."""
from math import cos, sin, tau
from art import brick, glass, metal, room_window

PLACE = dict(name="Wilf Hall and Provincetown Playhouse", group="building",
             at=[-74.00003487, 40.73089742], angle=56.93538,
             replace=[[0, 0, 4, 4]], view=[0, -8, 12, 19.87, 41, -62])

# NYC plan divided along the translated roof breaks. The return wraps a court.
A, B = (-14.767, -13.656), (14.7, -13.66)
C, D = (14.702, -5.367), (15.239, 4.689)
E, F = (15.212, 12.175), (-1.983, 12.111)
G, H = (-2.01, 19.612), (-7.608, 19.591)
I, J = (-7.576, 10.706), (-14.663, 10.68)
K = (-14.763, 1.013)
L, R = (-14.766, -7.02), (14.701, -6.84)
P, Q = (-8.39, 10.703), (-8.39, 3.94)
T, U, V = (9.43, 3.97), (9.43, -5.14), (14.714, -5.14)
W = (15.201, 4.0)
iron, zinc = metal("434347"), metal("acaaa3")
cream, terra = "eee2c9", "bf7058"
masonry = brick("a65543")


def build(m):
    # Open the street wall for the recessed bays.
    for a, b, h in [(B,R,21),(R,C,24.5),(C,V,24.5),(V,W,27.8),
                    (W,D,7.6),(D,E,7.6),(E,F,7.6),(F,G,7.6),
                    (G,H,7.6),(H,I,7.6),(I,P,7.6),(P,J,24.5),
                    (J,K,24.5),(K,L,24.5),(L,A,21)]:
        m.quad((*a,0), (*b,0), (*b,h), (*a,h), brick("985341"))
    m.cap([A,B,R,L],21,"cfc7b8")
    m.cap([L,R,C,V,U,T,Q,P,J,K],24.5,"525745")
    m.cap([U,V,W,T],27.8,"c9c4b9")
    m.cap([Q,T,W,D,E,F,G,H,I,P],7.6,"77795a")
    for a,b,z,h,n in [(L,R,21,24.5,14),(T,Q,7.6,24.5,9),
                      (Q,P,7.6,24.5,3),(U,V,24.5,27.8,0),
                      (T,U,24.5,27.8,0),(W,T,7.6,27.8,0)]:
        w=m.wall(a,b)
        w.panel(w.length/2,z,w.length,h-z,metal("626463") if not n or a==L else masonry,0)
        if n:
            for j in range(n):
                x=w.length*(j+.5)/n
                for base in ([21.24] if a==L else [8.1,11.42,14.74,18.06,21.38]):
                    pane=room_window("607580",*w.pt(x,base))
                    w.panel(x,base,1.75 if a==L else 1.38,2.34,pane,.055)
                    if m.detail:
                        w.panel(x,base+1.17,1.75 if a==L else 1.38,.075,iron,.1)
                        w.box(x,base-.09,1.76,.17,.1,zinc,.06)
        elif m.detail:
            for j in range(10):
                w.panel(w.length/2,24.92+j*.21,w.length-.48,.105,iron,.055)
    for a,b,z in [(L,R,24.5),(T,Q,24.5),(Q,P,24.5),(P,J,24.5),
                  (J,K,24.5),(K,L,24.5),(T,U,24.5),(Q,W,7.6),
                  (E,F,7.6),(F,G,7.6),(G,H,7.6),(H,I,7.6),(I,P,7.6),
                  (W,E,7.6),(U,V,27.8),(V,W,27.8),(W,T,27.8),(T,U,27.8)]:
        w=m.wall(a,b)
        w.box(w.length/2,z-.03,w.length,.22,.03 if z==27.8 else .33,zinc,-.12)
    # Paving around the planted strip and rail on the sixth-floor terrace.
    m.box(0,-10.16,21,18,2.55,.14,"777557")
    m.box(0,-10.16,21.14,17.55,2.16,.09,"526641")
    for x in (-12,12):
        m.box(x,-10.22,21,4.2,4.3,.09,"948778")
    m.box(0,-13.29,21,29.32,.09,1.02,glass("768489"))
    m.box(0,-13.29,22.02,29.32,.11,.08,iron)
    for x in (-5,1):
        m.box(x,-1,24.5,1,.98,.21,"bab6aa")
        m.box(x,-1,24.71,.7,.68,.06,glass("85989c"))
    if m.detail:
        for i in range(23):
            m.box((i-11)*1.32,-13.37,21,.065,.065,1.04,iron)
        for i in range(5):
            m.box(-7+i*3.5,-10.18,21.23,2.35,1.68,.06,"667344")
        for x in (-12.4,-11.4):
            m.box(x,-8,21,.8,1.16,.64,zinc)
            m.column(x,-8,21.64,.31,.08,iron,10)
    street(m)


def street(m):
    w=m.wall(A,B)
    step=w.length/4
    for i in range(4):
        x=step*(i+.5)
        width=step-.24
        if i in (0,3):
            w.box(x+(-1 if i==0 else 1)*(step/2-.06),0,.12,.24,21,masonry,-.12)
        if i:
            w.panel(step*i,0,.26,21,glass("36404a"),-.19)
            if m.detail:
                for z in (2,5,8,11,14,17,20):
                    w.panel(step*i,z,.26,.1,zinc,-.12)
        for sign in (-1,1):
            a=x+sign*width/2
            w.box(a-sign*.06,0,.12,.24,21,masonry,-.12)
        w.box(x,20.51,width,.55,.32,iron,.06)
        w.box(x,20.83,width,.85,.17,zinc,.13)
        if m.detail:
            w.box(x,20.65,width,.74,.08,"918a83",.08)
            for j in range(12):
                w.box(x+(j-5.5)*.55,4.93,.1,.13,.18,"733c32",.02)
        # Each brick panel has three real openings across, with deep reveals.
        bottom=5.24 if i in (0,3) else 0
        for sill,h in [( .31,1.39),(2.67,2.04),(5.93,2.19),(9.55,2.19),
                       (13.17,2.19),(16.79,2.19)]:
            if sill<bottom:
                continue
            w.box(x,bottom,width-.24,.24,sill-bottom,masonry,-.12)
            edge=x-width/2+.12
            for j in (-1,0,1):
                s=x+j*2.12
                left=s-.65
                w.box((edge+left)/2,sill,left-edge,.24,h,masonry,-.12)
                edge=s+.65
                w.panel(s,sill,1.32,h,iron,-.21)
                color=("637886","506371","809095")[(i+j+int(sill))%3]
                w.panel(s,sill+.07,1.17,h-.14,room_window(color,*w.pt(s,sill+h/2)),-.17)
                if m.detail:
                    w.panel(s,sill+.06,.045,h-.12,zinc,-.113)
                    w.panel(s,sill+h*.5,1.22,.085,iron,-.095)
                    w.box(s,sill+h,1.47,.32,.18,terra,-.09)
                    w.box(s,sill-.085,1.39,.36,.095,terra,-.08)
            end=x+width/2-.12
            w.box((end+edge)/2,sill,end-edge,.24,h,masonry,-.12)
            bottom=sill+h
        w.box(x,bottom,width-.24,.24,20.54-bottom,masonry,-.12)
        w.box(x,5.18,width,.28,.105,"823f33",-.08)
        if i in (0,3):
            entrance(m,w,x,width,i==0)
        else:
            w.panel(x,0,width,.25,iron,.05)


def entrance(m,w,x,width,theatre):
    w.box(x,0,width-.24,.24,5.24,brick("7e4435") if theatre else masonry,-.12)
    trim=cream if theatre else iron
    w.panel(x,0,3.54,2.96,trim,.055)
    for j in (-1,1):
        for dx,b in ((.51,.92),(1.32,.46)):
            w.panel(x+j*dx,.2,b,2.42,glass("344549"),.106)
        if m.detail:
            w.box(x+j*.11,.86,.043,.1,.81,zinc,.15)
    if theatre:
        for j in (-1,1):
            for r,out,tint in [(.43,.09,cream),(.331,.13,glass("42525a"))]:
                for k in range(16):
                    def pt(t):
                        return w.pt(x+j*2.47+r*cos(t),2.18+r*sin(t),out)
                    m.tri(w.pt(x+j*2.47,2.18,out),pt(tau*k/16),pt(tau*(k+1)/16),tint)
            w.box(x+j*1.7,0,.17,.21,2.93,cream,.11)
        w.box(x,2.89,3.62,.26,.14,cream,.12)
        w.box(x,3.71,5.65,.94,.3,cream,.44)
        if m.detail:
            w.box(x,3.83,5.68,1,.05,"b19b83",.45)
            for i in range(5):
                w.box(x+(i-2)*1.01,3.63,.16,.17,.08,"f4dfae",.58)
    else:
        for j in (-1,0,1):
            s=x+j*2.1
            w.panel(s,3.48,2.06 if not j else 1.22,1.31,glass("506270"),.08)
            if j:
                w.panel(x+j*2.57,.12,1.09,2.95,glass("40515a"),.08)
        w.box(x,3.08,6.62,3.32,.34,iron,1.62)
        w.box(x,3.17,6.7,3.38,.22,zinc,1.64)
