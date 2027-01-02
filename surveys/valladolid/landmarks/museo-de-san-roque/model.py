"""Museo de San Roque and the adjoining Parque de los Héroes."""
from math import cos, sin, pi
from art import glass, lit, metal, pavers, turf

PLACE = dict(
    name="Museo de San Roque",
    at=[-88.19956769,20.68969691], angle=1.5, group="attraction",
    view=[0,11,4.2,18.95,60,62], detail=135,
    replace=[[.8,0,39.5,13.7],[11.4,9.1,16,15]],
    clear=[[0,1,42,15],[0,30.5,41,45]],
)
PINK="d49985"
PARCHMENT="e7ccb2"
CUT="b39372"
WOOD="412d28"
IRON=metal("483832")


def door(m,x,y,a,scale):
    def p(u,v,z):
        return x+scale*(u*cos(a)-v*sin(a)), y+scale*(u*sin(a)+v*cos(a)), scale*z
    def box(u,v,z,w,d,h,c):
        m.box(*p(u,v,z),scale*w,scale*d,scale*h,c,a)
    box(0,-.04,.16,2.98,.2,3.95,WOOD)
    for s in (-1,1):
        box(s*1.68,-.13,.14,.41,.42,4.02,CUT)
        box(s*1.68,-.15,3.97,.61,.49,.23,PARCHMENT)
    n=12 if m.detail else 6
    for i in range(n):
        def pt(j,r,d):
            return p(r*cos(pi*j/n),d,4.1+r*sin(pi*j/n))
        m.tri(p(0,-.14,4.1),pt(i,1.5,-.14),pt(i+1,1.5,-.14),WOOD)
        m.quad(pt(i,1.49,-.3),pt(i,1.87,-.3),pt(i+1,1.87,-.3),pt(i+1,1.49,-.3),PARCHMENT if i%3==0 else CUT)
        m.quad(pt(i,1.49,-.3),pt(i,1.49,0),pt(i+1,1.49,0),pt(i+1,1.49,-.3),CUT)
    if m.detail:
        for i in range(-4,5):
            box(i*.3,-.16,.29,.029,.04,3.73,"785542")
        for s in (-1,1):
            box(2.22*s,-.17,2.1,.36,.18,.88,"844930")
    m.light(*p(0,-1.13,3.29),5.2,"ffd2a1",True)


def garden(m):
    m.box(0,32.1,.02,40,48,.12,pavers("d3bda1"),bottom=False)
    for s in (-1,1):
        for t in (-1,1):
            x,y=s*10.36,32.1+t*11.65
            m.box(x,y,.14,15.85,18.44,.21,"dfcaaf")
            m.box(x,y,.35,15.2,17.68,.11,turf("628149"))
            m.tree(x+s*3.4,y-t*2.1,.46,9.5+s+t*.51,"tree")
            m.tree(x-s*3.2,y+t*4.8,.46,8.3+t*.63,"palm")
            if m.detail:
                m.box(s*1.84,y,.55,.68,3.11,.13,"f5e7cb")
                m.box(s*2.17,y,.66,.11,3.13,.61,"f5e7cb")
                for j in (-1,1):
                    m.box(s*1.84,y+j,.14,.51,.18,.41,CUT)
                m.column(s*2.2,32.1+t*4,.14,.092,3.43,IRON,6)
                m.column(s*2.2,32.1+t*4,3.57,.2,.46,lit("ffda91"),6,upper=.31)
                m.column(s*2.2,32.1+t*4,4.03,.37,.25,IRON,6,upper=.03)
                m.light(s*2.2,32.1+t*4,3.74,8.67,"ffe0a3",True)
    m.column(0,32.1,.14,3.31,.15,"b69375",16)
    m.column(0,32.1,.29,2.99,.05,"e2ccb2",16)


def build(m):
    garden(m)
    # Long nave, east service rooms, west door looking into the forecourt.
    m.box(0,0,0,37.96,12.33,11.81,PINK,bottom=False,top="c9ad96")
    m.box(9.1,8.1,0,10.04,4.1,6.51,"ce896e",bottom=False,top=CUT)
    m.box(14.64,11.33,0,6.98,11.21,5.97,PINK,bottom=False,top="d3b598")
    m.box(-22.98,.16,.01,8.04,13.92,.12,pavers("cfb99a"))
    for i in range(3):
        m.box(-20.71+i*.66,0,.13,.69,5.2,.093*(i+1),CUT)
    door(m,-18.99,0,-pi/2,1)
    door(m,1,-6.17,0,.86)
    m.box(-18.58,0,11.81,.8,12.33,2.32,PINK)
    for s in (-1,1):
        m.box(-18.6,4.09*s,14.12,.79,1.37,.77,PINK)
        m.box(-18.56,5.76*s,14.12,.88,.83,1.04,PINK)
        m.box(0,s*6.01,11.81,37.55,.34,.46,PINK)
        for j in (-12,11):
            m.box(j,s*6.18,7.33,1.33,.19,2.92,glass("815d4a"))
        if m.detail:
            for j in range(10):
                m.box(-18.99,s*5.97,j*1.16,.115,.4,.83,CUT)
            for j in range(11):
                m.box(-15+j*3.08,s*6.34,11.17,.25,1.1,.26,WOOD)
            for j in (-16,-8,0,8,16):
                m.box(j,s*6.19,0,.38,.24,11.72,"c78770")
    m.column(-17.46,4.61,11.81,1.06,5.78,"c58370",16)
    m.column(-17.46,4.61,17.59,1.11,.25,PARCHMENT,16)
    m.box(-19,0,7.18,.23,3.21,3.69,glass("392f2e"))
    m.box(-19.11,0,10.85,.3,3.65,.22,CUT)
    for i in range(10):
        def crest(j,x,r,z):
            return (x, r*cos(j*pi/10), z+r*sin(j*pi/10))
        m.tri((-19,0,14.12),crest(i,-19,1.68,14.12),crest(i+1,-19,1.68,14.12),PINK)
        m.tri((-18.18,0,14.12),crest(i,-18.18,1.68,14.12),crest(i+1,-18.18,1.68,14.12),PINK)
        m.quad(crest(i,-19,1.68,14.12),crest(i+1,-19,1.68,14.12),crest(i+1,-18.18,1.68,14.12),crest(i,-18.18,1.68,14.12),PINK)
        if m.detail:
            m.beam(crest(i,-19.05,1.16,11.15),crest(i+1,-19.05,1.16,11.15),.07,PARCHMENT,4)
    if m.detail:
        for i in range(3):
            m.box(-19.16,i-1,7.18,.13,.085,3.69,IRON)
            m.box(-19.16,0,7.96+i*1.04,.13,3.22,.081,IRON)
        m.box(-19.12,0,11.12,.14,.12,.89,PARCHMENT)
        m.box(-19.12,0,11.64,.14,.68,.12,PARCHMENT)
        m.box(-19.04,0,14.47,.16,.33,.33,CUT)
