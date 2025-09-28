spisok = [1,-1,2,3,4,5,6,]

k=0
sorted=False
while not sorted:
    sorted =True
    k=k+1
    for i in range(len(spisok)-k):
        if spisok[i]>spisok[i+1]:
            aux=spisok[i]
            spisok[i]=spisok[i+1]
            spisok[i+1]=aux
            sorted=False
    print(spisok)        

print('au fost necesare ',k,' iteratii de sortare')
print(spisok)         
