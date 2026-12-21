def product(n,p):
    if(n==0):
        return p
    return product(n//10,(n%10)*p)
n = int(input())
p = 1
y = product(n,p)
print(y)
    
