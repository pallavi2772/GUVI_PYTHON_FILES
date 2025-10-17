import turtle

def batman_logo():
    turtle.bgcolor("black")
    bat = turtle.Turtle()
    bat.color("yellow")
    bat.speed(0)
    bat.begin_fill()

    # Batman logo shape
    bat.left(90)
    for i in range(5):
        bat.circle(50, 180)
        bat.circle(-50, 180)
    bat.end_fill()
    bat.hideturtle()
    turtle.done()

batman_logo()
