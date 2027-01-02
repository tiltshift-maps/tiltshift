"""The Easton. Local X follows East 18th toward Third Avenue."""
from math import pi, sin, cos
from art import brick, metal, glass, room_window

PLACE = dict(name="The Easton · 153–155 East 18th Street",
             at=[-73.98578605, 40.73618331], angle=-28.5874,
             group="building", replace=[[0, 0, 1.4, 1.4]],
             view=[.32, -9.7, 11.1, 19.92, 30, 8], frame=320)

# Keep the front line. Fit only the west party wall to command 18.
F = -11.025
PLAN = [(-5.805, F), (6.501, F), (6.501, -5.137), (4.34, -5.138),
        (3.371, -4.511), (3.371, -3.135), (4.278, -3.135),
        (4.277, 12.793), (-4.397, 12.793), (-4.396, -3.135),
        (-3.178, -3.135), (-3.178, -4.511), (-4.002, -5.137),
        (-5.79, -5.137)]
STONE, LIGHT, SHADE = 'c3ad90', 'e0cfb1', '927b66'
IRON, SASH = metal('363339'), 'eee1c8'
RED = brick('aa5746')
LEVELS = [1.12, 4.82, 8.24, 11.67, 15.1, 18.53]


def build(m):
    fine = m.detail
    m.prism(PLAN, 0, 21.84, brick('996654'), 'd6cdbb')
    # Inset coping on the narrow rear wing and court shoulders
    for a, b in zip(PLAN[1:], PLAN[2:]+PLAN[:1]):
        w = m.wall(a, b)
        w.box(w.length/2, 21.84, w.length, .17, .42, 'ac8872', -.09,
              top='e3d6bd')

    def front(x, z, width, h, depth, paint):
        assert min(width, h, depth) > 0
        m.box(.35+x, F+.015-depth/2, z, width, depth, h, paint)

    front(0, .04, 12.28, 4.21, .125, STONE)
    front(0, 4.25, 12.28, 17.59, .09, RED)
    for z, h, d, color in [(0,.5,.22,SHADE),(.93,.15,.23,LIGHT),
                           (4.17,.22,.42,LIGHT),(7.76,.22,.38,STONE),
                           (17.98,.16,.28,STONE),(21.55,.48,.48,SHADE),
                           (22.03,.27,.77,STONE),(22.3,.2,.84,LIGHT)]:
        front(0, z, 12.29, h, d, color)
    if fine:
        for i in range(23):
            front((i-11)*.53,21.28,.21,.74,.62,SHADE)
        for side in (-1,1):
            for i in range(5):
                front(side*4,1.38+i*.48,4.22,.045,.145,'786452')
            for i in range(3):
                for x in (2.09,4.1,5.82):
                    front(side*x,5.04+i*.59,.62,.115,.17,STONE)

    # Window surrounds, including round heads and three-part flat lintels.
    def opening(w, s, z, width, h, style, out=0):
        assert width > .18 and h > width and w.length >= width
        paint = room_window('516471', *w.pt(s,z))
        arc = style == 'arch'
        panel = w.arch if arc else w.panel
        panel(s,z-.08,width+.28,h+.24,STONE if style!='plain' else '724e41',out+.032)
        panel(s,z,width,h,paint,out+.065)
        if not fine:
            return
        w.panel(s,z+.51*h,width,.065,SASH,out+.092)
        for sign in (-1,1):
            w.panel(s+sign*(width/2+.032),z,.065,h-(width/2 if arc else 0),SASH,out+.084)
        w.box(s,z-.13,width+.35,out+.24,.12,LIGHT,(out+.21)/2)
        if style in ('flat','crest'):
            for k in (-1,0,1):
                base = z+h+.03
                peak = base+(.46 if k==0 else .32)
                m.quad(w.pt(s+.37*k-.17,base,out+.12), w.pt(s+.37*k+.17,base,out+.12),
                       w.pt(s+.5*k+.23,peak,out+.12), w.pt(s+.5*k-.23,peak,out+.12),STONE)
        if style in ('crest','bow'):
            w.box(s,z+h+.12,width+.39,.24,.115,LIGHT,.105)
            w.box(s,z+h+.235,.32,.2,.18,SHADE,.095)
        if arc:
            for k in range(1,6):
                def stone(t,r):
                    return w.pt(s+r*cos(t), z+h-width/2+r*sin(t), out+.11)
                t=k*pi/6
                m.quad(stone(t-.065,.56),stone(t-.065,.82),stone(t+.065,.82),stone(t+.065,.56),LIGHT)

    face = m.wall((.35,F),(6.5,F))
    for sign in (-1,1):
        for x in (3.08,5.02):
            opening(face,sign*x,LEVELS[0],.99,2.17,'base',.115)
            opening(face,sign*x,LEVELS[1],1.03,2.34,'arch',.08)
            if fine:
                front(sign*x,3.46,.31,.71,.32,SHADE)
                front(sign*x,3.86,.39,.27,.39,LIGHT)
        for j,z in enumerate(LEVELS[1:],1):
            opening(face,sign*1.03,z,1.01,2.34 if j==1 else 2.12,
                    'arch' if j==1 else 'crest' if j==5 else 'flat',.08)
        # Faceted bows, each with a paired sash and widening stone belts.
        c = .35+sign*4.01
        def bow(z,top,depth,paint):
            path=[(c-1.91,F-.09),(c-1.72,F-depth+.23),(c,F-depth),
                  (c+1.72,F-depth+.23),(c+1.91,F-.09)]
            m.prism(path,z,top,paint,bottom=True)
            return path
        path = bow(7.98,21.55,.58,RED)
        for z,h in [(7.77,.21),(11.14,.28),(14.49,.43),(17.86,.32),(21.55,.6),(22.15,.35)]:
            bow(z,z+h,.73 if z<21 else 1.02,STONE if z<22 else LIGHT)
        for i in (1,2):
            wall=m.wall(path[i],path[i+1])
            for j,z in enumerate(LEVELS[2:]):
                opening(wall,wall.length/2,z,1.02,2.12,'bow' if j in (0,3) else 'base')
            if fine:
                for j in (0,1):
                    wall.box(.08+j*(wall.length-.16),11.45,.115,.16,6.36,STONE,.045)
        # Oval sidelights surrounded by a stone ring
        for k in range(20 if fine else 10):
            def oval(i,r):
                t=2*pi*i/(20 if fine else 10)
                return face.pt(sign*1.89+.34*r*cos(t),2.37+1.02*r*sin(t),.19)
            m.tri(oval(k,0),oval(k,1),oval(k+1,1),glass('334553'))
            m.quad(oval(k,1),oval(k,1.31),oval(k+1,1.31),oval(k+1,1),LIGHT)
        front(sign*1.23,0,.43,4.12,.58,STONE)
        front(sign*1.23,0,.53,.73,.66,SHADE)
        front(sign*1.23,3.72,.55,.35,.69,LIGHT)
    front(0,.41,1.96,3.45,.17,'45332b')
    front(0,3.86,2.29,.23,.48,LIGHT)
    for k in range(3):
        front(0,k*.16,1.97,.16,1.1-k*.29,'b19b83')
    if fine:
        for side in (-1,1):
            front(.44*side,1.18,.71,2.39,.22,glass('35444c'))
            front(2.15*side,.13,.34,.66,.28,'443738')

    # Iron galleries, open stairs, lower hanging ladder
    for i in range(5):
        z=4.39+i*3.43
        front(0,z,3.92,.13,1.24,IRON if i else STONE)
        for dz in ([.32,.98,1.12] if fine else [1.12]):
            m.box(.35,F-1.18,z+dz,3.88,.065,.06,IRON)
        n=16 if fine else 6
        for j in range(n+1):
            m.box(.35+1.9*(2*j/n-1),F-1.18,z+.12,.045,.05,1.02,IRON)
        for sign in (-1,1):
            front(1.9*sign,z+1.12,.06,.06,1.22,IRON)
            if fine:
                m.beam((.35+1.72*sign,F-.07,z-.68),(.35+1.72*sign,F-1.08,z+.02),.04,IRON,4)
        if i==4:
            break
        for y in (F-.47,F-.99):
            m.beam((-.78,y,z+.1),(1.48,y,z+3.47),.061,IRON,4)
        if fine:
            for k in range(12):
                m.box(-.69+k*.188,F-.73,z+.22+k*.28,.21,.57,.055,IRON)
    for x in (-.69,-.18):
        m.box(x,F-1.23,2.99,.05,.055,2.59,IRON)
    for j in range(8):
        m.box(-.435,F-1.23,3.04+j*.31,.51,.06,.04,IRON)

    for idx, bays in [(2,1),(4,1),(6,7),(7,4),(8,7),(10,1),(12,1)]:
        w=m.wall(PLAN[idx],PLAN[idx+1])
        for i in range(bays):
            for z in LEVELS:
                opening(w,w.length*(i+.5)/bays,z,.75 if bays==1 else .94,1.85,'plain')

    # CityGML stair enclosure with a short west nib.
    m.prism([(-.23,-.58),(4.27,-.58),(4.27,1.94),(-.23,1.94),
             (-.23,1.2),(-1.14,1.2),(-1.14,.28),(-.23,.28)],
            21.84,24.44,brick('965d4b'),'928b80')
    m.box(2.02,.7,24.44,4.61,2.61,.09,'766d65',top='acaa9d')
    for x,y,w,d in [(2,.72,1.79,1.12),(-1.71,-7.9,.81,.81)]:
        z=24.6 if y>0 else 21.84
        if z>24:
            # Keep the glazed cover within the highest survey plane.
            m.box(x,y,z-.07,w,d,.07,glass('475759'))
        else:
            m.box(x,y,z,w,d,.28,'75675d',top=glass('58646a'))
    m.box(-.42,9.98,21.84,.86,1.32,1.4,brick('975942'))
    m.box(-.42,9.98,23.24,1,1.46,.15,'83756a')
