"""299 Tenth Avenue. Local +X faces the avenue."""
from art import brick, glass, room_window, metal, warm

PLACE = dict(name="299 Tenth Avenue", group="building",
             at=[-74.00251252, 40.75050077], angle=-28.567,
             replace=[[0, 0, 2, 2]], view=[10, .2, 9.8, 20.36, 61, -91])

# Matched party lines, with the three recesses on the court side.
PLAN = [(-13.376,-3.605), (13.293,-3.581), (13.309,3.971),
        (5.926,3.936), (5.920,3.437), (5.291,3.238),
        (-.302,3.236), (-.302,2.352), (-2.739,2.351),
        (-2.739,3.223), (-5.954,3.222), (-5.954,3.910),
        (-6.015,3.910), (-13.373,3.960)]
IRON = metal("302e30")
STONE = "e0c9ab"


def shop(m, f):
    f.panel(3.77, 0, 7.53, 4.45, "926953")
    # Separate walk-up entry and transom.
    f.panel(.84, .08, 1.24, 3.12, "392f2b", .06)
    f.panel(.84, 2.45, 1.08, .65, warm("ead6a2"), .09)
    f.panel(.84, .92, .98, 1.38, glass("43555a"), .09)
    f.box(.84, .02, 1.35, .37, .15, "817971", .16)
    f.box(4.35, 2.96, 5.44, .14, 1.24, IRON, .10)
    f.panel(4.35, 3.13, 5.07, .97, "c7945e", .19)
    # Glazed leaves set forward of the restaurant door.
    f.panel(4.74, .16, 1.02, 2.84, glass("485756"), .07)
    for s,w,n,z,tint in [(2.91,2.42,3,.26,glass("425559")),
                         (6.08,1.6,2,1.04,warm("b89871"))]:
        f.box(s,.14,w,.29,2.84,"b87c43",.17)
        f.panel(s,z,w,2.98-z,tint,.33)
        for i in range(n+1):
            f.panel(s+w*(i/n-.5),z,.055,2.98-z,"e7e1d3",.36)
        for h in (.98,1.68,2.42):
            if h>=z:
                f.panel(s,h,w,.052,"ede6d9",.365)
    f.box(4.18,.12,.17,.35,2.86,"ad6b38",.19)
    f.box(4.75,.01,1.11,.68,.14,"776a61",.34)
    f.box(4.34,2.99,5.64,.78,.12,IRON,.42)
    f.box(4.34,2.69,5.64,.085,.41,"26262b",.81)
    if m.detail:
        for s in (1.56,7.12):
            f.box(s,2.47,.08,.74,.58,IRON,.40)
        for s in (4.32,5.17):
            f.box(s,.15,.065,.12,2.8,"eee5cd",.11)
        for z in (.92,1.58,2.31):
            f.panel(.84,z,1,.055,IRON,.12)
        f.panel(.84,.9,.055,1.4,IRON,.12)
        for s in (2.1,3.6,5.1,6.6):
            f.box(s,4.05,.29,.33,.065,IRON,.23)
        for s in (4.08,5.36):
            for d in (.54,1.18):
                f.box(s,.04,.04,.04,.85,IRON,d)
            f.box(s,.88,.045,.86,.05,IRON,.82)


def escape(m, f, z, floor):
    f.box(3.82,z,4.96,.93,.095,IRON,.51)
    f.box(3.82,z+.96,4.96,.055,.06,IRON,.96)
    for s in (1.37,6.27):
        f.box(s,z,.065,.065,1,IRON,.96)
        f.box(s,z+.96,.05,.91,.055,IRON,.51)
    if m.detail:
        f.box(3.82,z+.31,4.94,.045,.046,IRON,.96)
        for j in range(1,25):
            f.box(1.37+j*.196,z+.08,.028,.033,.89,IRON,.96)
        for j in range(12):
            s=1.57+j*.41
            for sign in (-1,1):
                m.beam(f.pt(s,z+.1,.96),f.pt(s+sign*.13,z+.2,.96),.021,IRON,4)
                m.beam(f.pt(s+sign*.13,z+.2,.96),f.pt(s,z+.31,.96),.021,IRON,4)
    if floor<3:
        a,b=(2.58,4.99) if floor%2 else (4.99,2.58)
        for out in (.29,.84):
            m.beam(f.pt(a,z+.1,out),f.pt(b,z+3.24,out),.055,IRON,4)
        if m.detail:
            for i in range(1,14):
                f.box(a+(b-a)*i/14,z+.09+3.14*i/14,.2,.56,.042,IRON,.56)


def build(m):
    m.prism(PLAN,0,17.66,brick("994f3d"),cap="a7a29a")
    f=m.wall(PLAN[1],PLAN[2])
    back=m.wall(PLAN[-1],PLAN[0])
    shop(m,f)
    for i in range(4):
        z=4.98+3.14*i
        f.box(3.77,z-.19,7.52,.13,.12,"bd886a",.07)
        for j,s in enumerate((1.02,2.76,4.79,6.53)):
            pane=room_window(("506173","697781","425665")[(j+i)%3],*f.pt(s,z))
            if i==3:
                f.arch(s,z,1.37,2.41,STONE,.055)
                f.arch(s,z,1.12,2.24,"422f2a",.08)
                f.arch(s,z+.06,.97,2.09,pane,.105)
                f.box(s,z+2.22,.2,.19,.29,STONE,.13)
            else:
                f.panel(s,z,1.16,2.04,"4c3430",.047)
                f.panel(s,z+.06,1,1.92,pane,.082)
                f.box(s,z+2,1.44,.19,.24,STONE,.10)
            f.box(s,z-.09,1.35,.24,.13,STONE,.12)
            if m.detail:
                f.panel(s,z+.99,1,.068,"ded2bb",.125)
                for x in (s-.49,s+.49):
                    f.panel(x,z+.05,.045,1.82,"c8bda8",.12)
                if i!=3:
                    f.box(s,z+2.22,1.5,.22,.062,"f2debc",.12)
                if (i,j) in ((0,0),(2,3),(3,1)):
                    f.box(s,z+.04,.71,.39,.37,"c2b9a6",.26)
                    f.panel(s,z+.12,.58,.2,"544f4b",.47)
        escape(m,f,z-.36,i)
        for wall,bays in [(back,(.97,2.69,4.79,6.53)),
                          (m.wall(PLAN[5],PLAN[6]),(.98,2.75,4.52)),
                          (m.wall(PLAN[9],PLAN[10]),(.84,2.32))]:
            for s in bays:
                wall.panel(s,z,1,1.84,room_window("536069",*wall.pt(s,z)))
                if m.detail:
                    wall.box(s,z-.09,1.13,.15,.105,"b59780",.07)
                    wall.panel(s,z+.89,1,.07,"bda995",.07)
    for z,d,h,c in [(16.94,.26,.14,STONE),(17.08,.18,.36,"653e34"),
                    (17.44,.39,.16,"b79070"),(17.6,.52,.18,"ebd4ad")]:
        f.box(3.77,z,7.52,d,h,c,d*.49)
    if m.detail:
        for j in range(19):
            f.box(.26+j*.39,17.08,.15,.35,.35,STONE,.175)
    # Inboard parapets leave the adjoining roofs untouched.
    for a,b in zip(PLAN,PLAN[1:]+PLAN[:1]):
        w=m.wall(a,b)
        if w.length>.2 and a!=PLAN[1]:
            w.box(w.length/2,17.66,w.length,.145,.31,"94614e",-.077,top="cab8a5")
    m.box(-1.56,.87,17.66,2.34,2.49,1.61,brick("825343"))
    m.box(-1.56,.87,19.27,2.49,2.62,.14,"d1cabe")
    m.box(-1.56,.87,19.41,1.9,1.94,.09,metal("626467"))
    for x,y in [(-7.55,3.27),(3.98,2.85)]:
        m.box(x,y,17.66,.86,.69,.91,brick("824837"))
        m.box(x,y,18.57,.97,.78,.13,STONE)
        for dx in (-.22,.22):
            m.column(x+dx,y,18.70,.136,.23,IRON,8)
    for x,y in [(-9.2,-.35),(1.75,.35),(8.6,-.48)]:
        m.column(x,y,17.66,.107,.74,metal("777574"),8)
        m.column(x,y,18.4,.16,.08,IRON,8)
