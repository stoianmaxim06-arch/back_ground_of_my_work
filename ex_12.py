import json

with open("points_3.json", "r", encoding="utf-8") as file:
    points=json.load(file)
    
rez = []
for point in points:
    if point["x"]>0 and point["y"]>0:
        rez.append(point)

i = 0
with open("response.txt", "w", encoding="utf-8") as f:
    
    f.write('In cadranul I sunt punctele \n')
    for point in rez:
      i=i+1  
      f.write(str(i)+'. '+point['name']+'('+str(point['x'])+';'+str(point['y'])+')\n')
      


    
