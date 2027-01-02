from art import brick, metal, glass, room_window

PLACE = dict(name="185 Wythe Avenue", group="building",
             at=[-73.96150921, 40.71788852], angle=-39.29516,
             replace=[[0, 0, 3, 3]], view=[-6, 4, 9, 18.25, 48, 169])

red = brick("ad6047")
dark = brick("874535")
stone = "dfcaa5"
iron = metal("363937")
tin = metal("959a95")
deck = "bcbab1"
Y = 30.353
sw, se, ne, nw = (-35.568, -Y), (35.587, -Y), (35.568, Y), (-35.587, Y)
# Walk the internal step north from the notch facing North 4th.
step = [(-14.49, -Y), (-14.49, -24.44), (-9.55, -24.44),
        (-9.55, .22), (1.8, .22), (1.8, 16.75), (-1.2, 16.75),
        (-1.2, 24.78), (2.04, 24.78), (2.04, Y)]


def ribbon(m, w, a, b, count):
    span = b-a
    mid = (a+b)/2
    pitch = span/count
    assert pitch > 1
    w.panel(mid, 0, span, .73, "70665e")
    for floor, (z,h) in enumerate(((1.02,2.52),(4.94,2.42),(8.77,2.45),(12.48,2.54))):
        frame = tin if floor == 3 else iron
        w.panel(mid,z-.07,span,h+.14,frame,.045)
        w.box(mid,z+h+.07,span,.2,.29,stone,.035)
        if m.detail:
            w.box(mid,z-.14,span,.23,.085,dark,.045)
        for i in range(count):
            s = a+(i+.5)*pitch
            tint = ("40505a","607880","54676e","839296")[floor]
            pane = room_window(tint,*w.pt(s,z))
            w.panel(s,z,pitch-.115,h,pane,.083)
            if m.detail:
                for f in (-.25,0,.25):
                    w.panel(s+pitch*f,z,.056,h,frame,.12)
                for f in ((.49,) if floor == 1 else (.25,.5,.75)):
                    w.panel(s,z+h*f,pitch-.115,.048,frame,.145)
                if (i+floor*5)%9 == 3 and floor != 1:
                    w.box(s,z+.11,.78,.42,.42,tin,.21)
                    w.panel(s,z+.19,.6,.24,iron,.44)
            else:
                w.panel(s,z+h*.49,pitch-.115,.08,frame,.13)


def warehouse(m, w, a, b, n, loading=False):
    pitch = (b-a)/n
    assert pitch > 3
    w.panel((a+b)/2,0,b-a,.78,"796960")
    for i in range(n):
        s = a+pitch*(i+.5)
        w.box(s-pitch/2+.29,.1,.52,.21,18.66,dark,.045)
        if loading and i in (1,2,3):
            w.panel(s,.24,pitch-.96,4.03,iron,.055)
            w.panel(s,.37,pitch-1.34,3.65,tin,.09)
            w.box(s,4.31,pitch-.62,1.03,.2,iron,.4)
            if m.detail:
                for j in range(12):
                    w.panel(s,.56+j*.29,pitch-1.34,.048,"696d6a",.14)
        else:
            w.panel(s,1.37,pitch-1.36,2.46,glass("414a4b"),.07)
            if m.detail:
                for j in range(8):
                    w.panel(s+(.0625+j/8-.5)*(pitch-1.36),1.37,.07,2.46,iron,.11)
        for j in range(3):
            z = 5.93+j*4.37
            width = pitch-1.55
            w.panel(s,z-.08,width+.18,2.55,iron,.05)
            w.box(s,z-.2,width+.37,.26,.15,"c2ab90",.045)
            for side in (-1,1):
                x = s+side*width*.25
                w.panel(x,z,width*.5-.105,2.37,room_window("627073",*w.pt(x,z)),.09)
                if m.detail:
                    for k in (-1,0,1):
                        w.panel(x+width*k/8,z,.055,2.37,iron,.13)
            if m.detail:
                for k in (1,2,3):
                    w.panel(s,z+k*.59,width,.06,iron,.16)


def entry(m,w):
    s = Y
    w.box(s,.02,4.1,.21,15.46,red,.045)
    for z in (4.68,8.5,12.25):
        w.panel(s,z,1.18,2.66,iron,.18)
        w.panel(s,z+.09,.96,2.46,room_window("8d9690",*w.pt(s,z)),.21)
        w.panel(s,z+1.35,.98,.08,iron,.24)
        w.box(s,z-.12,1.38,.36,.13,stone,.1)
    w.box(s,0,3.19,.96,.15,"aaa297",.48)
    w.box(s,.15,2.91,.61,.17,"cabfae",.305)
    w.panel(s,.32,2.58,3.19,iron,.18)
    for sign in (-1,1):
        x = s+sign*.59
        m.column(*w.xy(s+sign*1.4,.19),.15,.23,3.45,red,10)
        w.panel(x,.38,1.11,2.55,glass("48616a"),.215)
        w.panel(x,1.1,1.11,.52,metal("dfa948"),.25)
        if m.detail:
            w.box(s+sign*.16,.36,.055,.12,2.64,iron,.3)
    w.panel(s,3.04,2.3,.36,glass("95a7aa"),.215)
    w.box(s,3.51,3.36,.54,.23,dark,.21)


def plant(m):
    # High service spine and smaller stair enclosure.
    m.box(.3,19.085,15.6,3,4.67,7.0,red,top=deck)
    m.box(-1.5,-12.3,19.1,12,20,1.82,"968776",top="d0cfc6")
    m.box(6,-15,19.1,3,6,1.44,tin,top=deck)
    m.box(-29,1,15.6,10,4,.32,iron)
    for i in range(4):
        for j in (-1,1):
            x,y = -32.6+i*2.4,1+j*.95
            m.box(x,y,15.92,2.08,1.72,1.21,tin,top="d5d3ca")
            m.column(x,y,17.13,.65,.13,iron,10 if m.detail else 6)
            if m.detail:
                m.column(x,y,17.26,.2,.08,tin,8)
                for k in range(3):
                    m.box(x,y,17.275,1.2,.065,.055,tin,k*1.0472)
    for x,y,z in [(-30,-6,15.6),(-22,1,15.6),(15,15,19.1),(21,-6,19.1),
                  (-3,-9,20.92),(2,-18,20.92),(7,19,19.1)]:
        m.box(x,y,z,2.6,1.72,.38,"716e65")
        m.box(x,y,z+.38,2.15,1.44,.53,tin)
        if m.detail:
            for i in range(5):
                m.box(x-.76+i*.38,y,z+.91,.19,1.19,.055,iron)


def build(m):
    m.sides([sw,se,ne,nw],0,[sw,se,ne,nw],15.6,red)
    m.cap([nw,sw]+step,15.6,deck)
    m.prism([se,ne]+step[::-1],15.6,19.1,dark,cap="968f88")
    wythe = m.wall(nw,sw)
    fourth = m.wall(sw,se)
    fifth = m.wall(ne,nw)
    rear = m.wall(se,ne)
    ribbon(m,wythe,0,Y-2.05,10)
    ribbon(m,wythe,Y+2.05,2*Y,10)
    entry(m,wythe)
    ribbon(m,fourth,0,20.57,7)
    ribbon(m,fifth,34.05,fifth.length,13)
    warehouse(m,fourth,21.1,fourth.length,9,True)
    warehouse(m,fifth,0,33.5,6,True)
    warehouse(m,rear,0,rear.length,11)
    for wall,a,b,z in [(wythe,0,wythe.length,15.6),(fourth,0,21.08,15.6),
                       (fourth,21.08,fourth.length,19.1),(rear,0,rear.length,19.1),
                       (fifth,0,33.53,19.1),(fifth,33.53,fifth.length,15.6)]:
        wall.box((a+b)/2,z-.08,b-a,.41,.36,"c0b9a9",-.08)
        if m.detail:
            wall.box((a+b)/2,z+.28,b-a,.47,.084,tin,-.08)
    plant(m)
