# import math
#---------------------------------
# elems = []
# suma = 0
# for n in range(0,30):    
#     E = n/3**n
#     print('f(',n,')=',E)
#     elems.append(E)
#     suma = suma + E
    
#-----------------------
n=0
dn=0.5
elems = []
suma = 0
while n<30:
    E = n/3**n
    print('f(',n,')=',E)
    elems.append(E)
    suma = suma+E
    n = n + dn

print(suma)    
    