"""Twin rear tenement wings by the West 29th Street rail crossing."""
from art import brick, metal, glass, room_window

PLACE = dict(name="508–510 West 29th Street", group="building",
             at=[-74.00226811, 40.75158202], angle=-29,
             replace=[[0, 0, 4, 4]], frame=320, view=[0, 8, 7, 20.32, 36, -129])

# Start at the park end of the street wall and walk counterclockwise.
PLAN = [(7.669,12.659), (-7.578,12.664), (-7.578,-2.95),
        (-6.306,-2.95), (-6.308,-6.254), (-7.541,-6.253),
        (-7.518,-13.733), (-.502,-13.736), (-.499,-6.747),
        (-1.351,-6.747), (-1.349,-2.863), (1.625,-2.864),
        (1.623,-6.567), (.652,-6.566), (.648,-13.388),
        (7.805,-13.391), (7.808,-6.871), (6.068,-6.87),
        (6.07,-2.776), (7.662,-2.777)]
IRON = metal("39383c")
STONE = "695b56"
SASH = "302f32"


def opening(w, s, z, width, height, detail, index):
    assert s > width/2 and s+width/2 < w.length and min(width,height) > .24
    pane = room_window(("506271","445466","657380","394c59")[index%4], *w.pt(s,z))
    w.panel(s,z,width,height,SASH,.043)
    w.panel(s,z+.09,width-.17,height-.18,pane,.073)
    if detail:
        w.panel(s,z+height*.49,width-.14,.065,SASH,.1)
        w.box(s,z-.075,width+.16,.19,.095,STONE,.075)


def escape(m, x, sign):
    # Paired outward-facing ladders, with brackets back to the brick piers.
    def bar(a,b,r=.036):
        m.beam(a,b,r,IRON,4)
    for k in range(4):
        z=3.68+2.96*k
        m.box(x,13.125,z-.11,3.87,1.02,.11,IRON)
        m.box(x,13.58,z+.86,3.84,.065,.068,IRON)
        for side in (-1,1):
            u=x+side*1.88
            m.box(u,13.12,z+.86,.064,.94,.068,IRON)
            m.box(u,12.68,z,.055,.055,.875,IRON)
            bar((u,12.63,z-.68),(u,13.5,z-.08),.054)
        count=22 if m.detail else 4
        for j in range(count+1):
            m.box(x-1.88+j*3.76/count,13.58,z,.048,.048,.87,IRON)
        if k:
            def point(t,y):
                return (x+sign*(1.22-2.44*t),y,z-.05-2.96*t)
            for y in (12.92,13.43):
                bar(point(0,y),point(1,y),.068)
            if m.detail:
                for i in range(1,13):
                    m.box(*point(i/13,13.175),.19,.58,.05,IRON)
        elif m.detail:
            for dx in (-.25,.25):
                m.box(x+sign*1.45+dx,13.69,1.68,.055,.18,2.52,IRON)
            for i in range(8):
                m.box(x+sign*1.45,13.71,1.73+i*.31,.52,.05,.05,IRON)


def build(m):
    m.prism(PLAN,0,16.21,brick("bcb4a5"),cap="dedacd")
    walls=[m.wall(a,b) for a,b in zip(PLAN,PLAN[1:]+PLAN[:1])]
    front=walls[0]
    front.panel(7.62,0,15.22,3.36,brick("874c3e"),.018)
    front.panel(7.62,3.36,15.22,11.7,brick("b2aba1"),.018)
    front.box(7.62,15.04,15.2,.32,2.06,brick("984d3c"),-.092)
    front.box(7.62,17.1,15.22,.39,.105,"794439",-.091)
    for row in range(4):
        z=3.85+2.96*row
        front.box(7.62,z-.17,15.21,.16,.135,STONE,.048)
        if row:
            front.box(7.62,z+1.92,15.21,.145,.22,STONE,.038)
        for bay in range(8):
            s=1.04+1.88*bay
            opening(front,s,z,1.16,1.94,m.detail,row*3+bay)
            if m.detail:
                for dx in (-.62,.62):
                    front.panel(s+dx,z,.092,1.94,STONE,.078)
                front.box(s,z+1.96,1.41,.21,.18,STONE,.056)
                if row<3:
                    front.box(s,z+2.14,.44,.16,.108,STONE,.042)
                if (row,bay) in [(3,0),(3,3),(3,7),(2,4),(1,7),(0,1)]:
                    front.box(s,z+.03,.76,.43,.375,"b4aa98",.18)
                    front.panel(s,z+.09,.64,.23,"504d49",.407)
    for i,s in enumerate((.99,2.84,5.17,7.79,9.17,12.86,14.43)):
        opening(front,s,1.04 if i!=3 else 1.69,.65 if i==3 else 1.02,
                .98 if i==3 else 1.63,m.detail,i)
    for s in (6.47,10.91):
        front.arch(s,0,1.48,3.17,"b08062",.065)
        front.arch(s,0,1.24,3.02,SASH,.09)
        front.panel(s,.045,1.06,2.32,"65514a",.12)
        front.panel(s,1.05,.82,1.15,glass("37444a"),.15)
        if m.detail:
            front.box(s,0,1.57,.46,.125,"928478",.18)
            front.box(s+.415,.84,.055,.11,.31,"bf9560",.18)
            front.panel(s,.22,.79,.56,"493e39",.153)
    for side in (-1,1):
        escape(m,.045+side*3.91,side)

    # Park wall, air shafts and the two unequal yard elevations.
    for i,centers in {19:[8.55,10.12,11.67], 17:[1.05,2.94],
                      3:[.83,2.48], 6:[.95,2.65,4.36,6.05],
                      14:[1,2.71,4.42,6.13], 9:[1.92],11:[1.85],
                      7:[2.1,4.8],13:[2.15,4.95]}.items():
        for row in range(5):
            for j,s in enumerate(centers):
                small=i==19 and j==1
                opening(walls[i],s,1.01+2.96*row+(.32 if small else 0),
                        .52 if small else .95,1.41 if small else 1.78,
                        m.detail,row+j+i)
    for w in walls[1:]:
        w.box(w.length/2,16.21,w.length,.15,.29,"9d897a",-.076)
    for side in (-1,1):
        x=side*2.34
        m.box(x,2.72,16.2,1.62,1.89,.77,brick("886353"))
        m.box(x,2.72,16.97,1.72,1.99,.12,"574d4a")
        m.box(x*1.7,-1.39,16.2,1.57,1.83,.35,"9b9085")
        m.box(x*1.7,-1.39,16.55,1.44,1.71,.1,glass("667782"))
        if m.detail:
            for dx in (-.32,.32):
                m.box(x*1.7+dx,-1.39,16.65,.055,1.74,.05,IRON)
            for dy in (-.43,.43):
                m.box(x,2.72+dy,17.09,1.19,.49,.08,IRON)
    m.box(.05,6.43,16.21,.14,12.23,.17,"ab9887")
