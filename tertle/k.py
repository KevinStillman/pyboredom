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

r = 50

def k_med():    #medium sized K
    t.seth(90)
    t.forward(50)
    t.right(90)
    t.forward(20)
    t.right(90)
    t.forward(50)
    t.left(155)
    t.forward(55)
    t.seth(0)
    t.forward(20)
    t.seth(-115)
    t.forward(60)
    t.seth(290)
    t.forward(60)
    t.seth(180)
    t.forward(20)
    t.seth(110)
    t.forward(50)
    t.seth(270)
    t.forward(48)
    t.seth(180)
    t.forward(21)
    t.seth(90)
    t.forward(70)

# smart letters are a wip. 
def smart_k(r):
    t.left(90)
    t.forward(r)
    t.right(90)
    t.forward(r)
    t.right(90)
    t.forward(r)
    t.left(155)
    t.forward(r)
    t.seth(0)
    t.forward(r*0.4)
    t.seth(-115)
    t.forward(r*1.2)
    t.seth(290)
    t.forward(r*1.2)
    t.seth(180)
    t.forward(r*0.4)
    t.seth(110)
    t.forward(r)
    t.seth(270)
    t.forward(r*0.96)
    t.seth(180)
    t.forward(r*0.42)
    t.seth(90)
    t.forward(r*1.4)
