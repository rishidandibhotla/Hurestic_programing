def rook_steps(h, k):
    check_found = False
    for l in range(1, 8):
        r = []
        if h-l >= 0: r.append([k, h-l])
        if k+l <= 7: r.append([k+l, h])
        if k-l >= 0: r.append([k-l, h])
        if h+l <= 7: r.append([k, h+l])
        
        for m in r:
            if m[0] == j and m[1] == i:
                print("Rook gives check!")
                check_found = True
                break
        if check_found: break
    if not check_found: print("Rook: not a check")

def bishop_steps(z, a):
    check_found = False
    for l in range(1, 8):
        r = []
        if a-l >= 0 and z+l <= 7: r.append([a-l, z+l])
        if a+l <= 7 and z-l >= 0: r.append([a+l, z-l])
        if a-l >= 0 and z-l >= 0: r.append([a-l, z-l])
        if a+l <= 7 and z+l <= 7: r.append([a+l, z+l])
        
        for m in r:
            if m[0] == j and m[1] == i:
                print("Bishop gives check!")
                check_found = True
                break
        if check_found: break
    if not check_found: print("Bishop: not a check")

def knight_steps(b, c):
    r = []
    offsets = [[-1,-2], [-1,2], [2,-1], [-2,-1], [1,2], [1,-2], [2,1], [-2,1]]
    for off in offsets:
        row, col = c + off[0], b + off[1]
        if 0 <= row <= 7 and 0 <= col <= 7:
            r.append([row, col])
    check_found = False
    for m in r:
        if m[0] == j and m[1] == i:
            print("Knight gives check!")
            check_found = True
            break
    if not check_found: print("Knight: not a check")

def queen_steps(d, e):
    rook_steps(e, d)
    bishop_steps(e, d)

board = [[0, 1, 0, 1, 0, 1, 0, 1],
         [1, 0, 1, 0, 1, 0, 1, 0],
         [0, 1, 0, 1, 0, 1, 0, 1],
         [1, 0, 1, 0, 1, 0, 1, 0],
         [0, 1, 0, 1, 0, 1, 0, 1],
         [1, 0, 1, 0, 1, 0, 1, 0],
         [0, 1, 0, 1, 0, 1, 0, 1],
         [1, 0, 1, 0, 1, 0, 1, 0]]

i = 6
j = 4
board[j][i] = 5

print("   0  1  2  3  4  5  6  7")
for count, row in enumerate(board):
    print(count, row)

rook_steps(6, 0)
bishop_steps(2, 2)
knight_steps(5, 2)
