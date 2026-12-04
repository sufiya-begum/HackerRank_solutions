# Enter your code here. Read input from STDIN. Print output to STDOUT
from collections import defaultdict
n,m = map(int,input().split())
position = defaultdict(list)
for i in range(1,n+1):
    word = input().strip()
    position[word].append(str(i))
for _ in range(m):
    query = input().strip()
    if position[query]:
        print(" ".join(position[query]))
    else:
        print(-1)
