"""Embarcadero observation ride with the viewing cabin raised."""
from math import cos, sin, tau
from art import circle, glass, lit, metal

PLACE = dict(
    name="Torre Escénica de Cancún",
    at=[-86.78827775,21.14374858], angle=0, group="attraction",
    view=[0,0,46,18.02,71,-43], detail=171,
    replace=[circle(0,0,6.2,16)], clear=[circle(0,0,8.1,16)],
)
RED = "c44344"
IVORY = "eee6cb"
STEEL = metal("747982")
BLUE = "387f98"


def build(m):
    n = 32 if m.detail else 16
    m.column(0,0,0,7.8,.58,"c9bd9d",n)
    m.column(0,0,.58,6.42,1.5,"7b4c42",n)
    m.column(0,0,2.08,6.55,.25,IVORY,n)
    m.column(0,0,2.33,1.49,80.3,RED,16)
    # Plain collars replace branded lettering and printed graphics.
    for i in range(5):
        m.column(0,0,8+i*14,1.52,1.37,"dd8040",16)
        m.column(0,0,9.37+i*14,1.52,1.18,BLUE,16)
    m.column(0,0,76.2,2.5,1.57,"be6142",n,upper=6.18)
    m.column(0,0,77.77,6.2,1.11,BLUE,n,upper=6.54)
    m.column(0,0,78.88,6.54,2.45,glass("376073"),n,upper=5.93)
    m.column(0,0,81.33,6.07,.42,BLUE,n)
    m.column(0,0,81.75,5.93,.88,IVORY,n,upper=2.2)
    m.column(0,0,82.63,2.17,3.8,STEEL,16,upper=3.15)
    m.column(0,0,86.43,3.32,.6,BLUE,16)
    for i in range(7):
        m.column(0,0,87.03+2.34*i,.39,2.34,IVORY if i%2 else RED,8)
    m.column(0,0,103.41,.36,.45,lit("ff4242"),8)
    for i in range(n):
        a=i*tau/n
        def p(r,z):
            return r*cos(a),r*sin(a),z
        m.beam(p(6.54,78.88),p(5.94,81.33),.077,STEEL,4)
        if m.detail:
            m.beam(p(2.45,76.14),p(6.19,77.75),.105,"853a32",4)
            m.beam(p(2.21,82.63),p(3.21,86.4),.093,IVORY,4)
            m.box(*p(5.99,78.93),.21,.71,.14,lit("ffd5a8"),a)
            m.box(*p(6.44,.58),.13,.22,1.54,IVORY,a)
        if i%(n//4)==0:
            m.light(*p(5.75,80),4.2,"ffd394",True)
            m.light(*p(4.52,2.5),6,"ffcf98",True)
