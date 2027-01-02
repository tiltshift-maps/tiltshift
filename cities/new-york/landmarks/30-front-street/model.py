"""Olympia DUMBO. Local axes follow the survey, with Front on the north."""
from math import cos, sin
from art import glass, clear_glass, metal, room_window, water

PLACE = dict(name="Olympia DUMBO", at=[-73.99079227, 40.70215796],
             group="building", angle=0, replace=[[0, 0, 6, 6]],
             view=[0, 0, 51, 17.55, 63, 143])

# From the York / Front tip, counterclockwise. Match the low garage face.
BASE = [(-57.76,30.02), (-12.23,-15.10), (-.53,-24.19), (5.82,-27.91),
        (12.93,-31.63), (20.36,-35.36), (26.16,-37.54), (31.41,-39.19),
        (31.62,-33.65), (33.568,13.72), (22.91,17.02), (22.74,19.58),
        (-34.69,22.49), (-34.51,24.37), (-42.72,32.07), (-57.07,32.41)]
STONE = "b4aa99"
BRONZE = metal("736458")
BAND = "988879"
FRAME = "554b45"
DARK = "353639"
GLAZE = clear_glass("91b1bb")


def podium(m):
    m.prism(BASE, 0, 24, STONE, cap="b9b4aa")
    for i, w in enumerate(m.walls(BASE)):
        length = w.length
        if i in (7,8) or length < 3:
            continue
        n = round(length / 3.25)
        step = length / n
        w.panel(length/2, 14.2, length, .55, BAND, .09)
        for j in range(n):
            s = (j+.5)*step
            lobby = i == 11 and 7 <= j <= 9
            garage = i == 1 and j < 2
            blank = 1 <= i <= 6 or (i == 0 and j >= 8)
            for k,(z,h) in enumerate(((.28,4.55),(5.35,8.65),(15,8.48))):
                if lobby and k == 1:
                    continue
                width = step - .53
                tint = room_window("597383", *w.pt(s,z))
                if blank:
                    tint = "978f83"
                if garage and k == 0:
                    tint = DARK
                    width = step-.08
                if lobby and k == 0:
                    h, width, tint = 12.4, step-.18, glass("466370")
                w.panel(s,z,width,h,tint,.075)
                if m.detail and not blank:
                    w.panel(s,z,.11,h,FRAME,.14)
                    w.panel(s,z+h*.65,width,.15,FRAME,.16)
            if m.detail and not lobby and not garage:
                w.box(s-step/2+.22,.12,.37,.44,23.85,STONE,.17)
        if i == 11:
            s = step*8.5
            for side in (-1,1):
                w.box(s+side*step*1.55,0,.6,1.12,13.5,BRONZE,.46)
            w.box(s,12.8,step*3.4,1.16,.83,BRONZE,.48)
            w.box(s,4,step*2.8,2.8,.25,FRAME,1.31)
            for side in (-1,1):
                w.panel(s+side*.9,.08,1.63,3.58,glass("91a6a7"),.23)
    # One recessed glazed volume above the colonnade.
    upper = [(-23,10),(-15,-2),(17,-16.3),(28,-16.6),(30.5,-14),(31,11),(15,16),(-18,18)]
    m.prism(upper,24,30,FRAME,cap="b1aaa0")
    for w in m.walls(upper):
        n = round(w.length/3)
        pitch = w.length/n
        for j in range(n):
            s = pitch*(j+.5)
            w.panel(s,24.35,pitch-.46,5.25,room_window("708791",*w.pt(s,25)),.08)
            if m.detail:
                w.box(s-pitch/2+.21,24,.34,.44,5.95,BAND,.16)
                w.panel(s,26.2,pitch-.44,.12,DARK,.18)


def recreation(m):
    # Court and pool follow the two tangents of York.
    def deck(x,y,a):
        def part(u,v,z,b,d,h,color):
            m.box(x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),24+z,b,d,h,color,a,bottom=False)
        return part
    court = deck(15.9,-24,-.46)
    court(0,0,0,26,11.8,.11,"54747a")
    court(0,0,.11,23.5,10.4,.05,"526b87")
    for t in (-1,1):
        court(0,t*5,.16,23,.09,.05,"dddccf")
        court(t*11.5,0,.16,.09,10,.05,"dddccf")
        if m.detail:
            court(t*6.2,0,.16,.09,10,.05,"dddccf")
            court(0,t*3.8,.16,22.9,.09,.05,"dddccf")
    court(0,0,.16,.1,11,.94,FRAME)
    pool = deck(-29,9,-.78)
    pool(0,0,0,22,6,.38,"ece4d6")
    pool(0,0,.38,19,4.4,.08,water("66b7c9"))
    pool(0,3.7,0,23,.45,2.2,FRAME)
    pool(14,0,0,4.5,6,3.8,BAND)
    for x,y in [(-47,28),(-10,-10),(28,-34)]:
        m.column(x,y,24,2,.56,"888579",8)
        m.column(x,y,24.56,1.8,.5,"677450",8)


def sail(x):
    return [(x,-6-.5*x),(14,-13),(22,-16),(26,-16),(28.8,-14.5),
            (30,-11.5),(30,-1),(29,1.8),(26.5,3.55),(24,4.24),(x,10-.24*x)]


def terrace(m, ring, z):
    # Deep cantilever with a continuous glass balustrade on three sides.
    a,b = ring[0],ring[-1]
    slab = [a,b,(b[0]-3,b[1]+.72),(a[0]-3,a[1]+1.5)]
    m.prism(slab,z,z+.43,BAND,cap="b8aea1",bottom=True)
    for w in m.walls(slab)[1:]:
        w.panel(w.length/2,z+.43,w.length,1,GLAZE,-.08)
        if m.detail:
            w.panel(w.length/2,z+1.4,w.length,.075,FRAME,-.055)
            n = max(1,round(w.length/2))
            for j in range(n):
                w.panel(j*w.length/n+.08,z+.43,.065,1,FRAME,-.055)


def build(m):
    podium(m)
    recreation(m)
    h = 3.6
    for floor in range(21):
        z = 30+floor*h
        x = -15+round(23*(floor/20)**3,1)
        ring = sail(x)
        m.prism(ring,z,z+h,FRAME,cap=BAND)
        terrace(m,ring,z)
        for i,w in enumerate(m.walls(ring)):
            l = w.length
            if i == 5:
                w.panel(l/2,z,l,.14,DARK,.08)
                continue
            n = max(1,round(l/2.94))
            pitch = l/n
            if m.detail:
                w.panel(l/2,z+.04,l,.39,BAND,.14)
            for j in range(n):
                s = (j+.5)*pitch
                tint = room_window("7996a7",*w.pt(s,z+.46))
                width = pitch-(.18 if i==10 else .52)
                assert width > .6
                w.panel(s,z+.46,width,3.03,tint,.07)
                if m.detail:
                    w.panel(s+.23*width,z+.46,.105,3.03,BRONZE,.14)
                    if i != 10:
                        w.box(s-pitch/2+.23,z+.41,.32,.36,3.15,BRONZE,.13)
    # Two round service enclosures behind a closely finned mechanical screen.
    roof = sail(9)
    # Screen rises toward the solid eastern spine.
    def crest(x):
        return 110.6 + (x-9)*.11

    for a,b in zip(roof,roof[1:]+roof[:1]):
        m.quad((*a,105.6),(*b,105.6),(*b,crest(b[0])),(*a,crest(a[0])),DARK)
    for i,w in enumerate(m.walls(roof)):
        if i == 5:
            continue
        n = max(1,round(w.length/(.95 if m.detail else 1.85)))
        for j in range(n):
            s = (j+.5)*w.length/n
            rise = 8.09 if i in (4,6) else crest(w.xy(s)[0])-104.93
            w.box(s,105.6,.27,.54,rise,BRONZE,.12)
    for y in (-1,-7):
        m.column(18.5,y,105.6,2.68,6.2,"93715b",12,cap="b89172")
    m.box(25,-6,105.6,5,13,5.9,"898787",top="b8b7ae")
    if m.detail:
        for y in (-10,-6,-2):
            m.column(25,y,111.5,1.4,.39,DARK,10)
