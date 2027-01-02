"""509 and the narrow 511 entrance, seen from West 24th."""
from art import brick, metal, glass, window, leaf

PLACE = dict(name="Marianne Boesky Gallery (509 West 24th Street)",
             at=[-74.00424187, 40.74884743], angle=-29.01486, group="building",
             view=[-.5, -9, 7, 20.05, 38, -6], frame=320,
             replace=[[0, 0, 2, 2]])


def build(m):
    enamel = brick("faf8f1")
    zinc = metal("b6bdbe")
    pearl = metal("e6e6df")
    iron = metal("424c50")
    roof = "777776"
    block = brick("b5afa4")
    deck = "b09b83"

    def slab(l, r, f, b, z, h, paint, cap=None):
        assert l < r and f < b and z < h
        m.box((l+r)/2, (f+b)/2, z, r-l, b-f, h-z, paint, top=cap)

    # Follow the two registered west faces to their back corner. Round
    # inward on the 5 mm mesh grid, then resume the surveyed lot edge.
    def west(y):
        if y < -7.96:
            return -8.62 - .007 * (y + 7.96)
        return -8.62 + .001 * (y + 7.96)

    def west_strip(r, f, b, z, h, paint):
        m.prism([(west(f),f),(r,f),(r,b),(west(b),b)],z,h,paint)

    # Small tile rounding differences on the east toe and north hall.
    m.prism([(5.86,-15.039),(9.02,-15.039),(9.085,-9.75),
             (9.255,14.96),(-2.70,14.98),(-9.15,14.984),
             (-9.151,11.21),(west(11.21),11.21),(west(6.37),6.37),
             (5.86,6.37)], 0, 6.5, block, roof)
    m.prism([(west(-14.45),-14.45),(5.86,-14.45),(5.86,6.37),
             (west(6.37),6.37),(west(-7.96),-7.96)], 0, 11.9, zinc, deck)

    # Corrugated stair bay and folding metal frontage between the two doors.
    for l,r,h in [(west(-14.79),-6.79,11.9),(-5.86,2.48,3.02),(5.03,5.86,3.02)]:
        if l < -8:
            west_strip(r,-14.79,-14.45,0,h,zinc)
        else:
            slab(l,r,-14.79,-14.45,0,h,zinc)
        n = round((r-l)/(.112 if m.detail else .36))
        for i in range(n):
            x = l+(i+.5)*(r-l)/n
            slab(x-.024,x+.024,-14.84,-14.79,.025,h-.04,pearl)
    for z in (5.06,8.22):
        slab(-8.01,-6.81,-14.91,-14.78,z,z+.77,pearl)
        slab(-7.94,-6.84,-14.94,-14.91,z+.07,z+.7,glass("32414a"))
        if m.detail:
            for i in range(5):
                slab(-7.94,-6.84,-14.97,-14.94,z+.13+i*.12,z+.16+i*.12,iron)

    for l,r,n in [(-6.79,-5.86,1),(2.48,5.03,3)]:
        slab(l,r,-14.54,-14.45,0,3.02,pearl)
        slab(l,r,-14.9,-14.54,0,.06,block)
        for i in range(n):
            x = l+(i+.5)*(r-l)/n
            w = .5*(r-l)/n-.055
            pane = window("67797c") if n == 3 and i == 1 else glass("41535a")
            slab(x-w,x+w,-14.57,-14.54,.19,2.94,pane)
            if m.detail and (n==1 or i==1):
                slab(x-w-.04,x-w,-14.68,-14.54,.76,1.54,iron)

    # Deep reveals in the glazed brick screen, paired rails at the transom.
    for l,r,z,h in [(-6.94,5.86,3.02,4.12),(-6.94,-2.54,4.12,10.81),
                    (1.46,5.86,4.12,10.81),(-6.94,5.86,10.81,11.9)]:
        slab(l,r,-15.038,-14.45,z,h,enamel)
    slab(-2.54,1.46,-14.77,-14.45,4.12,10.81,iron)
    for i in range(4):
        x = -2.54+i
        for j,(z,h) in enumerate([(4.19,7.4),(7.46,7.9),(7.96,10.73)]):
            color = ("364c58","607681","485e6c")[j]
            pane = window(color) if (i,j)==(2,2) else glass(color)
            slab(x+.04,x+.96,-14.81,-14.77,z,h,pane)
        if i:
            slab(x-.034,x+.034,-14.88,-14.77,4.12,10.81,pearl)
        for z in [7.4,7.9]:
            slab(x+.034,x+.966,-14.86,-14.77,z,z+.06,pearl)
    slab(-2.54,1.46,-15.05,-14.77,4.12,4.18,zinc)
    slab(-6.94,5.86,-15.04,-14.77,11.9,11.98,pearl)

    # Registered CityGML dogleg and separate western service enclosure.
    m.prism([(west(-9.99),-9.99),(-3,-9.99),(-3,-6.36),(2.14,-6.36),
             (2.14,-3.34),(-3.26,-3.34),(-3.26,-5.91),(west(-5.91),-5.91),
             (west(-7.96),-7.96)],
            11.9,15.8,metal("686869"),"777574")
    slab(-7.47,-3.02,1,5.52,11.9,14.9,zinc,"beb9ad")
    for i in range(5):
        x=-2.94+i
        slab(x,x+.93,-6.42,-6.36,12.12,15.46,
             window("52717a") if i==1 else glass("42616b"))
    for i in range(3):
        x=3.33+i*.68
        slab(x,x+.59,-12.8,-10.15,11.9,12.07,iron)
        slab(x+.04,x+.55,-12.73,-10.22,12.07,12.13,glass("54757c"))
    # Low terrace borders, hedges and mechanical court.
    for f,b in [(-14.45,-9.99),(-5.91,6.16)]:
        west_strip(west(f)+.19,f,b,11.9,12.38,enamel)
    west_strip(5.66,6.16,6.37,11.9,12.38,enamel)
    slab(5.66,5.86,-14.45,6.37,11.9,12.38,enamel)
    for l,r,y in [(-5.9,4.9,-14.02),(-2.5,5.4,5.45),(-2.7,.1,-7.45)]:
        slab(l,r,y-.32,y+.32,11.9,12.26,iron)
        n = round((r-l)/(.55 if m.detail else 1.45))
        for i in range(n):
            slab(l+i*(r-l)/n,l+(i+1)*(r-l)/n,y-.29,y+.29,12.26,
                 12.67+.09*(i%3),leaf(("526139","687340","57643d")[i%3]))
    slab(-3,5.6,-3.27,4.92,11.9,11.97,roof)
    for x,y in [(-2.1,3.7),(-.45,3.7),(1.2,3.7),(4.37,2),(4.37,.25),(-6.4,-.18)]:
        slab(x-.64,x+.64,y-.68,y+.68,11.9,12.79,zinc,"dbd7cc")
        m.column(x,y,12.79,.45,.12,iron,12)
        if m.detail:
            for i in range(-2,3):
                slab(x-.34,x+.34,y+i*.12-.02,y+i*.12+.02,12.91,12.95,zinc)

    # Three lanterns over the north gallery.
    for x in (-5.6,0,5.6):
        slab(x-1.53,x+1.53,9.08,12.14,6.5,7.03,block)
        m.prism([(x-1.5,9.11),(x+1.5,9.11),(x+1.5,12.11),(x-1.5,12.11)],
                7.03,7.42,pearl,glass("c6d3cd"),
                roof=[(x-1.28,9.33),(x+1.28,9.33),(x+1.28,11.89),(x-1.28,11.89)])
        if m.detail:
            for dx in (-.43,.43):
                slab(x+dx-.03,x+dx+.03,9.33,11.89,7.42,7.47,pearl)
    if m.detail:
        for i in range(18):
            y=-13.6+i*1.05
            slab(5.03,5.6,y,y+.035,11.9,11.93,"897966")
        for i in range(14):
            y=-13.4+i*.22
            slab(-5.8,3.04,y,y+.026,11.9,11.93,"95816c")
