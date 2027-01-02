"""113 Spring. X follows the storefront toward Mercer, Y runs into the lot."""
from art import brick, glass, metal, room_window

F = -14.5176
BACK = 12.31
PLACE = dict(name="113 Spring Street", group="building",
             at=[-73.99983342, 40.72376635], angle=-32.689786,
             frame=320, view=[0, -14.6, 14.6, 21.04, 39, 25],
             replace=[[0, 0, 3, 4]])

ivory = "e7ded0"
light = "faf1e2"
shade = "b5a898"
iron = metal("c9bdb0")
sash = "514740"
roof = "837f7a"
brickwork = brick("99725d")
levels = (5.52, 9.86, 13.94, 17.78)
bays = (-4.20, -2.10, 0, 2.10, 4.20)


def build(m):
    # Retain the slight skew of the four NYC corners.
    m.prism([(-5.81844,F), (5.82451,F), (5.81885,BACK), (-5.82412,BACK)],
            0, 22.5, brickwork, cap=roof)
    m.prism([(-5.82412,BACK), (5.81885,BACK), (5.81838,14.5175), (-5.82459,14.5175)],
            0, 2.7, brickwork, cap="989390")
    for z in levels:
        for x in (-3.84, -1.28, 1.28, 3.84):
            m.box(x,BACK+.025,z+.29,1.49,.09,2.49,room_window("56646a",x,BACK,z))
            m.box(x,BACK+.09,z+.18,1.74,.26,.12,shade)
            if m.detail:
                m.box(x,BACK+.09,z+1.47,1.5,.06,.09,sash)
                m.box(x,BACK+.12,z+2.78,1.74,.27,.19,"ab9079")
    frontage(m)
    escape(m)
    rooftop(m)


def frontage(m):
    def trim(x,z,w,h,out,paint,inside=-.015):
        m.box(x,F-(out+inside)/2,z,w,out-inside,h,paint)

    # Dark back of the colonnade, individual deep-set sash and transom lights.
    trim(0,0,11.56,21.23,.045,"89796a")
    for row,(z,head) in enumerate(zip((0,)+levels, (4.48,9.12,13.2,17.04,20.85))):
        for j,x in enumerate(bays):
            door = row == 0 and j in (1,4)
            sill = z + (.14 if row else .41 if door else .81)
            h = head-sill
            trim(x,z,1.84,head-z+.08,.11,sash,.035)
            pane = room_window(("43545a","64767d","596c76","50616a","75868b")[(row+2*j)%5],x,F,sill)
            trim(x,sill,1.62,h,.14,pane,.10)
            split = sill + h*(.51 if row else .74)
            trim(x,split,1.68,.085 if row else .15,.195,sash,.135)
            if row:
                trim(x,sill-.115,1.87,.115,.245,ivory,.08)
            if m.detail or door:
                trim(x,sill,.045 if row else .098,h,.221,sash,.13)
            if door:
                trim(x,0,1.63,.4,.18,"724d38",.09)
                for dx in (-.11,.11):
                    trim(x+dx,.98,.04,.46,.26,"c79c63",.13)
            elif not row:
                trim(x,.08,1.73,.64,.18,"69584a",.09)
                trim(x,.72,1.77,.09,.25,shade,.1)
            if m.detail:
                for dx in (-.87,.87):
                    trim(x+dx,sill,.07,h,.186,shade,.09)

        for x in (-5.48,5.48):
            trim(x,z,.65,head-z+.13,.43,ivory)
            if m.detail:
                if not row:
                    for k in range(10):
                        trim(x,z+.04+.445*k,.58,.385,.51,light,.42)
                else:
                    trim(x,z+.14,.32,head-z-.3,.49,light,.4)
                    trim(x,z+.23,.13,head-z-.5,.52,shade,.48)
        for x in (-3.15,-1.05,1.05,3.15):
            r = .153 if row else .196
            y = F-.29
            trim(x,z,.49,.29,.56,ivory)
            trim(x,head-.19,.46,.32,.55,ivory)
            if m.detail:
                m.lathe(x,y,[(r+.045,z+.29),(r+.045,z+.36),(r,z+.43),
                             (r,head-.42),(r+.036,head-.36),(r+.036,head-.29),
                             (r+.065,head-.19)],light,10)
                if not row:
                    m.column(x,y,.36,.211,1.36,ivory,12)
                    m.column(x,y,1.72,.235,.11,light,12)
            else:
                m.column(x,y,z+.29,r,head-z-.48,light,7)
        top = levels[row] if row < 4 else 22.5
        trim(0,head+.13,11.61,top-head-.13,.42,ivory)
        trim(0,top-.24,11.63,.24,.76 if row<4 else 1.03,light,.40)
        if m.detail:
            trim(0,top-.36,11.6,.12,.58,shade,.41)
            trim(0,top-.43,11.6,.07,.52,light,.395)
            for x in (-5.48,5.48):
                trim(x,head+.15,.54,top-head-.39,.71,light,.4)
    # Frieze panels, scroll blocks and dentils.
    for x in bays:
        trim(x,21.39,1.72,.4,.46,shade,.41)
        if m.detail:
            trim(x,21.45,1.58,.28,.485,ivory,.45)
    for x in (-5.23,-3.15,-1.05,1.05,3.15,5.23):
        trim(x,21.34,.24,.92,.82,ivory,.405)
        if m.detail:
            trim(x,21.89,.29,.36,.96,light,.8)
    if m.detail:
        for k in range(40):
            trim((k-19.5)*.26,21.87,.115,.19,.66,light,.405)


def escape(m):
    # Bowed railings span bays two and three. All flights descend to the right.
    a,b = -3.25,1.15
    y = F-1.56
    def rod(p,q,r=.028):
        m.wire(p,q,r,iron)

    for i,z in enumerate(levels):
        m.box(-1.05,F-.95,z-.09,4.4,1.25,.11,metal("88796d"))
        for x in (a,b):
            rod((x,y,z),(x,y,z+.99),.045)
            rod((x,y,z+.99),(x,F-.39,z+.99),.04)
            rod((x,F-.39,z),(x,F-.39,z+.99),.04)
            rod((x,y,z-.07),(x,F-.32,z-.75),.045)
            for k in range(1,5):
                rod((x,y+k*.23,z),(x,y+k*.23,z+.99))
        for h,d in ((.99,0),(.64,.065),(.07,0)):
            rod((a,y-d,z+h),(b,y-d,z+h),.04)
        n = 26 if m.detail else 13
        for k in range(1,n):
            x = a+(b-a)*k/n
            rod((x,y,z),(x,y-.09,z+.36))
            rod((x,y-.09,z+.36),(x,y,z+.99))
        if i:
            low = levels[i-1]
            for depth in (.68,1.33):
                v = F-depth
                m.beam((.54,v,low),(-2.32,v,z),.068,iron,5)
                rod((.54,v,low+.73),(-2.32,v,z+.73),.036)
                for k in range(5):
                    x,h = .54-.715*k,low+(z-low)*k/4
                    rod((x,v,h),(x,v,h+.73))
            for k in range(1,15):
                x,h = .54-2.86*k/15,low+(z-low)*k/15
                rod((x,F-.68,h),(x,F-1.33,h),.044)
    for x in (.25,1.03):
        rod((x,y-.09,4.94),(x,y-.09,11.18),.058)
    for k in range(20):
        h = 5+.32*k
        rod((.25,y-.09,h),(1.03,y-.09,h))


def rooftop(m):
    m.box(4.025,-3.94,22.5,3.58,10.2,4.4,"827971",top="716d69")
    for x in (-5.72,):
        m.box(x,-1.11,22.5,.16,26.8,.29,"92857c")
    m.box(5.72,-11.77,22.5,.16,5.46,.29,"92857c")
    m.box(5.72,6.68,22.5,.16,11.04,.29,"92857c")
    m.box(0,12.2,22.5,11.27,.19,.29,shade)
    # Raised, pale roof light in the open western portion.
    m.box(-1.94,-2.67,22.5,2.9,4.26,.28,"584f49")
    m.box(-1.94,-2.67,22.78,2.65,4,.31,glass("d5d4be"))
    if m.detail:
        for k in range(5):
            m.box(-1.94,-4.64+.985*k,23.09,2.7,.07,.06,"867e74")
        m.box(-1.94,-2.67,23.09,.07,4,.07,"867e74")
    for y in (3,5.24,7.48,9.72):
        m.box(4.16,y,22.5,1.83,1.93,.32,"514d4b")
        m.box(4.16,y,22.82,1.53,1.63,.99,"aca8a0")
        m.column(4.16,y,23.81,.56,.12,metal("454946"),10)
        if m.detail:
            m.column(4.16,y,23.93,.16,.065,shade,8)
            for k in range(4):
                m.box(3.38,y,23+.16*k,.07,1.36,.065,"635e59")
