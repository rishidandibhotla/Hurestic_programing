import random
def generate_unique_random_numbers(start, end, count):
    if count > (end - start + 1):
        raise ValueError("Count exceeds the number of unique values in the range.")

    return random.sample(range(start, end + 1), count)


start = 0
end = 15
count = 16

urn = generate_unique_random_numbers(start, end, count)
print(urn)
board = [[0,  0,  0,  0],
         [0,  0,  0,  0],
         [0,  0,  0,  0],
         [0,  0,  0,  0]]
print("   0   1   2   3 ")
for count, row in enumerate(board):
    print(count, row)
k = 0
for i in range(4):
    for j in range(4):
        board[j][i] = urn[k]
        k += 1
c = 0
z = None
i = 0
j = 0
while c<16:
    j = c // 4
    i = c % 4
    if board[j][i] == 0:
        z = (j,i)
        break
    c = c+1
print('zero is at',z)
print("   0   1   2   3 ")
for count, row in enumerate(board):
    print(count, row)
f = 1
nj = 0
ni = 0
while f < 100:
    print(f)
    d = input("enter the direction: ")
    if d == "down" and j > 0:
        nj, ni = j - 1, i
    elif d == "up" and j < 3:
        nj, ni = j + 1, i
    elif d == "right" and i > 0:
        nj, ni = j, i - 1
    elif d == "left" and i < 3:
        nj, ni = j, i + 1
    else:
        print("Invalid move.")
    f += 1
    print ( j , i , nj , ni)
    #temp = board[j][i]
    board[j][i] = board[nj][ni]
    board[nj][ni] =  0 #temp
    j = nj
    i = ni

    print("   0   1   2   3 ")
    for count, row in enumerate(board):
        print(count, row)
    required = [[1,  2,  3,  4],
                [5,  6,  7,  8],
                [9, 10, 11, 12],
                [13, 14, 15, 0]]

    if board == required:
        break0
