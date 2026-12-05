# https://open.kattis.com/problems/skak

rook1, rook2 = map(int, input().split())
pawn1, pawn2 = map(int, input().split())

if pawn1 == rook1 or pawn2 == rook2:
    print(1)
else:
    print(2)
