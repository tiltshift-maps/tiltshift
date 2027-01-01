"""501 West 23rd. Local x runs toward Tenth, y up the avenue."""
from art import glass, metal, room_window

PLACE = dict(name="Jim Kempner Fine Art", at=[-74.00426054, 40.7479936],
             angle=-28.91, group="building", replace=[[0, 0, 2, 2]],
             view=[1, -1.4, 5.9, 20.48, 57, -14])

oxide = metal("80483a")
umber = metal("673b33")
frame = metal("302e33")
pearl = "e7e3d9"
felt = "615f5e"
zinc = metal("a6aca9")


def build(m):
    box = m.box
    W, S, E, N = -4.233, -9.482, 7.648, 6.714
    X = 1.39
    # Roof partitions registered to the block. The skinny low strip beside
    # the front studio is the reveal under the projecting upper bay.
    # Return to the surveyed west edge behind 505 and its rear trim.
    west = [(-4.804,N),(-4.804,2.69),(-4.70,2.69),(-4.70,2.49),(W,2.49)]
    outline = [(W,S),(X,S),(X,-.91),(E,1.62),(E,N),*west]
    m.prism(outline, 0, 6.2, umber, felt)
    def slab(a,b,c,d,z,h,t):
        box((a+c)/2,(b+d)/2,z,c-a,d-b,h-z,t,top=felt,bottom=False)

    slab(W,S,.57,-6.86,6.2,9.3,pearl)
    slab(W,-6.86,.57,-3.47,6.2,10.9,pearl)
    step = [(W,-1.93),(-2.36,-1.93),(-2.36,-.44),(-1.9,-.44),
            (-1.9,1.48),(.57,1.48)]
    m.prism([(W,-3.47),(.57,-3.47),*step[::-1]],6.2,9.8,pearl,felt)
    m.prism([*step,(.57,N),*west],6.2,13.5,metal("535051"),felt)
    slab(.57,2.8,4.28,N,6.2,9,pearl)

    def lights(a,b,z,h,n,trim=frame,shaded=()):
        wall=m.wall(a,b)
        pitch=wall.length/n
        for i in range(n):
            s=(i+.5)*pitch
            color=("709298","86a4a9","587985")[i%3]
            pane = glass(color) if i in shaded else room_window(color,*wall.pt(s,z))
            wall.panel(s,z,pitch-.045,h,pane,.047)
        for i in range(n+1):
            wall.box(i*pitch,z,.075,.108,h,trim,.068)
        for t in (z-.09,z+h):
            wall.box(wall.length/2,t,wall.length+.09,.16,.09,trim,.075)
        if m.detail:
            wall.box(wall.length/2,z-.12,wall.length+.13,.26,.045,zinc,.09)

    # Street picture window turns into the two-storey garden wall.
    lights((-1.83,S),(1.32,S),3.27,2.65,1)
    lights((X,S),(X,-.94),.26,2.77,4)
    lights((X,S),(X,-.94),3.27,2.65,4,shaded=(2,3))
    lights((X,-.91),(E,1.62),.24,2.79,3)
    lights((X,-.91),(E,1.62),3.27,2.65,3)
    lights((E,1.68),(E,4.13),.18,2.72,2)
    lights((E,1.68),(E,4.13),3.27,2.65,1,shaded=(0,))
    box(E+.049,5.41,0,.11,2.5,6.24,metal("999796"))
    if m.detail:
        for y in (4.33,5.47,6.49):
            box(E+.12,y,0,.045,.04,6.24,frame)
        for x in (-3.72,-2.64,-1.56,-.48,.6):
            box(x,S-.018,.12,.023,.04,3,umber if x>0 else frame)
        box((W+X)/2,S-.04,.03,X-W,.09,.18,"ada29a")

    # Narrow white fins and deep weathering steel oriel.
    lights((-3.99,S),(.44,S),6.65,2.17,7,pearl)
    lights((.57,S+.09),(.57,-6.93),6.65,2.17,2,pearl)
    lights((W+.23,-6.86),(.39,-6.86),9.4,1.28,2,pearl)
    box(.995,-5.15,6.21,1.04,3.39,3.08,oxide)
    box(1.01,-5.15,6.12,1.14,3.53,.15,frame)
    lights((1.515,-6.68),(1.515,-3.64),6.47,2.53,1)
    lights((.57,-3.39),(.57,1.38),6.46,3.1,3)
    lights((-1.82,1.48),(.47,1.48),9.96,3.05,1)
    lights((.57,1.57),(.57,4.85),9.32,3.67,2)
    lights((.69,2.8),(4.15,2.8),6.48,2.24,2,pearl)
    lights((4.28,2.95),(4.28,5.55),6.48,2.24,2,pearl)
    box(-.59,1.22,13.08,2.49,.69,.2,frame)
    box(.79,3.1,13.08,.6,3.64,.2,frame)

    # Gravel court and open steel perimeter with alternating solid plates
    # and voids. The beams span across the cut-out street corner.
    m.prism([(X,S),(E,S),(E,1.62),(X,-.91)],0,.105,"c3b399")
    def plate(a,b,z,h,t):
        wall=m.wall(a,b)
        wall.box(wall.length/2,z,wall.length,.14,h,t,-.07)
    south=((X,S),(E,S))
    east=((E,S),(E,1.62))
    for side in (south,east):
        plate(*side,3.04,.17,frame)
        plate(*side,5.97,.22,frame)
    plate(*south,.1,.16,"aca198")
    plate((X,S),(3.65,S),.26,2.78,oxide)
    plate((3.79,S),(E,S),.26,2.78,umber)
    plate((X,S),(4.16,S),3.21,2.76,oxide)
    plate((E,S),(E,-.39),.1,.16,"aca198")
    plate((E,S),(E,-5.91),.26,2.78,oxide)
    plate((E,-5.77),(E,-.39),.26,2.78,umber)
    plate((E,-5.77),(E,-1.73),3.21,2.76,oxide)
    box(E-.07,S+.07,3.21,.14,.14,2.76,frame)
    # Glazed avenue gate, transom and recessed pull
    plate((E,-.39),(E,1.62),.1,2.94,frame)
    lights((E,-.26),(E,1.47),.18,2.47,2)
    if m.detail:
        box(E+.135,.5,.81,.08,.05,.82,zinc)
        for y in (-4.41,-3.06):
            box(E+.01,y,.29,.025,.026,5.66,umber)
        for i in range(5):
            box(6.61-i*.72,.48-i*.28,.108,.65,.72,.046,"ab9e91")

    # Raised glazing, roof edges and small services on the low east roof.
    def curb(x,y,z,w,d,t):
        box(x,y,z,w,d,.13,t,bottom=False)
        box(x,y,z+.13,w-.14,d-.14,.06,glass("799599"))
        if m.detail:
            box(x,y,z+.19,.045,d,.04,zinc)
    curb(-1.86,-8.8,9.3,4.27,.92,pearl)
    curb(-2.18,-5.07,10.9,2.06,2.02,frame)
    curb(2.39,4.71,9,3.03,2.69,zinc)
    for x,y,z,w,d in [(-1.83,-5.165,10.9,4.76,3.39),
                      (-1.83,-8.17,9.3,4.76,2.62),(2.42,4.75,9,3.7,3.88)]:
        for i in (-1,1):
            box(x+i*(w-.08)/2,y,z,.08,d,.13,pearl)
            box(x,y+i*(d-.08)/2,z,w-.16,.08,.13,pearl)
    for y in (4.09,5.63):
        box(5.74,y,6.2,1.16,1.29,.71,zinc)
        m.column(5.74,y,6.91,.42,.055,frame,10)
        if m.detail:
            for i in range(-2,3):
                box(5.74+i*.13,y,6.97,.035,.61,.03,zinc)
    box(6.71,4.83,6.2,.35,2.86,.26,"aaa59e")
    box(-3.13,4.86,13.5,2.12,2.26,.09,metal("444341"))
