"""Spingler Building. X faces Union Square, Y runs toward 15th Street."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="Spingler Building", at=[-73.99177794, 40.73569225],
             group="building", angle=-29.012, view=[9,-3,21,19.45,63,-52],
             replace=[[0,0,3,3]], detail=62)

sand = brick("d8a56c")
ivory = "efe2ca"
cast = metal("abaea5")
shadow = "756658"
iron = metal("433d39")
rail = metal("786c5d")
roof = "aca9a2"
# Outer walls include the little return against the Lincoln Building.
outline = [(20.94,-15.5),(20.94,9.3),(-8.16,9.3),(-8.13,4.6),
           (-13.36,4.63),(-13.31,9.31),(-33.06,9.30),(-33.07,2.43),
           (-15.9,2.43),(-13.59,.64),(-13.59,-8.75),(-2.83,-8.75),
           (-2.83,-14.43),(9.47,-14.37),(14,-14.43),(18.93,-14.41),(18.89,-15.5)]


def roofscape(m):
    m.prism(outline,0,38.5,brick("9f6950"),roof)
    m.prism(outline[2:6][::-1],0,11,brick("98664e"),"837b70")
    for i in range(1,len(outline)):
        w=m.wall(outline[i],outline[(i+1)%len(outline)])
        w.box(w.length/2,38.49,w.length,.2,.43,"98624b",-.11,ivory)
        # Windows only along the exposed returns and the low courtyard.
        if i not in (1,2,3,4,5,7,8,9,10,11):
            continue
        start=7 if i==1 else 0
        count=int((w.length-start)/2.6)
        for j in range(count):
            s=start+(w.length-start)*(j+.5)/count
            for z in (12,16.4,20.8,25.2,29.6,34):
                tint=room_window("53616a",*w.pt(s,z))
                w.panel(s,z,1.32,2.73,tint)
                if m.detail:
                    w.panel(s,z+1.68,1.36,.12,iron,.08)
                    w.box(s,z-.14,1.6,.22,.15,"cfbba3")
    m.prism([(-2.6,-4.98),(12.34,-4.98),(12.33,-.2),(-2.58,-.25)],
            38.5,41.95,brick("895e49"),"d6d1c5")
    m.box(4.86,-2.6,41.72,15.16,5,.23,shadow)
    m.box(4.86,-2.6,41.95,14.99,4.85,.05,"d6d1c5")
    for x,y,z in [(-9,-7,38.5),(-11,1,38.5),(15,-12,38.5)]:
        m.box(x,y,z,2.3,1.6,1.05,metal("787470"),top="bbb9ae")
        for dx in (-.52,.52):
            m.column(x+dx,y,z+1.05,.43,.12,iron,8)
    if m.detail:
        for x in range(1,12,2):
            m.box(x,-5,39.25,1.4,.14,1.7,iron)
            for k in range(5):
                m.box(x,-5.1,39.4+k*.31,1.4,.08,.09,cast)


def arc(m,w,s,z,r,width,out,color,n=14):
    def p(i,d):
        return w.pt(s+d*cos(pi*i/n),z+d*sin(pi*i/n),out)
    for i in range(n):
        m.quad(p(i,r),p(i,r+width),p(i+1,r+width),p(i+1,r),color)


def facade(m,w):
    w.panel(12.4,0,24.8,11.5,"ded4c4")
    w.panel(12.4,11.5,24.8,22.1,sand)
    w.panel(12.4,33.6,24.8,4.9,"ddd9c9")
    w.panel(12.4,0,24.8,1.15,"68483a",.08)
    for z,h,d,c in [(10.3,.6,.27,ivory),(10.9,.26,.53,shadow),(11.16,.34,.7,ivory),
                    (15.16,.26,.35,cast),(15.42,.32,.46,ivory),(33.46,.27,.35,cast),
                    (36.43,.22,.4,ivory),(37.32,.5,.55,cast),(37.82,.44,.83,shadow),
                    (38.26,.42,1.07,ivory),(38.68,.28,1.18,cast)]:
        w.box(12.4,z,14.88 if z>=37.32 else 24.8,d,h,c,d/2)
        if z>=37.32:
            for end in (2.48,22.32):
                w.box(end,z+.25,4.96,d+.21,h,c,d/2+.105)
    if m.detail:
        for i in range(36):
            w.box(.5+i*.68,38.06 if i<7 or i>=29 else 37.82,.3,.7,.4,ivory,.54)
        for i in range(5):
            w.panel(12.4,11.82+i*.69,24.8,.16,ivory,.08)
    for i in range(5):
        s=2.48+4.96*i
        outer=i in (0,4)
        if i!=2:
            w.panel(s,.13,3.72,5.5,iron,.12)
            for u in (-.85,.85):
                w.panel(s+u,.29,1.59,2.96,glass("344853"),.16)
            w.box(s,3.27,3.86,.49,2.44,"ac2924",.31)
        else:
            w.arch(s,.08,2.88,5.5,iron,.16)
            arc(m,w,s,4.14,1.44,.23,.25,ivory)
            for u in (-1,1):
                x,y=w.xy(s+u*1.78,.45)
                m.column(x,y,.63,.28,3.95,"ac7959",10)
                for z,h,c in [(0,.78,"614230"),(4.56,.34,ivory)]:
                    w.box(s+u*1.78,z,.78,.84,h,c,.4)
                w.panel(s+u*.57,.15,1.04,3.4,glass("443c36"),.21)
            w.box(s,5.62,4.38,.74,.76,ivory,.38)
        for j,z in enumerate([6.93,11.63,15.86,20.27,24.68,29.09,33.86]):
            height=[3.17,3.04,3.17,3.17,3.17,3.9,2.4][j]
            tint=room_window("506477" if (i+j)%3 else "657787",*w.pt(s,z))
            span=3.16 if outer else 3.66
            if j==5 and not outer:
                w.arch(s,z,span,height,tint,.16)
                arc(m,w,s,z+height-span/2,span/2,.49,.23,ivory)
                arc(m,w,s,z+height-span/2,span/2+.12,.11,.27,cast)
                w.panel(s,z,.2,height,iron,.3)
            else:
                for u in (-1,1):
                    a=s+u*span*.26
                    width=span*.45
                    if j==5:
                        w.arch(a,z,width,3.21,tint,.15)
                        arc(m,w,a,z+3.21-width/2,width/2,.15,.2,shadow,8)
                        w.box(a,z+3.17,.23,.22,.36,ivory,.22)
                    else:
                        w.panel(a,z,width,height,tint,.15)
                if not outer or j in (0,1,6):
                    w.panel(s,z,.17,height,iron if j!=1 else ivory,.22)
            w.panel(s,z-.13,span+.12,.15,ivory,.21)
            if m.detail:
                for u in (-1,1):
                    w.panel(s+u*span*.26,z+height*.59,span*.46,.105,iron,.26)
                if j!=5:
                    w.box(s,z+height,span+.16,.21,.15,shadow,.15)
                    for u in (-1,1):
                        w.box(s+u*span/2,z,.13,.21,height,iron,.13)
            if (j in (3,4,5) and not outer) or j==0 or j==6:
                low=36.72 if j==6 else z-1.05
                w.panel(s,low,span,.82,cast,.15)
                if m.detail:
                    w.panel(s,low+.11,span-.26,.6,"87857a",.18)
                    for k in range(-2,3):
                        a=s+k*.55
                        m.quad(w.pt(a,low+.12,.22),w.pt(a+.27,low+.4,.22),
                               w.pt(a,low+.68,.22),w.pt(a-.27,low+.4,.22),ivory)
    for a in (5,9.94,14.86,19.8):
        w.box(a,6.16,.94,.38,4.14,ivory,.22)
        w.box(a,15.75,.84,.33,15.24,sand,.2)
        w.box(a,30.85,1.1,.49,.52,ivory,.23)
        w.box(a,33.75,.72,.38,2.68,cast,.2)


def escape(m,w):
    decks=[6.58,11.53,15.82,20.23,24.64,29.05,33.82]
    for k,z in enumerate(decks):
        w.box(12.4,z,4.62,1.29,.13,rail,1)
        w.box(12.4,z+1.1,4.62,.08,.08,rail,1.62)
        for j in range(17 if m.detail else 3):
            w.box(10.12+j*(.285 if m.detail else 2.28),z+.13,.052,.06,.97,rail,1.62)
        if m.detail:
            for a in (10.12,14.68):
                w.box(a,z+1.1,.08,1.3,.08,rail,1)
        if k:
            bottom=decks[k-1]
            for d in (.62,1.34):
                m.beam(w.pt(11.06,bottom+.14,d),w.pt(13.74,z,d),.092,rail,4)
            if m.detail:
                for j in range(1,14):
                    w.box(11.06+2.68*j/14,bottom+(z-bottom)*j/14,.23,.79,.065,rail,1)
    if m.detail:
        for a in (14.04,14.64):
            w.box(a,3.45,.06,.07,4.23,rail,1.71)
        for j in range(10):
            w.box(14.34,3.52+j*.32,.6,.06,.05,rail,1.71)


def build(m):
    roofscape(m)
    street=m.wall(*outline[:2])
    facade(m,street)
    escape(m,street)
