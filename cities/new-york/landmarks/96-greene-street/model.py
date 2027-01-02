"""Fernbach's three-bay front. Local +Y runs from Greene to the court."""
from art import brick, glass, metal, room_window

PLACE = dict(name="96 Greene Street", group="building",
             at=[-73.99978969, 40.72412747], angle=-122.689512,
             replace=[[0, 0, 2, 3]],
             view=[0, -14.45, 14.65, 20.94, 35, 138], frame=330)

cream, light, shade = "e3d4bc", "fff0d5", "b19c84"
sash, iron = "645c50", metal("514c45")
front = -14.242


def build(m):
    # Survey party lines, including the two intermediate vertices.
    plan = [(-3.6882, -14.24285), (3.68884, -14.24130),
            (3.68884, -5.43487), (3.68884, 11.5),
            (-3.6882, 11.58), (-3.68826, -8.49587)]
    wall = brick("a6816d")
    m.prism(plan, 0, 21.38, wall, "bbb8ad")
    m.prism([plan[4], plan[3], (3.68884, 14.24236), (-3.6882, 14.24083)],
            0, 6.3, wall, "8d8980")

    def trim(x, z, width, height, reach, paint=cream, inset=None):
        if inset is None:
            inset = reach*.6
        m.box(x, front-(reach-inset)/2, z, width, reach+inset, height, paint)

    trim(0, 0, 7.36, 21.38, .055, shade)
    # Deep display openings, central double leaf and high transoms.
    for x in (-2.12, 0, 2.12):
        trim(x, .06, 2.07, 4.73, .10, sash)
        sill = .46 if x else .18
        trim(x, sill, 1.79, 4.42-sill, .14, glass("415461"))
        trim(x, 3.21, 1.85, .125, .19, sash)
        if x:
            trim(x, .04, 1.92, .39, .21)
        else:
            trim(x, .03, 1.95, .12, .46, "918679")
            trim(x, .15, .085, 3.06, .195, sash)
            if m.detail:
                for side in (-1, 1):
                    trim(side*.13, 1.05, .04, .7, .24, metal("cba76e"))
    # The outer stiles carry inset panels above fluted feet.
    levels = [(0, 4.83), (5.56, 9.04), (9.65, 12.94),
              (13.55, 16.77), (17.38, 20.47)]
    for i, (base, head) in enumerate(levels):
        h = head-base
        for sign in (-1, 1):
            x = sign*3.42
            trim(x, base, .51, h, .35)
            if m.detail:
                trim(x, base+h*.32, .36, h*.62, .38, shade)
                trim(x, base+h*.35, .275, h*.56, .415, light)
                for j in range(-2, 3):
                    trim(x+j*.083, base+.1, .04, h*.25, .39, light)
        for x in (-1.06, 1.06):
            trim(x, base, .46, .23, .49, cream)
            m.column(x, front-.285, base+.23, .178, h-.54, cream,
                     12 if m.detail else 6, upper=.15)
            m.column(x, front-.285, head-.31, .15, .20, light, 8, upper=.255)
            trim(x, head-.11, .54, .11, .56, cream)
            if m.detail:
                for z in (base+.24, base+1.06, head-.38):
                    m.column(x, front-.285, z, .2, .065, light, 12)
        if i:
            for j, x in enumerate((-2.12, 0, 2.12)):
                trim(x, base+.045, 1.96, h-.13, .105, sash)
                tint = room_window(("576673", "455564", "697782")[(i+j)%3],
                                   x, front, base)
                trim(x, base+.16, 1.75, h-.38, .146, tint)
                trim(x, base+h*.48, 1.82, .085, .205, cream)
                if m.detail:
                    trim(x, base+.14, .06, h-.33, .19, cream)
                    trim(x, base+.015, 1.94, .10, .315, light)
                    for s in (-1, 1):
                        trim(x+s*.914, base+.115, .068, h-.255, .20)
        end = levels[i+1][0] if i<4 else 21.38
        trim(0, head, 7.365, end-head, .365)
        trim(0, head, 7.37, .105, .495, shade)
        trim(0, end-.15, 7.37, .15, .565, light)
        if m.detail:
            trim(0, end-.235, 7.36, .065, .46, light)
            for x in (-3.42, 3.42):
                m.beam((x, front-.35, head+.27), (x, front-.47, head+.27),
                       .138, shade, 10)
            if not i:
                for j in range(-13, 14):
                    trim(j*.25, head+.115, .135, .125, .46, light)

    # Bracketed projecting crown.
    trim(0, 21.38, 7.36, .98, .42, shade, .32)
    for j in range(-4, 5):
        x = j*.84
        trim(x, 21.4, .22, .81, .68, cream)
        if m.detail:
            trim(x, 21.88, .29, .34, .825, light)
            if j<4:
                trim(x+.42, 21.56, .49, .44, .47, cream)
    trim(0, 22.18, 7.37, .16, .87, cream, .33)
    trim(0, 22.34, 7.375, .27, .96, light, .34)
    escape(m)
    roof(m)
    for base, head in levels[1:]:
        for x in (-2.18, 0, 2.18):
            m.box(x, 11.54, base+.28, 1.41, .19, head-base-.65,
                  room_window("54616a", x, 11.54, base+.28))
            if m.detail:
                m.box(x, 11.61, base+.17, 1.63, .26, .11, shade)
                m.box(x, 11.63, (base+head)/2, 1.46, .065, .09, sash)


def escape(m):
    y = front-1.29
    for i, z in enumerate((5.5, 9.59, 13.49, 17.32)):
        a, b = -3.04, 1.1 if i else 3.05
        mid = (a+b)/2
        m.box(mid, front-.73, z-.105, b-a+.13, 1.32, .105, iron)
        for x in (a, mid, b):
            m.box(x, y, z, .065, .065, .92, iron)
            if x != mid:
                m.box(x, y+.48, z+.84, .055, .96, .08, iron)
                m.box(x, y+.96, z, .055, .055, .84, iron)
            if m.detail:
                m.beam((x, front-.25, z-.72), (x, y, z-.08), .042, iron, 4)
        for dz in (.18, .85):
            m.box(mid, y, z+dz, b-a, .07, .07, iron)
        if m.detail:
            for left, right in ((a,mid), (mid,b)):
                for k in range(2):
                    lo = left+k*(right-left)/2
                    hi = lo+(right-left)/2
                    for u,v in ((lo,hi),(hi,lo)):
                        m.beam((u,y,z+.22), (v,y,z+.88), .027, iron, 4)
    for x in (-2.87,-2.32):
        m.box(x,y-.065,5.45,.063,.09,16.95,iron)
        m.box(x,y+.26,22.24,.063,.68,.075,iron)
    for k in range(53 if m.detail else 27):
        m.box(-2.595,y-.065,5.51+k*(.32 if m.detail else .64),.55,.065,.045,iron)


def roof(m):
    m.box(0,.69,21.38,7.34,20.94,2.52,"c5bfb1",top="dad9d1")
    for x in (-3.58,3.58):
        m.box(x,-12,21.38,.19,4.4,.55,shade)
    for x in (-2.15,0,2.15):
        m.box(x,-9.80,21.62,1.73,.105,1.94,
              room_window("4b606d",x,-9.8,21.62))
    for x,y,r in ((-3,6,.31),(-3,7.4,.24),(-3,-2,.22),(2.94,-6,.19)):
        m.column(x,y,23.9,r,.54,"857c71",8)
        m.column(x,y,24.44,r+.06,.12,"b2aaa0",8)
    if m.detail:
        for k in range(-8,9):
            m.box(0,.69+k*1.16,23.9,7.25,.029,.025,"c0c0b9")
