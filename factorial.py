# -------------------------
def factorial_n(n:int)->int:
    p=1
    for i in range(1,n+1):
        p=p*i
    return p
# -------------------------
def suma_n(n:int)->int:
    s=0
    for i in range(1,n+1):
        s=s+i
    return s
# -------------------------
print (factorial_n(10))
print (suma_n(10))
