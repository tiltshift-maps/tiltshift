"""West eight bays of the Centennial Brewery frontage."""
from art import glass, metal, room_window

PLACE = dict(name="409–411 West 14th Street", at=[-74.00597466, 40.7415363],
             angle=-29.14545, group="building", replace=[[0, 0, 2, 2]],
             view=[0, -12, 11, 20.16, 53, 33], frame=390)

W = 7.652
F = -16.155
STEP = 8.46
cream = "d7c698"
stone = "f5edda"
iron = metal("37383e")
edge = metal("56575a")
slate = metal("797977")
roof = "e8e5d9"
shadow = "504740"


def build(m):
    a, b = (-W, F), (W, F)
    m.prism([a, b, (W, STEP), (-W, STEP)], 0, 19.4, cream, cap=roof)
    m.prism([(-W, STEP), (W, STEP), (W, 15.45), (-W, 15.44)],
            0, 10.2, "af9781", cap="908c82")
    front = m.wall(a, b)
    storefront(m, front)
    upper(m, front)
    crown(m, front)
    services(m)
    rear = m.wall((W, STEP), (-W, STEP))
    for z in (11.25, 15.05):
        for i in range(8):
            x = 1.18 + i*1.85
            rear.panel(x, z, 1.12, 2.15, shadow)
            rear.panel(x, z+.1, .94, 1.96, room_window("57696f", *rear.pt(x,z)), .07)
            if m.detail:
                rear.box(x, z-.07, 1.24, .19, .11, stone, .08)
                rear.panel(x, z+1, .94, .08, iron, .105)


def storefront(m, wall):
    # Taller than a single storey, with two ranks of transoms.
    wall.box(W, 0, 2*W, .16, 6.34, iron, .07)
    grid = [.21, 1.92, 3.62, 5.33, 7.49, 9.61, 11.53, 13.49, 15.09]
    for i, (l, r) in enumerate(zip(grid, grid[1:])):
        x, width = (l+r)/2, r-l-.19
        assert width > 1.1
        door = i in (3, 4, 7)
        wall.panel(x, .12, width, 2.73, room_window("293a45", *wall.pt(x,.12)), .18)
        wall.panel(x, 3.12, width, 1.23, glass("465362"), .18)
        wall.panel(x, 4.61, width, 1.31, glass("34424b"), .18)
        if m.detail:
            if door:
                wall.box(x, .07, 1.14, .11, 2.76, "212329", .22)
                wall.panel(x, .26, .97, 2.46, glass("384651"), .304)
                wall.box(x-.34, .88, .047, .12, .86, metal("d7af70"), .335)
            for j in range(1,5):
                wall.panel(x-width/2+j*width/5, 4.61, .029, 1.31, edge, .22)
            for j in range(1,5):
                wall.panel(x, 4.61+j*.26, width, .027, edge, .25)
            wall.box(x, 2.85, width, .36, .095, iron, .33)
    for i, x in enumerate(grid):
        w = .39 if i%2 == 0 else .158
        wall.box(x, 0, w, .184, 6, edge, .228)
        if m.detail:
            for z, h in [(.22,2.43),(3.21,.99),(4.68,1.17)]:
                wall.panel(x, z, w*.62, h, iron, .35)
    for z, h, d in [(2.95,.14,.38),(4.37,.21,.41),(5.96,.15,.42),
                    (6.11,.37,.32),(6.48,.105,.58)]:
        wall.box(W, z, W*2, d, h, iron if z!=6.48 else edge, d/2)


def upper(m, wall):
    for floor, (z, h) in enumerate([(6.76,2.53),(10.77,2.34),(14.59,2.15)]):
        for i in range(8):
            x = 1.14+i*1.86
            pane = room_window(("516473","69808a","586e7c")[(i+2*floor)%3], *wall.pt(x,z))
            wall.panel(x, z, 1.13, h, shadow)
            wall.panel(x, z+.07, 1, h-.14, pane, .075)
            wall.box(x, z-.09, 1.27, .24, .125, stone, .106)
            wall.panel(x, z+h*.52, 1.03, .074, iron, .11)
            # Segmental drip hood with dropped ends and projecting key.
            def arc(t, offset, depth):
                return wall.pt(x+t, z+h+.128-.34*t*t+offset, depth)
            n = 6 if m.detail else 2
            for j in range(n):
                l, r = -.76+1.52*j/n, -.76+1.52*(j+1)/n
                m.quad(arc(l,0,.155),arc(r,0,.155),arc(r,.19,.155),arc(l,.19,.155),stone)
                if m.detail:
                    m.quad(arc(l,.19,.155),arc(r,.19,.155),arc(r,.19,0),arc(l,.19,0),"ded5c0")
                    m.quad(arc(l,0,0),arc(r,0,0),arc(r,0,.155),arc(l,0,.155),"aa9b84")
            if m.detail:
                for side in (-1,1):
                    wall.box(x+side*.66, z+h-.32, .2, .16, .33, stone, .073)
                    wall.panel(x+side*.513, z+.04, .045, h-.08, iron, .11)
                m.quad(arc(-.089,-.04,.2),arc(.089,-.04,.2),
                       arc(.139,.275,.2),arc(-.139,.275,.2), "fff8e9")
                if (floor,i) in [(0,5),(1,2),(2,2),(2,3),(2,7)]:
                    wall.box(x, z+.06, .66, .59, .42, "cccac3", .28)
                    wall.panel(x, z+.112, .55, .31, iron, .604)
                    for k in range(4):
                        wall.panel(x, z+.15+k*.07, .53, .025, slate, .64)
    if m.detail:
        for x, color in [(5.44,"a87683"),(12.33,"373550")]:
            m.beam(wall.pt(x,9.4), wall.pt(x,10.32,1.64), .042, iron)
            m.box(x-W,F-1.11,8.16,.054,.91,1.92,color)


def crown(m, wall):
    for z, h, d, c in [(17.67,.1,.28,stone),(17.77,.12,.2,"baad94"),
                       (17.89,1.14,.12,"c7bca7"),(19.03,.16,.48,stone),
                       (19.19,.088,.55,"ad9d86"),(19.278,.122,.63,stone)]:
        wall.box(W,z,2*W,d,h,c,d/2)
    for i in range(17):
        x = .19+i*(2*W-.38)/16
        wall.box(x,17.89,.156,.31,1.14,stone,.155)
        if m.detail:
            wall.box(x,18.58,.217,.29,.31,stone,.25)
            wall.box(x,18.89,.305,.46,.14,stone,.23)
            wall.panel(x,18.01,.061,.49,"ae9c83",.34)
            if i < 16:
                wall.panel(x+.465,18.085,.614,.52,"ded4c2",.155)
                wall.panel(x+.465,18.67,.68,.09,stone,.16)


def services(m):
    # Registered L-shaped high roof, flush with the east party wall.
    m.prism([(3.84,-8.06),(4.94,-8.06),(4.94,-11.66),(W,-11.66),
             (W,-2.49),(3.84,-2.49)],19.4,23.6,"d9cfb8",cap=roof)
    for x,l,r in [(-W+.095,F,STEP),(W-.095,F,-11.66),(W-.095,-2.49,STEP)]:
        m.box(x,(l+r)/2,19.4,.19,r-l,.22,"c8bda5")
    m.box(0,STEP-.1,19.4,14.92,.2,.22,"c8bda5")
    for x,y,z,r in [(6.25,-9.96,23.6,.73),(5.82,-6.72,23.6,.81),
                    (5.82,-4.42,23.6,.81),(-5.71,-9.4,19.4,.82),
                    (-5,6.83,19.4,.53),(-3.22,6.83,19.4,.53),(-1.44,6.83,19.4,.53)]:
        m.box(x,y,z,2*r,2*r,.47,"bab7ab",top=slate)
        m.column(x,y,z+.47,r*.77,.09,iron,10)
        m.column(x,y,z+.56,r*.24,.047,slate,8)
        if m.detail:
            for j in (-1,1):
                m.box(x+j*r*.86,y,z+.47,.066,r*1.82,.07,roof)
    for x in (-4,0,4):
        m.box(x,11.92,10.2,2.52,2.95,.34,slate,top="bcbab2")
        if m.detail:
            for i in range(5):
                m.box(x,10.9+i*.5,10.54,2.23,.17,.08,edge)
