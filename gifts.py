l = [5,6,6,7,7,6,7,5]
k = 2
mx = 0
d = {}
i = 0
j = 0
while(j<len(l)):
    if l[j] in d:
        d[l[j]] += 1
    else:
        d[l[j]] = 1
    while len(d) > k:
        d[l[i]] -= 1
        if d[l[i]] == 0:
            del d[l[i]]
        i += 1
    mx = max(mx,j-i+1)
    j+=1
print(mx)
