def fact(n,p,i):
    if(i==0):
        return p
    return fact(n,p*i,i-1)
n = int(input())
x = fact(n,1,n)
print(x)
