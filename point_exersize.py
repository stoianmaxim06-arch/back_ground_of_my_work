from turtle import Turtle
import math
#--------------------------------------------------------------#
def distanse_between_two_points(x1:float,x2:float,y1:float,y2:float)->float:
    distance:float = math.sqrt(math.pow(x2-x1,2)+math.pow(y2-y1,2)) 
    return distance


#--------------------------------------------------------------#
import json

with open("points_3.json", "r", encoding="utf-8") as file:
    points=json.load(file)
    
#--------------------------------------------------------------#
p_minim = points[0]
p_maxim = points[0]

d_minim = distanse_between_two_points(p_minim["x"],0,p_minim["y"],0)
d_maxim = distanse_between_two_points(p_maxim["x"],0,p_maxim["y"],0)
#--------------------------------------------------------------#
d=0
k=10
t = Turtle()
t.speed(0)
t.penup()
t.goto(0,0)
t.pendown()
t.circle(2)

t.goto(0,500)
t.goto(0,-500)
t.goto(0,0)
t.goto(500,0)
t.goto(-500,0)
#--------------------------------------------------------------#
for p in points:    
    d=distanse_between_two_points(p['x'],0,p["y"],0)
    t.penup()
    t.goto(p['x']*k,p["y"]*k)
    t.pendown()
    t.circle(2)
    t.penup()
    t.goto((p['x']*k)+10,(p["y"]*k)+10)
    t.pendown()
    t.write(p["name"])
    
    print(p["name"],d)
    if d>d_maxim:
        d_maxim = d
        p_maxim = p
    if d<d_minim:
        d_minim = d
        p_minim = p
#--------------------------------------------------------------#
print("maxim",p_maxim, d_maxim)
print("minim",p_minim,d_minim)

d=distanse_between_two_points(p_minim["x"],p_maxim["x"],p_minim["y"],p_maxim["y"])
print('distance between',p_maxim,p_minim,d)
#--------------------------------------------------------------#
t.penup()
t.goto(p_minim['x']*k,p_minim["y"]*k)
t.pendown()
t.color("red")
t.goto(p_maxim['x']*k,p_maxim["y"]*k)
#--------------------------------------------------------------#

t.screen.mainloop()
