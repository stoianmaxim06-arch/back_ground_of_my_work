import json
import my_shared_functions 

with open("dates.json","r", encoding="utf-8") as file :
    data=json.load(file)

students = data["students"]
index = 0
fiz = 0
mat = 0
lit = 0
for std in students:
    
    index +=1
    
    fiz = my_shared_functions.average_list_values(std['grades']['Physics'])
    mat = my_shared_functions.average_list_values(std['grades']['Mathematics'])
    lit = my_shared_functions.average_list_values(std['grades']['Literature'])
    
    print(index,'.',std['name'], my_shared_functions.average_list_values([fiz,mat,lit]))