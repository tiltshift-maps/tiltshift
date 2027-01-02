"""Paired Hudson loft fronts. Local X runs south, Y into the lot."""
from art import brick, glass, metal, room_window

PLACE = dict(name="114–116 Hudson Street", at=[-74.00833957, 40.7196645],
             angle=-97.30, group="building", replace=[[0, 0, 3, 3]],
             view=[0, -7, 14, 20.06, 53, 134], frame=320, detail=52)

N, S, F, R = -6.56, 6.56, -11.573, 11.573
red = brick("ba6048")
side = brick("984e40")
stone = "ddc9a6"
iron = metal("968e7f")
dark = metal("394448")
zinc = metal("afb9b5")
fin = metal("748485")
roof = "827f78"


def build(m):
    # Five registered survey surfaces, split at the restored facade.
    def mass(a,b,c,d,z,h,color,top=roof):
        m.box((a+b)/2,(c+d)/2,z,b-a,d-c,h-z,color,top=top,bottom=False)

    mass(N,-.58,F,-7.93,0,20.3,red,"bdb3a1")
    mass(-.58,S,F,-6.32,0,23.4,side,"b4aa98")
    mass(N,-.58,-7.93,-5.29,0,23.4,zinc)
    mass(-.58,2.68,-6.32,-5.29,0,23.4,zinc)
    mass(N,2.68,-5.29,4.41,0,26.1,"938d83","cac6b9")
    mass(2.68,S,-6.32,1.75,0,26.1,side,"cac6b9")
    mass(-.72,S,4.41,R,0,7.4,side)
    mass(2.68,S,1.75,4.41,0,7.4,side)
    mass(N,-.72,4.41,9.02,0,19.6,red,"b2aaa0")
    mass(N,-.72,9.02,R,0,7.4,side)

    # Projecting architectural members and inlaid glazing.
    def trim(x,z,w,h,depth,color,y=F):
        m.box(x,y-depth/2,z,w,depth,h,color)

    def pane(x,y,z,w,h,color):
        a,b=x-w/2,x+w/2
        m.quad((a,y,z),(b,y,z),(b,y,z+h),(a,y,z+h),color)

    # Three tall sash openings on each historic loft floor.
    for i in range(4):
        z=5.18+i*3.59
        for j,x in enumerate((-5.44,-3.54,-1.64)):
            tint=room_window(("789297","566e76","879c9f")[(i+j*2)%3],x,F,z)
            trim(x,z,1.08,2.53,.055,"543e35")
            pane(x,F-.07,z+.07,.95,2.39,tint)
            trim(x,z-.14,1.27,.14,.21,stone)
            trim(x,z+2.53,1.28,.24,.12,stone)
            trim(x,z+1.16,1,.073,.065,iron,F-.05)
            if m.detail:
                trim(x,z+.07,.035,2.39,.045,iron,F-.052)
                for dx in (-.494,.494):
                    trim(x+dx,z+.04,.048,2.45,.049,iron,F-.05)
                trim(x,z+2.37,.94,.09,.034,"c5bba5",F-.052)
    for z,h,d,c in [(4.91,.13,.15,stone),(18.94,.1,.11,"944837"),
                    (19.16,.14,.12,"cb7759"),(19.95,.15,.2,"994531"),
                    (20.1,.2,.29,"bd6951")]:
        trim(-3.57,z,5.98,h,d,c)
    for j in range(11):
        trim(-6.31+j*.547,19.56,.23,.39,.16,"ae523d")
    if m.detail:
        for j in range(29):
            trim(-6.45+j*.205,19.31,.105,.127,.078,"d58160")
        trim(-3.57,20.27,6.04,.07,.32,iron)

    # Fluted iron shop piers and the northern lobby door.
    for x in (-6.36,-4.51,-2.66,-.81):
        trim(x,0,.34,4.28,.18,iron)
        for z,h,w,d in [(0,.31,.4,.26),(.31,.19,.38,.22),(3.93,.16,.38,.24),
                         (4.09,.19,.4,.27)]:
            trim(x,z,w,h,d,"b1aa97",F-.02)
        if m.detail:
            for dx in (-.103,.103):
                trim(x+dx,.5,.034,3.43,.04,stone,F-.18)
            for z in (1.35,1.46,3.72):
                trim(x,z,.35,.054,.24,stone)
    trim(-3.57,4.28,5.98,.52,.25,iron)
    trim(-3.57,4.68,6.05,.12,.39,"d5c6aa",F-.01)
    for k,x in enumerate((-5.435,-3.585,-1.735, .61,2.90,5.19)):
        w=1.49 if k<3 else 2.19
        lo=.09 if k in (0,4) else .55
        trim(x,0,w,lo,.098,iron)
        trim(x,lo,w,4.28-lo,.055,dark)
        pane(x,F-.072,lo+.04,w-.09,4.18-lo,room_window("496069",x,F,lo))
        trim(x,3.44,w,.09,.084,iron,F-.05)
        if k in (0,4):
            trim(x,lo,.058,3.44-lo,.10,zinc,F-.05)
            if m.detail:
                for dx in (-.13,.13):
                    trim(x+dx,1,.035,.61,.16,stone,F-.054)
    trim(2.91,4.28,6.92,.59,.13,dark)
    if m.detail:
        for j in range(38):
            trim(-.39+j*.178,4.31,.042,.49,.093,iron,F-.12)
    for z in (4.22,4.87):
        trim(2.91,z,6.97,.085,.58,zinc)

    # Curtain wall. Narrow operable side lights flank the broad vision panes.
    edges=(-.58,1.23,1.94,3.79,4.50,6.34)
    for i in range(5):
        z=4.96+i*3.59
        trim(2.88,z,6.92,3.59,.062,fin)
        for j,(a,b) in enumerate(zip(edges,edges[1:])):
            x=(a+b)/2
            c=room_window(("6d939c","547682","87a6a8")[(j+i)%3],x,F,z)
            pane(x,F-.083,z+.36,b-a-.075,2.54,c)
            if m.detail:
                pane(x,F-.077,z+2.99,b-a-.08,.51,glass("526467"))
                trim(x,z+2.9,b-a,.07,.077,zinc,F-.06)
                if j in (0,4):
                    trim(x+.22,z+.36,.041,2.54,.065,iron,F-.06)
        for dz in (.26,2.23,3.12):
            trim(2.88,z+dz,6.94,.065,.54 if dz!=.26 else .39,
                 zinc if dz!=.26 else dark,F-.06)
    for k,x in enumerate(edges):
        trim(x,4.95,.091,18.45,.25 if k in (1,4) else .15,zinc)
        if m.detail:
            trim(x+.018,4.99,.036,18.35,.29,dark)
    for x in (-.48,1.75,4.08,6.30):
        trim(x,0,.097,4.22,.17,fin)
    trim(2.88,22.91,6.94,.49,.11,zinc)

    # Setback penthouse and north service screen.
    def lights(a,b,y,z,h,n):
        step=(b-a)/n
        for k in range(n):
            x=a+(k+.5)*step
            m.box(x,y,z,step-.17,.105,h,room_window("607d83",x,y,z))
            if m.detail:
                m.box(x,y,z+h*.67,step-.16,.16,.067,zinc)
    lights(-.42,2.6,-5.29,23.57,2.33,3)
    lights(2.85,6.41,-6.32,23.57,2.33,3)
    lights(-6.38,-2.89,-7.93,20.47,2.64,3)
    trim(-1.81,20.3,1.86,3.08,.24,zinc,-7.93)
    if m.detail:
        for k in range(8):
            trim(-1.81,20.51+k*.34,1.64,.16,.042,fin,-8.17)
        for x in (-2.35,-1.81,-1.27):
            trim(x,20.4,.06,2.83,.082,zinc,-8.17)
    for i in range(3):
        lights(-6.34,-.89,9.02,8.13+i*3.75,2.54,3)
    for i in range(5):
        lights(2.85,6.39,1.75,8.2+i*3.59,2.58,3)
        lights(-.55,2.54,4.41,8.2+i*3.59,2.58,2)
    lights(-6.19,-.98,4.41,20.1,2.56,4)
    lights(-6.19,-.98,4.41,23.43,2.43,4)

    def rail(a,b,y,z,n):
        m.box((a+b)/2,y,z+.94,b-a+.07,.084,.08,dark)
        for i in range(n+1):
            m.box(a+(b-a)*i/n,y,z,.065,.068,.94,fin)
        if m.detail:
            for dz in (.23,.54):
                m.box((a+b)/2,y,z+dz,b-a,.045,.041,fin)
    rail(-6.45,-.7,-11.25,20.3,5)
    rail(-.47,6.43,-11.35,23.4,6)
    rail(-6.42,-.84,8.82,19.6,5)
    # Coped roof, mechanical curb and paired fans.
    for a,b,y in [(N,2.68,-5.19),(2.68,S,-6.22),(N,2.68,4.31),(2.68,S,1.65)]:
        m.box((a+b)/2,y,26.1,b-a,.18,.24,zinc)
    for x,y,d in [(-6.45,-.44,9.32),(6.45,-2.285,7.69)]:
        m.box(x,y,26.1,.16,d,.21,zinc)
    mass(-5.73,-2.12,-2.9,2.88,26.1,28.04,fin,"d4d1c4")
    mass(-1.69,.53,-2.23,1.54,26.1,26.51,dark)
    for y in (-1.24,.54):
        m.box(-.58,y,26.51,1.73,1.6,.87,zinc)
        m.column(-.58,y,27.38,.58,.11,dark,12 if m.detail else 8)
        if m.detail:
            for j in range(-3,4):
                m.box(-.58,y+j*.13,27.49,.84,.043,.032,fin)
    if m.detail:
        for j in range(6):
            trim(-3.96,26.44+j*.21,2.66,.103,.11,dark,-2.9)
        for x in (1.55,2.12):
            m.column(x,-1.1,26.1,.14,.79,iron,8)
            m.column(x,-1.1,26.89,.21,.13,zinc,8)
