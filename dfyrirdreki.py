# https://open.kattis.com/problems/dfyrirdreki
# Had to look up how to even solve the math itself and identify how to determine the number of real roots a second degree polynomial has.

a = int(input())
b = int(input())
c = int(input())

X = (b ** 2) - (4 * a * c)

if X > 0:
    print(2)
elif X == 0:
    print(1)
else:
    print(0)
