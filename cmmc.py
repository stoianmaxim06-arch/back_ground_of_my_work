def maxABC (a:int, b:int, c:int) -> int:
    if a>=b and a>=c:
         return a
    if b>=c and b>=a:
         return b
    if c>=a and c>=b:
         return c
# ------------------------------------
def isMultipluComun (m:int, a:int, b:int, c:int) ->bool:
     return  (m%a==0) and (m%b==0) and (m%c==0) 
# ------------------------------------
def CMMC (a:int, b:int, c:int) ->int:
     max = maxABC(a,b,c)
     x = max
     while not isMultipluComun(x,a,b,c):
            x=x+max
    
     return x
# ------------------------------------     
print(CMMC(9,3,114))

