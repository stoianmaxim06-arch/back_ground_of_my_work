#----------------------------------
def arithmetic(a:float,b:float,c:str)->float :    

    if c == "+" :
      return a+b

    if c =="-":
      return a-b

    if c == "*":
      return a*b

    if c == "/"  and b != 0:
      return a/b

    return "Неизвестная операция"
#----------------------------------
def is_year_leap(x:int)->bool:
  
  if x%400==0:
    return True 
  
  if x%100==0:
    return False 
  
  if x%4==0:
    return True
  
  return False
#---------------------------------------
def season(z:int)->str:
  
  if z in [12,1,2]:
    return "Зима"
  
  if z in [3,4,5]:
    return "Весна"
  
  if z in [6,7,8]:
    return "Лето"
  
  if z in [9,10,12]:
      return "Осень"
  
  return " ERROR IN INPUT DATA"
#------------------------------------------
def bank(a:float, years:int)->float:
  s:int = a;  
  for i in range(0,years):
    s=s*1.1
  return s
#--------------------------------------------
def is_prime(x:int)->bool:
  for i  in range(2,x//2):
    if x%i==0:
      return False    
  return True
#----------------------------
def all_prime_valus_in_range (start:int,end:int)->list[int]:
  prime_list:list[int] = []
  for i in range(start,end):
    if is_prime(i):
      prime_list.append(i)
  return prime_list   
#-----------------------------------
def date(day:int,month:int,year:int)->bool:
  days_in_moth = [31,28,31,30,31,30,31,31,30,31,30,31]
  
  if not (year>=0 and year<=2025):
    return False 
  
  if not (month>0 and month<=12):
    return False

  max_days = days_in_moth[month-1]
  if month==2 and is_year_leap(year):
    max_days=29
  
  if max_days < day:
    return False
 
  return True
#---------------------------------------------
import math
def square(a:int)->list[float]:
    return [
      a*4,
      a*a,
      a*math.sqrt(2)
      ]
#-----------------------------------------
