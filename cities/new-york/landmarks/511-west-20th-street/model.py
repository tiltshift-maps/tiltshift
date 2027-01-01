from art import brick, metal, room_window, glass, rectangle

F, W, R = -14.077, 3.751, 13.334
PLACE = dict(name="511 West 20th Street", at=[-74.0060693, 40.74629175],
             group="building", angle=-28.89, view=[0, -6, 9.5, 20.19, 54, 13],
             replace=[[0, 0, 1, 1]],
             buildingCut=[[(-W,F),(-3.18,F),(-3.18,13.327),(-W,13.327)]])


def build(m):
    box = m.box
    rust = metal("a4463f")
    iron = metal("443d3b")
    stone = "64544b"
    lime = brick("ccc9bd")
    roof = "ddd8c8"
    sash = "e6dfce"
    # Low annex and dogleg at the east end of the upper lofts
    m.prism([(-W,F),(W,F),(W,R),(-W,R)], 0, 8.3, lime, roof)
    m.prism([(-W,F),(W,F),(W,6.51),(.64,6.51),(.64,4.36),(-W,4.36)],
            8.3,16.7,lime,roof)
    box(0,F,3.52,7.49,.07,13.18,brick("bd7958"))
    for x in (-W+.09,W-.09):
        for a,b,z in [(F,4.36 if x<0 else 6.51,16.7),
                      (4.36 if x<0 else 6.51,R,8.3)]:
            box(x,(a+b)/2,z,.18,b-a,.32,lime,top="ada398")
    box(0,R-.09,8.3,7.14,.18,.3,lime)
    # Painted pilasters, shutter, separate lobby and paired shop doors
    def front(x,z,w,h,c,d=.1,out=.08):
        box(x,F-out,z,w,d,h,c)
    front(0,0,7.5,3.63,"343639")
    front(-2.36,.04,2.35,3.15,metal("79858a"),.08,.16)
    green = metal("176050")
    for x,c in [(-3.63,iron),(-1.07,iron),(.27,green),(.72,green),(3.51,green)]:
        front(x,0,.21,3.32,c,.28,.22)
        if m.detail:
            front(x,.05,.26,.6,c,.34,.24)
            front(x,2.95,.29,.19,c,.34,.24)
            front(x,.74,.06,2.14,c,.09,.35)
    front(-.4,.11,1.02,2.49,"354151",.09,.15)
    front(-.4,2.63,1,.43,glass("75695a"),.08,.16)
    front(2.1,.15,2.48,2.69,room_window("425861",2.1,F,.15),.08,.16)
    front(2.1,.12,.066,2.76,iron,.09,.23)
    front(2.1,3.03,3.08,.37,green,.56,.33)
    front(-1.6,3.21,4.14,.23,iron,.44,.23)
    if m.detail:
        for i in range(18):
            front(-2.36,.14+i*.167,2.35,.025,"4d585f",.04,.21)
        front(-.75,1.03,.045,.39,"d0ad75",.12,.24)
        for x in (-.4,2.1):
            front(x,0,1.22 if x<0 else 2.56,.11,"a0998a",.6,.34)
    # Continuous brownstone heads, isolated pale sash and left escape doors
    for i in range(4):
        z = 4.12+3.08*i
        front(0,z+1.94,7.46,.34,stone,.15,.099)
        front(0,z-.12,7.49,.12,stone,.25,.14)
        for j,x in enumerate((-2.52,-.87,.8,2.46)):
            frame = rust if j==0 else sash
            front(x,z,1,1.94,frame,.09,.11)
            pane = room_window(("445360","52616a","384957")[(i+j)%3],x,F,z)
            front(x,z+.07,.83 if j else .58,1.8,pane,.055,.177)
            front(x,z+.93,.89,.055 if j else .16,frame,.06,.219)
            if m.detail:
                front(x,z+1.94,1.13,.36,"716054",.13,.15)
                front(x,z-.065,1.09,.074,stone,.29,.18)
                if (i,j) in [(3,2),(1,3)]:
                    front(x,z,.61,.26,"a49985",.44,.31)
                    front(x,z+.05,.5,.16,"514e49",.05,.54)
        deck = z-.155
        end = -1.91 if i==3 else 1.84
        mid = (end-3.59)/2
        front(mid,deck,end+3.59,.16,rust,1.06,.6)
        front(mid,deck+1.08,end+3.59,.05,rust,.05,1.12)
        count = round((end+3.59)/(.16 if m.detail else .56))
        for k in range(count+1):
            front(-3.59+(end+3.59)*k/count,deck+.16,.031,.92,rust,.04,1.12)
        for x in (-3.59,end):
            front(x,deck+1.08,.05,.05,rust,1.04,.6)
            if m.detail:
                m.beam((x,F-.07,deck-.73),(x,F-1,deck),.045,rust,4)
                for k in range(5):
                    front(x,deck+.16,.03,.92,rust,.04,.2+k*.19)
        # Parallel descending flights and shallow counterbalanced bottom ladder
        lo,hi = (-2.57,.36) if i else (-2.6,2.86)
        drop = 3.08 if i else .82
        for y in (.37,1.02):
            for dz,r in [(0,.092),(.74 if i else .4,.032)]:
                m.beam((lo,F-y,deck+dz),(hi,F-y,deck-drop+dz),r,rust,4)
        for k in range(16 if i else 21):
            t = (k+.5)/(16 if i else 21)
            x,h = lo+(hi-lo)*t,deck-drop*t
            front(x,h,.19,.05,rust,.68,.69)
            if m.detail and k%4==0:
                front(x,h,.035,.74 if i else .4,rust,.04,1.02)
    for z,h,d in [(16.03,.1,.32),(16.13,.43,.24),(16.56,.17,.63),(16.73,.1,.79)]:
        front(0,z,7.5,h,iron,d,d/2)
    if m.detail:
        for k in range(21):
            front(-3.51+.351*k,16.29,.16,.27,iron,.45,.23)
    # High Line flank and windows onto the annex
    for j in range(3):
        y=1.48+j*1.53
        box(W,y,13.64,.1,1.13,1.13,sash)
        box(W+.074,y,13.71,.06,.97,.98,room_window("51616a",W,y,13.71))
        box(W+.11,y,14.15,.05,1,.05,sash)
    box(W+.19,3.01,13.61,.44,.72,.37,"918d85")
    for x,y in [(-2.83,4.36),(-1.52,4.36),(-.24,4.36),(1.4,6.51),(2.81,6.51)]:
        for z in (10.4,13.55):
            box(x,y,z,1,.1,1.68,stone)
            box(x,y+.07,z+.08,.86,.06,1.52,room_window("435360",x,y,z))
            if m.detail:
                box(x,y+.12,z+.79,.92,.06,.06,sash)
                box(x,y+.08,z-.06,1.15,.29,.09,"b2a28e")
    # Hipped stair head, roof lights on curbs, vent pipes
    box(2.17,3.52,16.7,2.64,3.16,2.45,brick("947363"))
    box(3.51,3.52,16.7,.09,.96,2.09,iron)
    m.prism(rectangle(2.17,3.52,2.95,3.49),19.15,19.74,iron,
            roof=rectangle(2.17,3.52,.55,1.11))
    for x,y,z,w,d in [(0,-10.89,16.7,3.09,1.42),(-1.93,2.12,16.7,1.76,1.28),
                      (.04,9.81,8.3,2.37,1.73)]:
        box(x,y,z,w,d,.26,"908477",top=glass("627582"))
        if m.detail:
            for k in range(5):
                box(x+w*(k-2)*.24,y,z+.26,.055,d,.07,"c2b9a5")
    for y in (-5.64,-4.45,.57):
        m.column(-3.26,y,16.7,.14,.62,iron,8)
        m.column(-3.26,y,17.32,.19,.1,"9c9383",8)
