def isprime(n,i):
    if(n%i==0):
        return False
    if(i>n//2):
        return True
    return isprime(n,i+1)
n = int(input())
x = isprime(n,2)
print(x)
