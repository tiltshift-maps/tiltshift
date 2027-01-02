"""Kent Avenue, looking inland. Local right runs toward North Sixth."""
from art import brick, glass, metal, room_window

L, R, F = -3.82062, 4.03489, -8.17911
plan = [(L, F), (R, F), (4.03910, 6.80789), (1.34267, 6.80788),
        (1.34321, 8.81160), (-3.81572, 8.81160)]
PLACE = dict(name="121 Kent Avenue", group="building",
             at=[-73.96171723, 40.72008627], angle=-129.22786,
             view=[0, -7.5, 7.25, 20.88, 61, 165], frame=360, detail=50,
             replace=[[0, 0, 1.6, 1.6]])

iron = metal("383638")
lip = metal("605958")
coal = "24252a"
clay = brick("bd785f")
roof = "504c50"


def build(m):
    # Recessed shop vestibule and separate right-hand apartment entry.
    base = [(L,F), (-1.40,F), (-1.40,F+.84), (.18,F+.84), (.18,F),
            (2.57,F), (2.57,F+.34), (3.85,F+.34), (3.85,F)] + plan[1:]
    m.prism(base, 0, 3.39, brick("99604e"), cap=False)
    m.prism(plan, 3.39, 13.51, clay, cap=roof, bottom=True)
    box = m.box
    front = m.wall(plan[0], plan[1])

    def trim(x, z, width, height, projection, paint, back=.025):
        box(x, F+(back-projection)/2, z, width, back+projection, height, paint)

    for a,b in [(L,-1.4),(.18,2.57),(3.85,R)]:
        trim((a+b)/2,0,b-a,3.38,.06,iron)
    for x,w,d,n in [(-.61,1.58,.84,2),(3.21,1.28,.34,1)]:
        box(x,F+d/2,.015,w,d+.04,.09,"b5a697")
        box(x,F+d,.105,w,.12,3.26,coal)
        for j in range(n):
            s=x+w*((j+.5)/n-.5)
            box(s,F+d-.07,.14,w/n-.04,.08,2.25,lip)
            front.panel(s-L,.41,w/n-.19,1.84,glass("455362"),.13-d)
            if m.detail:
                box(s+.25,F+d-.14,1.03,.035,.07,.36,"bba887")
        front.panel(x-L,2.46,w-.13,.45,glass("938b79"),.09-d)
        if m.detail:
            for k in (-1,1):
                box(x+k*(w/2-.025),F+d/2,2.5,.07,d,.72,iron)
    for x in (-2.60,1.37):
        trim(x,.89,2.29,.13,.27,lip)
        trim(x,1.02,2.20,2.35,.13,coal)
        for side in (-1,1):
            front.panel(x-L+side*.512,1.09,.99,1.70,glass("526675"),.16)
        front.panel(x-L,2.86,2.03,.44,glass("859298"),.16)
        for side in (-1,1):
            s=x+side*1.09
            trim(s,1.03,.088,2.33,.21,iron)
            if m.detail:
                for z in (1.12,2.76,3.18):
                    trim(s,z,.124,.08,.245,lip)
                trim(s,.64,.108,.25,.18,coal)
        if m.detail:
            trim(x,.32,1.92,.44,.085,"484143")
            m.beam((x,F-.1,3.66),(x,F-.54,3.74),.029,lip)
            m.beam((x,F-.54,3.74),(x,F-.62,3.51),.029,lip)
            m.column(x,F-.62,3.39,.145,.15,metal("aaa599"),8,.042)
    trim(.105,3.37,7.82,.45,.24,iron)
    trim(.105,3.82,7.84,.105,.41,lip)
    trim(.105,3.925,7.83,.09,.45,coal)
    if m.detail:
        for i in range(21):
            trim(-3.60+i*.369,3.68,.102,.14,.35,lip)
        for x in (-3.64,-1.46,.23,2.47,3.9):
            trim(x,3.38,.16,.29,.36,lip)
        for x in (-2.57,-.61,1.35,3.18):
            trim(x,3.46,1.37,.13,.26,"494446")

    # Segmental heads on first and third rows. Paired narrow shutter leaves.
    for row in range(3):
        z=4.56+2.91*row
        for i,x in enumerate((-2.78,-.86,1.06,2.98)):
            pane=room_window(("496071","526473","394e5e")[(i+row)%3],x,F,z)
            trim(x,z,1.025,1.98,.067,coal)
            front.panel(x-L,z+.08,.85,1.82,pane,.091)
            trim(x,z-.095,1.15,.105,.19,lip)
            trim(x,z+1.04,.925,.063,.112,iron)
            for side in (-1,1):
                s=x+side*.733
                trim(s,z+.04,.403,1.92,.095,iron)
                if m.detail:
                    for dz in (.13,1.04):
                        front.panel(s-L,z+dz,.302,.80,"49484a",.119)
            if m.detail:
                trim(x,z+.09,.034,1.80,.12,iron)
            if row==1:
                trim(x,z+1.98,1.16,.18,.16,lip)
            else:
                for j in range(4):
                    def edge(k):
                        return (x+.30*(k-2), z+2.066-.029*(k-2)**2)
                    a,h=edge(j)
                    b,t=edge(j+1)
                    def section(u,v):
                        return [(u,F-.17,v),(u,F+.02,v),(u,F+.02,v+.16),(u,F-.17,v+.16)]
                    p,q=section(a,h),section(b,t)
                    for k in range(4):
                        m.quad(p[k],q[k],q[k-1],p[k-1],lip if k==0 else iron)
                    if j==0:
                        m.quad(*p[::-1],iron)
                    if j==3:
                        m.quad(*q,iron)
        # The rear is inferred, split across the two actual survey returns.
        for y,centres in [(8.8116,(-2.95,-1.27,.44)),(6.80789,(2.70,))]:
            wall=m.wall((4,y),(-4,y))
            for x in centres:
                wall.box(4-x,z,1.06,.13,1.79,coal,.024)
                wall.panel(4-x,z+.075,.88,1.62,room_window("526270",x,y,z),.116)
                if m.detail:
                    wall.box(4-x,z-.08,1.16,.24,.09,"af9886",.06)
                    wall.box(4-x,z+.87,.94,.061,.06,iron,.108)

    for z,h,d,c in [(12.60,.11,.18,coal),(12.71,.49,.24,iron),
                    (13.20,.12,.39,lip),(13.32,.27,.44,iron),(13.59,.10,.53,lip)]:
        trim(.10,z,7.82,h,d,c)
    # Party parapets and rear coping follow the step.
    for a,b in zip(plan[1:],plan[2:]+plan[:1]):
        wall=m.wall(a,b)
        wall.box(wall.length/2,13.50,wall.length-.12,.16,.24,"736765",-.09)
    box(-.93,1.26,13.50,1.40,1.18,.36,iron)
    box(-.93,1.26,13.86,1.51,1.28,.083,"706867")
    box(.27,3.69,13.50,.83,.80,.73,brick("9b5947"))
    box(.27,3.69,14.23,.93,.90,.115,"bf8164")
    for i in range(6):
        x=-3.26+i*.78
        y=8.12
        box(x,y,13.50,.68,.76,.54,metal("b4b1a7"))
        if m.detail:
            m.column(x,y,14.04,.237,.053,iron,10)
            m.column(x,y,14.093,.073,.026,"898a88",8)
