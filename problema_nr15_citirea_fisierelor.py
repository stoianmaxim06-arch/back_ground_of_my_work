#--------------------------
def is_prime(x:int)->bool:
  for i  in range(2,x//2):
    if x%i==0:
      return False    
  return True
# --------------------------

distinct_all_numbers  = set()


with open("numbers.txt", "r") as file:
    for line in file:
        num = int(line.strip())
        distinct_all_numbers.add(num) 
        
#----------------------------------------
fibbonachi = {1,1}
x1=1
x2=1
aux=0
while x2<10000:
    fibbonachi.add(x1+x2)
    aux=x2
    x2=x2+x1
    x1=aux


a = set()
a= fibbonachi & distinct_all_numbers


numere_prime = set()
for x in distinct_all_numbers:
    if is_prime(x):
        numere_prime.add(x) 

print(numere_prime)
print(numere_prime & fibbonachi)
        
        