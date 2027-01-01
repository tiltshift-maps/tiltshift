"""Park-facing professional offices between 32 and 29 Washington Square West."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="31 Washington Square West", at=[-73.9991827, 40.73195688],
             angle=57.16, group="building", replace=[[0, 0, 2, 2]],
             view=[-.70, -15, 10.5, 20.22, 66, -60], detail=52)

# Across the row, then inward from the park. Match the registered party walls.
L, R = -4.90, 3.51
F, STEP, BACK, END = -16.88, -13.81, 3.42, 16.29
stone = ashlar("dac6a6")
cap = "e8d7be"
iron = metal("423831")
sash = metal("ede1ca")
body = brick("995842")


def build(m):
    def slab(a, b, z, h, paint, roof=None):
        m.box((L+R)/2, (a+b)/2, z, R-L, b-a, h, paint, top=roof, bottom=False)

    slab(F+.38, END, 0, 5, body, "918982")
    slab(F+.14, BACK, 5, 13.86, body, "aba398")
    slab(STEP, BACK, 18.86, 2.83, brick("89503f"), "958f87")
    # Five-storey frontage. Recess the glazing behind individually built piers.
    front = m.wall((L, F), (R, F))
    bays = (1.68, 4.20, 6.72)
    front.box(4.205, 3.87, 8.41, .42, 1.13, body, -.21)
    for level in range(4):
        z = 5 + level*3.465
        s = z + .36
        h = 1.91 if level < 3 else 1.66
        front.box(4.205, z, 8.41, .18, .36, body, -.09)
        front.box(4.205, s+h, 8.41, .18, 3.105-h, body, -.09)
        for x, w in ((.44,.88), (2.94,.92), (5.46,.92), (7.965,.89)):
            front.box(x, s, w, .18, h, body, -.09)
        for j, x in enumerate(bays):
            tint = room_window(("455660","536671","394853")[(level+j)%3], *front.pt(x,s+.9))
            front.panel(x, s, 1.61, h, tint, -.102)
            front.box(x, s+h, 1.84, .24, .24, stone, .012)
            front.box(x, s-.09, 1.74, .32, .10, cap, .035)
            for dx in (-.76, 0, .76):
                front.panel(x+dx, s, .075, h, sash, -.057)
            if m.detail:
                front.panel(x, s+h-.09, 1.6, .09, sash, -.05)
                front.panel(x, s, 1.6, .07, sash, -.05)
                front.panel(x, s+h*.72, 1.6, .045, sash, -.045)
                front.panel(x, s+h-.10, 1.6, .055, iron, -.033)
                front.box(x, s+h+.22, 1.92, .29, .06, cap, .025)
                if (level,j) in ((0,0),(1,2),(2,1),(3,0)):
                    front.panel(x-.38,s+.1,.65,h-.26,"a69f8d",-.08)

    # Pale portal surrounding the recessed bronze and glass lobby screen.
    for x in (.325, 8.085):
        front.box(x, 0, .65, .5, 3.98, stone, -.15)
        front.box(x, 0, .68, .57, .43, "77695e", -.12)
    front.box(4.205, 3.68, 7.11, .54, .44, stone, -.13)
    front.box(4.205, 4.10, 8.41, .29, .12, cap, .055)
    front.box(4.205, 0, 7.11, .53, .14, "93877c", -.13)
    for j in range(6):
        x = 1.23 + 1.19*j
        front.panel(x,.14,1.2,2.54, glass("495358" if j<4 else "354451"),-.33)
        front.panel(x,2.68,1.2,1.01,metal("975a43"),-.33)
        front.box(x-.59,.14,.08,.12,3.54,iron,-.26)
        if m.detail:
            front.panel(x, .18, 1.16, .18, iron, -.24)
            for k in range(4):
                front.panel(x-.44+.29*k,2.73,.035,.89,"ba8063",-.27)
    front.box(4.205,2.56,7.11,.23,.13,iron,-.215)
    if m.detail:
        for x in (6.38,6.64):
            front.box(x,.96,.045,.13,.57,metal("dbb678"),-.19)
        front.box(3,1.12,1.08,.1,.75,metal("a88b64"),-.21)
        for z in (.95,1.91,2.87):
            for x in (.325,8.085):
                front.panel(x,z,.65,.027,"988775",.112)

    for z, depth, height, paint in ((18.39,.23,.13,stone),(18.52,.32,.13,iron),
                                    (18.65,.47,.2,cap),(18.85,.55,.25,"b6a998")):
        front.box(4.205,z,8.41,depth,height,paint,.04)
    # Recessed sixth storey, terrace and service core.
    upper = m.wall((L, STEP), (R, STEP))
    for x in bays:
        upper.panel(x,19.35,1.63,1.68,room_window("495965",*upper.pt(x,19.35)))
        upper.box(x,19.24,1.82,.2,.11,stone)
        if m.detail:
            upper.panel(x,19.35,.07,1.68,sash,.08)
    for y in (STEP, BACK):
        m.box(-.695,y,21.69,8.4,.17,.3,"c8b8a7")
    for x in (L+.09,R-.09):
        m.box(x,-5.2,21.69,.17,17.22,.30,"b6a899")
    m.box(-1.68,-1.28,21.69,3.52,4.72,1.87,brick("865a49"),top="afa69b")
    m.box(-1.68,-1.28,23.56,3.68,4.88,.14,"c3bbb1")
    rear = m.wall((R, BACK), (L, BACK))
    for floor in range(5):
        z=5.76+floor*3.28
        for x in bays:
            rear.panel(x,z,1.45,1.75,room_window("42535b",*rear.pt(x,z)))
            if m.detail:
                rear.box(x,z-.10,1.58,.24,.1,stone)
                rear.panel(x,z,.06,1.75,iron,.08)
    for x,y,z in ((1.65,-4.4,21.69),(-2,-7,21.69),(1.64,-9.6,21.69),
                  (-2.2,7,5),(.38,9,5)):
        m.box(x,y,z,1.52,1.91,.18,iron)
        m.box(x,y,z+.18,1.39,1.76,.72,"bdbab0")
        if m.detail:
            m.column(x,y,z+.9,.5,.06,metal("525857"),12)
            for i in range(-3,4):
                m.box(x,y+i*.12,z+.96,.72,.035,.04,"85847e")
