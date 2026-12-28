"""Greene Street is at negative y. Right when facing the shop is south."""
from art import brick, glass, metal, room_window

F = -13.565
PLAN = [(-3.8174, F), (3.8107, F), (3.8157, 9.304), (3.8163, 12.598),
        (3.8165, 13.565), (-3.8114, 13.565), (-3.8128, 7.502)]
PLACE = dict(name="78 Greene Street", group="building",
             at=[-74.00043114, 40.7233788], angle=-122.7242,
             view=[0, -9, 13, 20.04, 36, 138],
             replace=[[0, 0, 1, 1]],
             buildingCut=[[(-3.815, -12.96), (-3.04, -12.96),
                           (-3.04, 13.563), (-3.810, 13.563)]])

stone = "d6c4a9"
cream = "f1e6cf"
shade = "a18a77"
iron = metal("292832")
sash = "eee7d8"


def build(m):
    box = m.box
    m.prism(PLAN, 0, 23.16, brick("956450"), cap="e9e5db")

    def trim(x, z, w, h, paint, d=.12, out=0):
        box(x, F-out-d/2, z, w, d, h, paint)

    def panel(x, z, w, h, paint, out=.025):
        a, b, y = x-w/2, x+w/2, F-out
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), paint)

    # Two independent entrances flank a projecting, split display case.
    panel(0, 0, 7.6, 4.74, stone)
    for x in (-3.49, 3.49):
        trim(x, 0, .62, 4.72, "b6a593", .19)
        trim(x, 0, .65, .83, shade, .23)
        trim(x, 3.31, .65, .35, stone, .28)
        if m.detail:
            for i in range(6):
                trim(x, .86+i*.405, .63, .37, stone, .225)
    for x, w in ((-2.53,1.27), (0,3.66), (2.53,1.27)):
        panel(x, 3.44, w, .84, glass("566064"), .08)
        if x:
            panel(x, .06, w, 3.19, sash, .09)
            panel(x, 2.49, w-.09, .68, glass("48535b"), .12)
            for side in (-1,1):
                c = x+side*.30
                panel(c, .65, .43, 1.65, glass("354450"), .14)
                if m.detail:
                    panel(c,.14,.41,.34,stone,.13)
                    trim(x+side*.09,.88,.045,.35,iron,.05,.16)
        else:
            trim(0, .08, 3.82, 3.24, sash, .35)
            for c in (-.91,.91):
                panel(c, .66, 1.72, 2.5, glass("789199"), .38)
            for z in (.48,3.22):
                trim(0,z,3.96,.12,cream,.46)
    for x in (-3.18,-1.91,1.91,3.18):
        trim(x,0,.12,4.34,sash,.21)
    for z,h,d,col in [(3.28,.16,.27,sash),(4.33,.29,.27,shade),(4.62,.19,.41,stone)]:
        trim(0,z,7.59,h,col,d)

    # Banded outer brick piers around a pale metal window wall.
    panel(0,4.81,7.61,17.75,brick("aa523f"))
    panel(0,4.81,6.19,17.75,stone,.05)
    for j in range(34):
        for x in (-3.45,3.45):
            panel(x,4.94+j*.51,.70,.236,stone,.06)
    floors = [4.86,8.95,12.52,15.96,19.29,22.48]
    for i, (z,end) in enumerate(zip(floors,floors[1:])):
        h = end-z
        trim(0,z,6.34,.15,cream,.22)
        trim(0,end-.29,6.28,.16,shade,.155)
        for j,x in enumerate((-2.34,-.83,.83,2.34)):
            w = 1.16 if j in (0,3) else 1.39
            panel(x,z+.25,w+.13,h-.66,"6d6159",.09)
            pane = room_window(("475761","586876","354957")[(i+j)%3],x,F,z+.31)
            panel(x,z+.31,w,h-.79,pane,.12)
            panel(x,z+.31+(h-.79)*.52,w,.069,sash,.16)
            if m.detail:
                panel(x,z+.31,.046,h-.79,sash,.15)
                for s in (-1,1):
                    trim(x+s*(w/2+.024),z+.27,.055,h-.69,cream,.06,.10)
        for x in (-3.045,-1.66,0,1.66,3.045):
            trim(x,z+.15,.16,h-.44,cream,.19)
            if m.detail:
                trim(x,z+.16,.23,.29,stone,.215)
                trim(x,end-.55,.24,.22,stone,.235)
                trim(x,end-.37,.29,.08,cream,.26)
                panel(x,z+.55,.055,h-1.18,stone,.21)
        # The more utilitarian courtyard elevation is inferred.
        for x in (-2.28,0,2.28):
            box(x,13.60,z+.31,1.35,.07,h-1,room_window("465765",x,13.6,z+.31))
            box(x,13.67,z+.18,1.55,.22,.13,shade)
            if m.detail:
                box(x,13.66,z+.31,.06,.06,h-1,stone)
                box(x,13.66,z+h*.46,1.39,.06,.07,stone)

    for z,h,d,col in [(22.38,.18,.26,stone),(22.56,.58,.24,shade),
                      (23.14,.13,.49,stone),(23.27,.14,.64,cream),
                      (23.41,.10,.68,"867466")]:
        trim(0,z,7.61,h,col,d)
    for j in range(15):
        x = (j-7)*.51
        trim(x,22.66,.21,.48,stone,.42)
        if m.detail:
            trim(x,22.98,.27,.14,cream,.52)
    escape(m,floors[:-1])
    roof(m)


def escape(m, levels):
    # Stacked flights all rise towards 72–76. A grating returns along the wall.
    box = m.box
    for i,z in enumerate(levels):
        box(0,F-.50,z,5.91,.61,.09,iron)
        for x in (-2.54,2.54):
            box(x,F-1.16,z,.83,.71,.09,iron)
            box(x,F-1.48,z+.94,.84,.055,.052,iron)
            if m.detail:
                for k in range(5):
                    box(x-.36+.18*k,F-1.48,z+.09,.036,.04,.88,iron)
                m.beam((x,F-.19,z-.57),(x,F-1.43,z),.044,iron,4)
        for x in (-2.93,2.93):
            box(x,F-.85,z+.94,.06,1.34,.052,iron)
            for k in range(7 if m.detail else 2):
                box(x,F-.27-k*(.20 if m.detail else 1.2),z,.05,.05,.95,iron)
        if not i:
            box(0,F-1.16,z,4.25,.71,.09,iron)
            box(0,F-1.48,z+.94,4.25,.055,.052,iron)
            for j in range(-12,13):
                box(j*.17,F-1.48,z+.09,.035,.04,.86,iron)
            continue
        low = levels[i-1]
        rise = z-low
        for y in (F-.84,F-1.47):
            for dz in (0,.89):
                m.beam((-2.19,y,low+dz),(2.19,y,z+dz),.053 if not dz else .032,iron,4)
        for j in range(17):
            x = -2.19+(j+.5)*4.38/17
            t = low+rise*(j+.5)/17
            if m.detail:
                box(x,F-1.155,t,.265,.65,.043,iron)
            if j%4 == 0:
                box(x,F-1.47,t,.046,.045,.91,iron)
        if m.detail:
            for j in range(29):
                box(-2.1+j*.15,F-.45,z,.042,.68,.11,iron)


def roof(m):
    box = m.box
    for x in (-3.70,3.70):
        box(x,0,23.16,.20,27.12,.32,"cfc6b7")
    for y in (-13.45,13.45):
        box(0,y,23.16,7.19,.21,.34,stone)
    # White front housing and smaller mid-roof curb. Rear membrane stays open.
    box(-1.83,-9.06,23.16,3.24,4.27,2.29,"b4a89a")
    box(-1.83,-9.06,25.45,3.47,4.51,.16,"f3efe3")
    box(-.17,-8.8,23.19,.09,1.04,1.94,metal("736960"))
    box(-1.3,-2.63,23.16,2.18,2.39,.41,"bcb1a2")
    box(-1.3,-2.63,23.57,1.87,2.08,.11,glass("736864"))
    box(-2.78,1.17,23.16,1.13,1.52,.79,"ab9887")
    box(-2.78,1.17,23.95,1.23,1.62,.11,cream)
    if m.detail:
        for y in (-3.15,-2.63,-2.11):
            box(-1.3,y,23.68,1.94,.055,.05,stone)
        box(-1.3,-2.63,23.68,.055,2.13,.06,stone)
        for y in (-5.51,-4.96,2.23):
            m.column(-3.08,y,23.16,.135,.64,metal("9b7360"),8)
