"""Two cast iron fronts and the recessed office addition at 893 Broadway."""
from art import brick, metal, glass, room_window

PLACE = dict(name="893 Broadway · 13 East 19th Street", group="building",
             at=[-73.99023581, 40.73888022], angle=-28.823545,
             view=[20.9, 3.4, 11.2, 20.97, 36, -58], frame=320, detail=62,
             replace=[[0, 0, 1, 1]])

# The west wall follows the two registered tiers of 0_0/97. Return to
# the survey corner beyond that building, under the shared line with 895.
plan = [(-13.015,-16.313), (-5.627,-16.313), (-5.627,-3.211),
        (-3.924,-3.211), (-3.924,-1.186), (22.352,-1.186),
        (19.491,7.994), (-13.561,7.994), (-13.561,7.24),
        (-13.05,7.24), (-13.015,-10.72)]
ivory, white, shade = "eee5d4", "fff8ea", "c9bca8"
iron, trim = metal("302f30"), metal("545453")


def front(m, wall, broadway):
    w = wall.length
    mid = w/2
    # Seed lights at the original survey bay centres through the west fit.
    survey_w = w if broadway else 7.934
    box, panel = wall.box, wall.panel
    # Deep painted reveals, broad fascia over the showroom and stepped sill lines.
    panel(mid, 0, w, 18.58, ivory, .035)
    if broadway:
        # Return the painted jambs past the dark reveal at both party walls.
        for x in [.21,w-.21]:
            for z,h in [(0,5.35),(5.53,.44),(6.24,3.37),(9.84,.58),
                        (10.67,2.73),(13.63,.97),(14.87,2.64)]:
                box(x,z,.4,.36,h,ivory,.2)
                if m.detail:
                    box(x,z+.07,.227,.04,h-.14,white,.39)
    divisions = [0, .25, .75, 1] if broadway else [0, .37, .685, 1]
    for i, (a,b) in enumerate(zip(divisions, divisions[1:])):
        s, width = (a+b)*mid, (b-a)*w-.22
        panel(s, .08, width, 5.26, iron, .085)
        panel(s, 3.94, width-.16, 1.24, glass("455359"), .12)
        door = (i==0 if broadway else i==1)
        seed = w - (1-(a+b)/2)*survey_w
        light = room_window("647879", *wall.pt(seed, .42))
        panel(s, .18 if door else .47, width-.19, 3.04 if door else 2.75, light, .125)
        if m.detail:
            box(s, 3.24, width, .10, .12, trim, .13)
            box(s, .05, width, .24, .11, shade, .13)
            if door:
                box(s, .18, .072, .09, 3.04, iron, .16)
                for side in [-1,1]:
                    box(s+side*.13, .92, .04, .08, .72, metal("ba955f"), .195)
            elif not broadway:
                box(s, .47, .07, .09, 2.75, trim, .16)
    for i, a in enumerate(divisions):
        s = .2+(w-.4)*a
        box(s, 0, .32, .29, 5.36, ivory, .15)
        if m.detail:
            for z,h,d in [(0,.22,.49),(.22,.34,.39),(.56,.09,.43),
                          (3.81,.11,.39),(3.92,.14,.45),(5.21,.15,.46)]:
                foot = min(d, 2*s) if not broadway and i == 0 else d
                box(s,z,foot,.42,h,white,.186)
            for dx in [-.096,0,.096]:
                box(s+dx,.67,.029,.055,3.12,shade,.30)
            for j in range(6):
                box(s,4.1+.18*j,.16,.08,.072,white,.30)

    n = 4 if broadway else 3
    bay = (w-.54)/n
    for floor,(z,h) in enumerate([(6.24,3.37),(10.67,2.73),(14.87,2.64)]):
        for j in range(n):
            s = .27+(j+.5)*bay
            panel(s,z,bay-.12,h,iron,.08)
            tint = ("536775","677780","435562")[(j+floor*2)%3]
            seed = w-.27-(n-j-.5)*(survey_w-.54)/n
            panel(s,z+.1,bay-.32,h-.2,room_window(tint,*wall.pt(seed,z)),.124)
            panel(s,z+h*.48,bay-.26,.09,iron,.16)
            if m.detail:
                bars = [0] if broadway else [-.15,.15]
                for dx in bars:
                    panel(s+dx*bay,z+.1,.036,h-.2,trim,.15)
                if not broadway:
                    for u in [.245,.745]:
                        panel(s,z+h*u,bay-.29,.038,trim,.154)
                box(s,z-.04,bay-.23,.22,.083,shade,.12)
        for j in range(n+1):
            s = .27+j*bay
            width = .20 if 0<j<n else .41
            box(s,z,width,.24,h,white,.14)
            if m.detail:
                box(s,z+h*.77,width+.115,.31,.11,ivory,.18)
                box(s,z+h*.77-.075,width+.05,.29,.075,shade,.168)
                if j in (0,n):
                    box(s,z+.23,.22,.05,h*.6,ivory,.27)
                    for u in [.29,.59]:
                        box(s,z+h*u,.24,.11,.09,white,.30)
                if not broadway:
                    box(s,z-.52,.16,.16,.16,white,.15)
        box(mid,z-.15,w,.35,.15,white,.18)
        box(mid,z+h,w,.27,.105,shade,.14)
        if m.detail:
            box(mid,z-.24,w,.19,.09,shade,.106)
            box(mid,z+h+.105,w,.39,.11,white,.20)
    box(mid,5.36,w,.31,.16,white,.16)
    box(mid,17.8,w,.38,.17,shade,.20)
    box(mid,18.33,w,.82,.25,white,.40)
    if m.detail:
        box(mid,18.58,w,.88,.092,ivory,.43)
        for j in range(n*10):
            box((j+.5)*w/(n*10),17.97,.082,.52,.36,ivory,.30)
    for j in range(n+1):
        box(.27+j*bay,17.73,.21,.69,.60,white,.35)


def build(m):
    deck = 18.58
    m.prism(plan,0,deck,brick("947766"),"b7a18a")
    front(m,m.wall(plan[5],plan[6]),True)
    front(m,m.wall(plan[0],plan[1]),False)
    # Set back from both street decks, with a wider plant zone at the elbow.
    pent = [(-12.91,-10.97),(-5.74,-10.97),(-5.74,-3.08),
            (-4.06,-3.08),(-4.06,-1.06),(15.94,-1.06),
            (15.94,7.88),(-12.945,7.88)]
    m.prism(pent,deck,22.18,metal("585955"),"898984")
    for i in [0,5]:
        face = m.wall(pent[i],pent[i+1])
        width = face.length/5
        for j in range(5):
            s = (j+.5)*width
            seed = s if i else face.length-(4.5-j)*7.72/5
            face.panel(s,18.76,width-.12,2.92,
                       room_window("526c76",*face.pt(seed,18.76)),.04)
            if m.detail:
                face.box(s,21.02,width-.08,.08,.055,iron,.055)
        face.box(face.length/2,21.8,face.length,.32,.2,trim,.13)
    for i in [0,5]:
        edge = m.wall(plan[i],plan[i+1])
        edge.box(edge.length/2,deck,edge.length,.29,.39,ivory,-.15)
        edge.box(edge.length/2,19.63,edge.length,.079,.08,iron,-.15)
        count = 24 if m.detail else 8
        for j in range(count+1):
            edge.box(.06+(edge.length-.12)*j/count,18.97,.047,.047,.66,iron,-.15)
    for i in (1,4,6,7,8,9,10):
        wall = m.wall(plan[i], plan[(i+1)%len(plan)])
        wall.box(wall.length/2,deck,wall.length,.10,1.07,"978a7a",-.05)
    # Roof hatch, grouped condensers and low service runs.
    m.box(-10,3.9,22.18,5.2,5.42,1.92,"827e75")
    m.box(-10,3.9,24.10,5.38,5.6,.17,"b0afa6")
    for x,y in [(-10,-3.7),(-10,-7.3),(-3,5.5),(1,5.5)]:
        m.box(x,y,22.18,3.12,2.46,.23,trim)
        m.box(x,y,22.41,2.90,2.22,1.12,"b6b5a9")
        if m.detail:
            for dx in [-.69,.69]:
                m.column(x+dx,y,23.53,.56,.09,iron,12)
                m.column(x+dx,y,23.62,.16,.05,trim,8)
            for j in range(5):
                m.box(x,y-1.12,22.56+j*.16,2.53,.05,.076,trim)
    m.box(5.4,2.57,22.18,16.8,.59,.32,"aeaaa2")
    m.box(-5.1,2.57,22.18,4.2,.74,.41,"bebbaf")
