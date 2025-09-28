#-----------------------------------------#
def average_list_values(values:list[float])->float:
    if len(values)>0:
        sum=0
        for n in values:
            sum=sum+n
        return sum/len(values)     
    return 0
#-----------------------------------------#