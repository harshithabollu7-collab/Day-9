def fun(l,i,t):
    if(i>0 or l[i]>t):   
        return fun(l,i-1,t)
    if(l[i]<=t):
        return l.insert(i+1,t)
l = [2,4,5,7,9]
x = fun(l,len(l)-1,4)
print(x)
