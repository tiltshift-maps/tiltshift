"""Schickel's through-block store, with the square at the negative Y end."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="The Century Building", group="building",
             at=[-73.98940202, 40.73715557], angle=-29.01895,
             replace=[[0, 0, 4, 4]], view=[-4, -27, 18, 19.48, 65, 38])

L, R, E = -14.82, 6.789, 21.642
F, J, B = -32.056, 1.371, 24.693
C = (L+R)/2
red, side = brick("b26149"), brick("956050")
clay, rust, buff = "cc7855", "884735", "dec6a9"
pale, iron, lead = "ede0c9", metal("264545"), metal("45474a")
deck, slate = "827e78", "656a75"


def opening(w, x, z, width, h, arch=False, split=False, color="52717b"):
    light = room_window(color, *w.pt(x, z))
    w.panel(x, z, width, h, iron, .065)
    w.panel(x, z+.1, width-.18, h-.2, light, .105)
    if not w.model.detail:
        return
    for dz in (.43, .75):
        w.panel(x, z+h*dz, width, .085, iron, .15)
    if split:
        w.panel(x, z, .115, h, iron, .15)
    if arch:
        for i in range(6):
            def p(j, rise):
                t = j/3-1
                return w.pt(x+t*(width/2+rise*.35), z+h+.23*(1-t*t)+rise, .14)
            w.model.tri(w.pt(x, z+h-.01, .14), p(i+1, 0), p(i, 0), iron)
            w.model.quad(p(i, 0), p(i+1, 0), p(i+1, .35), p(i, .35), rust)
        w.model.quad(w.pt(x-.125, z+h+.11, .2), w.pt(x+.125, z+h+.11, .2),
                     w.pt(x+.21, z+h+.6, .2), w.pt(x-.21, z+h+.6, .2), buff)
    else:
        w.panel(x, z+h, width+.18, .2, buff, .15)


def bow(m):
    # Two curved returns meet the broad central light.
    path = [(-2.63, 0), (-2.57, -.64), (-2.25, -1.14), (-1.8, -1.48),
            (-1.12, -1.61), (1.12, -1.61), (1.8, -1.48), (2.25, -1.14),
            (2.57, -.64), (2.63, 0)]
    def ring(k):
        return [(C+x*k, F+y*k) for x, y in path]
    m.prism(ring(.21), 11.45, 12.16, buff, False, ring(1.04))
    for z in (12.16, 16.96):
        m.prism(ring(1), z, z+1, lead)
        m.prism(ring(1.04), z+.94, z+1.18, pale)
        m.prism(ring(1), z+1.18, z+4.58, iron, False)
        m.prism(ring(1.04), z+4.58, z+4.8, buff)
        outline = ring(1)
        panes = [room_window("63838a", C+i, F-1, z) for i in (-2, 0, 2)]
        for i, (a, b) in enumerate(zip(outline, outline[1:])):
            w = m.wall(a, b)
            s = w.length/2
            w.panel(s, z+1.28, w.length-.035, 3.18, panes[0 if i<4 else 1 if i==4 else 2], .05)
            if m.detail:
                for dz in (2.66, 3.77):
                    w.panel(s, z+dz, w.length+.02, .09, iron, .1)
                if i == 4:
                    for dx in (-.6, .6):
                        w.panel(s+dx, z+1.2, .08, 3.3, iron, .11)
        for i in (0, 4, 5, 9):
            m.box(*outline[i], z, .28, .28, 4.82, buff)
    m.prism(ring(1.05), 21.76, 22.25, lead, lead, ring(.48))


def square(m):
    w = m.wall((C, F), (R, F))
    for z, h, depth, color in [(6.14,.28,.38,iron), (6.42,.35,.51,buff),
                                (12,.23,.32,buff), (17,.17,.34,clay),
                                (21.84,.18,.36,clay), (26.63,.38,.57,rust),
                                (27.01,.27,.87,pale), (27.28,.15,1.16,buff)]:
        w.box(0,z,21.6,depth,h,color,depth*.36)
    for x in (-10.28,-3.49,3.49,10.28):
        w.box(x,0,.86,.48,6.14,buff,.12)
        w.box(x,6.77,.97,.25,19.86,red,.1)
        for z in (0,4.65,6.77,11.63,16.61,24.95):
            w.box(x,z,1.03,.47,.38,buff,.18)
        if m.detail:
            for z in (1,7.25,11,16.1,25.4):
                w.panel(x,z,.57,.47,rust,.32)
                w.panel(x,z+.065,.43,.34,clay,.36)
            for dx in (-.29,0,.29):
                w.box(x+dx,17.36,.12,.22,7.58,clay,.17)
    for x, width in [(-5.36,2.76),(0,6.12),(6.89,5.9)]:
        w.panel(x,0,width,6.1,iron,.08)
        for i in range(3):
            a=x+(i-1)*width/3
            w.panel(a,.32,width/3-.15,3.93,room_window("39595b",*w.pt(a,.32)),.135)
            if m.detail:
                w.panel(a,2.93,width/3,.13,iron,.2)
                w.panel(a,1,.07,1,pale,.21)
        w.box(x,4.24,width,.81,.79,metal("175449"),.4)
    w.arch(-8.4,0,2.88,4.76,pale,.15)
    w.arch(-8.4,0,2.39,4.55,"51392c",.21)
    w.box(-8.4,4.71,3.04,.64,.55,lead,.29)
    w.panel(-8.4,0,.1,3.22,rust,.26)
    w.box(0,5.18,13.52,.47,.96,iron,.19)
    w.box(0,25.68,7.62,.67,.91,iron,.36)
    for j, z in enumerate((7.23,12.67,17.46,22.25)):
        for x in (-8.34,-5.46,5.46,8.34):
            opening(w,x,z,2.16,3.84 if not j else 3.24,j in (1,2),True)
        if j in (0,3):
            for x in ([-1.5,1.5] if not j else [-1.86,0,1.86]):
                opening(w,x,z,2.02 if not j else 1.44,3.85 if not j else 3.22,False,not j)
    if m.detail:
        for x in (-8.99,-7.58,-6.19,-4.79,4.79,6.19,7.58,8.99):
            w.box(x,25.8,1.24,.21,.73,clay,.09)
            w.arch(x,25.88,.94,.55,rust,.24)
        for i in range(-27,28):
            w.box(i*.38,26.84,.19,.29,.24,clay,.43)
        w.box(0,7.84,.84,.24,2.67,clay,.13)
        w.panel(0,8.07,.58,2.18,rust,.29)
    bow(m)


def crown(m):
    # The survey groups the gambrel into a single 36 m roof zone.
    for y,z,v,h,paint in [(F,27.3,F+2.25,33,slate),(F+2.25,33,F+5,36,"716e70")]:
        m.quad((L,y,z),(R,y,z),(R,v,h),(L,v,h),paint)
        for x in (L,R):
            m.quad((x,y,z),(x,F+5,z),(x,F+5,h),(x,v,h),side)
    m.box(C,F+2.25,32.92,21.6,.32,.22,iron)
    m.box(C,F+5,35.93,21.6,.28,.22,clay)
    w = m.wall((C,F),(R,F))
    for x in (-10.42,10.42):
        w.box(x,27.3,.69,3.1,6.4,buff,-1.5)
        w.box(x,32.7,.65,1.51,4.64,red,-3.44)
        w.box(x,37.34,.76,1.65,.33,rust,-3.44)
    for x in (-10,-3.36,3.36,10):
        w.box(x,27.43,1.43,.61,1.17,red,-.14)
        w.box(x,28.6,1.49,.7,.16,buff,-.14)
        m.column(C+x,F+.12,28.76,.22,.23,rust,8)
        m.column(C+x,F+.12,28.99,.23,.33,clay,8,.34)
        m.column(C+x,F+.12,29.32,.34,.27,clay,8,.14)
    for x in (-6.84,0,6.84):
        top=33.42 if not x else 32.72
        w.box(x,27.43,4.26,2.5,top-27.43,red,-1.25)
        w.box(x,top-.2,4.62,2.82,.23,buff,-1.15)
        for dx in ([-1.37,0,1.37] if x else [-.93,.93]):
            opening(w,x+dx,27.48,1.2 if dx==0 else .85 if x else 1.37,3.65)
            if m.detail:
                w.panel(x+dx,31.6,1.1,.63 if x else 1.22,clay,.13)
        # Upper lights sit behind the red masonry dormers.
        a=m.wall((C+x,F+1.18),(C+x+1,F+1.18))
        a.box(0,top,4.21,3.84,35.98-top,pale,-1.92)
        for dx in (-1.34,0,1.34):
            opening(a,dx,top+.11,1.09,35.62-top)
        a.box(0,35.94,4.54,4.13,.27,lead,-1.85)
        if m.detail:
            a.box(0,top+.84,4.25,.07,.08,lead,.35)
            for i in range(-9,10):
                a.panel(i*.22,top,.04,.85,lead,.35)


def eighteenth(m):
    w=m.wall((E,B),(L,B))
    span=w.length/5
    for z,h,paint in [(5.98,.55,iron),(11.95,.24,buff),(16.9,.32,rust),
                      (21.87,.2,buff),(26.43,.46,buff),(30.44,.47,lead)]:
        w.box(w.length/2,z,w.length,.53,h,paint,.21)
    for i in range(6):
        x=.43+i*(w.length-.86)/5
        w.box(x,0,.82,.34,30.44,red,.08)
        for z in (.12,5.37,16.42,26.92):
            w.box(x,z,.94,.45,.42,buff,.18)
        if m.detail:
            for j in range(5):
                w.panel(x,1+j*.89,.82,.24,buff,.29)
    for i in range(5):
        center=(i+.5)*span
        for dx in (-1.94,0,1.94):
            x=center+dx
            if i<3:
                opening(w,x,.21,1.82,5.46,False,True,"3c5456")
            for j,z in enumerate((7.13,12.57,17.56,22.47,27.32)):
                opening(w,x,z,1.41,[4.12,3.37,3.36,3.43,2.35][j],j in (1,2))
        if i>=3:
            w.box(center,0,5.7,.22,4.71,lead,.04)
            if m.detail:
                for j in range(10):
                    w.panel(center,.38+j*.42,5.62,.065,"777679",.19)
    x=span*3.5
    for z in (7,12,17,22,27):
        w.box(x,z,5.4,1.22,.19,lead,.64)
        w.box(x,z+1.12,5.4,.1,.1,lead,1.24)
        for k in range(-3,4):
            w.panel(x+k*.86,z+.19,.075,.96,lead,1.24)
        if z<27:
            for out in (.4,1.03):
                m.beam(w.pt(x-2.32,z+.16,out),w.pt(x+2.32,z+5,out),.114,lead,4)
            if m.detail:
                for j in range(1,16):
                    w.box(x-2.32+j*.29,z+j*.3125,.32,.72,.08,iron,.72)


def roofs(m):
    for x,y,w,d,h in [(-12.82,-24.94,4,4,38.6),(-12.82,-21.33,4,3.22,39.7),
                       (-12.65,22.46,4.34,4.46,36),(-13.44,16.51,2.74,4.72,34.3),
                       (-4.15,-13.42,9.08,6.64,36)]:
        base=36 if h>36 else 31.1
        m.box(x,y,base,w,d,h-base-.16,side,top=False,bottom=False)
        m.box(x,y,h-.16,w,d,.16,deck)
    m.column(-4.05,-13.37,36,1.74,2.46,"807264",14)
    m.column(-4.05,-13.37,38.46,1.84,.84,lead,14,.09)
    if m.detail:
        for z in (36.35,37.28,38.2):
            m.column(-4.05,-13.37,z,1.78,.09,iron,14)
    for x in (-3.6,-.6):
        m.box(x,12.54,31.1,2.89,3.35,1.57,"9b9991")
        m.column(x,12.54,32.67,1.15,.15,lead,10)
        m.column(x,12.54,32.82,.31,.13,"aaa69b",8)
    m.box(-8.66,6,31.1,.56,20,.37,"9a9590")
    m.box(-6.32,12.54,31.1,4.7,.56,.46,"aaa79e")
    m.box(4.48,-.54,31.1,3.7,2.84,.45,"bdbbb0")
    for x,y,w,d in [(L+.12,-2,.24,34),(R-.12,-8.5,.24,19.74),
                    (14.2,J+.12,14.86,.24),(E-.12,13,.24,23.3),
                    (5.61,B-.12,32,.24)]:
        m.box(x,y,31.1,w,d,.53,side,top=buff)


def build(m):
    m.prism([(L,F),(R,F),(R,J),(E,J),(E,B),(L,B)],0,27.3,side,False)
    m.prism([(L,F+5),(R,F+5),(R,J),(E,J),(E,B),(L,B)],27.3,31.1,side,deck)
    m.box(C,-22.705,31.1,R-L,8.702,4.9,side,top="91837a",bottom=False)
    m.box(-12.61,-17.604,31.1,4.42,1.5,4.9,side,top=deck,bottom=False)
    for x in (C-6.85,C+6.85):
        m.box(x,F-.01,6.78,6.59,.05,19.8,red)
    square(m)
    crown(m)
    eighteenth(m)
    roofs(m)
