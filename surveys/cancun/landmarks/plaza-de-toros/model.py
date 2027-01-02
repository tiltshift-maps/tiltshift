"""Covered arena at Av. Bonampak · Cancún."""
from math import cos, sin, tau
from art import circle, lit, metal, glass, pavers

PLACE=dict(
    name="Plaza de Toros Cancún",
    at=[-86.82109306,21.15013324],angle=0,group="stadium",
    view=[0,0,6.63,18.82,61,43],detail=134,
    replace=[circle(0,0,33.1,32)],clear=[circle(0,0,35,32)])

IVORY="f1e8d2"
CLAY="924235"
BLUE="40698b"


def build(m):
    n=48
    m.column(0,0,0,35,.13,pavers("ccb99d"),n)
    m.column(0,0,.13,29.8,5.1,CLAY,n)
    m.column(0,0,5.23,28.5,8.34,"4e3931",n,upper=30.4)
    for r,z,h,col in [(32.4,4.68,.39,IVORY),(32.7,8.93,.48,IVORY),
                      (32.98,13.43,.63,"6c3934"),(33.44,14.06,.51,IVORY)]:
        m.column(0,0,z,r,h,col,n)
    # Pale standing-seam canopy, shallow cone and circular crown.
    m.column(0,0,14.57,33.46,2.75,"f6f1e4",n,upper=12.72,cap=False)
    m.column(0,0,17.32,12.72,.17,"c9b598",n,upper=12.42)
    for i in range(32):
        a=i*tau/32
        b=a+tau/64
        def pt(r,t=a):
            return r*cos(t),r*sin(t)
        m.box(*pt(31.98),.12,.74,.7,13.4,IVORY,a,bottom=False)
        m.box(*pt(30.1,b),.45,.24,5.58,3.45,glass("4c5c69"),b)
        for z in [5.08,9.42]:
            m.box(*pt(32.13,b),z,.25,6.28,.92,CLAY,b,bottom=False)
        if i in [13,14,15,16,17,18,19,20,22,23,24,25,26,27]:
            m.quad((*pt(30.6,a),4.51),(*pt(30.6,a+tau/32),4.51),
                   (*pt(35.3,a+tau/32),3.71),(*pt(35.3,a),3.71),BLUE)
            m.box(*pt(35.05,b),3.33,.16,6.86,.41,BLUE,b)
        if i%4==0:
            m.light(*pt(33.3,b),7.24,8.28,"ffd399",True)
        if m.detail:
            m.beam((*pt(33.42),14.63),(*pt(12.72),17.4),.064,"dad5c7",4)
            for j in (-1,1):
                m.beam((*pt(31.8),9.85),(*pt(31.8,a+j*.077),13.41),.155,"b79678",5)
            for z in (6.29,10.56):
                m.box(*pt(32.15,b),z,.09,6.29,.095,metal("aa8a6e"),b)
            m.box(*pt(30.26,b),3.46,.15,4.25,.085,lit("ffdc96"),b)
    # Street-facing stepped thresholds and twin recessed gate leaves.
    for i in (14,18,21,24,27):
        a=(i+.5)*tau/32
        def bay(r,offset,z,w,d,h,c):
            m.box(r*cos(a)-offset*sin(a),r*sin(a)+offset*cos(a),z,w,d,h,c,a)
        for j in range(4):
            bay(34.55-.65*j,0,.14,.68,5.68,.12*(j+1),IVORY)
        for s in (-1,1):
            bay(30.44,s*1.36,.62,.32,2.6,2.93,glass("27353d"))
            if m.detail:
                bay(30.66,s*.21,1.36,.12,.075,.77,metal("d1ad64"))
                bay(32.4,s*2.8,.28,.27,.24,3.69,IVORY)
        bay(31.42,0,3.63,2.71,5.91,.23,IVORY)
        m.light(31.8*cos(a),31.8*sin(a),3.15,5,"ffd187",True)
    if m.detail:
        for i in range(32):
            a=(i+.5)*tau/32
            for z in (5.2,9.5):
                m.box(30.4*cos(a),30.4*sin(a),z,.3,5.72,2.97,glass("3a3737"),a)
            m.beam((33.42*cos(a),33.42*sin(a),14.63),
                   (12.72*cos(a),12.72*sin(a),17.4),.045,"dccdb4",4)
        for i in range(32):
            a=i*tau/32
            m.beam((0,0,17.53),(12.42*cos(a),12.42*sin(a),17.53),.041,"ded0b9",4)
