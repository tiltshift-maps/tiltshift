"""The Story House. The long axis points out to East 22nd."""
from math import cos, sin, pi
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="The Story House", at=[-73.98782841, 40.73970011],
             group="building", angle=-29.43, replace=[[0, 0, 2, 3]],
             view=[.28, 11, 18, 19.65, 54, -163], frame=340)


def build(m):
    stone = ashlar("dfd2bb")
    buff = brick("b89875")
    terra = "c8a780"
    ivory = "eddbb9"
    bronze = metal("493837")
    iron = metal("322f34")
    slate = "635e5a"
    roof = "545458"
    mid = .28
    # West boundary follows the jog in the adjoining custom rear extension.
    plan = [(-3.32, -14.03), (3.865, -14.03), (3.865, 13.84),
            (-3.305, 13.84), (-3.305, 12.15), (-3.265, -8.64)]
    m.prism(plan, 0, 36, brick("997565"), cap=roof)

    def front(x, z, w, h, paint, face, back=13.82):
        assert w > 0 and h > 0 and face > back
        if not m.detail and face-back < .16 and face <= 14.18:
            a,b = x-w/2,x+w/2
            m.quad((a,face,z),(a,face,z+h),(b,face,z+h),(b,face,z),paint)
            return
        m.box(x, (face+back)/2, z, w, face-back, h, paint)

    # A shallow masonry skin with projecting piers. The shop is on the west.
    front(mid, 0, 7.16, 9.5, stone, 14.025)
    front(mid, 9.5, 7.16, 26.5, buff, 14.02)
    for x, w in [(-1.12, 3.32), (2.28, 1.72)]:
        front(x, .06, w, 3.76, bronze, 14.075, 14)
        front(x, .14, w-.20, 3.57, glass("466167"), 14.10, 14.06)
    for x in (-1.10, .27, 2.78):
        front(x, .1, .085, 3.67, bronze, 14.15, 14.06)
    front(-.415, 2.91, 1.31, .1, bronze, 14.14, 14.08)
    front(2.28, 2.8, 1.6, .13, iron, 14.16, 14.08)
    front(.97, 2.67, .34, .6, bronze, 14.21, 14)
    front(.97, 2.74, .25, .46, ivory, 14.23, 14.18)
    canopy = [(1.16, 14), (3.47, 14), (3.47, 15.43), (1.16, 15.08)]
    m.prism(canopy, 3.92, 4.035, metal("9eaaa6"), cap=glass("859fa4"), bottom=True)
    for x in (1.33, 3.29):
        m.beam((x, 14, 4.48), (x, 15.02, 4), .04, iron)
    for z, h, depth, paint in [(4.23,.13,14.16,ivory), (4.48,.24,14.22,stone),
                                (8.82,.18,14.19,terra), (9,.43,14.24,stone),
                                (9.43,.2,14.44,ivory), (9.63,.11,14.28,terra)]:
        front(mid, z, 7.145, h, paint, depth, 14)
    for x in (-2.89, 3.45):
        front(x, 4.73, .75, 4.09, stone, 14.17, 14)
        front(x, 9.74, .64, 26.26, ashlar("cfb594"), 14.14, 14)
        front(x, 7.65, .34, 1.26, terra, 14.29, 14.13)
        for i in range(3):
            front(x, 8.14+i*.22, .42+i*.10, .19, ivory, 14.34+i*.03, 14.16)

    def arch(x, z, pane):
        count = 12 if m.detail else 6
        def pt(i, r, y):
            return (x+r*cos(i*pi/count), y, z+r*sin(i*pi/count))
        for i in range(count):
            m.tri((x,14.11,z), pt(i+1,.81,14.11), pt(i,.81,14.11), pane)
            tint = ivory if i in (count//2-1, count//2) else terra
            for r, s, y, color in [(.81,.88,14.17,bronze),(.88,1,14.23,tint)]:
                m.quad(pt(i,r,y),pt(i+1,r,y),pt(i+1,s,y),pt(i,s,y),color)
                m.quad(pt(i,s,y),pt(i+1,s,y),pt(i+1,s,14),pt(i,s,14),color)
        front(x,z+.82,.24,.36,ivory,14.29,14.01)

    bays = (-1.72, mid, 2.28)
    for level, sill in enumerate((4.99,9.94,14.16,18.28,22.28,26.13,29.5,32.79)):
        high = level >= 5
        h = (3.72,3.13,3.04,2.95,2.83,2.37,2.29,1.85)[level]
        for x in bays:
            pane = room_window("496174", x, 14.11, sill+h/2)
            front(x,sill,1.81,h,bronze,14.085,14)
            front(x,sill+.09,1.62,h-.18,pane,14.11,14.07)
            front(x,sill+h*.69,1.68,.095,iron,14.155,14.08)
            if x == mid or level == 0:
                front(x,sill+.04,.08,h-.08,bronze,14.18,14.07)
            if level == 7:
                arch(x,sill+h,pane)
            if m.detail:
                for sign in (-1,1):
                    front(x+sign*.89,sill,.085,h,iron,14.19,14.05)
            if 0 < level < 7:
                base = sill+h+.07
                front(x,base,1.87,.75,terra,14.095,14)
                front(x,base+.12,1.51,.48,"ac825e",14.125,14.08)
                if m.detail:
                    # Raised lozenge and paired scroll blocks in each spandrel.
                    for j in (-1,0,1):
                        a = x+.49*j
                        m.quad((a-.22,14.15,base+.36),(a,14.15,base+.56),
                               (a+.22,14.15,base+.36),(a,14.15,base+.16),ivory)
                        front(a,base+.29,.14,.14,terra,14.20,14.11)
        for x in (-.72,1.28):
            front(x,sill-.11,.24 if high else .18,h+.15,
                  terra if high else bronze,14.21,14)
            front(x,sill+h-.14,.36,.19,ivory if high else iron,14.255,14.08)
        front(mid,sill-.16,5.79,.15,ivory,14.29,14)
        if level == 5 and m.detail:
            for j in range(22):
                front(-2.45+.26*j,sill-.45,.12,.29,ivory,14.23,14)
    front(mid,35.82,7.15,.18,stone,14.24,14)

    # Smaller punched openings at the rear, with independent room sampling.
    for row in range(8):
        z = 5.55+row*3.91
        for x in (-1.98,.22,2.42):
            m.box(x,-14.065,z,1.36,.09,2.34,iron)
            m.box(x,-14.12,z+.1,1.16,.05,2.13,room_window("506570",x,-14.12,z))
            if m.detail:
                m.box(x,-14.16,z+1.35,1.24,.065,.08,bronze)
                m.box(x,-14.13,z-.1,1.58,.31,.13,terra)

    # Registered upper roof wraps around the central recess.
    upper = [(1.84,-2.33),(3.865,-2.33),(3.865,14.02),(.57,14.02),
             (.57,8.72),(-1.6,8.72),(-1.6,4.19),(1.83,4.19)]
    m.prism(upper,36,38.5,ashlar("ab9986"),cap="85817b")
    m.box(-3.105,0,36,.22,27.96,.65,slate)
    m.box(.33,-13.89,36,6.65,.23,.65,slate)
    m.box(3.73,-8.08,36,.23,11.46,.65,slate)
    m.box(-1.21,13.89,36,3.56,.26,.86,stone)
    for x,y in ((2.46,-10.8),(1.02,-10.8),(-1.94,-5.8),(-1.94,-3.8)):
        m.box(x,y,36,1.23,1.51,.66,metal("93948d"))
        if m.detail:
            m.column(x,y,36.66,.46,.1,iron,10)
            for j in range(-2,3):
                m.box(x,y+j*.14,36.76,.75,.055,.04,metal("afb3aa"))
    for x in (-.9,-.38,.14):
        m.box(x,8.72,36.55,.34,.1,1.47,iron)
        if m.detail:
            for i in range(8):
                m.box(x,8.79,36.62+.17*i,.32,.06,.055,slate)
