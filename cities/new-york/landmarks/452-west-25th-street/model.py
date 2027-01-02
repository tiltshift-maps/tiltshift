"""Chelsea row house. Positive y faces West 25th, positive x points to 450."""
from art import brick, metal, room_window, glass

PLACE = dict(name="452 West 25th Street", at=[-74.00267725, 40.74854069],
             group="building", angle=-28.98, view=[0, 10.4, 6.8, 20.89, 43, -147],
             frame=395, detail=45, replace=[[0, 0, 2, 3]])

F = 10.758
W = 3.006
stone = "dec9a4"
cream = "f3e3be"
sage = "688558"
pine = "364f40"
wood = "683d31"
iron = metal("344039")


def build(m):
    # CityGML step registered to the photogrammetric shell.
    lower = [(-W,-F),(W,-F),(W,-5.62),(1.06,-5.62),(1.06,-3.34),(-W,-3.34)]
    upper = [(-W,-3.34),(1.06,-3.34),(1.06,-5.62),(W,-5.62),(W,F),(-W,F)]
    m.prism(lower, 0, 7.2, brick("9e6350"), cap="c7c5b9")
    m.prism(upper, 0, 12.9, brick("b65740"), cap="d6d3c6")

    def box(x,y,z,w,d,h,c):
        assert min(w,d,h) > 0
        m.box(x,y,z,w,d,h,c)

    def front(x,z,w,h,c,depth=.12,offset=0):
        box(x,F+offset+depth/2,z,w,depth,h,c)

    def grille(x,y,z,w,h,nx,ny,c):
        assert w > .2 and h > .2
        for k in range(1,nx):
            box(x+w*(k/nx-.5),y,z,.027,.033,h,c)
        for k in range(1,ny):
            box(x,y+.012,z+k*h/ny-.014,w,.035,.028,c)

    # Cream garden level and the broken profile of the belt course.
    front(0,0,5.99,2.23,"c9b793",.065)
    front(0,2.23,5.99,.105,stone,.14)
    front(0,2.335,5.99,.105,cream,.19)
    front(0,2.44,5.99,.06,"bba583",.105)
    for x in (-1.87,0,1.87):
        door = x > 1
        z,h,w = (.04,2.07,1.32) if door else (.44,1.38,1.12)
        front(x,z,w,h,wood if door else cream,.07,.065)
        if door:
            front(x,z+.06,w-.16,1.94,"3e3329",.045,.135)
            front(x,1.68,.98,.30,glass("516664"),.035,.18)
            for dx in (-.245,.245):
                front(x+dx,.26,.42,1.29,wood,.035,.18)
            front(x-.4,.96,.055,.23,metal("cda464"),.075,.215)
        else:
            front(x,z+.08,w-.16,h-.16,room_window("455154",x,F,z),.04,.135)
            if m.detail:
                grille(x,F+.2,z+.05,w-.1,h-.1,7,3,pine)
            front(x,z-.11,1.24,.11,stone,.17,.065)

        # French casements on the piano nobile and four-by-six upper lights.
        for i,(sill,h) in enumerate(((2.84,2.44),(6.36,1.98),(9.37,1.74))):
            frame = wood if not i else "362e2b"
            front(x,sill,1.055,h,"633c30",.046)
            front(x,sill+.04,.99,h-.08,frame,.036,.046)
            pane = room_window(("50676c","536473","546779")[i],x,F,sill)
            front(x,sill+.1,.86,h-.20,pane,.033,.082)
            if m.detail:
                grille(x,F+.135,sill+.096,.88,h-.192,4,8 if not i else 6,frame)
            if i:
                front(x,sill+h/2-.035,.96,.07,frame,.055,.115)
            else:
                front(x,sill+.05,.066,h-.1,wood,.056,.115)
            front(x,sill-.115,1.23,.115,cream,.19)
            if m.detail and i:
                for dx in (-.46,.46):
                    front(x+dx,sill-.24,.136,.125,stone,.15)
                    front(x+dx,sill-.21,.09,.072,cream,.046,.15)
            head = sill+h
            front(x,head,1.18,.16,stone,.125)
            front(x,head+.16,1.34,.10,"c4aa89",.19)
            front(x,head+.26,1.43,.074,cream,.24)
            if m.detail:
                front(x,head+.135,1.26,.042,cream,.04,.125)

    # Bracketed and panelled painted cornice.
    front(0,11.60,5.98,.10,pine,.16)
    front(0,11.70,5.98,.76,sage,.14)
    front(0,12.46,5.98,.16,pine,.34)
    front(0,12.62,5.98,.18,sage,.49)
    front(0,12.80,5.98,.10,"95a677",.54)
    for x in (-2.8,-.935,.935,2.8):
        front(x,11.53,.19,.93,"57724d",.20,.14)
        front(x,12.28,.28,.18,sage,.12,.34)
        if m.detail:
            for z,w in ((11.63,.235),(11.84,.225),(12.19,.24)):
                front(x,z,w,.07,"8e9e70",.065,.34)
            front(x,11.46,.125,.07,pine,.23,.1)
    for x in (-1.87,0,1.87):
        front(x,11.82,1.48,.49,pine,.042,.14)
        front(x,11.88,1.37,.37,"78905f",.04,.182)
        if m.detail:
            for dx in (-.42,0,.42):
                m.beam((x+dx,F+.22,12.06),(x+dx,F+.28,12.06),.126,sage,8,.075)

    # Low spear fence stops at the inferred garden entrance.
    for x in (-2.91,-1.57,-.23,1.11,2.7,2.96):
        box(x,F+.89,0,.082,.082,1.41,pine)
        if m.detail:
            m.column(x,F+.89,1.41,.076,.16,sage,5,upper=0)
    for x,w in ((-.9,4.02),(2.83,.26)):
        for z in (.25,1.17):
            box(x,F+.89,z,w,.056,.058,sage)
        if m.detail:
            for k in range(1,round(w/.145)):
                u=x+w*(k/round(w/.145)-.5)
                box(u,F+.89,.17,.029,.029,1.16,sage)
                m.column(u,F+.89,1.33,.045,.12,sage,4,upper=0)
    for x in (-2.91,2.7):
        box(x,F+.445,1.17,.05,.89,.058,sage)

    # Garden side. Respect the short stepped return and the party walls.
    def rear(x,y,z,w,h):
        assert w > .22 and h > .25
        box(x,y-.036,z,w,.072,h,iron)
        box(x,y-.09,z+.08,w-.16,.036,h-.16,room_window("506878",x,y,z))
        box(x,y-.08,z-.1,w+.12,.16,.1,stone)
        if m.detail:
            box(x,y-.13,z+h/2,w,.045,.05,iron)
            box(x,y-.115,z,.044,.032,h,iron)

    for z in (.3,3.88):
        for x in (-1.78,0,1.78):
            rear(x,-F,z,1.65,2.72)
    for z,h in ((7.62,1.83),(10.15,1.75)):
        for x in (-1.94,0):
            rear(x,-3.34,z,1.02,h)
        rear(2.02,-5.62,z,.98,h)

    for x in (-2.92,2.92):
        box(x,3.71,12.9,.15,14.08,.16,"afa695")
        box(x,-8.21,7.2,.15,5.09,.16,"ada497")
    box(-2.92,-4.5,7.2,.15,2.31,.16,"ada497")
    box(0,-10.66,7.2,5.69,.17,.16,"ada497")
    # Modest vent cluster and hatch, away from party lines.
    box(-.84,-1.41,12.9,1.29,1.74,.23,"878780")
    box(-.84,-1.41,13.13,1.36,1.81,.09,metal("b8b9ae"))
    for x,y in ((1.87,-2.2),(1.87,-1.1),(-2.02,5.7)):
        box(x,y,12.9,.62,.72,.43 if m.detail else .505,metal("93978d"))
        if m.detail:
            m.column(x,y,13.33,.23,.05,iron,10)
            for k in (-1,0,1):
                box(x+k*.108,y,13.38,.026,.38,.025,"a4a8a0")
