# cook your dish here
t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int,input().split()))
    mp = float('inf')
    total = 0
    for price in a:
        mp = min(mp, price)
        total += mp 
    print(total)
        
mp local
map local
max keyword
memoryview keyword
min keyword
cmp keyword
imp snippet
import keyword
compile keyword