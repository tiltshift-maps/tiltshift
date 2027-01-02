"""The western half of The Rowan. Frontage runs from 66 toward 60."""
from art import brick, metal, room_window, glass, warm

X, Y = -4.90145, -13.28228


def xy(x, y):
    return X + x, Y + y


PLACE = dict(name="The Rowan at 62 North 3rd Street", group="building",
             at=[-73.96339654, 40.7173672], angle=140.68917,
             view=[.1, -10.2, 12.7, 20.14, 48, -152],
             frame=375, replace=[[0, 0, 2, 2]])


def build(m):
    clay = brick("a05846")
    steel = metal("30313b")
    zinc = metal("606879")
    limestone = "d0bfa8"
    deck = "c5b29c"

    def block(x, y, z, w, d, h, material):
        m.box(*xy(x, y), z, w, d, h, material)

    def solid(points, base, top, paint, cap):
        ring = [xy(*p) for p in points]
        for a, b in zip(ring, ring[1:]+ring[:1]):
            finish = paint
            if top >= 17.88 and min(a[0], b[0]) > 4 and b[1]-a[1] > 2:
                finish = "c5c4be"
            if top == 21.336 and a[1] == b[1] and a[0] > 1:
                finish = clay
            m.quad((*a, base), (*b, base), (*b, top), (*a, top), finish)
        m.cap(ring, top, cap)

    def left(y):
        return -.04816*y

    def right(y):
        # Follow 60's wall through its rear corner, then rejoin our survey.
        if y <= 9.705:
            return 10.997 - .05194*y
        return 10.493 - .02594*(y-9.705)

    def volume(start, end, base, top, colour, cap, recess=False):
        outline = [(left(start), start)]
        if recess:
            outline.extend([(7.45, 0), (7.45, .93), (right(.93), .93)])
        else:
            outline.append((right(start), start))
        if start < 9.705 < end:
            outline.append((right(9.705), 9.705))
        outline.extend([(right(end), end), (left(end), end)])
        solid(outline, base, top, colour, cap)

    # Retail extends out under the private rear terrace.
    solid([(0, 0), (2.04, 0), (2.04, .62), (4.49, .62), (4.49, 0),
           (7.45, 0), (7.45, .93), (right(.93), .93), (right(9.705), 9.705),
           (9.88336, 26.53097), (-1.27446, 26.46269)], 0, 4.22, clay, deck)
    volume(0, 21.4, 4.22, 17.88, clay, deck, True)
    solid([(left(.58), .58), (6.4, .58), (6.4, 3.8), (right(3.8), 3.8),
           (right(9.705), 9.705), (right(18.8), 18.8), (left(18.8), 18.8)],
          17.88, 21.336, zinc, deck)

    def pane(x, y, z, w, h, side=-1, shop=False):
        # The surround penetrates the masonry. The pane and dividers step out.
        day = ("486070", "577182", "496273", "647986")[int(x*8+z*3) % 4]
        tint = glass("35505c") if shop else room_window(day, *xy(x, y), z)
        def trim(dx, offset, dz, width, depth, height, paint):
            block(x+dx, y+side*offset, z+dz, width, depth, height, paint)
        trim(0, .015, 0, w, .14, h, steel)
        trim(0, .085, .08, w-.16, .06, h-.16, tint)
        trim(0, .10, h*(.69 if shop else .28), w-.08, .10, .068, steel)
        if not shop or w > 2:
            trim(0, .112, .045, .062, .094, h-.09, steel)
        if m.detail:
            trim(0, .06, -.065, w+.1, .28, .07, limestone)
            if not shop:
                for s in (-1, 1):
                    trim(s*w*.307, .11, .045, .058, .084, h-.09, steel)
                    for frac in (.52, .75):
                        trim(s*w*.4, .103, h*frac, w*.19, .066, .045, steel)
            else:
                trim(0, .10, h*.855, w-.06, .09, .07, steel)

    def guard(a, b, y, z, depth=0):
        count = max(2, round((b-a)/1.2))
        for i in range(count+1):
            block(a+(b-a)*i/count, y, z-.04, .065, .065, 1.06, steel)
        for i in range(1, 9 if m.detail else 5):
            dz = i*(.125 if m.detail else .25)
            block((a+b)/2, y, z+dz, b-a+.035, .052, .05, steel)
            if depth:
                for x in (a, b):
                    length = depth + (.87 if x == b else 0)
                    block(x, y+length/2, z+dz-.006, .05, length, .045, steel)
        if depth:
            for x in (a, b):
                block(x, y+depth+(.87 if x == b else 0), z-.04, .07, .07, 1.08, steel)

    for x, y, w in [(1.17, 0, 1.74), (3.265, .62, 2.44),
                    (5.62, 0, 2.22), (9.06, .93, 2.45)]:
        pane(x, y, .08, w, 3.76, shop=True)
        if w > 2.4:
            for s in (-1, 1):
                block(x+s*.12, y-.18, .83, .032, .09, 1.12, metal("c1b7a1"))
        if x < 7:
            block(x, y-.135, 3.42, w-.03, .09, .43, steel)
            if m.detail:
                for i in range(5):
                    block(x, y-.19, 3.46+i*.08, w-.09, .05, .025, zinc)
    block(9.04, .01, 3.79, 2.95, 1.95, .13, glass("66807d"))
    for x in (7.6, 9.04, 10.48):
        block(x, .01, 3.68, .09, 1.97, .17, steel)
    block(9.04, -.96, 3.66, 3.01, .09, .23, steel)
    for x, y, w in [(7.11, 0, .66), (7.64, .93, .35), (10.6, .93, .66)]:
        block(x, y, 0, w, .09, .54, zinc)
    block(7.62, .89, 1.91, .14, .22, .27, warm("ffcf8b"))
    if m.detail:
        block(7.62, .885, 1.03, .23, .15, .47, steel)
        for i in range(3):
            block(7.62, .8, 1.11+i*.12, .13, .05, .04, zinc)

    for floor in range(4):
        z = 4.22+floor*3.34
        for x, y, w in [(1.89, 0, 2.99), (5.52, 0, 2.94), (9.15, .93, 2.57)]:
            door = floor and x > 8
            pane(x, y, z+(.06 if door else .46), w, 2.85 if door else 2.45)
        for x in (1.05, 4.63, 8.23):
            pane(x, 21.4, z+.38, 2.73, 2.52, 1)
        if floor:
            solid([(4.93, -1.34), (10.8, -1.34), (10.8, .99),
                   (7.39, .99), (7.39, .06), (4.93, .06)],
                  z-.24, z, "ada393", deck)
            m.cap([xy(*p) for p in [(4.93,-1.34),(10.8,-1.34),(10.8,.99),
                                     (7.39,.99),(7.39,.06),(4.93,.06)]], z-.24, "b9afa2")
            block(7.865, -1.34, z-.26, 5.93, .09, .29, steel)
            guard(5, 10.73, -1.26, z, 1.24)
            block(10.73, .47, z-.05, .06, .99, .11, steel)
            if m.detail:
                block(7.865, -1.39, z-.255, 5.94, .06, .035, zinc)
    block(3.72, 0, 17.81, 7.53, .2, .09, limestone)
    block(9.16, .93, 17.81, 3.47, .2, .09, limestone)
    for x, w in [(1.77, 3.32), (4.89, 2.45)]:
        pane(x, .58, 17.94, w, 2.71)
    for x in (1.06, 4.68, 8.16):
        pane(x, 18.8, 18, 2.78, 2.68, 1)
    guard(7.5, 10.76, 1.04, 17.88)
    guard(-.8, 9.79, 21.3, 17.88)
    guard(-1.13, 9.75, 26.31, 4.22)
    guard(.09, 6.26, .71, 21.336)
    guard(-.76, 9.93, 18.68, 21.336)

    # Outboard stair tower and the lower shared-looking bank of roof services.
    solid([(6.45, 3.8), (right(3.8)-.04, 3.8), (right(9)-.04, 9), (6.45, 9)],
          21.32, 23.89, clay, "dad3c4")
    block(8.42, 3.81, 23.8, 3.99, .18, .13, zinc)
    for y in (5, 7.58):
        block(8.59, y, 23.87, 1.43, 1.28, .59, metal("b4b8b6"))
        m.column(*xy(8.59, y), 24.45, .48, .05, steel, 12 if m.detail else 6)
    block(1.75, 11.28, 21.31, 4.44, 2.47, 1.43, "968e83")
    block(1.75, 11.28, 22.73, 4.52, 2.55, .1, "dad6ca")
    block(1.4, 13.03, 21.32, 2.17, 1.23, 1.27, "beb8ad")
    if m.detail:
        for i in range(6):
            block(2.69, 12.54, 21.64+i*.13, 1.63, .13, .055, zinc)
