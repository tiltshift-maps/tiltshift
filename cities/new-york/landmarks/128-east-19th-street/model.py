"""128 East 19th. Local +Y faces the street, +X is the entrance end."""
from art import brick, glass, metal, room_window

W, E, F, R, T, J = -3.283, 3.783, 8.85, -6.442, -11.551, -.452

PLACE = dict(name="Lincoln Kirstein Residence", at=[-73.98607069, 40.73667795],
             group="building", angle=-28.58556, frame=398, view=[.25, 8.65, 5.85, 21.48, 48, -164],
             replace=[[0, 0, 1, 1]])


def build(m):
    box = m.box
    red, back = brick("a3454c"), brick("90534a")
    iron, zinc, slate = metal("262630"), metal("81818a"), "504e56"
    trim, base = "69656b", "625c60"
    # Continuous lower envelope. Narrow return is one roof step down.
    # Interpolate the shared wall of 126 from the batch projection.
    wt, wr, wf = -3.273, -3.281, -3.303
    plan = [(wt,T),(J,T),(J,R),(E,R),(E,F),(wf,F)]
    m.prism(plan, 0, 9.4, back, cap=False)
    m.cap([(wt,T),(J,T),(J,R),(wr,R)],9.4,"918577")
    m.prism([(wr,R),(E,R),(E,F),(wf,F)],9.4,10.66,back,cap="ada08d")

    def front(x,z,w,h,paint,out=.06,depth=.07):
        box(x,F+out-depth/2,z,w,depth,h,paint,bottom=False)

    front(.25,0,7.066,3.88,base)
    front(.25,3.88,7.066,6.78,red)
    # Windows share one occupied-room decision across both sashes.
    def sash(x,z,w,h,ground=False):
        edge = slate if ground else iron
        front(x,z-.07,w+.16,h+.14,"392e33",.10)
        front(x,z-.035,w+.08,h+.07,edge,.135)
        front(x,z,w,h,room_window("7e7774" if ground else "55606a",x,F,z),.16)
        front(x,z+h/2-.03,w,.06,edge,.20,.05)
        if m.detail:
            for k in (-1,1):
                front(x+k*w/6,z,.026,h,edge,.19,.035)
                front(x,z+h*(.5+k*.25),w,.026,edge,.19,.035)
            front(x,z+h,w+.11,.065,"39282b",.21)
        front(x,z-.12,w+.25,.095,trim if ground else "82373c",.255,.20)

    for x in (-1.96,.25,2.46):
        sash(x,4.37,.91,1.93)
        sash(x,7.57,.91,1.68)
    for x in (.37,1.21):
        sash(x,1.02,.74,1.95,True)
    for x in (-2.23,-.88):
        sash(x,1.73,.88,1.26,True)
        front(x,1.48,1.16,.2,iron,.47,.36)
        if m.detail:
            for i in range(5):
                front(x-.42+i*.21,1.68,.20,.12+.065*(i%3),"515c39",.40,.21)
    # Paneled entrance with transom, recessed panels, lantern and shallow steps.
    front(2.76,.29,1.32,2.85,trim,.15,.105)
    front(2.76,.29,1.11,2.16,iron,.19)
    front(2.76,2.56,1.05,.43,glass("514642"),.19)
    if m.detail:
        for x in (2.54,2.98):
            for z,h in ((.41,.67),(1.25,.66),(2.04,.24)):
                front(x,z,.37,h,"39343a",.23)
                front(x,z+.04,.29,h-.08,"211f25",.25,.03)
        front(2.76,1.13,.29,.06,metal("987151"),.28)
        front(2.28,1.18,.055,.29,metal("baa17b"),.28)
        front(1.89,1.93,.135,.24,"edbc80",.31,.22)
        front(1.89,2.17,.18,.09,iron,.34,.25)
    for x in (-3.01,-1.55,-.213,1.78,3.41):
        front(x,.12,.115,3.10,trim,.24,.175)
    for i in range(2):
        front(2.76,i*.15,1.54,.15,"ad836e",1.48-i*.43,1.42-i*.43)
    for x,w in ((.79,2.34),(-2.31,1.84)):
        front(x,0,w,.54,brick("907564"),1.51,.24)
        front(x,.54,w,.09,"b29f88",1.55,.31)
        front(x,1.06,w,.045,iron,1.45,.055)
        for i in range(0,11,1 if m.detail else 5):
            width = .055 if i % 5 == 0 else .026
            front(x+(w-.055)*(i/10-.5),.63,width,.43,iron,1.45,.04)
    # Two different cornice profiles, with paired blocks at the lower rail.
    for z,h,d,c in ((3.16,.27,.29,trim),(3.43,.09,.41,slate),(3.52,.27,.48,zinc),
                    (3.79,.09,.53,"a19a93"),(9.97,.09,.19,slate),(10.06,.47,.21,trim),
                    (10.53,.10,.29,slate),(10.91,.13,.61,slate),
                    (11.04,.12,.67,zinc),(11.16,.12,.73,"a29e97")):
        front(.25,z,7.066,h,c,d,d-.02)
    front(.25,10.63,7.066,.28,slate,.14,.15)
    for i in range(11):
        front(-2.95+.64*i,10.63,.155,.28,trim,.56,.46)
    if m.detail:
        for x in (-2.98,-1.55,-.21,1.77,3.4):
            for dx in (-.1,.1):
                front(x+dx,3.32,.11,.18,slate,.43,.22)

    # Garden elevation and inward-facing windows in the narrow wing.
    for y,centers in ((R,(.67,2.7)),(T,(-2.5,-1.25))):
        for x in centers:
            for z in (.75,3.86,6.96):
                w = .78 if y==T else 1.01
                box(x,y-.04,z,w,.12,1.68,room_window("52606a",x,y,z))
                if m.detail:
                    box(x,y-.11,z+.84,w,.05,.055,iron)
                    box(x,y-.08,z-.1,w+.18,.23,.1,"c19880")
    for z in (.85,3.96,7.07):
        for y in (-7.73,-10.22):
            box(J+.03,y,z,.13,.86,1.55,room_window("565961",J,y,z))

    # Broad greenish ribbed field by the street and subdued roof service details.
    m.prism([(wr,R),(W+.18,R),(W+.18,F),(wf,F)],10.66,11.10,back,cap="b7aea0")
    box(E-.09,1.204,10.66,.18,15.292,.44,back,top="b7aea0")
    box(.25,F-.11,10.66,6.706,.22,.62,trim)
    box(.25,R+.09,10.66,6.706,.18,.34,back)
    box(.25,6.36,10.66,6.55,3.91,.17,metal("557974"))
    if m.detail:
        for i in range(15):
            box(-2.83+i*.44,6.36,10.83,.055,3.91,.07,metal("91aaa0"))
    box(3.31,-3.8,10.66,.56,1.18,1.58,back)
    box(3.31,-3.8,12.24,.66,1.28,.16,"aba295")
    box(-1.8,-4.3,10.66,1.46,1.78,.28,slate)
    box(-1.8,-4.3,10.94,1.28,1.57,.09,glass("657788"))
    for y in (-8.81,-10.21):
        box(-2.49,y,9.4,.85,.88,.46,zinc)
        m.column(-2.49,y,9.86,.29,.07,iron,8)
