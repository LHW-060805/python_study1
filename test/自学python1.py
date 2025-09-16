import turtle as t
t.hideturtle()
t.speed(0)

def draw(s,n):
    if n==1:
        t.fd(s)
    else:
        for i in [0,60,-120,60]:
            t.left(i)
            draw(s/3,n-1)
def fun(c1,c2,w1,w2):
    t.pencolor(w1)
    t.pensize(w2)
    draw(c1,c2)


fun(400,3,'blue',5)
t.done()