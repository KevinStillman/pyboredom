###################################################
###                                             ###
###             Written by Keviqn               ###
###      (https://github.com/KevinStillman)     ###
###                                             ###
###                                             ###
###              Mar 13, 2026                   ###
###                                             ###
###                                             ###
###################################################

import turtle as t
from k import k_med

def a_med():
    t.seth(75)
    t.forward(50)
    t.right(140)
    t.forward(120)
    t.seth(180)
    t.forward(20)
    t.seth(115)
    t.forward(40)
    t.seth(180)
    t.forward(15)
    t.seth(255)
    t.forward(37)
    t.seth(180)
    t.forward(18)
    t.seth(75)
    t.forward(70)
    #now the inner triangle
    t.penup()
    currentx, currenty = t.pos()
    newx = currentx + 10
    newy = currenty - 15
    t.goto(newx, newy)
    t.pendown()
    t.seth(75)
    r = 25
    for i in range(3):
        t.forward(10)
        t.right(120)
    

print(t.pos())
a_med()
# currentx, currenty = t.pos()
# newx = currentx + 150
# # newy = currenty + 150
# t.penup()
# t.goto(150, 0)
# t.pendown()
# print(t.pos())
# k_med()
t.exitonclick() 