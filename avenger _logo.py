import turtle
def avenger():
    p=turtle.Turtle()
    p.speed(5)
    p.hideturtle()
    p.pensize(2)
    turtle.bgcolor("black")
    p.color("black")

    p.penup()
    p.right(90)
    p.forward(200)
    p.left(90)
    p.pendown()

    p.fillcolor("red")
    p.color("red")
    p.begin_fill()
    p.circle(200)
    p.end_fill()

    p.penup()
    p.left(90)
    p.forward(20)
    p.right(90)
    p.pendown()

    p.fillcolor("white")
    p.color("white")
    p.begin_fill()
    p.circle(180)
    p.end_fill()

    p.penup()
    p.left(90)
    p.forward(20)
    p.right(90)
    p.pendown()

    p.fillcolor("red")
    p.color("red")
    p.begin_fill()
    p.circle(160)
    p.end_fill()

    p.penup()
    p.left(90)
    p.forward(20)
    p.right(90)
    p.pendown()

    p.fillcolor("black")
    p.color("black")
    p.begin_fill()
    p.circle(140)
    p.end_fill()
    
    p.left(180)
    p.circle(-140,30)

    p.fillcolor("white")
    p.color("white")
    p.begin_fill()
    p.left(100)
    p.fd(80)

    p.right(75)
    p.fd(45)

    p.right(103)
    p.fd(450)

    p.right(75)
    p.fd(70)

    p.left(-85)
    p.backward(-250)

    p.right(120)
    p.fd(50)

    p.right(60)
    p.fd(170)

    p.left(160)
    p.fd(220)

    p.left(108)
    p.fd(70)

    p.left(90)
    p.fd(29)

    p.right(125)
    p.fd(60)

    p.right(100)
    p.fd(64)

    p.left(-134)
    p.fd(20)

    p.left(90)
    p.bk(-84)

    p.right(-71)
    p.fd(70)
    p.end_fill()

    p.penup()
    p.bk(30)
    p.left(109)
    p.fd(100)
    p.pendown()

    p.fillcolor("white")
    p.begin_fill()
    p.fd(45)
    p.left(90)
    p.fd(48)
    p.left(138)
    p.fd(64)
    p.end_fill()
    

avenger()
turtle.exitonclick()