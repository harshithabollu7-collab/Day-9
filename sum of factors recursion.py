def sumfact(n,i,s):
    if(i>n):
        return s
    if(n%i==0):
        s=s+i
    return sumfact(n,i+1,s)
n = int(input())
x = sumfact(n,1,0)
print(x)
