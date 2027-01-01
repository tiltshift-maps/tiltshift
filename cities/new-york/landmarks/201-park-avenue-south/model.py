"""Former Germania Life tower. Local X runs along East 17th."""
from art import ashlar, brick, metal, room_window, glass, shingle

PLACE = dict(name="W New York – Union Square", at=[-73.98854612, 40.736583],
             angle=-28.97, group="building", replace=[[0, 0, 4, 4]],
             view=[0, 0, 48, 17.95, 61, 66])

plan = [(-17.56,-11.77), (17.669,-11.764), (17.656,13.158), (4.82,13.16),
        (4.82,5.10), (-3.45,5.10), (-3.45,13.15), (-17.56,13.15)]
deck = [(-15.84,-9.03), (14.38,-9.02), (14.38,13.16), *plan[3:7], (-15.84,13.15)]
stone = ashlar("d7c9b3")
trim, sill, reveal = "f1dfbf", "b39c80", "64554c"
iron = metal("48424a")
slate = shingle("ab513d")


def centers(c, n, step):
    return [c + (i-(n-1)/2)*step for i in range(n)]


def build(m):
    walls = m.walls(plan)
    for i,w in enumerate(walls):
        paint = stone if i in (0,1,7) else brick("bda789")
        m.quad(w.pt(0,0),w.pt(w.length,0),w.pt(w.length,72),w.pt(0,72),paint)
        if i in (0,1,7):
            frontage(m,w,i)
        else:
            for j in range(13):
                z = 19.65+j*3.76
                for s in centers(w.length/2,4 if w.length>10 else 2,2.85):
                    pane(m,w,s,z,1.24,2.26,.06)
    for i,w in enumerate(walls):
        a,b = deck[i],deck[(i+1)%8]
        m.quad((*w.a,72),(*w.b,72),(*b,85.7),(*a,85.7),
               slate if i in (0,1,7) else brick("b69b7c"))
        if i in (0,1,7):
            dormers(m,w,i)
            m.beam((*w.a,72),(*a,85.8),.28,iron,6)
    m.cap(deck,85.7,"938e84")
    for w in m.walls(deck):
        w.box(w.length/2,85.55,w.length,.32,.5,iron)
    roof(m)


def pane(m,w,s,z,width,height,d):
    paint = room_window("405366",*w.pt(s,z))
    if m.detail:
        w.panel(s,z-.1,width+.23,height+.2,reveal,d-.035)
        w.panel(s,z+height*.54,width,.095,iron,d+.035)
    w.panel(s,z,width,height,paint,d)


def frontage(m,w,i):
    n = 5 if i==0 else 3
    mid = w.length/2
    bays = centers(mid,n,6.84 if n==5 else 7.8)
    for z,h,d,color in [(14.3,.52,.71,sill),(14.82,.26,.88,trim),
                        (62.95,.42,.46,sill),(63.37,.17,.56,trim),
                        (67.42,.45,.35,iron),(71.57,.48,.72,trim)]:
        # Return the low cornice only along the exposed wall before the annex.
        if i==1 and z<14.9:
            exposed = 3.04
            w.box(exposed/2-d/4,z,exposed+d/2,d,h,color)
        else:
            w.box(mid,z,w.length+d,d,h,color)
    if i!=1:
        base(m,w,bays,i)
    for j in range(14):
        z = 15.87+j*3.94+(0.5 if j>=12 else 0)
        for k,c in enumerate(bays):
            inside = 0<k<n-1
            count = 3 if inside and n==3 else 2
            xs = centers(c,count,2.54)
            for s in xs:
                pane(m,w,s,z,1.48 if inside else 1.31,2.62,.09)
            if inside and j<11:
                span = xs[-1]-xs[0]+2.1
                if not m.detail:
                    w.panel(c,z-.31,span,.24,sill,.12)
                else:
                    w.box(c,z-.31,span,.46,.24,sill)
                if m.detail:
                    w.panel(c,z-.12,span+.16,.12,trim,.26)
                    for s in centers(c,count-1,2.54):
                        w.panel(s,z,.35,2.57,trim,.055)
                        for h in (.22,2.31):
                            w.panel(s,z+h,.52,.13,sill,.1)
        if m.detail and j<12:
            w.panel(mid,z-.68,w.length,.064,sill,.04)
            for end in (.74,w.length-.74):
                for h in range(5):
                    w.panel(end,z+h*.59,1.46,.065,sill,.06)
    for c in [1.05,w.length-1.05]+[(a+b)/2 for a,b in zip(bays,bays[1:])]:
        if m.detail:
            w.box(c,63.58,1.37,.35,3.68,trim)
        else:
            w.panel(c,63.58,1.37,3.68,trim,.12)
        if m.detail:
            w.panel(c,63.83,1.1,3.16,sill,.2)
            m.quad(w.pt(c,64,.23),w.pt(c+.48,65.7,.23),
                   w.pt(c,66.92,.23),w.pt(c-.48,65.7,.23),trim)
    if m.detail:
        for c in centers(mid,int(w.length),1):
            w.box(c,71.23,.32,.55,.34,sill)


def base(m,w,bays,i):
    mid=w.length/2
    w.box(mid,0,w.length,.25,.52,"834f42")
    w.box(mid,5.46,w.length+.42,.65,.42,sill)
    w.box(mid,16.03,w.length-.35,.48,.21,trim,.5)
    if m.detail:
        for j in range(18):
            w.panel(mid,.68+.76*j,w.length,.095,reveal,.045)
    posts = centers(mid,int(w.length*2)-2,.5)
    # Both ends bear on the projecting stone course even at overview scale.
    for c in posts if m.detail else (posts[0],posts[-1]):
        w.box(c,15.08,.16,.17,.95,trim,.49)
    for k,c in enumerate(bays):
        entry = i==7 and k==0
        for z,width,h in [(.3,4.95,4.85),(6.46,3.54,7.14)]:
            if z>6 and k in (0,len(bays)-1):
                for s in centers(c,2,2.54):
                    pane(m,w,s,6.54,1.38,2.72,.13)
                    pane(m,w,s,10.83,1.38,2.56,.13)
                    if m.detail:
                        w.arch(s,9.28,1.98,1.07,trim,.15,6)
                        w.arch(s,9.3,1.55,.84,sill,.18,6)
                continue
            if m.detail:
                w.arch(c,z,width+.52,h+.29,sill,.08,10)
                w.box(c,z+h-.1,.59,.58,.65,trim)
                for x in centers(c,3,width*.24):
                    w.panel(x,z,.12,h-.67,iron,.21)
                w.panel(c,z+h-width/2,width,.16,iron,.22)
            w.arch(c,z,width,h,room_window("354454",*w.pt(c,z)),.15,8)
        if entry:
            w.box(c,3.48,5.9,2.52,.3,iron,1.16)
            w.panel(c,.12,3.3,3.26,glass("776451"),.27)
            for x in centers(c,3,1.58):
                w.box(x,.1,.13,.15,3.36,iron,.36)


def dormers(m,w,i):
    long = i==0
    mid=w.length/2
    for row,(z,h) in enumerate([(72.25,2.32),(76.22,2.16),(79.98,2.17),(83.29,1.96)]):
        # Vertical fronts cut through the sloping tile skin.
        slope = (.2,.239,.126)[i if i!=7 else 2]
        d = .16-(z-72)*slope
        if row<2:
            groups = list(zip(centers(mid,5 if long else 3,6.36 if long else 7.08),
                              [2-row]+[3]*(3 if long else 1)+[2-row]))
        elif row==2:
            groups = [(c,1) for c in centers(mid,10,2.96)] if long else [
                (mid+x,3 if x==0 else 1) for x in (-8.55,-5.63,0,5.63,8.55)]
        else:
            groups = [(c,1) for c in centers(mid,8 if long else 5,3.48)]
        for c,n in groups:
            pale = row<2 or n==3
            color = trim if pale else iron
            width = n*1.64+.31
            if row==3:
                w.arch(c,z-.16,width,h+.34,iron,d,6 if m.detail else 4)
                w.arch(c,z,1.29,h,room_window("48586a",*w.pt(c,z)),d+.08,6 if m.detail else 4)
                continue
            if m.detail:
                w.box(c,z-.22,width,1.18,h+.53,color,d-.59)
                w.box(c,z+h+.27,width+.34,1.39,.22,sill if pale else iron,d-.51)
            else:
                w.panel(c,z-.22,width,h+.67,color,d)
            for x in centers(c,n,1.64):
                pane(m,w,x,z,1.15,h,d+.075)
            if row:
                m.tri(w.pt(c-width*.55,z+h+.44,d+.1),w.pt(c+width*.55,z+h+.44,d+.1),
                      w.pt(c,z+h+(.98 if n==1 else 1.29),d+.1),color)
            elif m.detail:
                w.arch(c,z+h+.51,1.22,.68,sill,d+.04,6)


def roof(m):
    # CityGML L-shaped plant and separate west return, relative to the street lines.
    m.prism([(-6.5,-.14),(10.4,-.14),(10.4,7.44),(14.37,7.44),
             (14.37,13.13),(4.85,13.13),(4.85,5.08),(-6.5,5.08)],
            85.7,91.82,metal("827b74"),cap="b5aea1")
    m.box(-7.98,3.63,85.7,2.92,7.54,2.7,iron)
    m.box(-7.22,10,85.7,7.49,3.58,4.9,"908478")
    for x in (-4,0,4,8):
        m.box(x,2.46,91.82,3,3.46,.28 if not m.detail else .18,iron,top="666566")
        if m.detail:
            for y in (1.66,3.26):
                m.column(x,y,92.0,.68,.10,"403f41",10)
    if m.detail:
        for x in centers(-.6,13,1.15):
            m.box(x,-.19,87.42,.88,.14,2.9,iron)
        for y in (-7,-5,-3):
            m.box(11.65,y,85.7,3,1.63,1.38,"acaaa3")
            m.column(11.65,y,87.08,.64,.18,iron,10)
    # Open terrace framing, leaving out the hotel's wordmark.
    for a,b in [((-15,-8.55),(13.9,-8.55)),((-15,9),(-15,-8.55))]:
        w=m.wall(a,b)
        for s in centers(w.length/2,int(w.length/3),3):
            w.box(s,85.7,.16,.16,3.17,iron)
        for z in (86.72,88.73):
            w.box(w.length/2,z,w.length,.17,.14,iron)
