# https://open.kattis.com/problems/ofugsnuid

X = int(input())

list = [0] * X

for i in range(X):
    list[i] = int(input())

list = list[::-1]

for i in range(X):
    print(list[i])
