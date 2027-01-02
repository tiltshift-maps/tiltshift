"""Court Street remnant of the Marble Buildings. Positive Y runs into the lot."""
from art import brick, metal, room_window, window

PLACE = dict(name="52 Court Street", at=[-73.99137526, 40.69232689],
             angle=70.12, group="building", replace=[[0, 0, 2, 2]],
             frame=320, view=[-.27, -7.65, 8.4, 21.43, 24, -67])

F = -9.578
W = 6.587
stone, light, shadow = "d5bfa2", "ebd7b9", "a18c76"
iron = metal("34343b")
zinc = metal("888888")


def build(m):
    # The projecting lower shop ends at the surveyed street line.
    m.box(0, 0, 0, W, -2*F, 7.46, stone)
    m.box(0, .42, 7.46, W, -2*F-.84, 7.56, brick("a38474"))
    m.box(0, F+.9, 7.46, W-.01, .14, 7.51, stone)
    upper = F+.83

    def strip(x, y, z, w, h, d, paint):
        assert min(w, h, d) > 0
        m.box(x, y-d/2, z, w, d, h, paint)

    def sash(x, y, z, w, h, tone="495866"):
        assert w > .19 and h > .2
        strip(x, y, z, w, h, .062, iron)
        strip(x, y-.062, z+.075, w-.15, h-.15, .033,
              window(tone) if z == .38 else room_window(tone, x, y, z))
        if m.detail:
            strip(x, y-.095, z+h*.51, w-.12, .065, .041, iron)

    # Paired entry leaves, display and the narrow stair entrance.
    for x, w in [(-2.39,.86), (-1.50,.86), (.16,2.16), (2.18,1.39)]:
        sill = .38 if x == .16 else .08
        sash(x, F, sill, w, 2.62-sill, "384c59")
        if m.detail and x != .16:
            strip(x+(.26 if x == -2.39 else -.26), F-.095, .92, .05, .45, .07, zinc)
    for x,w in [(-3.04,.42), (1.36,.24), (3.07,.36)]:
        strip(x, F, 0, w, 2.68, .18, light)
    strip(-.8, F, 2.62, 4.41, .32, .32, light)
    strip(-.8, F, 2.94, 4.57, .82, .14, "bda78a")
    strip(2.31, F, 2.64, 1.75, .38, .87, "514655")
    strip(2.31, F-.84, 2.54, 1.79, .13, .08, light)
    strip(0, F, 3.79, 6.53, .43, .34, light)
    strip(0, F, 4.27, 6.06, .64, .105, iron)
    for x in [-2.51, -.91, 0, .91, 2.51]:
        sash(x, F, 5.12, .9 if abs(x)<2 else .96, 1.36)
        if abs(x)==.91:
            strip(x, F-.095, 5.14, .72, .5, .43, zinc)
            if m.detail:
                for i in range(5):
                    strip(x, F-.525, 5.2+i*.08, .59, .04, .03, iron)
    if m.detail:
        for x in (-1.98, 1.98):
            m.beam((x,F,3.58),(x,F-.63,3.8),.047,iron)
            m.beam((x,F-.63,3.8),(x,F-.67,3.4),.046,iron)
            m.column(x,F-.67,3.27,.18,.16,light,8)
        for z in (4.99,6.58,6.97):
            strip(0,F,z,6.54,.032,.021,shadow)

    # Returned edges, rustication, shallow bowed heads and projecting stools.
    for y,z,d in [(F,7.21,.42),(upper,14.15,.54)]:
        strip(0,y,z-.14,6.46,.14,d*.38,shadow)
        strip(0,y,z,6.55,.25,d,light)
        if m.detail:
            strip(0,y-d,z+.14,6.56,.08,.055,stone)
    strip(0,upper,14.4,6.54,.4,.24,stone)
    strip(0,upper,14.8,6.57,.3,.61,light)
    for x in (-3.04,3.04):
        strip(x,upper,7.48,.27,6.53,.084,light)
    if m.detail:
        for i in range(16):
            strip(0,upper,7.62+.41*i,5.8,.03,.018,shadow)
            for x in (-3.04,3.04):
                strip(x,upper-.084,7.62+.41*i,.27,.03,.02,shadow)
    for z,h in [(8.0,2.11),(11.37,1.89)]:
        for x in (-2.03,0,2.03):
            sash(x,upper,z,1.09,h,"414e5c")
            strip(x,upper,z-.16,1.39,.16,.28,light)
            for side in (-1,1):
                strip(x+side*.59,upper,z,.09,h,.127,light)
            for i in range(-2,3):
                rise = .14-.032*i*i
                strip(x+i*.27,upper,z+h,.27,.14+rise,.172,light)
            if m.detail:
                for side in (-1,1):
                    strip(x+side*.49,upper,z-.31,.16,.15,.17,shadow)
    if m.detail:
        for x in (.42,1.54):
            m.beam((x,upper,7.54),(.98,upper-.15,9.76),.029,iron)
        m.beam((.98,upper-.15,9.76),(.98,upper-.69,9.76),.034,iron)

    # Low parapet and modest service details in the shadow of the taller walls.
    m.box(0,.44,15.02,6.54,18.18,.055,"706b68")
    for x in (-3.19,3.19):
        m.box(x,.44,15.075,.16,18.18,.26,shadow)
    for y in (-8.57,9.45):
        m.box(0,y,15.075,6.22,.15,.26,shadow)
    for x,y,w,d in [(-.64,1.2,1.2,1.8),(1.25,4.8,.85,1.15)]:
        m.box(x,y,15.075,w,d,.32,zinc)
        m.box(x,y,15.395,w-.14,d-.14,.08,iron)
        if m.detail:
            for i in range(5):
                m.box(x,y+(i-2)*.16,15.475,w-.23,.06,.045,zinc)
    m.column(-2.14,7.8,15.075,.23,.86,zinc,8)
    m.column(-2.14,7.8,15.935,.31,.12,iron,8)
    rear = m.wall((W/2,-F),(-W/2,-F))
    for z in (4.99,8.08,11.46):
        for s in (1.32,3.29,5.26):
            rear.box(s,z,1.05,.09,1.79,iron,.045)
            rear.box(s,z+.08,.9,.04,1.62,room_window("52616b",*rear.pt(s,z)),.11)
