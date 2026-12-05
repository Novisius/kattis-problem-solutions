# https://open.kattis.com/problems/oddecho

x = int(input())

for i in range(x):
    if i%2 == 0:
        print(input())
    else:
        input()
