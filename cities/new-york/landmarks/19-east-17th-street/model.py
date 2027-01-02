"""West member of Silliman & Farnsworth's pair. Local x follows East 17th."""
from math import cos, sin, pi, atan2, hypot
from art import brick, metal, glass, room_window

PLACE = dict(name="19 East 17th Street", group="building",
             at=[-73.99088735, 40.73757481], angle=-28.900515,
             frame=320, view=[0, -9.4, 15.7, 21.08, 33, 24],
             replace=[[0, 0, 2, 2]])

plan = [(-4.1278, -11.4886), (4.1092, -11.4886), (4.1089, 7.372),
        (3.2996, 12.4277), (-.8426, 11.5368), (-4.1282, 10.8301),
        (-4.1281, 8.4787), (-4.1278, -8.4015)]
iron = metal("303238")
sash = metal("514440")
stone = "c59674"
buff = "e0bc94"
red = brick("ab5942")
rust = "894735"
slate = metal("55505a")


def build(m):
    box = m.box
    m.prism(plan, 0, 23.83, brick("905947"), cap="514d54")
    # Front panels start in the masonry, depth measured toward the street.
    def panel(x, z, w, h, depth, paint):
        box(x, -11.47-depth/2, z, w, depth+.05, h, paint)

    panel(0, .04, 7.98, 5.61, .045, metal("423e3f"))
    for x, w in [(-2.68, 1.82), (0, 3.16), (2.68, 1.82)]:
        panel(x, .21, w, 3.6, .102, glass("47616a"))
        panel(x, .18, .084, 3.64, .148, iron)
        panel(x, 2.94, w, .115, .152, iron)
        if m.detail:
            for side in [-1, 1]:
                panel(x+side*w/2, .12, .075, 3.75, .16, sash)
                if x:
                    panel(x+side*.112, 1.05, .038, .5, .19, buff)
            panel(x, .07, w, .22 if x else .44, .18, iron)
        panel(x, 3.78, w+.12, .26, .53, slate)
    panel(0, 4.13, 7.62, 1.08, .19, iron)
    for x in [-3.84, 3.84]:
        panel(x, 0, .49, 5.52, .23, "72635c")
        panel(x, 5.03, .54, .51, .32, stone)
        panel(x, 5.61, .48, 18.94, .18, red)
        panel(x, 24.55, .51, .18, .26, stone)

    for i, (base, rise) in enumerate([(5.65, 4.99), (10.64, 4.6),
                                        (15.24, 4.37), (19.61, 4.22)]):
        sill, h = base+.34, rise-1.04
        panel(0, base, 7.55, rise-.025, .036, red if i >= 2 else brick("966345"))
        panel(0, base-.13, 7.63, .28, .285, stone if i < 2 else rust)
        for x, w in [(-2.68, 1.57), (-.71, 1.2), (.71, 1.2), (2.68, 1.57)]:
            panel(x, sill-.12, w+.21, h+.25, .086, sash)
            pane = room_window(["58717a", "435967", "637a82", "526576"][i], x, -10, sill)
            panel(x, sill, w, h, .122, pane)
            panel(x, sill+h*.53, w+.02, .089, .168, sash)
            panel(x, sill-.18, w+.22, .16, .255, buff)
            if m.detail:
                for u in ([-.167, .167] if w > 1.4 else [0]):
                    panel(x+u*w, sill, .042, h, .153, sash)
                for t in [.28, .775]:
                    panel(x, sill+t*h, w, .042, .158, sash)
                panel(x, sill+h+.08, w+.25, .17, .235, stone)
                panel(x, sill+h+.28, w+.16, .088, .146, rust)
        for x in [-1.6, 1.6]:
            panel(x, base+.15, .39, rise-.41, .21, [stone,"bd8967","b86146",red][i])
            panel(x, base+rise-.57, .53, .3, .287, stone)
            if m.detail:
                panel(x, base+.18, .45, .32, .248, stone)
                panel(x, base+rise-.33, .6, .09, .327, buff)
                if i < 2:
                    for dx in [-.098, .098]:
                        panel(x+dx, base+.6, .052, rise-1.25, .233, buff)
                else:
                    m.quad((x-.14,-11.8,base+rise-.42),(x,-11.8,base+rise-.55),
                           (x+.14,-11.8,base+rise-.42),(x,-11.8,base+rise-.29), rust)
        if m.detail:
            for x in [-3.84, 3.84]:
                panel(x, base+rise-.52, .46, .25, .222, stone)
            panel(0, base-.25, 7.57, .086, .31, sash)
        landing(m, base, rise, i == 3)

    # Dark iron pediment and its recessed fan.
    panel(0, 23.65, 7.6, .24, .34, sash)
    panel(0, 23.89, 7.42, .56, .155, red)
    for x in [-2.73, 2.73]:
        panel(x, 24, 1.32, .25, .196, rust)
        panel(x, 24.45, 1.89, .12, .23, stone)
    a,b,c = (-1.9,-11.79,24.31),(1.9,-11.79,24.31),(0,-11.79,25.68)
    m.tri(a,b,c,rust)
    back = [(x,-11.12,z) for x,y,z in (a,b,c)]
    m.tri(*back[::-1], red)
    for p,q,r,s in [(a,c,back[2],back[0]),(c,b,back[1],back[2])]:
        m.quad(p,q,r,s,sash)
        m.beam(p,q,.102,iron,6)
    panel(0,24.26,3.9,.14,.39,sash)
    center = (0,-11.814,24.42)
    for k in range(12):
        def arc(j):
            return (.85*cos(j*pi/12),-11.814,24.42+.85*sin(j*pi/12))
        m.tri(center,arc(k),arc(k+1),stone if k%2 else "b67250")
        m.wire(arc(k),arc(k+1),.048,sash)
    panel(0,24.43,.65,.31,.392,stone)
    roof(m)
    # The oblique rear line faces the Broadway block interior.
    angle = atan2(1.5976,7.4278)
    for z in [6.5,11.5,16,20.4]:
        for x in [-2.86,-1.23,.4,2.03]:
            y = 10.8301 + (x+4.1282)*.21508
            box(x,y+.052,z,1.13,.15,2.68,room_window("425661",x,y,z),angle)
            box(x,y+.08,z-.15,1.32,.27,.14,stone,angle)
            if m.detail:
                box(x,y+.125,z+1.38,1.17,.066,.078,sash,angle)


def landing(m,z,rise,last):
    # Each flight climbs east, mirrored by the separate building next door.
    m.box(0,-12.16,z-.12,7.44,1.45,.14,iron)
    def rod(a,b,r=.032):
        m.wire(a,b,r,iron)
    for x in [-3.67,3.67]:
        rod((x,-12.83,z+1),(x,-11.48,z+1))
        rod((x,-11.48,z),(x,-11.48,z+1))
        rod((x,-11.48,z-.81),(x,-12.81,z),.055)
    for dz in ([.18, .9,1] if m.detail else [1]):
        rod((-3.67,-12.83,z+dz),(3.67,-12.83,z+dz),.043)
    n = 32 if m.detail else 10
    for j in range(n+1):
        x = -3.67+7.34*j/n
        rod((x,-12.83,z),(x,-12.83,z+1),.022 if j%4 else .041)
    end = -11.38 if last else -12.31
    high = 24.18 if last else z+rise
    for dy in [-.39,.39]:
        p,q = (-2.58,-12.31+dy,z),(2.58,end+dy,high)
        m.beam(p,q,.117,iron,4)
        rod((*p[:2],z+.94),(*q[:2],high+.94),.048)
        for j in range(9):
            t = j/8
            x,y,h = -2.58+5.16*t,-12.31+(end+12.31)*t+dy,z+(high-z)*t
            rod((x,y,h),(x,y,h+.94),.026)
    for j in range(1,19):
        t = j/19
        x,y,h = -2.58+5.16*t,-12.31+(end+12.31)*t,z+(high-z)*t
        if m.detail:
            m.box(x,y,h-.03,.29,.84,.06,iron)
        else:
            rod((x,y-.39,h),(x,y+.39,h),.055)


def roof(m):
    for p,q in zip(plan[1:],plan[2:]+plan[:1]):
        dx,dy = q[0]-p[0],q[1]-p[1]
        length = hypot(dx,dy)
        m.box(p[0]+dx/2-.1*dy/length,p[1]+dy/2+.1*dx/length,23.81,
              length,.19,.42,brick("87503f"),atan2(dy,dx),top="ae9281")
    m.box(-.5,-1.4,23.82,3.45,8.5,.17,"464249")
    m.box(-.5,-1.4,23.99,3.09,8.12,.055,"5f5960")
    for y in [-3.4,-1.55,.3]:
        m.column(-.53,y,24.03,.24,.29,slate,8,cap="aaa499")
    m.box(2.58,5.25,23.8,1.86,3.08,1.24,brick("754737"),top=iron)
    m.box(2.58,5.25,25.04,2.04,3.26,.15,slate)
    for x,y in [(-2.54,8.96),(-2.82,-8.83),(2.58,2.29)]:
        m.column(x,y,23.82,.18,.58,slate,8,cap="d0cbc1")
        if m.detail:
            m.column(x,y,24.29,.246,.06,"9b9694",10)
    if m.detail:
        for y in [-7.65,7.87,9.54]:
            m.box(-.06,y,23.829,7,.057,.025,"655f65")
