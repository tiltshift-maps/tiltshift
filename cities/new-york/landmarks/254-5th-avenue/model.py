"""254 Fifth Avenue. Local east points out through the shopfront."""
from art import brick, glass, metal, room_window

PLACE = dict(name="254 Fifth Avenue", at=[-73.9874185, 40.74503792],
             angle=-28.88, group="building", view=[10, 0, 13, 20.35, 48, -50],
             replace=[[0, 0, 1.6, 1.6]])

FRONT = 12.076
BACK = -12.077
STEP = 9.55
IRON = metal("353537")
BRASS = metal("ad9068")
LIP = metal("81766a")
STONE = "dfcbb0"


def build(m):
    # Meet the hotel masonry below its projecting trim.
    ring = [(BACK, -3.014), (FRONT, -3.065), (FRONT, 3.017), (BACK, 3.020)]
    m.prism(ring, 0, 22.5, brick("d6bb99"), cap=False)
    m.cap([(STEP, -3.06), *ring[1:3], (STEP, 3.017)], 22.5, "927e71")
    attic = [ring[0], (STEP, -3.06), (STEP, 3.017), ring[3]]
    m.prism(attic, 22.5, 25.6, brick("a98f79"), cap="aaa5a0")

    def trim(y, z, width, height, paint, depth=.16, offset=.05):
        assert min(width, height, depth) > 0
        m.box(FRONT+offset, y, z, depth, width, height, paint)

    def glazing(z, height, width, tone, frame):
        # One projecting surround with a dark reveal and four separate lights.
        pitch = width/4
        assert pitch > .14 and height > .2
        trim(0, z-.09, width+.18, height+.18, frame)
        trim(0, z-.02, width+.04, height+.04, IRON, .08, .125)
        for i in range(4):
            y = (i-1.5)*pitch
            paint = room_window(tone, FRONT, y, z)
            m.quad((FRONT+.18, y-pitch/2+.04, z),
                   (FRONT+.18, y+pitch/2-.04, z),
                   (FRONT+.18, y+pitch/2-.04, z+height),
                   (FRONT+.18, y-pitch/2+.04, z+height), paint)
        if m.detail:
            for i in range(-2, 3):
                trim(i*pitch, z, .075, height, frame, .115, .155)
            trim(0, z-.12, width+.26, .105, LIP, .29, .115)
            trim(0, z+height+.02, width+.17, .06, frame, .18, .105)

    # Bronze fascia, separate office door and tall glazed restaurant entry.
    glazing(.22, 4.35, 4.8, "65777b", BRASS)
    trim(0, 4.66, 5.66, .84, IRON, .28, .12)
    trim(0, 5.44, 5.76, .07, BRASS, .32, .15)
    trim(0, .02, 5.08, .13, "807870", .55, .24)
    for y in (-2.68, 2.68):
        trim(y, .04, .34, 4.6, IRON, .34, .16)
        if m.detail:
            trim(y, .1, .43, .55, LIP, .4, .19)
            trim(y, .82, .15, 3.38, BRASS, .08, .32)
            trim(y, 4.38, .47, .23, BRASS, .42, .19)
    trim(0, 2.85, 4.92, .12, BRASS, .2, .2)
    trim(.6, 2.65, 3.63, .21, IRON, 1.02, .49)
    if m.detail:
        trim(.6, 2.66, 3.59, .045, BRASS, .05, 1)
        for y in (-1.38, -.18, .18):
            trim(y, 1, .055, .83, BRASS, .16, .24)
        for y in (-.6, .6, 1.8):
            trim(y, 3, .05, 1.55, STONE, .09, .205)

    glazing(5.72, 3.05, 4.8, "86969a", STONE)
    for z in (10.45, 14.5, 18.55):
        glazing(z, 1.84, 4.8, "455663", IRON)
    trim(0, 22.4, 6, .14, LIP, .28, .02)

    rear = m.wall(ring[3], ring[0])
    for z in (1.2, 6.1, 10.4, 14.45, 18.5, 23):
        for s in (1.24, 3.02, 4.8):
            rear.panel(s, z-.08, 1.23, 2.03, IRON)
            rear.panel(s, z, 1.03, 1.84, room_window("52636a", *rear.pt(s, z)), .06)
            if m.detail:
                rear.box(s, z-.13, 1.35, .24, .12, STONE, .08)
                rear.panel(s, z+.89, 1.03, .07, IRON, .08)

    # Sloped glazed enclosure behind the parapet, leaving a narrow terrace.
    for y in (-2.65, 2.65):
        m.quad((STEP, y, 22.5), (11, y, 22.5), (11, y, 24),
               (STEP, y, 25.47), LIP)
    m.quad((11, -2.65, 22.5), (11, 2.65, 22.5),
           (11, 2.65, 24), (11, -2.65, 24), glass("688085"))
    m.quad((STEP, -2.65, 25.47), (11, -2.65, 24),
           (11, 2.65, 24), (STEP, 2.65, 25.47), glass("92a8aa"))
    for i in range(-2, 3):
        y = i*1.325
        m.beam((STEP, y, 25.47), (11, y, 24), .057, IRON, 4)
        m.box(11, y, 22.5, .1, .09, 1.5, IRON)
    for i in range(-3, 4):
        m.box(11.88, .93*i, 22.5, .065, .065, .72, IRON)
    for z in (22.79, 23.16):
        m.box(11.88, 0, z, .08, 5.7, .065, IRON)

    for y in (-2.9, 2.9):
        m.box(-1.26, y, 25.6, 21.58, .18, .39, LIP)
    m.box(-11.96, 0, 25.6, .19, 5.6, .39, LIP)
    # Low service curbs and a cluster of vented units on the narrow flat roof.
    for x, y, w, d in [(-8, 1, 2.8, 2.1), (-2, .2, 2.2, 1.7),
                       (1, .2, 2.45, 1.7), (6, -1, 1.3, 1.4)]:
        m.box(x, y, 25.6, w, d, .14, IRON)
        m.box(x, y, 25.74, w-.16, d-.16, .22, metal("d3d0bf"))
        if m.detail:
            for i in range(-3, 4):
                m.box(x+i*w*.1, y, 25.96, .055, d*.65, .03, LIP)
