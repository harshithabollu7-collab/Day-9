def armstrong(n,p,d,t):
    if n ==0:
        if(t==p):
            return True
        else:
            return False
    return armstrong(n//10,p+(n%10)**d,d,t)
n = int(input())
d = len(str(n))
x = armstrong(n,0,d,n)
print(x)
    
