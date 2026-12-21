def fun(l,i):
    if(i<0):
        return
    x=l[i]
    fun(l,i-1)
    l[len(l)-1-i]=x
    return
l = [5,9,4,1,2]
x = fun(l,len(l)-1)
print(l)



