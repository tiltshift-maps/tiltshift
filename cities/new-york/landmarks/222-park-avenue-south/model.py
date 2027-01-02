"""The Belvidere. X runs down East 18th toward Park Avenue South."""
from art import brick, glass, metal, room_window

W, E, S, N = -23.95, 25.47, -8.50, 7.75
PLAN = [(W, S), (E, S), (E, N), (-18.07, N), (-18.07, 12.70), (-23.94, 12.69)]
PLACE = dict(name="Belvidere Building · 222 Park Avenue South",
             group="building", at=[-73.98889389, 40.73746772], angle=-29.164,
             view=[14, -4, 25, 19.16, 48, 2], frame=320, replace=[[0, 0, 5, 5]],
             buildingCut=[[(W, S), (-23.34, S), (-23.34, 11.98), (-23.94035, 11.98)]])

BUFF = brick("dcc09a")
STONE = "c7b699"
CREAM = "f2dfba"
SASH = "342f30"
COPPER = metal("418174")
SHADE = "294943"
ROOF = "958e85"


def streets(m, wall, count, avenue):
    pitch = (wall.length - .84) / count
    width = pitch - 1.28
    for i in range(count):
        x = .42 + (i + .5)*pitch
        # A high shopfront and a lower row of loft lights share stone piers.
        lobby = avenue and i == count-1
        w = width - .32
        wall.panel(x, .24, w, 4.38, SASH, .05)
        wall.panel(x, .39, w-.23, 3.93, glass("526567"), .10)
        wall.panel(x, 4.82, w, 2.77, SASH, .05)
        wall.panel(x, 4.98, w-.24, 2.47, glass("54636a"), .1)
        reach = 1.82 if lobby else 1.12
        color = "aa835c" if lobby else "393337"
        wall.box(x, 3.45, w+.12, reach, .23, color, reach/2)
        for end in (-1, 1):
            edge = x+end*(w+.12)/2
            m.tri(wall.pt(edge,3.68), wall.pt(edge,3.68,reach),
                  wall.pt(edge,4.39), color)
        m.quad(wall.pt(x-(w+.12)/2,3.68,reach), wall.pt(x+(w+.12)/2,3.68,reach),
               wall.pt(x+(w+.12)/2,4.39), wall.pt(x-(w+.12)/2,4.39), color)
        if m.detail:
            for dx in (-.84, 0, .84):
                wall.panel(x+dx,.4,.084,3.03,SASH,.145)
                wall.panel(x+dx,5,.105,2.43,SASH,.145)
            wall.panel(x,2.83,w-.24,.11,SASH,.16)
            if lobby or (avenue and i == 0):
                for dx in (-.14,.14):
                    wall.box(x+dx,1.12,.045,.13,.68,"c5a476",.19)
        for level in range(9):
            z = 8.92 + 3.57*level
            pane = room_window(("526575","586978","445866")[(i+level*2)%3],
                               *wall.pt(x,z))
            wall.panel(x,z,width,2.73,SASH,.05)
            wall.panel(x,z+.12,width-.24,2.49,pane,.105)
            wall.panel(x,z+.12,.155,2.49,SASH,.16)
            wall.panel(x,z+1.36,width-.24,.085,SASH,.20)
            if m.detail:
                wall.box(x,z-.13,width+.08,.25,.13,CREAM,.07)
                if level < 8:
                    wall.panel(x,z+2.79,width,.47,"ac855f",.06)
                    for dx, span in ((0,width-1.56),(-width/2+.39,.62),(width/2-.39,.62)):
                        wall.panel(x+dx,z+2.85,span,.35,"dabe98",.11)
                if (i*7+level*11+int(avenue))%13 == 1:
                    wall.box(x+.91,z+.15,.79,.59,.45,"d3cdbd",.33)
                    wall.panel(x+.91,z+.23,.66,.29,"565b59",.66)
        # Paired punched openings beneath the lattice frieze.
        for dx in (-pitch/4,pitch/4):
            s = x+dx
            wall.panel(s,41.12,1.83,2.53,CREAM,.055)
            wall.panel(s,41.24,1.5,2.21,SASH,.11)
            wall.panel(s,41.34,1.30,2.01,room_window("465864",*wall.pt(s,41.34)),.16)
            wall.panel(s,42.31,1.30,.09,SASH,.205)
            if m.detail:
                wall.box(s,45.02,.28,1.29,.19,SHADE,.68)
                wall.box(s,45.48,.25,.22,.46,COPPER,1.48)
        if m.detail:
            wall.box(x,40.25,.47,.52,.57,STONE,.16)
    for i in range(count+1):
        s = .42 + i*pitch
        for size, out, tint in ((.78,.08,CREAM),(.5,.125,"367662")):
            m.tri(wall.pt(s-size/2,40.32,out),wall.pt(s,40.32-2.46*size,out),
                  wall.pt(s+size/2,40.32,out),tint)
        if m.detail:
            wall.box(s,.04,.83,.32,7.62,STONE,.035)
            wall.box(s,7.66,.82,.48,.26,CREAM,.09)
            wall.box(s,0,.82,.49,.56,"8c8271",.12)
    wall.panel(wall.length/2,43.7,wall.length-.54,1.12,"438072",.065)
    for j in range(count*6):
        s = .42+(j+.5)*pitch/6
        r = pitch/12
        def diamond(a,b,out):
            return [wall.pt(s+dx,44.26+dz,out) for dx,dz in
                    ((-a,0),(0,-b),(a,0),(0,b))]
        m.quad(*diamond(r,.56,.115),CREAM)
        if m.detail:
            m.quad(*diamond(r*.75,.41,.165),"ac5940" if j%6==2 else "31705d")


def roof(m):
    # Low perimeter and terrace partitions, interrupted for the stair heads.
    for x,y,w,d in ((.76,-8.32,49.34,.36),(25.29,-.22,.36,15.84),
                    (-12.7,-2.01,16,.19),(-15.7,-5.07,.19,5.93),
                    (-4.85,-5.07,.19,5.93),(4.56,-1.53,18.31,.19),
                    (13.64,-4.91,.19,6.53),(18.93,3.11,.19,8.97),
                    (21.97,-1.31,5.89,.19),(-10.28,7.57,15.5,.35)):
        m.box(x,y,45.9,w,d,.74,"d1c4b1",bottom=False)
    # Surveyed lift and stair enclosures. Keep the tall shaft off the tank.
    for x,y,w,d,top in ((-22.44,-1.35,3,3.14,49),(-21.8,8.76,4.28,3.46,49.2),
                        (11.86,5.13,7.7,5.22,49),(13.65,5.95,4.69,3.49,53.8)):
        z = 49 if top>50 else 45.9
        m.box(x,y,z,w,d,top-z-.18,brick("a08771"),bottom=False)
        m.box(x,y,top-.18,w+.1,d+.1,.18,"bdb9ac")
    for x,y,w,d in ((-12,-4,6,3.6),(6,-4.4,6,4.1),(22,3,4,6)):
        m.box(x,y,45.9,w,d,.51,"bfb7a5",bottom=False)
        m.box(x,y,46.41,w-.4,d-.4,.16,glass("596d73"))
        if m.detail:
            for i in range(-2,3):
                m.box(x+i*.79,y,46.57,.065,d-.4,.06,"c4c1ae")
    for x in (3.6,6.5,17.46):
        m.box(x,4.9,45.9,2.28,3,1.36,"b7b3a6",bottom=False)
        for y in (4.22,5.58):
            m.column(x,y,47.26,.49,.13,"4b5253",10)
    x,y = -.15,4.25
    m.box(x,y,45.9,4.45,4.55,2.4,"877e72",bottom=False)
    m.column(x,y,48.3,2.08,4.52,"987053",16,cap=False)
    if m.detail:
        for z in (48.35,49.12,50.1,51.3,52.62):
            m.column(x,y,z,2.12,.095,SASH,16,cap=False)
    m.column(x,y,52.82,2.08,.87,"b18563",16,upper=0)


def build(m):
    m.prism(PLAN,0,8.5,STONE,cap=False)
    m.prism(PLAN,8.5,45.9,BUFF,cap=ROOF)
    streets(m,m.wall(PLAN[0],PLAN[1]),9,False)
    streets(m,m.wall(PLAN[1],PLAN[2]),3,True)
    # Continuous mitred returns. No overlap between the two cornice runs.
    for z,d,h,tint in ((7.94,.26,.42,STONE),(8.36,.52,.26,CREAM),
                       (40.42,.29,.32,STONE),(40.74,.44,.19,CREAM),
                       (44.86,.42,.35,CREAM),(45.21,1.41,.33,SHADE),
                       (45.54,1.54,.36,COPPER)):
        m.prism([(W,S-d),(E+d,S-d),(E+d,N),(E,N),(E,S),(W,S)],
                z,z+h,tint,bottom=True)
    for a,b,n,first in ((PLAN[5],PLAN[0],6,3),(PLAN[4],PLAN[5],2,1),
                        ((-.68,N),PLAN[3],6,1),(PLAN[3],PLAN[4],2,1)):
        wall=m.wall(a,b)
        for j in range(n):
            x=(j+.5)*wall.length/n
            for level in range(first,11):
                z=5.25+level*3.57
                wall.panel(x,z,1.51,2.31,room_window("586069",*wall.pt(x,z)),.065)
                if m.detail:
                    wall.panel(x,z+1.15,1.51,.095,SASH,.12)
                    wall.box(x,z-.14,1.72,.22,.14,STONE,.065)
    roof(m)
