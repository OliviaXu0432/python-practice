import turtle


screen = turtle.Screen()


root = screen.getcanvas().winfo_toplevel()   
root.attributes("-topmost", True)            



screen.bgcolor('blue')

franklin = turtle.Turtle()
franklin.shape('turtle')
franklin.speed(0)
franklin.pensize(3)

franklin.pencolor('gold')
franklin.fillcolor('orange')

franklin.begin_fill()
franklin.circle(80)
franklin.left(45)
franklin.circle(80)
franklin.left(45)
franklin.circle(80)
franklin.left(45)
franklin.circle(80)
franklin.left(45)
franklin.circle(80)
franklin.left(45)
franklin.circle(80)
franklin.left(45)
franklin.circle(80)
franklin.left(45)
franklin.circle(80)
franklin.end_fill()


franklin.hideturtle()
turtle.done()