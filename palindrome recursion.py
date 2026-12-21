def palindrome(n,s,t):
    if n ==0:
        if s==t:
            return True
        else:
            return False
    return palindrome(n//10,s*10+n%10,t)
n = int(input())
s = 0
rev = palindrome(n,s,n)
print(rev)
    
