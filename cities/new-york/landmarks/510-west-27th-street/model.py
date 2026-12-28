"""Pearse warehouse. Street at +Y, High Line at +X."""
from art import brick, glass, metal, room_window

PLACE = dict(name="510–514 West 27th Street", at=[-74.00321328, 40.75035203],
             angle=-28.68, group="building", view=[0, 2, 12, 19.8, 61, -141],
             detail=65, replace=[[0, 0, 3, 3]],
             buildingCut=[[-11.09, 1.48, .62, 19.1]])

plan = [(-11.404,-13.305), (5.526,-13.311), (5.527,-16.126),
        (8.463,-16.116), (8.463,-13.574), (11.188,-13.576),
        (11.191,13.736), (-11.400,13.734)]
face = brick("936751")
common = brick("896050")
stone = "c5ae92"
iron = metal("353437")
red = brick("92352e")
tar = "595353"


def street(m):
    w = m.wall(plan[6], plan[7])
    pitch = w.length/4
    for j in range(5):
        b = max(.51, min(w.length-.51, j*pitch))
        w.box(b, 4.42, 1.02, .17, 17.4, face, .062)
        for z in (.12, 1.15, 2.94):
            w.box(b, z, 1.03, .14, .36 if z < 1 else .16, "792e2a", .055)
    for j in range(4):
        s = pitch*(j+.5)
        for f in range(5):
            z = 4.87+3.39*f
            for sign in (-1,1):
                x = s+sign*(1.29 if j in (0,3) else 1.06)
                pane = room_window(("476070","546976","405567")[(j+f+sign)%3], *w.pt(x,z+1.09))
                w.panel(x,z,1.61,2.22,iron,.04)
                w.panel(x,z+.08,1.43,2.06,pane,.069)
                w.panel(x,z+1.06,1.48,.083,iron,.11)
                if m.detail:
                    w.panel(x,z+2.04,1.41,.088,"8b8981",.12)
                    if (j,f,sign) in ((1,4,1),(0,1,1),(2,0,-1)):
                        w.box(x+.19,z+.05,.85,.46,.43,"bcb8aa",.24)
                        w.panel(x+.19,z+.12,.68,.25,"5f6363",.49)
            w.box(s,z-.105,4.58,.195,.115,stone,.091)
            w.panel(s,z+2.22,4.6,.274,stone,.058)
        for k in range(3):
            w.box(s,21.03+k*.09,4.61,.11+k*.06,.09,face,.04)
        # Two split outer loading bays and two full-width shutters
        for x,d in ([(s-1.17,1.96),(s+1.17,1.96)] if j in (0,3) else [(s,4.26)]):
            door = j == 0 and x < s
            floor = .03 if j == 2 else .61
            w.panel(x,floor,d,3.41-floor,iron,.045)
            if door:
                for a in (-.42,.42):
                    w.panel(x+a,.67,.789,2.66,"664d40",.09)
                    w.panel(x+a,1.47,.68,1.53,glass("29383c"),.12)
                    w.panel(x+a*.28,1.24,.06,.49,stone,.15)
                for i in range(4):
                    w.box(x,.15*i,2.02,1.07-.25*i,.155,"937259",.55-.125*i)
                m.dome(*w.xy(x,.06),3.12,1.14,1.06,"274438",16,5 if m.detail else 2)
                w.box(x,3.02,2.24,1.1,.15,"213731",.53)
            else:
                w.panel(x,floor+.06,d-.2,3.31-floor,metal(("704339","743b36","736f69","80423a")[j]),.086)
                if m.detail:
                    for i in range(1,11):
                        w.panel(x,floor+i*(3.31-floor)/11,d-.2,.045,"463d38",.11)
                if floor > .1:
                    w.box(x,.49,d+.1,.42,.13,"77655a",.17)
                w.box(x,3.32,d+.09,.47,.29,iron,.21)
        w.box(s,3.69,4.83,.16,.24,"553935",.066)
        if m.detail:
            for k in range(6):
                w.panel(s-2+k*.8,3.76,.11,.11,"ac8563",.17)
    for z,h,d,c in [(4.01,.17,.28,"705849"),(4.18,.25,.44,stone),
                    (21.59,.15,.35,"775e49"),(21.74,.21,.46,"b69c7a")]:
        w.box(w.length/2,z,w.length,d,h,c,.09)


def arched(m,w,s,z,blind):
    pane = brick("704e42") if blind else room_window("405867", *w.pt(s,z+1.09))
    w.panel(s,z,1.46,2.17,"483830",.034)
    w.panel(s,z+.07,1.28,2.08,pane,.068)
    if not blind and m.detail:
        w.panel(s,z+1.15,1.33,.064,iron,.1)
    w.panel(s,z-.08,1.53,.096,"b19882",.091)
    def arc(t,dy):
        return w.pt(s+t*.73,z+2.17+.19*(1-t*t)+dy,.065)
    for a,b in ((-1,-.5),(-.5,0),(0,.5),(.5,1)):
        m.quad(w.pt(s+a*.73,z+2.15,.068),w.pt(s+b*.73,z+2.15,.068),
               arc(b,0),arc(a,0),pane)
        m.quad(arc(a,0),arc(b,0),arc(b,.21),arc(a,.21),brick("785141"))


def build(m):
    m.prism(plan,0,4.42,common,cap=False)
    m.prism(plan,4.42,22.35,common,cap="dad6ca")
    w = m.wall(plan[6],plan[7])
    w.panel(w.length/2,0,w.length,4.42,red,.017)
    street(m)
    east = m.wall(plan[5],plan[6])
    back = m.wall(plan[0],plan[1])
    for f in range(5):
        z = 4.87+3.39*f
        for j in range(5):
            arched(m,east,3.13+5.22*j,z,j!=3)
        for j in range(6):
            arched(m,back,1.54+j*2.66,z,False)
        # Rear service landing
        back.box(13.51,z-.56,4.73,1.08,.13,iron,.56)
        back.box(13.51,z+.35,4.73,.065,.074,iron,1.06)
        for k in range(13 if m.detail else 3):
            back.box(11.18+4.66*k/(12 if m.detail else 2),z-.45,.045,.05,.82,iron,1.06)
        m.beam(back.pt(11.4,z-.44,.8),back.pt(14.63,z-3.84,.8),.085,iron,4)
    for w in m.walls(plan):
        w.box(w.length/2,22.35,w.length,.26,.52,common,-.13,top=stone)
    # West corner stair and east hoist head
    for x,y,width,depth,h in [(-9.57,11.49,3.64,4.43,3.28),(9.71,5.21,2.93,5.34,2.89)]:
        m.box(x,y,22.35,width,depth,h,face,top=tar)
        m.box(x,y,22.35+h,width+.09,depth+.09,.13,"928574",top="77726b")
        if m.detail:
            for k in range(5):
                m.box(x,y+(k-2)*.86,22.49+h,width,.069,.05,"aaa092")
    for x in (-9.53,9.31):
        for dx,h in ((-1.03,1.66),(1.03,1.66)):
            m.box(x+dx,13.59,22.87,1.76,.34,h,face,top=stone)
        m.box(x,13.59,24.25,.36,.34,.28,face)
        m.box(x,13.59,24.53,3.86,.38,.11,stone)
    m.box(-9.53,13.779,23.05,.18,.043,1.13,"483531")
    m.box(7.01,-14.43,22.35,2.83,3.24,1.81,common,top=tar)
    for x,y in [(7.91,10.4),(6.35,5.9),(3.2,7.6),(-4,-7)]:
        m.box(x,y,22.35,1.21,1.52,.51,"b2aea2")
        m.column(x,y,22.86,.41,.11,iron,8)
    if m.detail:
        for x in (-7,-3,1,5):
            m.box(x,0,22.35,.045,25,.028,"bfbcb5")
        m.box(5.6,7.54,22.35,4.32,.46,.34,"bfbab0")
    # Close the vertical section left by the exact west cut above the roof.
    for y0,y1,h in [(-7.98,8.65,33.9),(8.65,10.96,28.8)]:
        m.quad((-11.4,y0,22.35),(-11.4,y1,22.35),(-11.4,y1,h),(-11.4,y0,h),"928f88")
