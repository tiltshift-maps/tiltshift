"""Aria · curved three-bay residential tower overlooking the canal."""
from math import sin, cos
from art import lit, glass, room_window, turf, water

PLACE = dict(
    name="Aria Puerto Cancún",
    at=[-86.80912662, 21.16429166], angle=113.5, group="building",
    view=[0, 5, 34, 18, 63, -103], detail=185,
    replace=[[0,0,69,30]], clear=[[0,10,69,52]],
)
STONE = "f4ecda"
AZURE = glass("789baf")
BRONZE = "987e6c"


def build(m):
    m.box(0,23,0,53,34,7.2,"dccfb8",top="efe1c9")
    m.box(0,24,7.21,28,19,.09,turf("75a05f"))
    m.box(-17,24,7.22,5,22,.11,water("39b4bb"))
    m.box(4,36,7.22,34,4,.11,water("39b4bb"))
    for side in (-1,1):
        for i in range(6):
            m.box(side*26.5,11+i*5,1,.14,3.6,3.5,glass("4e5054"))
        m.light(side*14,35,7.64,9,"75c3d1",True)
    for j in (-1,0,1):
        a = j*.225
        x,y = 21.8*j,2.46*abs(j)-1.5

        def part(u,v,z,w,d,h,c):
            m.box(x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),z,w,d,h,c,a,bottom=False)

        part(0,0,0,22.15,21,79.7,STONE)
        part(0,-11,0,22,2,7.2,"ded2c1")
        part(0,-12.1,.32,15.8,.35,5.58,glass("4a636d"))
        part(0,-14.6,4,16,5.8,.28,"726558")
        for end in (-1,1):
            part(end*7.73,-17.25,0,.23,.23,4,STONE)
        if m.detail:
            for k in range(-3,4):
                part(k*2.36,-14.6,4.27,.16,6,.1,STONE)
        part(-9.4,11.5,7.2,4.5,3.5,73.8,BRONZE)
        if j==1:
            part(9.4,11.5,7.2,4.5,3.5,73.8,BRONZE)
        for i in range(19):
            z = 7.2+i*3.81
            part(0,-11.7,z,16.2,3.5,.34,STONE)
            part(0,-13.3,z+.34,16,.22,1,AZURE)
            part(0,10.59,z+.69,12,.21,2.6,AZURE)
            if m.detail:
                for k in (-1,0,1):
                    part(5.18*k,-10.66,z+.34,5,.38,3.45,room_window("496071",x,k,z))
                part(0,-12.74,z+.34,.44,.62,3.47,STONE)
                part(0,11.32,z,15,2,.25,STONE)
                for side in (-1,1):
                    part(side*9.2,-10.57,z+1.12,1.47,.18,1.8,AZURE)
            else:
                part(0,-10.66,z+.34,15.5,.38,3.45,glass("496071"))
        part(0,-.4,79.69,22.7,26,.48,STONE)
        part(0,1.3,80.17,17.55,16,2.7,glass("495f69"))
        part(0,1.3,82.87,18.9,17,.35,STONE)
        part(-5,4,83.22,4,4,1.5,"ded8cb")
        if m.detail:
            # Fine balcony rails, alternating lit rooms and shaded roof loggias.
            for i in range(19):
                z = 7.2+i*3.81
                part(0,-13.38,z+1.34,16,.15,.1,STONE)
                for k in (-1,1):
                    part(k*5.1,-13.42,z+.34,.085,.12,1,STONE)
                    part(k*4.4,10.77,z+.72,2.2,.15,2.4,room_window("496071",x+k*4,y,z))
                if (i+j)%4 == 1:
                    part(-3,-11.4,z+3.64,3,.16,.12,lit("ffce8a"))
            for k in range(-5,6):
                part(k*1.57,-10,82.92,.18,5.5,.2,BRONZE)
            for k in (-1,1):
                part(k*7.84,-12.22,80.17,.22,.22,2.92,STONE)
                part(k*7.31,4,83.22,1.74,3.22,.65,BRONZE)
            m.light(x,y-14.5,3.85,6,"ffcf91",True)
    # Street porte-cochère beneath the garden deck.
    m.box(0,40.15,.06,14,.42,5.78,glass("334958"))
    m.box(0,42.44,5.84,19,5.86,.63,STONE)
    for side in (-1,1):
        m.box(side*8,44.33,0,1.48,1.31,5.86,STONE)
        m.light(side*6.8,43.5,5.66,8,"ffcc8b",True)
        if m.detail:
            for j in range(5):
                m.box(side*(.72+j*1.47),40.4,.08,.1,.13,5.66,BRONZE)
            m.box(side*4,44.6,5.7,6.7,.22,.16,lit("ffda9f"))
