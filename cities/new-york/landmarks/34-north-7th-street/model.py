"""The Edge North, in block axes. Positive y faces North 7th."""
from art import glass, metal, room_window

PLACE = dict(name="The Edge North Tower", group="building",
             at=[-73.96255439, 40.72047032], angle=-39.48,
             view=[-1, 0, 23, 18.45, 62, 177], anchor=[-12, 5, 58.2],
             replace=[[0, 0, 3, 3]])

# Clockwise from the south party wall around the west wing and entrance.
south = [(-3.005,-18.773), (-3.005,-38.642), (-21.993,-38.638),
         (-30.678,-38.214), (-31.567,-34.227), (-32.802,-34.199), (-33.455,-.939)]
porch = [(-32.382,-.921), (-32.092,2.643), (-31.103,2.697), (-30.139,11.636)]
bend = [(-28.513,11.986), (-27.523,15.089), (-27.032,15.9),
        (-26.484,16.673), (-25.911,17.367), (-25.226,18.089),
        (-24.523,18.725), (-23.776,19.309), (-22.988,19.836),
        (-22.164,20.305), (-21.309,20.713), (-20.426,21.057),
        (-19.52,21.337), (-18.596,21.55), (5.67,22.612)]
kent = [(5.635,24.194), (36.273,24.493), (52.278,24.489),
        (52.278,3.03), (35.982,3.035), (35.982,6.241), (25.289,6.244)]
court = [(25.289,1.244), (8.357,1.248), (7.884,-.261), (.583,-.136),
         (.622,2.161), (-3.82,2.238), (-3.809,2.848), (-8.799,2.934),
         (-8.858,-.606), (-10.033,-.586), (-10.288,-15.678)]
link = [(1.384,-15.681), (1.384,-18.774)]
stone, roof, trim = "dfd3c2", "bebdb6", metal("b2bdbe")
shadow, rail = metal("465260"), glass("286184")


def build(m):
    def mass(path, base, top, color=stone):
        m.prism(path[::-1], base, top, color, cap=roof)

    # Terrace outlines share edges, including the dogleg beside the court.
    mass(south + porch + bend + kent + court + link, 0, 5.6)
    heel = [(-10.288,-20.8), (-3.005,-20.8)]
    seam = [(-28.57,-.85), (-28.68,-8.78)]
    mass(south[1:] + seam + [(-28.1,-11.57), (-26.4,-16.15),
         (-20.7,-16.15), (-20.7,-14.68), (-18.15,-14.68),
         (-18.15,-15.678), court[-1]] + heel, 5.6, 26.2)
    mass([south[-1]] + porch + [bend[0], seam[0]], 5.6, 7.3)
    step = [(25.289,11.82), (23.17,11.82), (23.17,22.61)]
    mass([bend[-1]] + kent + step, 5.6, 20.4)
    mass(seam[::-1] + bend + step[::-1] + court +
         [(-16.67,-15.678), (-16.54,-8.97)], 5.6, 26.3)

    # Main residential shoulders, penthouse returns and louvred crown.
    front = [(-28.38,11.4), (-21.3,11.3), (-21.26,16.04),
             (-15.68,15.97), (-15.65,18.65), (-1.86,18.43),
             (-1.91,16.52), (2.61,16.44), (2.56,15.02), (8.36,14.95)]
    mass([seam[1]] + front + [(8.25,6.9), (6.91,2.08), court[4]] +
         court[5:] + [(-16.67,-15.678), (-16.54,-8.97)], 26.3, 46.7)
    mass([front[0]] + bend[:3] + [(-26.49,16.68), (-22.16,17.41),
         (-21.67,18.3)] + front[4:0:-1], 26.3, 34.8)
    mass([seam[1], (-16.54,-8.97), (-16.67,-15.678), (-18.15,-15.678),
          (-18.15,-14.68), (-20.7,-14.68),
          (-20.7,-16.15), (-26.4,-16.15), (-28.1,-11.57)], 5.6, 32)
    mass([(-26.64,-9.05), (-18.15,-9.05), (-18.15,-14.68), (-25.38,-14.56),
          (-26.64,-11.55)], 32, 35.5)
    mass([(-18.15,-8.97), (-16.54,-8.97), (-16.67,-15.678),
          (-18.15,-15.678)], 32, 43.5)
    mass([(6.91,2.08)]+court[1:5], 26.3, 43.3)
    crown = [(-21.5,-.37), (-21.35,11.03), (-3.05,10.73),
             (-3.19,2.84), (-8.799,2.934), (-8.858,-.606)]
    mass(crown, 46.7, 57.76, shadow)
    m.box(-12.3,5.25,57.76,19.55,12.97,.34,trim,top="eceae0")
    m.box(-14,4.5,58.1,4,7,.1 if not m.detail else .04,shadow,bottom=False)
    if m.detail:
        for j in range(12):
            y = 1.24+.58*j
            m.box(-14,y,58.14,3.94,.17,.06,trim,bottom=False)
    m.box(.55,7.4,46.7,6.9,2.25,3.8,stone,top=roof,bottom=False)

    def balcony(w, s, z, width, depth=1.56):
        w.box(s,z,width,depth+.12,.22,"afa89f",depth/2-.06)
        # Continuous blue safety glass seated directly on each slab.
        left, right = s-width/2, s+width/2
        for a,b in [((left,.02),(left,depth)), ((left,depth),(right,depth)),
                    ((right,depth),(right,.02))]:
            m.quad(w.pt(a[0],z+.22,a[1]),w.pt(b[0],z+.22,b[1]),
                   w.pt(b[0],z+1.22,b[1]),w.pt(a[0],z+1.22,a[1]),rail)
        if m.detail:
            w.box(s,z+1.2,width+.08,.09,.07,shadow,depth)
            for i in range(5):
                w.panel(left+i*width/4,z+.21,.065,1.01,trim,depth+.025)

    def facade(a,b,n,first,count,full=(),decks=(),loft=False,base=True):
        w = m.wall(a,b)
        dx = (w.length-.54)/n
        for i in range(n):
            s = .27+(i+.5)*dx
            tall = i in full
            if base:
                w.panel(s,.4,dx-.23,4.55,glass("476478"),.065)
                if m.detail:
                    w.panel(s,3.66,dx-.18,.11,trim,.12)
                    w.panel(s,.4,.1,4.55,trim,.14)
            for j in range(first,first+count):
                floor = 5.5+3.12*j
                z = floor+(.13 if tall else .69)
                width = dx*(.96 if tall else .62)
                h = 2.93 if tall else 1.83
                tint = room_window(("7c9fb4","89aabc","7796aa")[(i+j//3)%3],*w.pt(s,z))
                w.panel(s,z,width,h,tint,.073)
                if m.detail:
                    for offset in ((-.24,0,.24) if tall else (0,)):
                        w.panel(s+offset*width,z,.082,h,trim,.13)
                    if tall:
                        w.panel(s,z+.64,width,.075,trim,.155)
                    else:
                        w.panel(s,z-.075,width+.11,.098,trim,.103)
                if i in decks and (not loft or j%2==0):
                    balcony(w,s,floor,dx*.94)
        if m.detail:
            for i in range(n+1):
                if i in full or i-1 in full:
                    w.box(.27+i*dx,5.5+3.12*first,.1,.21,count*3.12,trim,.06)

    # The duplex fronts alternate double-height window stacks with loggias.
    facade(kent[2],kent[1],4,0,4,range(4),(1,3),True)
    facade(kent[1],kent[0],7,0,4,range(7),(1,3,5),True)
    facade(kent[3],kent[2],5,0,4,(0,3,4),(1,3),True)
    facade(bend[-1],bend[-2],6,0,6,(0,1,2,3,5),(1,3),True)
    facade(south[-1],south[-2],8,0,6,(0,3,4,5,7),(2,6))
    facade(south[3],south[2],2,0,6,(0,1))
    facade(south[2],south[1],5,0,6,(1,2,4))
    facade((23.17,22.61),bend[-1],5,5,1,(),base=False)
    facade((-25.38,-14.56),(-18.15,-14.68),2,8,1,(0,1),base=False)
    facade((-26.49,16.68),bend[2],1,7,2,(0,),base=False)
    facade((-22.16,17.41),(-26.49,16.68),2,7,2,(0,1),base=False)
    facade(front[4],(-21.67,18.3),2,7,2,(0,1),base=False)
    facade(court[1],court[0],4,0,6,(0,3))
    facade(court[-1],court[-2],4,0,13,(0,2,3),(2,))
    facade(court[3],court[2],2,0,12,(0,1))
    facade(court[7],court[6],2,0,13,(0,1))
    facade(front[5],front[4],4,7,6,(0,2,3),(0,3),base=False)
    facade(front[9],front[8],2,7,6,(0,1),(1,),base=False)
    facade((8.25,6.9),front[9],2,5,8,(0,1),(0,),base=False)
    facade(front[0],seam[1],5,7,6,(0,3,4),(0,3),base=False)
    facade(bend[0],seam[0],3,1,5,(0,2),(0,),base=False)
    facade(front[2],front[1],1,10,3,(0,),base=False)
    facade(front[3],front[2],2,10,3,(0,1),(0,),base=False)
    facade(front[1],front[0],2,10,3,(0,1),(1,),base=False)

    # Rounded street corner and recessed lobby below the tower.
    for a,b in zip(bend[1:13],bend[2:14]):
        w = m.wall(b,a)
        for j in range(7):
            z = .45 if not j else 5.63+(j-1)*3.12
            w.panel(w.length/2,z,w.length-.065,4.55 if not j else 2.91,glass("739ab2"),.07)
    # Dark base at the service end, with a louvred utility door.
    service = m.wall(porch[0],south[-1])
    service.panel(.54,.15,.92,3.1,shadow,.065)
    if m.detail:
        for i in range(8):
            service.panel(.54,1.9+i*.14,.76,.053,trim,.12)
    lobby = m.wall(porch[-1],porch[-2])
    lobby.panel(4.5,.22,6.2,5.8,glass("314857"),.09)
    lobby.box(4.5,4.35,7.4,3.4,.29,shadow,1.6)
    lobby.box(4.5,4.64,7.6,3.5,.11,trim,1.6)
    for s in (2.65,4.5,6.35):
        lobby.box(s,0,.13,.22,4.35,trim,.16)
    lobby.panel(4.5,3.24,6.3,.14,trim,.2)
    if m.detail:
        # Capped terrace edges and the individual roof access huts.
        for a,b,z in [(south[3],south[2],26.2),(south[2],south[1],26.2),
                      (south[-1],south[-2],26.2),(kent[3],kent[2],20.4),
                      (kent[2],kent[1],20.4),(kent[1],kent[0],20.4),
                      (bend[-1],bend[-2],26.3),(front[5],front[4],46.7)]:
            w=m.wall(a,b)
            w.box(w.length/2,z,w.length-.12,.27,.43,stone,-.17,trim)
        for x,y,z in [(-29,-21,26.2),(-12,-30,26.2),(48,18,20.4),
                      (20,16,26.3),(-24,5,46.7),(-6,14,46.7)]:
            m.box(x,y,z,2.1,3,1.45,stone,top=trim,bottom=False)
            m.box(x,y,z+1.45,2.3,3.2,.16,shadow,bottom=False)
    for a,b in zip(crown,crown[1:]+crown[:1]):
        w=m.wall(b,a)
        for i in range(1,14 if m.detail else 4):
            w.panel(w.length/2,46.8+i*(.74 if m.detail else 2.5),w.length,.16,metal("72818a"),.06)
        if m.detail:
            for i in range(round(w.length/2)):
                w.box(.4+i*2,46.7,.13,.2,11.06,trim,.05)
    for x,y,z,dx,dy,h in [(42.15,9.04,20.4,4.5,2.65,2.4),(38.98,13.12,20.4,9,3.23,2.4),
                          (12.2,8.45,26.3,7.8,3.65,2.6),(-21.7,-22.3,26.2,2.9,5.4,2.9)]:
        m.box(x,y,z,dx,dy,h,trim,top="dddcd5",bottom=False)
        if m.detail:
            for i in (-1,1):
                m.column(x+i*dx*.24,y,z+h,min(dx*.19,dy*.32),.18,shadow,10)
