# https://open.kattis.com/problems/aldur

y = int(input())
x = int(input())
z = 1000001

for i in range(y-1):
    z = int(input())
    if z < x:
        x = z

print(x)
