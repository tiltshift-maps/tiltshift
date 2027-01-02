"""West 22nd Street loft. Local +Y faces the sidewalk, +X is viewer left."""
from art import brick, glass, metal, room_window

PLACE = dict(name="156 West 22nd Street", group="building",
             at=[-73.99549502, 40.74298189], angle=-29.114829,
             view=[0, 8.95, 6.3, 21.05, 51, -155], frame=320, replace=[[0, 0, 2, 2]])

W, E, FRONT = -3.286, 3.295, 8.969


def build(m):
    masonry = brick("854e40")
    iron = metal("292932")
    zinc = metal("aca9a0")
    header = brick("a46248")
    cap = "c6b49d"
    # Leave depth for the steel sash and the two recessed doors.
    m.prism([(-3.287, -9.034), (3.294, -8.906), (E, 8.69), (W, 8.69)],
            0, 13.175, masonry, "625e5b")

    def front(left, right, base, top, face, paint, back=8.69):
        assert right > left and top > base and face > back
        m.box((left+right)/2, (face+back)/2, base, right-left,
              face-back, top-base, paint)

    for a,b in [(W,-2.84),(2.84,E)]:
        front(a,b,0,12.1,FRONT,masonry)
    for a,b in [(5.6,6.55),(8.85,9.8)]:
        front(-2.84,2.84,a,b,FRONT,masonry)
    front(-2.84,2.84,2.62,3.3,FRONT,masonry)
    front(W,E,12.1,13.175,FRONT,masonry)
    front(W,E,13.175,13.29,9.035,cap,8.625)

    for level,z in enumerate((3.3,6.55,9.8)):
        # Five steel double-hung lights in each uninterrupted opening.
        for i in range(5):
            x = (i-2)*1.12
            tint = ("637681","76909a","59717e")[(level+i)%3]
            front(x-.56,x+.56,z,z+2.3,8.795,room_window(tint,x,FRONT,z))
            if m.detail:
                front(x-.514,x+.514,z+.06,z+.095,8.83,metal("75848a"),8.79)
        for j in range(6):
            x = (j-2.5)*1.12
            front(x-.04,x+.04,z,z+2.3,8.935,iron,8.78)
        for dz in (0,1.085,2.23):
            front(-2.8,2.8,z+dz,z+dz+.07,8.89,iron,8.79)
        front(-2.91,2.91,z-.105,z,9.035,"593b36",8.955)
        front(-2.89,2.89,z+2.33,z+2.57,8.995,header,8.96)
        if m.detail:
            front(-2.86,2.86,z+2.30,z+2.33,9.055,iron,8.95)
            for j in range(1,48):
                x = (j-24)*.12
                front(x-.008,x+.008,z+2.34,z+2.56,9.006,"cb9776",8.99)

    # Small window cooler on the right, with a dark grille.
    front(-2.67,-1.81,6.55,6.99,9.27,zinc,8.79)
    if m.detail:
        for i in range(5):
            z = 6.63+i*.06
            front(-2.61,-1.97,z,z+.028,9.29,iron,9.26)
        front(W,E,12.86,12.93,9.015,"643c30",8.965)

    # Brushed entrance surround, shop door, divided display and kick panels.
    for a,b in [(-2.84,-2.7),(.21,.41),(1.39,1.69),(2.72,2.84)]:
        front(a,b,0,2.62,9.015,zinc)
    front(1.69,2.72,0,2.62,8.77,metal("89877f"))
    front(.41,1.39,0,2.62,8.75,iron)
    front(.49,1.31,.18,2.39,8.78,glass("48545b"),8.74)
    front(-2.7,.21,0,1.04,8.99,metal("999d9d"))
    front(-2.7,.21,1.04,2.62,8.865,glass("677c82"))
    front(-1.28,-1.23,1.04,2.62,8.96,zinc,8.86)
    front(-2.74,.25,1,1.055,9.06,zinc,8.98)
    if m.detail:
        front(1.8,2.57,1.39,1.66,8.80,iron,8.76)
        front(1.45,1.62,1.11,1.47,9.045,iron,9.01)
        for x,y in [(.55,8.78),(1.84,8.77)]:
            front(x,x+.045,.89,1.24,y+.09,zinc,y-.01)
        front(.44,1.36,1.01,1.09,8.81,iron,8.77)
        front(.4,1.4,0,.055,9.13,cap,8.75)
        front(-.59,.09,.19,.81,9.01,"74777a",8.98)

    # Folded red canvas, closed cheeks and valance.
    a,b = -2.91,1.53
    red = "b3223b"
    m.quad((a,8.96,3.18),(b,8.96,3.18),(b,9.96,2.56),(a,9.96,2.56),red)
    for x in (a,b):
        pts = [(x,8.96,3.18),(x,8.96,2.56),(x,9.96,2.56)]
        m.tri(*(pts if x==b else pts[::-1]),"8c2133")
    front(a,b,2.21,2.56,9.96,red,9.92)
    if m.detail:
        front(a,b,2.26,2.285,9.972,"f6d2b1",9.955)
        for i in range(22):
            x = a+(i+.5)*(b-a)/22
            m.tri((x-.1,9.96,2.21),(x,9.96,2.15),(x+.1,9.96,2.21),"992037")

    # The yard elevation follows the skew rear lot edge.
    def rear(x,z,out):
        return (x,-9.034+(x+3.287)*.128/6.581-out,z)

    def panel(x,w,z,h,out,paint):
        assert w>0 and h>0
        m.quad(rear(x-w/2,z,out),rear(x+w/2,z,out),
               rear(x+w/2,z+h,out),rear(x-w/2,z+h,out),paint)

    for z in (3.52,6.77,10.02):
        for x in (-1.91,0,1.91):
            panel(x,1.52,z,2,.022,iron)
            panel(x,1.38,z+.08,1.84,.04,room_window("536873",x,-9,z))
            if m.detail:
                panel(x,1.42,z+.93,.075,.052,iron)
                panel(x,1.63,z-.09,.09,.045,cap)

    # Low perimeter flashing around the shaded flat roof.
    for x in (W+.09,E-.09):
        m.box(x,0,13.175,.17,17.24,.18,"85776c")
    m.box(0,-8.73,13.175,6.54,.21,.18,"85776c")
    if m.detail:
        for x in (-2,-1,0,1,2):
            m.box(x,0,13.175,.035,17.15,.015,"746f68")
