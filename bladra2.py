# https://open.kattis.com/problems/bladra2

v, a, t = map(int, input().split())

d = float((v * t) + (.5 * (a * (t ** 2))))

print(d)
