import turtle as t
t.pu()
t.goto(-600,0)
t.pensize(3)
t.pencolor('red')
t.speed(0)
def draw(l=10):
    t.pu()
    t.fd(l)
    t.pd()
def fun1(l=100,n=90,flag=True):
    draw()
    if flag==False:
        t.pu()
    t.fd(l)
    if flag==False:
        t.pu()
    draw()
    t.left(n)

d={0:[0,1,1,1,1,1,1],1:[0,1,0,0,0,0,1],2:[1,1,1,0,1,1,0],3:[1,1,1,0,0,1,1],4:[1,1,0,1,0,0,1],5:[1,0,1,1,0,1,1],
   6:[1,0,1,1,1,1,1],7:[0,1,1,0,0,0,1],8:[1,1,1,1,1,1,1],9:[1,1,1,1,0,1,1]}
dg=10
g=[90-dg, 90+dg, 90-dg, 0, 90+dg, 90-dg, -90+dg]
def fund(n):
    for i in range(7):
        fun1(n=g[i],flag=d[n][i])      #此处的[0][1][2]等代表笔划，及对应字典中的数字
             #7笔，代表要不要画

from datetime import datetime
time=datetime.now().strftime('%Y %m %d')
y,m,day=time.split(' ')
def funall(str,c,color):
    for i in str:
        fund(int(i))    #y有四个数字，则需要执行四次代码fund（），所以需要for循环来实现
        draw(l=20)
    t.write(c,font=100)
    draw(l=20)
    t.color(color)
funall(y,'年','blue')
funall(m,'月','yellow')
funall(day,'日','green')
t.done()