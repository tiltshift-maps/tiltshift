"""Novare. Local X follows West Fourth, positive Y runs back to the terrace."""
from math import pi, sin, cos
from art import window, ashlar, brick, metal, glass, room_window

PLACE = dict(name="Novare", at=[-73.99997257, 40.7314908], angle=-32.81,
             group="building", replace=[[0, 0, 2, 2]], frame=420, view=[-1, -6, 10, 20.10, 51, 14])

L, R = -8.89, 8.86
A, B = -5.36, 4.59
C = (A+B)/2
F, Y, T = -14.13, -13.015, 7.30
front = [(L,F),(A,F),(A,Y),(B,Y),(B,F),(R,F)]
back = [(R,12.495),(5.35,12.495),(5.35,14.165),(-5.26,14.165),(-5.26,12.495),(L,12.495)]
stone = ashlar("d6c9b4")
cream, shade, ivory = "e5d7bf", "948474", "f5e8cf"
iron, lead = metal("38383b"), metal("737982")
red = "ae2726"
masonry = brick("835248")


def build(m):
    fine = m.detail
    box = m.box
    # A low deck across the back, with a shallow three-sided projection.
    m.prism(front+back, 0, 15, masonry, "aa9985")
    for p,q in zip([(R,T)]+back, back+[(L,T)]):
        w = m.wall(p,q)
        w.box(w.length/2,15,w.length,.14,.37,shade,-.08)
        w.box(w.length/2,15.9,w.length,.07,.07,iron,-.08)
        posts = int(w.length)+1 if fine else 2
        for i in range(posts):
            w.box((i+.5)*w.length/posts,15.37,.05,.05,.53,iron,-.08)
    for x in [-6.7,6.7]:
        box(x,11.7,15,3,.8,.48,"695244")
        box(x,11.7,15.48,2.9,.74,.46,"526447")
    box(0,10.7,15,.2,6.8,1.38,"74695f")
    for x in [-3.5,3.5]:
        box(x,10.45,15,1.8,.85,.42,"e6d5bb")
    # The modern rear has broad divided lights. The two long flanks are blind.
    def lights(x,y,z,width,h):
        paint = room_window("537080",x,y,z)
        box(x,y+.05,z,width,.11,h,iron)
        box(x,y+.12,z+.09,width-.18,.06,h-.18,paint)
        if fine:
            for u in (-.166,.166):
                box(x+u*width,y+.18,z,.065,.06,h,iron)
            box(x,y+.18,z+h*.75,width,.06,.07,iron)
            box(x,y+.1,z-.11,width+.21,.32,.11,cream)
    for z in [.65,4.2,7.8,11.4]:
        for x in [-7.1,7.1]:
            lights(x,12.495,z,2.05,2.36)
        for x in [-3.85,-1.4,1.4,3.85]:
            lights(x,14.165,z,2.18,2.36)
    for x in [-5.2,-1.86,1.86,5.2]:
        lights(x,T,15.04,3.24,2.91)

    def high(x):
        return 20.12-abs(x)*.191
    # Ease the ridge into the steeper carved street gable behind the parapets.
    throat = -7.0
    for x,start,end in [(L,T,throat),(R,throat,T)]:
        m.quad((x,start,15),(x,end,15),(x,end,high(x)),(x,start,high(x)),masonry)
        a,b = ((x,Y,17.25),(x,throat,high(x))) if x==R else ((x,throat,high(x)),(x,Y,17.25))
        m.quad((*a[:2],15),(*b[:2],15),b,a,masonry)
        box(x+(.09 if x==L else -.09),(throat+T)/2,high(x)-.2,.18,T-throat,.24,lead)
    m.quad((R,T,15),(L,T,15),(L,T,high(L)),(R,T,high(R)),masonry)
    m.tri((R,T,high(R)),(L,T,high(L)),(0,T,20.12),masonry)
    for u,v,p,q,h,k in [(L,A,L,A,17.25,17.05),(A,C,A,0,17.05,20.65),
                         (C,B,0,B,20.65,17.05),(B,R,B,R,17.05,17.25)]:
        m.quad((u,Y-.16,h),(v,Y-.16,k),(q,throat,high(q)),(p,throat,high(p)),lead)
    # Paired light courts cut through the slopes, with an extra return toward the street.
    for left,right,a,b,c in [(L,0,-6.53,-4.07,-1.85),(0,R,1.04,3.36,5.97)]:
        def roof(x,y):
            return (x,y,high(x))
        for u,v,s in [(left,a,-1.32),(a,b,-6.4 if left else -4.75),
                      (b,c,-4.75 if left else -6.4),(c,right,-1.32)]:
            m.quad(roof(u,throat),roof(v,throat),roof(v,s),roof(u,s),lead)
        m.quad(roof(left,-1.32),roof(right,-1.32),roof(right,T),roof(left,T),lead)
        hole = [(a,-1.32),(c,-1.32),(c,-6.4),(b,-6.4),(b,-4.75),(a,-4.75)] if not left else [
            (a,-1.32),(c,-1.32),(c,-4.75),(b,-4.75),(b,-6.4),(a,-6.4)]
        for p,q in zip(hole,hole[1:]+hole[:1]):
            m.quad((*p,15),(*q,15),roof(*q),roof(*p),"41424a")
            if fine:
                m.beam(roof(*p),roof(*q),.085,"aaaeb0",4)
        m.cap(hole[::-1],15.04,glass("26333e"))
    box(0,(T+throat)/2,20.06,.17,T-throat,.14,"c2c2bb")
    for y in [-1,5.8]:
        m.column(0,y,20.15,.62,.65,"52545a",10)
        m.column(0,y,20.8,.7,.22,lead,10)
    box(1.05,3.8,19.97,.68,2,.19,"bcbab2")

    # West Fourth limestone screen. The middle bay sits behind both wings.
    def slab(x,y,z,w,h,color,depth=.15,out=.08):
        box(x,y-out,z,w,depth,h,color)
    def arc(x,y,z,r,t,color,out,full=False,n=14):
        n = n if fine else 7
        def point(i,radius):
            angle = pi*i/n
            return (x+radius*cos(angle),y-out,z+radius*sin(angle))
        for i in range(n*(2 if full else 1)):
            m.quad(point(i,r),point(i,r+t),point(i+1,r+t),point(i+1,r),color)
    def opening(x,y,z,r,spring,paint):
        w = m.wall((0,y),(1,y))
        w.arch(x,z,r*2,spring-z+r,paint,.19,16 if fine else 7)
        arc(x,y,spring,r,.23,shade,.22)
        if fine:
            arc(x,y,spring,r+.22,.13,ivory,.27)
        for side in (-1,1):
            u = x+side*(r+.15)
            slab(u,y,z,.29,spring-z,cream,.23,.23)
            slab(u,y,spring-.16,.43,.18,ivory,.32,.26)
        if fine:
            arc(x,y,spring,r+.055,.065,cream,.3)
            slab(x,y,z-.1,r*2+.56,.12,ivory,.32,.23)
    def circle(x,y,z,r):
        arc(x,y,z,.001,r,glass("495361"),.22,True)
        arc(x,y,z,r,.105,shade,.26,True)
        arc(x,y,z,r+.105,.092,ivory,.28,True)
        if fine:
            for i in range(4):
                u,v = cos(i*pi/4)*r,sin(i*pi/4)*r
                m.beam((x-u,y-.3,z-v),(x+u,y-.3,z+v),.032,cream,4)
    def door(x,y,z,r):
        h = z+2.24*r
        opening(x,y,z,r,h,glass("433f41"))
        slab(x,y,z,2*r-.05,h-z,red,.055,.245)
        slab(x,y,z,.055,h-z,"602827",.055,.29)
        if fine:
            for i in [-.74,-.25,.25,.74]:
                for t,size in [(.14,.46),(.74,1.26)]:
                    slab(x+i*r,y,z+t*r,.36*r,size*r,"8e201e",.04,.29)
                    slab(x+i*r,y,z+(t+.06)*r,.28*r,(size-.12)*r,"bd3328",.04,.32)
            for a in range(1,6):
                m.beam((x,y-.27,h),(x+r*cos(pi*a/6),y-.27,h+r*sin(pi*a/6)),.034,shade,4)
            arc(x,y,h,r*.47,.045,cream,.31)
    def rake(x,y,z,half,rise,out):
        for side in [-1,1]:
            m.beam((x+half*side,y-out,z),(x,y-out,z+rise),.155,ivory,5)
            if fine:
                m.beam((x+half*side,y-out,z-.29),(x,y-out,z+rise-.29),.094,shade,4)
                n = round(half/.48)
                for i in range(n):
                    t = (i+.5)/n
                    slab(x+half*t*side,y,z+rise*(1-t)-.92,.155,.48,cream,.25,out)
                    arc(x+half*t*side,y,z+rise*(1-t)-.76,.11,.065,shade,out+.14)
    for a,b in [(L,A),(B,R)]:
        x = (a+b)/2
        slab(x,F,0,b-a,17.35,stone,1.24,-.5)
        for z,h,depth in [(0,.41,.44),(6.03,.2,.46),(6.3,.1,.34),(15.68,.18,.37),(16.15,.24,.53),(17.31,.16,.48)]:
            slab(x,F,z,b-a,h,cream,depth,.11)
        door(x,F,.19,.816)
        circle(x,F,4.68,.48)
        opening(x,F,7.52,.57,13.55,window("495967") if a==B else glass("495967"))
        if fine:
            slab(x,F,7.52,.058,6.5,shade,.08,.25)
            for z in [9,10.5,12,13.5]:
                slab(x,F,z,1.14,.055,shade,.08,.26)
            for i in range(5):
                u = x+(i-2)*.43
                slab(u,F,14.85,.16,.65,shade,.08,.18)
                slab(u,F,16.48,.17,.72,"73695e",.08,.2)
        for u in (a+.37,b-.37):
            slab(u,F,0,.68,17.6,cream,.63,.27)
            for z in [.18,5.6,5.95,16.93,17.39]:
                slab(u,F,z,.82,.19,ivory,.8,.3)
            if fine:
                slab(u,F,.74,.29,4.55,shade,.06,.607)
                slab(u,F,.74,.19,4.48,stone,.06,.65)
                slab(u,F,6.38,.32,10.48,ivory,.14,.59)
            m.column(u,F-.25,17.58,.52,.79,cream,8,upper=.37)
            m.column(u,F-.25,18.37,.37,1.76,stone,8)
            m.column(u,F-.25,20.13,.45,.2,ivory,8)
            m.column(u,F-.25,20.33,.46,2.27,cream,8,upper=.025)
            if fine:
                for off in [-.17,.17]:
                    slab(u+off,F,18.58,.076,1.39,shade,.06,.61)

    slab(C,Y,0,B-A,17.05,stone,.2,.06)
    for sign in [-1,1]:
        x = C+sign*(B-A)/2
        m.tri((C,Y-.16,20.65),(min(x,C),Y-.16,17.05),(max(x,C),Y-.16,17.05),stone)
    rake(C,Y,17.05,(B-A)/2,3.6,.31)
    for z,h in [(5.91,.2),(6.24,.12)]:
        slab(C,Y,z,B-A,h,cream,.39,.2)
    opening(C,Y,7.21,2.12,13.18,glass("405063"))
    for i in range(4):
        x = C+(i-1.5)*1.045
        slab(x,Y,7.24,.99,5.81,room_window("516277",x,Y,7.24),.04,.24)
        if fine:
            for z in [8.4,9.64,10.88,12.12]:
                slab(x,Y,z,1,.045,iron,.04,.3)
            arc(x,Y,12.65,.46,.05,cream,.32)
    for i in [-1,0,1]:
        slab(C+i*1.045,Y,7.2,.085,6.05,cream,.085,.32)
    for i in [-1,1]:
        arc(C+i*1.045,Y,13.18,.98,.093,cream,.33)
    circle(C,Y,14.51,.48)
    # Projecting gabled porch and iron-divided flight.
    P = F-.19
    slab(C,P,1.55,4.38,4.51,stone,1.39,-.64)
    m.tri((C-2.19,P-.06,6.06),(C+2.19,P-.06,6.06),(C,P-.06,8.11),stone)
    for u,v,h,k in [(C-2.19,C,6.06,8.11),(C,C+2.19,8.11,6.06)]:
        m.quad((u,P-.06,h),(v,P-.06,k),(v,Y-.18,k),(u,Y-.18,h),lead)
    rake(C,P,6.06,2.19,2.05,.25)
    circle(C,P,6.65,.25)
    door(C,P,1.55,1.31)
    for side in [-1,1]:
        x = C+1.99*side
        slab(x,P,1.55,.34,4.98,ivory,.46,.19)
        m.column(x,P-.19,6.53,.29,.57,cream,4,upper=.025)
    for i in range(10):
        box(C,P-.23-i*.278,0,3.62,.29,1.55-i*.155,cream)
    for x in [C-1.77,C,C+1.77]:
        m.beam((x,P-.2,2.36),(x,P-2.81,.94),.057,iron,5)
        for i in range(10 if fine else 4):
            t = i/(9 if fine else 3)
            box(x,P-.2-2.61*t,1.36-1.42*t,.052,.052,1.0,iron)
