import turtle as t
import random
import string
from k import draw_k, smart_k


r = 365
n = 100000
z = 720

def bitch(shape, r):
    if shape == "circle":
        t.circle(r)
    elif shape == "trap":
        t.forward(r)
        t.right(60)
        t.forward(r)
        t.right(60)
        t.forward(r)
    elif shape == "triangle":
        t.forward(r)
        t.right(120)
        t.forward(r)
        t.right(120)
        t.forward(r)
    elif shape == "K":
        draw_k()

def generate_colorcode():
    code = ""
    characters = "A"+ "B" + "C" + "D" + "E" +"F" + string.digits
    for i in range(6):
        code += random.choice(characters)
    print(code)
    return code

def randomjump():
    minx = -600
    miny = -1100
    maxx = 1100
    maxy = 600
    currentx, currenty = t.pos()

    newx = random.randrange(minx, maxx)
    newy = random.randrange(miny, maxy)

    t.penup()
    t.goto(newx, newy)
    t.pendown()

def draw(r, n, z, colorscheme):
    t.setup(width=2560, height=1440)



    bw = ["black", "white", "grey"]
    rb = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]
    autumn = ["#FF7F50", "#FF8C00", "#FFA500", "#FFB347", "#FFD580", "#E25822", "#D2691E", "#8B4513", "#A0522D", "#CD853F", "#DEB887", "#F4A460", "#B22222", "#8B0000", "#800000", "#B5651D", "#C04000", "#DAA520", "#B8860B", "#EEDC82"]
    xmas = ["red", "green"]
    stars = ["black"]
    t.speed(10)
    nums = random.randrange(n)
    #for i in range(nums):
    while True:
        if colorscheme == "random":
            color = "#" + generate_colorcode()
        elif colorscheme == "bw":
            color = random.choice(bw)
        elif colorscheme == "rb":
            color = random.choice(rb)
        elif colorscheme == "autumn":
            color = random.choice(autumn)
        elif colorscheme == "xmas":
            color = random.choice(xmas)
        elif colorscheme == "stars":
            color = random.choice(stars)
        
        radiu = random.randrange(r)
        turn = random.randrange(z)
        shapes = ["triangle", "circle", "trap", "K"]
        shape = random.choice(shapes)
        t.color(color)
        t.right(turn)
        t.fillcolor(color)
        t.begin_fill()
        bitch(shape, radiu)
        t.end_fill()
        randomjump()
        
draw(r, n, z, "random")
