# def fizz_buzz(n):
#     for i in range(1,n+1):
#         if i % 15==0:
#             print("FizzBuzz")
#         elif i % 3 == 0:
#                 print("Fizz")
#         elif i % 5 == 0:
#             print("Buzz")
#         else:
#             print(i)
#
# print(fizz_buzz(130))

# def digit_sum(n):
#     total = 0
#     while n > 0:
#         total += n % 10
#         n //= 10
#     return total
#
# print(digit_sum(12653))

# def alternate_case(s):
#     result = ''
#     for i in range(len(s)):
#         if i%2==0:
#             result += s[i].upper()
#         else:
#             result += s[i].lower()
#
#     return result
# print(alternate_case('hello world'))
# import turtle


# def draw_poligon(t,sides,length):
#     for i in range (sides):
#         t.fd(length)
#         t.lt(360/sides)
#
# wn = turtle.Screen()
# wn.bgcolor("lightgreen")
# t=turtle.Turtle()
# t.pensize(3)
# colors = ["red","yellow","blue"]
# for i in range (3):
#     t.penup()
#     t.goto(-150+i*120,-30)
#     t.pendown()
#     t.color(colors[i])
#     draw_poligon(t,i+3,60)
#
# wn.exitonclick()



# import turtle
# def draw_square(t,size):
#     for i in range(4):
#         t.fd(size)
#         t.lt(90)
# wn = turtle.Screen()
# wn.bgcolor("lightgreen")
# t=turtle.Turtle()
# t.pensize(2)
# for i in range(12):
#     t.penup()
#     t.goto(0,0)
#     t.pendown()
#     draw_square(t,80)
#     t.left(30)
#
# wn.exitonclick()

import turtle
def draw_square(t,size,filled):
    if filled:
        t.begin_fill()
    for i in range(4):
        t.forward(size)
        t.left(90)
    if filled:
        t.end_fill()

wn = turtle.Screen()
wn.bgcolor("lightgreen")
t=turtle.Turtle()
size = 40
for row in range(6):
    for col in range(6):
        t.penup()
        t.goto(-120+col*size,-120+row*size)
        t.pendown()
        draw_square(t,size,(row+col)%2==0)

wn.exitonclick()