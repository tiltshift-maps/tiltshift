"""No. 23, from the west foot of the park elevation. Local Y follows the party wall."""
from art import brick, metal, room_window, glass

PLACE = dict(name="23 Washington Square North", group="building",
             at=[-73.998049126694, 40.73208068644], angle=-28.82286,
             view=[4.25, 1, 8.9, 20.55, 67, 17], anchor=[4, 7, 19],
             replace=[[4, 11.3, 3, 3]],
             buildingCut=[[(.51, 25.41), (4.096, 25.41), (4.096, 26.153), (.51, 26.153)]])

iron = metal("312e33")
stone = "ab705a"
cream = "f6e8ce"
slate = "494852"
red = brick("a15e48")


def build(m):
    plan = [(0, 0), (8.505, -.577), (8.505, 17.212), (6.587, 19.089),
            (4.097, 19.089), (4.097, 26.154), (0, 26.154)]
    f = m.wall(*plan[:2])
    m.prism(plan, 0, 2.2, "99614f", cap=False)
    m.prism(plan, 2.2, 15.65, red, "91867c")
    m.prism(plan[:2]+[(8.505, 12), (0, 12)], 15.65, 16.6, red, cap=False)
    # Sloping street roof, short rear fall and standing party cheeks.
    for y, yy in [(0, -.577), (12, 12)]:
        a, b = (0, y, 16.6), (8.505, yy, 16.6)
        c, d = (8.505, 8, 19.42), (0, 8, 19.42)
        m.quad(*((a,b,c,d) if y == 0 else (b,a,d,c)), slate)
        for u,v in [(a,d),(b,c)]:
            m.tri(u, (v[0], v[1], 16.6), v, red)
    # Rear garden room, cross gable and small companion bulkhead.
    m.box(6, 13, 15.65, 4.18, 5, 2.3, brick("a45339"), top=False)
    for y in (10.5, 15.5):
        m.tri((3.91,y,17.95),(8.09,y,17.95),(6,y,18.92),red)
    for x in (3.79,8.21):
        m.quad((x,10.43,17.895),(x,15.63,17.895),(6,15.63,18.92),(6,10.43,18.92),slate)
    m.box(2.75, 13.9, 15.65, 1.4, 4.25, 2.08, "8d8277", top=slate)
    m.box(2.75,16.04,15.65,.92,.12,1.91,cream)
    m.box(2.75,16.12,16.45,.67,.06,.9,glass("344552"))
    for x in (5.05,6.95):
        m.box(x,15.52,15.78,1.25,.09,1.91,cream)
        m.box(x,15.58,15.87,1.09,.06,1.72,room_window("364856",x,15.58,16))
    for x,y in [(.38,7.6),(8.14,8.5)]:
        m.box(x,y,18,.55,1,2.2,red)
        m.box(x,y,20.2,.66,1.12,.13,"80756a")
        for k in (-.25,.25):
            m.column(x,y+k,20.33,.15,.19,iron,8)
    for i in range(3):
        y = 4.85+i*.55
        # This patch is on the western triangle of the front roof.
        def strip(dz):
            return [(x, t, 16.6+2.82*t/8+dz)
                    for x,t in [(.68,y),(3.91,y),(3.91,y+.21),(.68,y+.21)]]
        lower, upper = strip(-.025), strip(.055)
        m.quad(*upper,"c4b8a9")
        for k in range(4):
            m.quad(lower[k-1],lower[k],upper[k],upper[k-1],"86786b")
    if m.detail:
        for x in (5.05,6.95):
            for dx in (-.22,.22):
                m.box(x+dx,15.624,15.87,.046,.034,1.72,"c79d72")
            for z in (16.39,16.96):
                m.box(x,15.629,z,1.1,.04,.045,"c79d72")
        # Small outdoor table in front of the two terrace doors.
        m.box(5.52,16.72,16.36,1.65,.83,.09,"d3a034")
        for x in (4.86,6.18):
            for y in (16.44,17):
                m.box(x,y,15.65,.07,.07,.71,iron)
    for x in (1.04,2.54):
        m.box(x,23.3,15.65,1.05,1.75,.38,"736f69")
        m.box(x,23.3,16.03,.88,1.57,.1,glass("80949b"))
    # Inset terrace guard along the returns.
    deck = [(.14,12),(.14,26),(3.96,26),(3.96,18.95),(6.51,18.95),(8.35,17.13),(8.35,12)]
    for a,b in zip(deck,deck[1:]):
        w=m.wall(a,b)
        n=int(w.length/(.56 if m.detail else 1.45))+1
        w.box(w.length/2,15.65,w.length,.16,.2,"75685f")
        w.box(w.length/2,16.58,w.length,.08,.07,iron)
        for i in range(n+1):
            w.box(w.length*i/n,15.85,.055,.055,.74,iron)
    for j in (2,3,4,6):
        w=m.wall(plan[j],plan[j+1] if j<6 else plan[0])
        for s in {2:[1.35],3:[1.24],4:[1.7,4.8],6:[2.1,5.7]}[j]:
            for z in (2.95,7.1,11.18,13.88):
                if m.detail:
                    w.box(s,z,1.12,.1,1.45,"d0b492")
                else:
                    w.panel(s,z,1.12,1.45,"d0b492")
                w.panel(s,z+.09,.94,1.26,room_window("465665",*w.pt(s,z)),.07)
                if m.detail:
                    w.box(s,z-.07,1.23,.23,.11,stone)
                    w.panel(s,z+.74,.98,.055,cream,.09)

    # Brownstone lintels, small attic lights and two ranks of French windows.
    def sash(x,z,h,width,level):
        f.box(x,z,width,.13,h,cream)
        f.panel(x,z+.09,width-.17,h-.18,room_window("40505c",*f.pt(x,z)),.084)
        f.panel(x,z+.08,.061,h-.16,cream,.104)
        if level in (1,2):
            f.panel(x,z+h-.69,width-.1,.094,cream,.12)
        if m.detail:
            for dx in (-.26,.26):
                f.panel(x+dx*width,z+.08,.029,h-.16,cream,.10)
            for k in range(1,int(h/.44)):
                f.panel(x,z+k*h/int(h/.44),width-.12,.027,"e4d6c0",.115)
        if level<4:
            f.box(x,z-.12,width+.18,.27,.12,stone)
        if level in (2,3):
            f.box(x,z+h+.03,width+.29,.22,.37,"985e47")
        if level==1:
            for d in (-1,1):
                u=x+d*(width/2+.3)
                f.box(u,z,.55,.15,h,"383838")
                if m.detail:
                    for k in range(2):
                        f.panel(u,z+.12+k*h/2,.4,h/2-.23,"494741",.094)
        if level==0:
            for i in range(6):
                f.panel(x+(i-2.5)*.19,z,.038,h,iron,.122)
    for level,(z,h,width) in enumerate([(.33,1.43,1.19),(2.48,3.36,1.29),
                                         (6.95,3.17,1.23),(11.2,2.63,1.21),(14.84,1.41,1.27)]):
        for x in ([4.5,7.12] if level<2 else [1.71,4.42,7.13]):
            sash(x,z,h,width,level)
    for z,h,d,c in [(14.59,.1,.16,stone),(16.25,.12,.25,"baa892"),
                    (16.37,.19,.47,"e3d1b5"),(16.56,.14,.72,cream)]:
        f.box(4.26,z,8.52,d,h,c,d*.38)
    f.box(5.79,2.19,5.27,.54,.17,iron,.19)
    # Portico and stoop.
    f.box(1.58,2.28,1.96,.16,3.41,cream)
    f.box(1.58,2.29,1.55,.1,2.72,"28252b",.11)
    f.panel(1.58,5.12,1.54,.46,glass("746958"),.105)
    if m.detail:
        for x in (1.2,1.96):
            for z in (2.49,3.74):
                f.box(x,z,.6,.07,1.07,"413938",.172)
                f.panel(x,z+.07,.48,.93,"2c292b",.226)
            f.panel(x,5.11,.046,.49,cream,.13)
            f.box(x,3.52,.1,.127,.19,"c5a267",.226)
    f.box(1.58,0,2.79,1.18,2.28,stone,.59)
    for i in range(11):
        y=1.18+.265*(i+.5)
        f.box(1.58,0,2.23,.265,2.28*(11-i)/11,stone,y)
        if m.detail:
            f.box(1.58,2.28*(11-i)/11-.07,2.26,.042,.07,"c98e6d",y+.154)
    for x in (.49,2.67):
        f.box(x,2.28,.51,.51,.21,"be8366",.85)
        m.column(*f.pt(x,2.49,.85),.202,3.06,stone,12,upper=.166)
        f.box(x,5.55,.54,.53,.25,stone,.85)
        if m.detail:
            for dx in (-.18,.18):
                m.beam(f.pt(x+dx,5.64,1.06),f.pt(x+dx,5.64,1.18),.132,"c58b70",10)
        m.beam(f.pt(x,3.04,1.19),f.pt(x,.77,4.09),.053,iron,6)
        for i in range(0,11,1 if m.detail else 2):
            f.box(x,2.28*(11-i)/11,.058,.06,.79,iron,1.19+.265*i)
    for z,h,d,c in [(5.8,.16,1.21,"885442"),(5.96,.43,1.15,stone),(6.39,.17,1.32,"bd8162")]:
        f.box(1.58,z,2.91,d,h,c,d/2-.02)
    # Iron gallery with returns and corbels.
    f.box(4.26,6.56,8.49,1.36,.2,iron,.62)
    for x in (3.32,4.85,6.38,8.01):
        m.beam(f.pt(x,6.06),f.pt(x,6.59,1.02),.068,iron)
    for z in (6.88,7.74):
        f.box(4.26,z,8.36,.073,.065,iron,1.23)
        for x in (.11,8.41):
            f.box(x,z,.07,1.2,.065,iron,.6)
    n=56 if m.detail else 16
    for i in range(n+1):
        f.box(.11+8.3*i/n,6.76,.043,.046,1,iron,1.23)
    for x in (.11,8.41):
        for y in (.18,.54,.9):
            f.box(x,6.76,.044,.043,1,iron,y)

    # Park-facing areaway. Keep the stair and basement access clear.
    for x,w in ((3.9,1.65),(7.06,2.41)):
        f.box(x,0,w,.72,.28,"70564a",3.27)
        f.box(x,.28,w+.05,.78,.63,"566532",3.27)
        if m.detail:
            n=round(w/.36)
            for k in range(n):
                f.box(x+w*((k+.5)/n-.5),.84,w/n,.71,.13+.055*(k%3),
                      ("68783e","727e43","62733b")[k%3],3.27)
    for z in (.16,.94):
        f.box(5.73,z,5.38,.073,.06,iron,3.86)
        for x in (3.07,8.39):
            f.box(x,z,.063,3.84,.06,iron,1.92)
    n=36 if m.detail else 14
    for i in range(n+1):
        f.box(3.07+5.32*i/n,0,.046,.047,1.08,iron,3.86)
    n=24 if m.detail else 6
    for x in (3.07,8.39):
        for i in range(n):
            f.box(x,0,.046,.047,1.08,iron,3.84*(i+.5)/n)
