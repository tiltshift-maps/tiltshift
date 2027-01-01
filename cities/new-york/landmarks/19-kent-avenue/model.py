"""25 Kent. Local x runs from Kent to Wythe, y from N 12th to N 13th."""
from math import cos, sin, radians
from art import brick, glass, metal, room_window, pavers, window

PLACE = dict(name="25 Kent", group="building", at=[-73.95781607, 40.72295869],
             angle=-39.12, replace=[[0, 0, 4, 4]], view=[0, 0, 19, 17.95, 63, 163])

# Projected NYC perimeter, starting at the Wythe mouth of the breezeway.
c, s = cos(radians(39.12)), sin(radians(39.12))
A,B,C,D,E,F,G,H,I,J,K,L = [(x*c-y*s, x*s+y*c) for x,y in [
    (32.29,-16.47),(24.43,-25.82),(30.70,-30.67),(14.87,-50.26),
    (-65.56,15.12),(-49.55,34.82),(-29.59,18.48),(-21.33,27.68),
    (-27.60,33.45),(-13.76,49.68),(66.34,-15.43),(52.11,-32.94)]]
clay = brick("a45942")
iron = metal("353738")
deck = pavers("cbbda9")
zline = [0, 6.6, 11.2, 15.8, 20.4, 25, 29.6, 34.2, 39.6]


def facade(m, w, floor, count, end=False, service=False):
    z, high = zline[floor:floor+2]
    pitch = (w.length - (1 if end else 1.3))/count
    mid = w.length/2
    if end:
        w.panel(mid, z, w.length-1, high-z-(1.1 if floor==7 else 0),
                glass("435964"), .055)
    for j in range(count):
        x = mid + (j-(count-1)/2)*pitch
        sill = z + (.15 if not floor or end else .48)
        height = (high-sill-(1.35 if floor==7 else .65)) if floor else 4.6
        width = pitch - (.12 if end else 1.1 if not floor else .77)
        tint = ("6993a4" if end else "486575" if floor else "39505b")
        pane = room_window(tint, *w.pt(x,sill))
        if service and j in (2,3):
            pane = iron
        w.panel(x, sill, width, height, pane, .115 if end else .065)
        # Keep the luminous outline of occupied shop arches at both scales.
        if not floor and not end and (m.detail or pane == window(tint)):
            spring = sill+height
            def head(t):
                return w.pt(x+width*t/2, spring+.82*(1-t*t), .065)
            for t in (-1,-.5):
                m.quad(head(t), head(-t), head(-t-.5), head(t+.5), pane)
        if not m.detail:
            continue
        if not floor:
            if not end:
                w.panel(x,spring-.16,width,.16,iron,.14)
            for k in range(1,6):
                w.panel(x+width*(k/6-.5),sill,.11,height,iron,.19)
            for h in (.05,3.05):
                w.panel(x,sill+h,width,.18,iron,.16)
            if j==count//2 and not service:
                w.box(x,3.32,min(5,width),1.65,.22,iron,.8)
                for sign in (-1,1):
                    w.panel(x+sign*.13,.95,.055,1.2,"d4b58c",.23)
        elif end:
            w.panel(x,sill,.125,height,iron,.24)
        else:
            # Dark jamb and head on the deep brick reveals.
            w.panel(x-width/2+.10,sill,.20,height,iron,.13)
            w.panel(x,sill+height-.12,width,.12,iron,.14)
    if m.detail and end and floor:
        w.panel(mid,z-.03,w.length-1,.10,"afbac0",.16)


def wing(m, north):
    # Opposite wings are staggered a plaza apart. The alternating recesses
    # leave terraces and projecting soffits on the two long street fronts.
    a,b,d,e = (K,J,I,L) if north else (E,D,C,F)
    inside = [A,H] if north else [G,B]
    sign = -1 if north else 1
    setbacks = [0,2.6,0,3.9,2.5,2.5,6,5]
    for f, inset in enumerate(setbacks):
        def shift(p,q,amount=inset):
            u = amount/abs(q[1]-p[1])
            return tuple(x+(y-x)*u for x,y in zip(p,q))
        left,right = shift(a,e),shift(b,d)
        ring = [left,right,d,*reversed(inside),e]
        lo,hi = zline[f:f+2]
        m.sides(ring,lo,ring,hi,clay)
        if f==7:
            m.cap(ring,hi,deck)
            if m.detail:
                for p,q in ((left,right),(right,d),(e,left)):
                    rim = m.wall(p,q)
                    rim.box(rim.length/2,hi,rim.length,.28,.34,clay,-.15,top="ab9380")
                    rim.box(rim.length/2,hi+.86,rim.length,.095,.10,iron,-.45)
                    for j in range(round(rim.length/3)):
                        rim.panel((j+.5)*rim.length/round(rim.length/3),hi,.11,.91,iron,-.45)
        elif inset!=setbacks[f+1]:
            delta = sign*(setbacks[f+1]-inset)
            # Follow the surveyed end lines also at the lip of each step.
            p,q = shift(a,e,setbacks[f+1]),shift(b,d,setbacks[f+1])
            m.quad((*left,hi),(*right,hi),(*q,hi),(*p,hi),
                   deck if delta*sign>0 else "704736")
            if m.detail and delta*sign>0:
                rail = m.wall(left,right)
                rail.panel(rail.length/2,hi,rail.length,1,glass("62757a"),-.15)
                rail.box(rail.length/2,hi+1,rail.length,.12,.11,iron,-.15)
        facade(m,m.wall(left,right),f,44 if f else 11,service=north and not f)
        for start,stop in [(right,d),(e,left)]:
            facade(m,m.wall(start,stop),f,round(abs(start[1]-stop[1])/2.85) if f else 4,True)
        for start,stop,n in [(d,inside[1],3),(inside[0],e,10)]:
            facade(m,m.wall(start,stop),f,n if f else max(1,n//3))
        if not f:
            facade(m,m.wall(inside[1],inside[0]),0,8)


def build(m):
    for north in (False,True):
        wing(m,north)
    # Skylit connector with inclined curtain walls above an open passage.
    def throat(t):
        return [(x+(u-x)*t/7,y+(v-y)*t/7)
                for (x,y),(u,v) in [(G,B),(B,G),(A,H),(H,A)]]
    low,top = throat(0),throat(1)
    m.cap(low[::-1],6.6,"81553f")
    m.cap(top,39.6,deck)
    for i in (1,3):
        def point(u,z):
            r = throat((z-6.6)/33)
            return (*(a+(b-a)*u for a,b in zip(r[i],r[(i+1)%4])),z)
        for z,h in zip(zline[1:],zline[2:]):
            for k in range(6):
                a,b=k/6,(k+1)/6
                m.quad(point(a,z),point(b,z),point(b,h),point(a,h),
                       room_window("385765",*point(a,z)))
            if m.detail:
                m.beam(point(0,z),point(1,z),.09,iron)
        if m.detail:
            for k in range(1,6):
                m.beam(point(k/6,6.6),point(k/6,39.6),.09,iron)
    # Split plant rooms, central screened fan well and low satellite runs.
    for x,y,w,d,h in [(-12,1,14,21,7.0344),(0,2,9,12,4.7),
                      (11,-8,22,4,4.1),(-39,-14,20,5,3.6),(37,14,16,5,3.6)]:
        m.box(x,y,39.6,w,d,h,"948978",top="c5c1b7",bottom=False)
        if m.detail:
            if h<7:
                for k in (-1,0,1):
                    m.box(x+k*w*.29,y,39.6+h,2,2,.46,metal("777673"),bottom=False)
            else:
                m.box(x,y,39.6+h-1.1,w+.12,d+.12,.95,"aca491")
                for side in (-1,1):
                    for j in range(5):
                        m.box(x+side*w/2,y-4,41+j*.72,.22,9,.55,iron)
            for side in (-1,1):
                m.box(x,y+side*d/2,39.95,w*.72,.15,h-.7,metal("605d55"))
    m.box(12,2,39.6,13,13,2.9,"756e63",top="413f39",bottom=False)
    m.box(13,2,42.5,5,11,1.1,"a7a79d",bottom=False)
    if m.detail:
        for y in (-1.5,2,5.5):
            m.column(13,y,43.6,1.48,.18,iron,12)
            m.column(13,y,43.78,.44,.16,"bebcb3",8)
        for x in (-21,21):
            m.box(x,0 if x<0 else 1,39.6,6,3,.5,"90908b",top=glass("536b78"))
