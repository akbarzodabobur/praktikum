a = [1,2,3,4]
n = len(a)
s = 0
for i in range(n):
    s += a[i] * (n -1 - i)
print(s)
