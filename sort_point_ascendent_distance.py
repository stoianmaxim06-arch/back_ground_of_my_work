from turtle import Turtle
import math
import json

#--------------------------------------------------------------#
def distanse_between_two_points(x1:float,x2:float,y1:float,y2:float)->float:
    distance:float = math.sqrt(math.pow(x2-x1,2)+math.pow(y2-y1,2)) 
    return distance
#--------------------------------------------------------------#



with open("points_3.json", "r", encoding="utf-8") as file:
    points=json.load(file)
    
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
sorted = False
    
while not sorted :
    sorted = True
    for i in range(len(points)-1):
        di = distanse_between_two_points(points[i]["x"],0,points[i]["y"],0)
        d_next = distanse_between_two_points(points[i+1]["x"],0,points[i+1]["y"],0)
        if di>d_next:
            aux = points[i]
            points[i] = points[i+1]
            points[i+1] = aux
            sorted = False 

#---------------------------------------------------------------
for p in points:        
    t.penup()
    t.goto((p['x']*k)+10,(p["y"]*k)+10)
    t.pendown()
    t.write(p["name"])
    t.penup()
    t.goto(p['x']*k,p["y"]*k)
    t.pendown()
    t.circle(2)
    
#--------------------------------------------------------------#
    t.penup()
    t.goto((points[0]['x']*k),(points[0]["y"]*k))
    t.pendown()

for p in points:        
    t.goto(p['x']*k,p['y']*k)

t.screen.mainloop()
