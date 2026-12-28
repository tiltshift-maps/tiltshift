"""West tower and its one bay of low frontage on West 29th."""
from art import brick, metal, glass, room_window

PLACE = dict(name="29th Street Towers – 224 West 29th Street",
             at=[-73.99423568, 40.74818134], angle=-28.979313,
             group="building", replace=[[0, 0, 3, 3]],
             view=[0, 5, 28, 19.18, 46, 235])

buff = brick("bd9678")
pier = brick("cba987")
red = brick("a67661")
court = brick("b69573")
stone, blush, ivory = "dbc1a1", "c68c70", "f1d7b2"
roof, iron = "bab5a9", metal("423a38")
W, E = -6.23, 4.11


sills = [9.39,13.1,17.65,21.4,25.15,29.36,33.25,36.71,40.24,43.12,46.83,50.07]


def build(m):
    # Published CityGML perimeter, including the two returns against 214.
    base = [(-6.262,-18.679),(1.599,-18.684),(1.584,-16.334),
            (1.58,-14.908),(1.557,-14.349),(1.552,-13.566),(1.562,-10.488),
            (4.136,-10.492),(4.129,-6.352),(9.052,-6.34),(9.076,-2.254),
            (9.045,1.801),(9.061,5.382),(9.052,7.592),(9.017,13.074),
            (-6.202,13.076),(-6.215,12.068),(-6.236,9.913),(-6.229,6.416),
            (-6.236,1.268),(-6.266,-3.321),(-6.215,-10.508),(-6.25,-14.315),
            (-6.227,-14.873),(-6.222,-16.3)]
    m.prism(base, 0, 9.7, buff, roof)
    # Successive slices keep the front folds independent of the rear stairs.
    fronts = [
        [(9.04,13.075),(W,13.075)],
        [(E,13.075),(W,13.075)],
        [(E,9.78),(.21,9.78),(.21,11.14),(-.96,12.1),(W,12.1)],
        [(E,7.5),(.23,7.5),(.23,8.98),(-1.09,9.91),(W,9.91)],
        [(E,5.30),(-.75,5.30),(-.75,6.43),(W,6.43)]]
    z = 9.7
    for top, f, back in [(16.9,0,-16.32),(29.2,1,-16.32),(32.8,1,-14.89),
                         (36.6,2,-14.89),(40,2,-14.33),(45.5,3,-14.33),
                         (46.3,3,-10.5),(53.3,4,-10.5)]:
        ring = [(W,back)]
        if back < -11:
            ring += [(1.56,back),(1.56,-10.5)]
        ring += [(E,-10.5)]
        if not f:
            ring += [(E,-6.34),(9.04,-6.34)]
        ring += fronts[f]
        m.prism(ring,z,top,buff,roof)
        # Oxide brick on the exposed west wall, pale brick inside the light court.
        m.wall(ring[-1],ring[0]).panel((ring[-1][1]-back)/2,z,
                                       ring[-1][1]-back,top-z,red,.04)
        if f:
            m.wall((E,-6.34),ring[-2]).panel((ring[-2][1]+6.34)/2,z,
                                                ring[-2][1]+6.34,top-z,court,.04)
        z = top

    def sash(w,s,z,width,h,offset=.11,divided=False):
        pane = room_window("39454b",*w.pt(s,z))
        if m.detail:
            w.panel(s,z-.08,width+.18,h+.19,iron,offset-.04)
            w.panel(s,z+h*.51,width,.085,iron,offset+.045)
            if divided:
                w.panel(s,z,.075,h,iron,offset+.045)
        w.panel(s,z,width,h,pane,offset)

    # Lower two floors have broad shop glazing and loft lights. The arched
    # lobby belongs to 214, east of the low bay.
    street = m.wall((9.04,13.075),(W,13.075))
    for i in range(3):
        s = 2.545+5.09*i
        street.panel(s,.16,4.66,4.39,iron,.07)
        street.panel(s,5.46,4.28,2.78,iron,.07)
        for j in range(4):
            x = s+(j-1.5)*1.06
            street.panel(x,5.58,.98,2.50,glass("304046"),.13)
            if i==2 and j>0:
                street.panel(x,.29,1.07,3.17,metal("625d58"),.13)
                if m.detail:
                    for k in range(14):
                        street.panel(x,.4+k*.22,1.06,.045,iron,.18)
            else:
                street.panel(x,.19 if j==0 else .53,.96,3.05 if j==0 else 2.71,
                             glass("35454a"),.13)
                if m.detail and not j:
                    street.panel(x+.32,1,.06,.72,stone,.18)
            street.panel(x,3.42,.96,.91,glass("465059"),.14)
        street.box(s,4.48,5.09,.39,.65,stone,.16)
        street.box(s,5.12,5.09,.55,.14,ivory,.22)
        street.box(s,8.32,5.09,.29,.26,stone,.1)
        if m.detail:
            for j in range(11):
                x=s+(j-5)*.44
                street.panel(x,4.49,.21,.34 if j%2 else .5,blush,.39)
                street.panel(x,4.91,.12,.16,ivory,.4)

    def crown(w,s,z,width):
        w.box(s,z-.69,width,.38,.66,stone,.16)
        w.box(s,z-.14,width,.55,.16,ivory,.21)
        if m.detail:
            for k in range(9):
                x=s+(k-4)*width/9
                w.panel(x,z-.66,.24,.31,blush,.39)
                m.tri(w.pt(x-.12,z-.35,.39),w.pt(x+.12,z-.35,.39),
                      w.pt(x,z-.22,.39),blush)
                w.box(x-.17,z-.67,.08,.18,.47,ivory,.34)

    def turret(w,s,z):
        w.box(s,z-1.47,.65,.61,2.05,stone,.24)
        w.box(s,z+.58,.49,.5,.38,blush,.23)
        w.box(s,z+.96,.56,.56,.12,ivory,.24)
        if m.detail:
            w.panel(s,z-1.24,.32,.92,"835c4a",.57)
            for dx in [-.25,.25]:
                w.box(s+dx,z-1.54,.105,.18,1.72,ivory,.57)
            w.box(s,z+1.08,.25,.31,.28,stone,.23)

    # Two projecting triple bays, one lower connector, folded upper returns.
    for f,lo,hi,top in [(0,3,4,16.9),(1,3,8,32.8),(2,9,10,40),
                        (3,11,12,46.3),(4,13,14,53.3)]:
        front=fronts[f]
        for b in ([0] if f==0 else [0,1]):
            right,left = (front[:2] if not b else front[-2:])
            if f==0:
                left=(E,13.075)
            elif f==1:
                middle=((W+E)/2,13.075)
                if b:
                    right=middle
                else:
                    left=middle
            w=m.wall(right,left)
            width=w.length
            for floor in range(lo,hi+1):
                sill=sills[floor-3]
                for j in (-1,0,1):
                    s=width*(.5+j*.264)
                    sash(w,s,sill,width*.182,2.42)
                    if m.detail:
                        w.box(s,sill-.15,width*.228,.25,.14,stone,.1)
            start=8.59 if f<2 else (32.8,40,46.3)[f-2]
            for j in (-1,1):
                w.box(width*(.5+j*.132),start,.22,.26,top-start-.65,pier,.09)
                if m.detail:
                    w.box(width*(.5+j*.132),start,.33,.34,.4,stone,.12)
                w.box(width/2+j*(width/2-.21),5.26 if f<2 else start,
                      .42,.43,top-(5.26 if f<2 else start),pier,.15)
            crown(w,width/2,top,width)
            if f<4:
                turret(w,.35,top)
                if b or not f:
                    turret(w,width-.35,top)
            if f==4:
                w.box(width/2,top,1.6,.4,.38,stone,.13)
        if f in (2,3):
            for a,b in zip(front[1:3],front[2:4]):
                w=m.wall(a,b)
                crown(w,w.length/2,top,w.length)

    # Rear wing, west service lights and the reveal facing the fire tower.
    west=m.wall((W,0),(W,-1))
    east=m.wall((E,0),(E,1))
    for floor in range(3,15):
        z=sills[floor-3]
        limit=11 if floor<=8 else 9 if floor<=10 else 7 if floor<=12 else 4
        for y,width in [(limit,1.48),(2.15,1.05),(-2.6,.8),(-5.15,.84),(-8.16,1.9)]:
            sash(west,-y,z,width,2.1,.14,width>1)
        if floor>4:
            for y in range(-4,limit+1,3):
                sash(east,y,z,1.52,2.08,.14,True)
        if floor<=12:
            sash(west,12.16,z,1.34,2.12,.14,True)
        back=-16.32 if floor<=7 else -14.89 if floor<=9 else -14.33 if floor<=12 else -10.5
        rear=m.wall((W,back),(1.56,back))
        for s in [1.06,2.95,4.84,6.73]:
            sash(rear,s,z,1.26,2.14,.09,True)
    m.box(W+.05,-9.65,9.7,.51,1.02,44.6,red)
    m.box(W+.05,-9.65,54.3,.67,1.19,.25,stone)

    # Stepped roof houses along the west parapet and plant on the link.
    for x,y,w,d,h in [(-3.49,3.84,5.48,5.18,57.9),(-4.83,-1.03,2.80,4.56,56)]:
        m.box(x,y,53.3,w,d,h-53.5,court,bottom=False)
        m.box(x,y,h-.2,w+.12,d+.12,.2,"d7d2c4",bottom=False)
        m.box(x+w/2+.03,y,53.33,.08,1.24,2.04,iron)
    for y in [-4.8,-1.6,1.6,4.8,8,11]:
        m.box(6.54,y,16.9,3.43,1.38,.61,metal("676865"),bottom=False)
        for x in [5.55,6.54,7.53]:
            m.box(x,y,17.51,.75,.92,.09,iron,bottom=False)
    for x in [W+.09,E-.09]:
        m.box(x,-2.6,53.3,.18,15.8,.37,stone,bottom=False)
    m.box(-1.06,-10.4,53.3,10.34,.2,.37,stone,bottom=False)
