
import turtle

t = turtle.Turtle()
t.speed(0)
turtle.bgcolor("#e8e1d3")
t.pensize(3)

# Функція малювання прямокутника
def rectangle(x, y, w, h, color):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()

    for i in range(2):
        t.forward(w)
        t.left(90)
        t.forward(h)
        t.left(90)

    t.end_fill()

# Функція малювання арки
def arch(x, y, color):
    t.penup()
    t.goto(x, y)
    t.setheading(90)
    t.pendown()
    t.color("#59483b")
    t.fillcolor(color)
    t.begin_fill()

    t.forward(80)
    t.circle(25, 180)
    t.forward(80)
    t.goto(x, y)
    t.end_fill()

# Фасад
rectangle(-150, -150, 300, 300, "#d8b58c")

# Дах
t.penup()
t.goto(-170, 150)
t.pendown()
t.fillcolor("#476b58")
t.begin_fill()
t.goto(0, 230)
t.goto(170, 150)
t.goto(-170, 150)
t.end_fill()

# Вікна
arch(-90, -40, "#91b8b0")
arch(40, -40, "#91b8b0")

# Двері
rectangle(-30, -150, 60, 105, "#75513e")

# Декоративні рослини
def flower(x, y):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()
    t.color("#477653")

    for i in range(6):
        t.circle(15, 60)
        t.left(120)
        t.circle(15, 60)
        t.left(60)

    t.penup()
    t.goto(x, y)
    t.dot(12, "#d69a45")

flower(-115, 100)
flower(115, 100)

# Напис
t.penup()
t.goto(-100, -210)
t.color("#59483b")
t.write("ART NOUVEAU", font=("Arial", 18, "bold"))

t.hideturtle()
turtle.done()
