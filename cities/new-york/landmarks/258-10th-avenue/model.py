"""Tenth Avenue at West 25th. Local X runs from the storefront into the lot."""
from math import pi
from art import brick, metal, room_window

PLACE = dict(name="258 Tenth Avenue (former Joe’s Tavern)",
             at=[-74.00305898, 40.74878069], angle=-28.973392, group="building",
             view=[-4, 0, 6, 20.55, 48, 135], frame=320, detail=52, replace=[[0, 0, 3, 2]])

iron = metal("343236")
sand = "c0a68c"
brown = "725246"
red = brick("a85043")


def opening(w, s, z, h, detail, blind=False, ac=False):
    w.panel(s, z, 1.12, h, "643632" if blind else iron)
    pane = brick("913e38") if blind else room_window("527388", *w.pt(s, z))
    w.panel(s, z+.08, .96, h-.16, pane, .058)
    w.box(s, z-.12, 1.24, .22, .12, brown if blind else sand, .045)
    w.box(s, z+h, 1.25, .14, .18, sand, .03)
    if detail:
        w.box(s, z+h+.18, 1.33, .18, .05, "ddc7a9", .04)
        if not blind:
            w.box(s, z+h*.49, 1, .07, .065, iron, .085)
            for offset in (-.52, .52):
                w.box(s+offset, z, .07, .095, h, iron, .06)
            w.panel(s, z+h-.21, .95, .12, "877968", .08)
    if ac:
        w.box(s, z+.025, .69, .49, .45, metal("c4c4b8"), .24)
        if detail:
            w.panel(s, z+.07, .59, .35, "4e5352", .5)
            for i in range(6):
                w.panel(s, z+.1+i*.055, .59, .019, "a4a499", .516)


def build(m):
    x, y, step = 9.022, 3.061, 3.79
    front = m.wall((-x, y), (-x, -y))
    street = m.wall((x, y), (-x, y))
    back = m.wall((step, -y), (step, y))
    roof = "49464a"
    m.prism([(-x,-y),(x,-y),(x,y),(-x,y)], 0, 3.4, red, roof)
    m.prism([(-x,-y),(step,-y),(step,y),(-x,y)], 3.4, 11.8, red, roof)
    m.prism([(step,.98),(x,.98),(x,y),(step,y)], 3.4, 6, red, roof)
    # Differently sized sash on the uppermost floor. Infilled side bays
    # still have the original stone heads.
    for floor, (z,h) in enumerate([(4.03,1.82),(6.92,1.75),(9.67,1.36)]):
        for j,s in enumerate((1,3.06,5.12)):
            opening(front, s, z, h, m.detail, ac=(floor,j) in [(1,1),(2,0)])
        for j,s in enumerate((6.35,9.68,15.91)):
            opening(street, s, z, h, m.detail, blind=j==2 or j==(1 if floor==0 else 0))
        for s in (1.03,3.02,5.07):
            if floor or s < 4:
                opening(back, s, z, h, m.detail)
    opening(street, 2.45, 3.99, 1.27, m.detail)

    # Boarded tavern, wrapping the corner. Recessed-looking side door.
    for w, middle, width, bays in [(front,y,6.1,3),(street,16.93,2.18,1)]:
        w.panel(middle, .02, width, 3.31, "653f37")
        w.box(middle, 2.83, width, .16, .44, "614e49", .06)
        w.box(middle, 3.27, width, .22, .1, "988270", .08)
        for i in range(bays):
            s = middle + (i-(bays-1)/2)*width/bays
            w.panel(s,.47,width/bays-.16,2.36,"26373e",.06)
            if m.detail:
                w.box(s,.38,width/bays-.12,.13,.09,brown,.07)
                w.panel(s,1.6,width/bays-.17,.025,"1b272c",.078)
        for i in range(bays+1):
            w.box(middle+(i-bays/2)*(width-.15)/bays,.01,.14,.16,2.82,
                  "884331" if i==2 else brown,.05)
    street.box(7.46,0,1.58,.14,3.06,"523b35",.025)
    street.panel(7.46,.04,1.23,2.78,"21282a",.112)
    street.box(7.46,3.06,1.75,.24,.19,sand,.07)
    street.panel(7.46,2.32,1.12,.41,"577381",.14)
    if m.detail:
        street.panel(7.46,.18,1.02,2,"424442",.135)
        street.box(7.89,.94,.07,.11,.31,"c09661",.16)
        street.box(7.46,0,1.59,.42,.1,"989087",.19)
    for s in (1.42,3.58,5.22,10.2,13.48):
        opening(street,s,.76,1.84,m.detail,blind=s>9)

    # Faded projecting blade, without lettering.
    for z in (3.85,7.47):
        m.box(-9.12,3.14,z,.52,.46,.12,iron)
    m.box(-9.32,3.36,3.61,.77,.32,4.2,metal("318374"),pi/4)
    if m.detail:
        for z in (3.61,7.76):
            m.box(-9.32,3.36,z,.81,.36,.05,metal("70ab90"),pi/4)
        for d in (-.25,.25):
            m.box(-9.32+d,3.36+d,3.66,.046,.35,4.1,"619e83",pi/4)

    # Paired console brackets and recessed panels beneath the crown.
    front.box(y,11.31,6.11,.23,.11,brown,.08)
    front.box(y,11.42,6.11,.17,.65,"775648",.055)
    front.box(y,12.07,6.11,.59,.2,"a38568",.21)
    for s in (.19,1.89,2.19,3.93,4.23,5.93):
        front.box(s,11.44,.18,.4,.63,"ac8b6f",.25)
        if m.detail:
            front.box(s,11.89,.23,.24,.16,"c3a385",.39)
            front.box(s,11.49,.13,.11,.18,brown,.45)
    if m.detail:
        for s in (1.04,3.06,5.08):
            front.panel(s,11.55,1.26,.39,"593e35",.16)
            front.panel(s,11.61,1.12,.27,"926e57",.18)
        for i in range(31):
            front.box(.12+i*.196,12.0,.096,.15,.07,sand,.385)
        front.box(y,12.19,6.11,.13,.07,"c3ac92",.515)

    for side in (-1,1):
        m.box(-2.615,side*2.965,11.8,12.81,.19,.35,red,top="93867b")
    m.box(3.69,0,11.8,.2,5.74,.31,red,top="95897f")
    for a in (-6.9,.64):
        m.box(a,-2.62,11.8,.8,.54,.87,brick("794239"))
        m.box(a,-2.62,12.67,.93,.67,.13,"837774")
        if m.detail:
            for dx in (-.19,.19):
                m.box(a+dx,-2.62,12.8,.23,.27,.03,"302b29")
    m.column(-1,2.08,11.8,.14,1.03,iron,8)
    if m.detail:
        for i in range(8):
            m.box(-8+i*1.42,0,11.8,.032,5.71,.024,"595456")
        m.box(6.22,-1.19,3.4,.85,.71,.17,iron)
        m.box(6.22,-1.19,3.57,.74,.6,.08,"797c76")
