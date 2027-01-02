"""857 Broadway at East 17th. Coordinates east and north in map metres."""
from art import brick, metal, glass, room_window

A = (-16.0451, 4.4115)
B = (11.4512, -10.9290)
C = (13.9642, -9.9821)
D = (15.3294, -3.9776)
E = (-12.2325, 11.3995)
PLAN = [A, B, C, D, E]

PLACE = dict(name="857 Broadway", at=[-73.9905677, 40.73735479], angle=0,
             group="building", view=[1, -1, 10, 20.00, 60, -28],
             replace=[[0, 0, 2, 2]])

iron = "dfad75"
light = "f8d297"
shade = "a16a46"
sash = metal("302c30")
steel = metal("393337")
red = brick("a64c42")


def build(m):
    m.prism(PLAN, 0, 19.41, red, cap="d6d1c5")
    side, bevel, broad = [m.wall(a,b) for a,b in zip(PLAN[:3], PLAN[1:])]
    start = side.length - 2.93

    # Miter continuous castings where the two street fronts meet the chamfer.
    def band(z, h, depth, color, full=False):
        left = 0 if full else start
        def edge(d):
            return [side.xy(left,d), side.xy(side.length+.463*d,d),
                    broad.xy(-.55*d,d), broad.xy(broad.length,d)]
        m.prism(edge(depth)+edge(.18 if h == .07 else -.04)[::-1], z, z+h, color, bottom=True)

    for z,h,d,t in [(18.4,.58,.24,iron),(18.98,.22,.57,light),
                    (19.2,.21,.49,iron)]:
        band(z,h,d,t,True)
    for z,h,d,t in [(4.74,.19,.34,light),(4.93,.73,.19,iron),
                    (5.66,.16,.36,light),(5.82,.45,.24,iron),
                    (10.48,.42,.27,iron),(10.9,.15,.43,light),
                    (14.53,.34,.22,iron),(14.87,.13,.36,light)]:
        band(z,h,d,t)
    if m.detail:
        for z in (5.39,10.67,14.7,18.46):
            band(z,.07,.31,light,z>18)
        for w,count in ((side,41),(bevel,4),(broad,8)):
            for i in range(count):
                s = (i+.5)*w.length/count
                w.box(s,18.57,.155,.33,.41,iron,.35)
                w.box(s,18.82,.215,.35,.14,light,.375)

    def pane(w,s,z,width,h,out=.10,split=.55,day="465563"):
        w.panel(s,z,width,h,sash,out)
        w.panel(s,z+.09,width-.16,h-.18,room_window(day,*w.pt(s,z)),out+.027)
        if m.detail and split:
            w.panel(s,z+split*h,width-.08,.075,sash,out+.055)

    # The corner door and north lobby are full height. Display windows sit on kicks.
    def shop(w,left,right,n,doors):
        step=(right-left)/n
        w.box((left+right)/2,0,right-left,.18,4.74,iron,.05)
        for i in range(n):
            s=left+(i+.5)*step
            z=.07 if i in doors else .52
            pane(w,s,z,step-.32,3.18-z,.164,0,"354453")
            w.panel(s,3.57,step-.29,1.01,glass("404048"),.17)
            if m.detail:
                for j in range(-2,3):
                    w.panel(s+j*(step-.3)/5,3.57,.032,1.01,sash,.20)
                w.panel(s,4.04,step-.3,.04,sash,.23)
                if i in doors:
                    w.panel(s,.09,.09,3.04,sash,.235)
                    w.box(s+.12,1.09,.04,.09,.6,light,.25)
                w.box(s-step/2+.074,.03,.15,.23,3.15,light,.145)
        w.box((left+right)/2,3.2,right-left-.05,.21,.34,shade,.17)

    shop(side,start,side.length,1,[])
    shop(bevel,0,bevel.length,1,[0])
    shop(broad,0,broad.length,3,[2])
    shop(side,.28,6.81,3,[1])
    shop(side,7.1,22.96,6,[1,4])
    side.box(11.66,4.75,22.94,.44,.37,iron,.15)
    side.box(11.66,5.12,23.14,.54,.14,light,.19)
    for s in [start+.2, side.length-.10]:
        m.column(*side.xy(s,.18),0,.205,3.18,light,10)
    m.column(*broad.xy(.11,.18),0,.205,3.18,light,10)

    for w,left,n in [(side,start,1),(bevel,0,1),(broad,0,3)]:
        step=(w.length-left)/n
        for z,top,d in [(6.27,10.48,.24),(11.05,14.53,.145),(15,18.4,.145)]:
            w.box((left+w.length)/2,z,w.length-left,d+.04,top-z,iron,(d-.04)/2)
            for i in range(n):
                s=left+(i+.5)*step
                pane(w,s,z+.09,step-(.32 if z<10 else .46),top-z-.19,d+.025,
                     .79 if z<10 else .51)
                if m.detail and z<10:
                    w.panel(s,z+.16,.063,3.12,sash,d+.11)
            for j in range(n+1):
                s=left+j*step+(.12 if j==0 else -.12 if j==n else 0)
                width=.15 if z<10 else .255
                w.box(s,z,width,.14,top-z,light,d+.055)
                if m.detail:
                    for level in (.15,1.13,top-z-.25):
                        w.box(s,z+level,width+.06,.20,.102,iron,d+.10)
                    for delta in (-.055,.055):
                        w.panel(s+delta,z+1.32,.028,top-z-1.68,shade,d+.145)

    # Two projecting show windows. The intervening stair lights are staggered.
    for s,width,n in [(3.63,6.15,3),(15.06,4.52,2)]:
        side.box(s,5.85,width,.61,4.63,iron,.28)
        for z in (5.8,6.31,10.45):
            side.box(s,z,width+.27,.75,.15,light,.35)
        for i in range(n):
            pane(side,s+((i+.5)/n-.5)*(width-.32),6.5,(width-.32)/n-.09,3.82,.61,.76)
        if m.detail:
            for i in range(n):
                side.panel(s+((i+.5)/n-.5)*width,6.02,width/n-.26,.22,shade,.615)
                side.panel(s+((i+.5)/n-.5)*width,6.55,.07,2.85,sash,.71)
    for z,centres in [(6.69,[11.38,20.98]),(8.12,[8.02]),
                      (11.42,[2,5.24,11.38,15.06,18.38,20.98,23.55]),
                      (12.85,[8.02]),(15.47,[2,5.24,11.38,18.38,20.98])]:
        for s in centres:
            pane(side,s,z,1.29,2.38,.047)
            if m.detail:
                side.box(s,z-.105,1.46,.2,.11,"884237",.065)
    pane(side,24.91,7.51,1.22,1.27,.05,0)

    escape(m,side)
    # Low street parapet, two capped brick stacks, rear service cluster.
    side.box(15.72,19.41,31.42,.24,.24,"baae9b",-.15)
    for s in (14.4,22.1):
        side.box(s,19.41,1.52,.83,1.15,red,-.81)
        side.box(s,20.56,1.72,1.01,.17,"837870",-.81)
    side.box(5.84,19.41,4.28,3.34,2.08,brick("9a6052"),-5.67)
    side.box(5.84,21.49,4.46,3.53,.16,"bfb8aa",-5.67)
    side.box(5.75,19.41,1.74,2.13,.41,metal("a8a6a0"),-2.21)
    side.box(5.75,19.82,1.54,1.93,.12,glass("77858b"),-2.21)
    for s in (1.22,2.55,10.17,11.53):
        side.box(s,19.41,1.12,1.31,.81,metal("aba99e"),-6.12)
        m.column(*side.xy(s,-6.12),20.22,.405,.09,steel,8)
    if m.detail:
        side.box(15.9,19.41,13.3,.22,.16,"99948b",-6.94)
        for s in (18.4,25.7):
            side.box(s,19.41,1.17,1.36,.38,"aaa59b",-2.1)
            side.box(s,19.79,.98,1.15,.14,steel,-2.1)


def escape(m,w):
    for x,end,z in [(25.06,26.55,3.13),(18.33,22.42,6.62),
                    (16.89,21.69,11.31),(16.89,21.69,15.36)]:
        w.box((x+end)/2,z,end-x,1.09,.105,steel,.52)
        w.box((x+end)/2,z+1.08,end-x,.07,.07,steel,1.03)
        n=round((end-x)/(.4 if m.detail else 1.25))
        for i in range(n+1):
            s=x+(end-x)*i/n
            w.box(s,z+.105,.055,.065,.975,steel,1.03)
            if m.detail and i%2==0:
                m.beam(w.pt(s,z-.55),w.pt(s,z,.95),.043,steel,4)
        for s in (x,end):
            w.box(s,z+1.08,.06,1.0,.06,steel,.5)
            w.box(s,z+.105,.065,.08,.975,steel,.025)
    for a,b,z,h in [(25.36,22.23,3.23,3.49),(20.3,18.45,6.72,4.69),
                    (20.3,18.45,11.41,4.05)]:
        for d in (.27,.92):
            m.beam(w.pt(a,z,d),w.pt(b,z+h,d),.07,steel,4)
        n=15 if m.detail else 8
        for i in range(n):
            t=i/n
            w.box(a+t*(b-a),z+h*t,.23,.68,.065,steel,.595)
