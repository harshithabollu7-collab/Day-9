s = "abaccdeeefeeda"
k = 3
mx = 0
d = {}
i = 0
j = 0
while(j<len(s)):
    if s[j] in d:
        d[s[j]] += 1
    else:
        d[s[j]] = 1
    while len(d) > k:
        d[s[i]] -= 1
        if d[s[i]] == 0:
            del d[s[i]]
        i += 1
    mx = max(mx,j-i+1)
    j+=1
print(mx)

