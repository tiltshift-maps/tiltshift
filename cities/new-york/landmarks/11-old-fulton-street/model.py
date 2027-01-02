"""Fulton Ferry row, first of the three restored houses."""
from art import brick, glass, metal, room_window, window

PLACE = dict(name="11 Old Fulton Street", at=[-73.99369744, 40.70292832],
             angle=-36.51444, group="building", view=[0, -6.4, 8.6, 20.82, 52, 56],
             replace=[[0, 0, 2, 2]])

W, F, STEP = 6.465, -10.009, 4.15
stone, pale, shade = "c3b9a8", "e7deca", "8d8479"
iron, green = metal("313239"), "31534f"


def build(m):
    box = m.box
    # Two survey roof fields, registered to the long party walls.
    # Embed both meshes below the downhill rear corner, keeping the 4.30 m roof.
    box(0, 0, -.50, W, -2*F, 4.80, brick("955949"), top="aaa6a0")
    box(0, (F+STEP)/2, 4.30, W, STEP-F, 8.90, brick("ae5946"),
        top="d4d0c5", bottom=False)

    def face(x, z, width, height, paint, reach, start=0, rear=False):
        y = STEP if rear else F
        box(x, y+(1 if rear else -1)*(reach+start)/2, z,
            width, reach-start, height, paint)

    # Stone post-and-lintel shopfront. The two panelled bulkheads
    # alternate with the public door and the narrower stair entry.
    face(0, 0, W, 3.53, "474541", .03)
    for x, w in [(-3.09,.285), (-1.44,.26), (.12,.28), (1.95,.30), (3.10,.265)]:
        face(x, 0, w, 3.53, stone, .215, .03)
        if m.detail:
            face(x, .02, w+.035, .17, shade, .24, .215)
    for i, (x, w) in enumerate([(-2.26,1.375), (-.665,1.29), (1.03,1.54), (2.534,.868)]):
        door = i%2
        base = .42 if door else .78
        face(x, .04, w, 3.49, green, .10, .03)
        face(x, base, w-.18, 3.4-base, window("66594a") if i == 2 else glass("395158"), .126, .10)
        bar = 2.62 if door else 2.0
        face(x, bar, w-.15, .09, green, .16, .126)
        if m.detail:
            face(x, .13, w-.23, base-.24, "243d3c", .124, .10)
            face(x, .17, w-.32, base-.32, "3b6158", .15, .124)
            if door:
                face(x-w*.34, .96, .045, .48, metal("bd9862"), .20, .126)
            else:
                face(x, base, .034, 3.4-base, "263d3d", .15, .126)
                face(x, base-.08, w-.05, .08, green, .195, .10)
    for z,h,d,c in [(3.53,.54,.235,stone),(4.07,.065,.26,shade),
                    (4.135,.095,.315,pale),(4.23,.07,.22,stone)]:
        face(0,z,W,h,c,d)

    for rear in (False, True):
        def trim(x,z,w,h,c,d,start=0):
            face(x,z,w,h,c,d,start,rear)
        for j,(sill,h) in enumerate([(4.36,2.26),(7.44,1.93),(10.31,1.72)]):
            for k,x in enumerate((-2.04,0,2.04)):
                z = sill + (.24 if rear else 0)
                pane = room_window(("415663","364c58","496171")[(j+k)%3],
                                   x, STEP if rear else F, z)
                trim(x,z,1.11,h,"583e36",.032)
                trim(x,z+.035,1.015,h-.07,pale,.065,.032)
                trim(x,z+.104,.87,h-.208,pane,.086,.065)
                trim(x,z+h/2-.038,.90,.076,pale,.12,.086)
                trim(x,z-.106,1.235,.106,stone,.173)
                trim(x,z+h,1.29,.195,stone,.095)
                if m.detail:
                    for a in (-.145,.145):
                        trim(x+a,z+.104,.028,h-.208,"cfbea1",.11,.086)
                    for a in (.27,.73):
                        trim(x,z+h*a,.87,.028,"cfbea1",.112,.086)
                    trim(x,z-.138,1.12,.032,shade,.11)

    # Shallow projecting roof cap and shadow courses.
    for z,h,d,c in [(12.81,.09,.13,"604740"),(12.90,.17,.23,"423c3a"),
                    (13.07,.13,.35,"595350"),(13.2,.14,.39,"81786c")]:
        face(0,z,W,h,c,d)
    if m.detail:
        for i in range(22):
            face(-3.045+.29*i,12.83,.095,.07,"877364",.19,.13)

    # Right-hand iron escape. Landings terminate inside this facade.
    def rod(a,b,r=.021):
        m.wire(a,b,r,iron)
    for level,z in enumerate((4.34,7.42,10.29)):
        box(2.09,F-.61,z-.11,2.02,.94,.11,iron)
        for x in (1.13,3.05):
            rod((x,F,z-.64),(x,F-1,z-.08),.035)
            rod((x,F-1.04,z),(x,F-.04,z),.038)
            rod((x,F-1.04,z+.86),(x,F,z+.86),.03)
            for y in (.17,.58,1.04):
                rod((x,F-y,z),(x,F-y,z+.86))
        rod((1.13,F-1.04,z+.86),(3.05,F-1.04,z+.86),.033)
        for i in range(1,12 if m.detail else 4):
            x=1.13+1.92*i/(12 if m.detail else 4)
            rod((x,F-1.04,z),(x,F-1.04,z+.86),.016)
        if level:
            low = (4.34,7.42)[level-1]
            for x in (2.42,2.94):
                rod((x,F-.95,low),(x,F-.42,z),.035)
            for i in range(1,10):
                y=F-.95+.053*i
                t=low+(z-low)*i/10
                rod((2.42,y,t),(2.94,y,t),.023)

    for x in (-3.14,3.14):
        box(x,(F+STEP)/2,13.2,.185,STEP-F,.24,"b5ab9c")
        box(x,(STEP-F)/2,4.3,.185,-F-STEP,.21,shade)
    box(0,STEP-.09,13.2,6.095,.18,.24,"b5ab9c")
    box(0,-F-.09,4.3,6.095,.18,.21,shade)
    # Narrow roof light, service curb and paired vents.
    box(2.05,1.31,13.2,1.18,3.86,.23,"807c74")
    box(2.05,1.31,13.43,1,3.66,.08,glass("586569"))
    if m.detail:
        for i in range(6):
            box(2.05,-.44+.7*i,13.51,1.02,.047,.053,"c5bfb3")
    box(-1.64,3.04,13.2,1.75,1.22,.18,"716b63")
    for x in (-2.07,-1.21):
        box(x,3.04,13.38,.71,.88,.525 if m.detail else .56,"b0aba0")
        if m.detail:
            m.column(x,3.04,13.905,.257,.035,iron,10)
    box(.55,7,4.3,2.25,1.12,.33,"827f78")
