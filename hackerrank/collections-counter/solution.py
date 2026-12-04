# Enter your code here. Read input from STDIN. Print output to STDOUT
from collections import Counter
x = int(input())
avail = Counter(map(int,input().split()))
cust = int(input())
total = 0
for _ in range(cust):
    size,price = map(int,input().split())
    if avail[size] > 0:
        total += price
        avail[size] -= 1
print(total)
