"""The narrow red house between the brown stoop and shuttered pair."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window

L, R, F, B = -3.327, 3.775, -9.269, 6.000
W, END = 1.015, 10.846
C = (L + R) / 2
PLACE = dict(name="113 Waverly Place", at=[-73.99909758, 40.73266492],
             group="building", angle=-32.783346, frame=390, view=[C, -7.8, 8.65, 20.56, 60, 11],
             replace=[[0, 0, 3, 5]])

cream = "f1e6d2"
stone = "d2bc9d"
iron = metal("343338")
wood = "eee8dd"
shadow = "493b36"
red = brick("b6634a")
back = brick("935945")
bays = (-2.03, .224, 2.478)


def build(m):
    box = m.box
    # Separate wall skins at the garden return so the lower roof dies into
    # a continuous rear wall. The street plinth replaces the first brick band.
    plan = [(L,F), (R,F), (R,B), (W,B), (W,END), (L,END)]
    m.prism(plan, 0, 3.12, "ded7ca", cap=False)
    m.prism(plan, 3.12, 5.5, back, cap=False)
    m.cap([(L,B),(W,B),(W,END),(L,END)], 5.5, "938c81")
    m.prism(plan[:3]+[(L,B)], 5.5, 16.27, back, cap="c9c6b8")

    def panel(x, y, z, w, h, paint, sign=-1):
        if w < 7:
            box(x,y-sign*.032,z,w,.064,h,paint)
            return
        a, b = x+sign*w/2, x-sign*w/2
        m.quad((a,y,z),(b,y,z),(b,y,z+h),(a,y,z+h),paint)

    panel(C, F-.018, 3.12, R-L, 13.15, red)

    def front(x,z,w,h,out,paint):
        box(x,F-out/2,z,w,out,h,paint)

    def arch(x,z,r,h,paint,depth):
        n = 16 if m.detail else 8
        for j in range(n):
            a,b = j*pi/n,(j+1)*pi/n
            y = F-depth
            m.quad((x+r*cos(b),y,z+h*sin(b)),(x+r*cos(a),y,z+h*sin(a)),
                   (x+r*cos(a),F,z+h*sin(a)),(x+r*cos(b),F,z+h*sin(b)),paint)
            m.tri((x,y,z),(x+r*cos(a),y,z+h*sin(a)),
                  (x+r*cos(b),y,z+h*sin(b)),paint)

    def sash(x,y,z,w,h,sign=-1, bars=False):
        face = y+sign*.06
        box(x,y+sign*.033,z,w+.16,.094,h+.16,shadow)
        panel(x,y+sign*.095,z+.034,w+.09,h+.09,wood,sign)
        paint = room_window("445663",x,y,z)
        panel(x,y+sign*.115,z+.08,w,h,paint,sign)
        panel(x,y+sign*.14,z+.06+h/2,w,.065,wood,sign)
        if m.detail:
            for dx in (-w/6,w/6):
                panel(x+dx,y+sign*.13,z+.08,.032,h,wood,sign)
            for f in (1,2,4,5):
                panel(x,y+sign*.134,z+.08+h*f/6,w,.03,wood,sign)
        if bars:
            box(x,face-.12,z-.056,w+.38,.38,.118,"665246")
            box(x,face-.27,z+.77,w+.31,.058,.06,iron)
            for dx in (-.5,.5):
                box(x+dx*(w+.25),face-.13,z+.77,.056,.28,.06,iron)
            n = 10 if m.detail else 4
            for j in range(n+1):
                box(x+(w+.25)*(j/n-.5),face-.27,z+.04,.042,.042,.75,iron)

    front(C,3.04,7.1,.13,.19,cream)
    front(C,12.13,7.1,.11,.125,stone)
    for i,x in enumerate(bays):
        if i < 2:
            sash(x,F,.62,1.04,1.5)
            front(x,2.28,1.33,.14,.18,stone)
            if m.detail:
                for j in range(7):
                    box(x+.16*(j-3),F-.17,.65,.035,.04,1.6,iron)
        sash(x,F,3.19,1.12,2.93)
        arch(x,6.28,.682,.63,stone,.085)
        arch(x,6.28,.585,.52,"e5cfaa",.11)
        front(x,6.25,1.38,.09,.16,cream)
        front(x,6.8,.14,.22,.145,cream)
        sash(x,F,7.6,1.10,2.44,bars=True)
        sash(x,F,12.49,1.08,2.05)
        for z in (10.2,14.7):
            front(x,z,1.38,.155,.147,stone)
            front(x,z+.155,1.52,.085,.21,cream)
        front(x,12.395,1.36,.095,.18,stone)
        front(x,10.94,1.26,.54,.078,stone)
        if m.detail:
            panel(x,F-.095,11.01,1.12,.40,"e9d7bb")
            for dx in (-.37,0,.37):
                panel(x+dx,F-.11,11.14,.14,.14,"c6b296")

    # Recess colour, paired leaves and semicircular fanlight at sidewalk level.
    x = bays[2]
    front(x,0,1.44,2.27,.106,"282528")
    for s in (-1,1):
        front(x+s*.79,0,.18,2.32,.205,cream)
        if m.detail:
            for z,h in ((.23,.59),(1,1.08)):
                panel(x+s*.303,F-.128,z,.505,h,"493a34")
                panel(x+s*.303,F-.15,z+.06,.41,h-.12,"282529")
            box(x+s*.09,F-.17,1,.048,.13,.21,metal("c59a55"))
    front(x,2.26,1.91,.14,.26,cream)
    arch(x,2.40,.92,.69,cream,.13)
    arch(x,2.40,.785,.56,glass("574f42"),.158)
    if m.detail:
        for j in range(1,6):
            a = pi*j/6
            m.beam((x,F-.18,2.39),(x+.78*cos(a),F-.18,2.4+.55*sin(a)),.018,stone)
    # Area fence with an opening at the door.
    for a,b in ((-3.27,1.59),(3.37,3.73)):
        box((a+b)/2,F-.46,1.04,b-a,.065,.075,iron)
        n = max(1,round((b-a)/(.16 if m.detail else .58)))
        for j in range(n+1):
            box(a+(b-a)*j/n,F-.46,0,.046,.046,1.16,iron)

    for z,h,d,c in ((15.39,.12,.14,stone),(15.51,.43,.19,"bd9c79"),
                    (15.94,.15,.34,cream),(16.09,.18,.46,stone)):
        front(C,z,7.10,h,d,c)
    if m.detail:
        for j in range(24):
            front(C+(j-11.5)*.29,15.73,.12,.21,.28,cream)
    for x in bays:
        for z in (6.09,9.54,12.98):
            sash(x,B,z,1,1.93,1)
    for x in (-2.2,-.12):
        for z in (.55,3.36):
            sash(x,END,z,.94,1.64,1)
    for z in (.55,3.36):
        sash(2.43,B,z,.94,1.64,1)

    # Pale flat roof and modest curbs, with the long back leg well below.
    for x in (L+.082,R-.082):
        box(x,(B+F)/2,16.27,.164,B-F,.23,"ae8973")
    box(C,B-.08,16.27,6.774,.16,.23,"ae8973")
    box(C,F+.08,16.27,6.774,.16,.23,stone)
    for x,y,w,d in ((-2.38,1.15,1.07,1.4),(2.30,-.35,.94,1.22)):
        box(x,y,16.27,w,d,.21,"928c80")
        box(x,y,16.48,w-.12,d-.12,.14,glass("829396"))
        if m.detail:
            box(x,y,16.62,.055,d-.12,.045,cream)
    box(-2.83,4.37,16.27,.62,1.17,1.18,back)
    box(-2.83,4.37,17.45,.72,1.27,.135,stone)
    for dy in (-.28,.28):
        box(-2.83,4.37+dy,17.565,.34,.35,.035,shadow)
