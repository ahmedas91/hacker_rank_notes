# %%
# duplicates(['a', 'b', 'a', 'c', 'b', 'a'])                      # ['a', 'b', 'a']
# duplicates_within([('x', 1), ('y', 2), ('x', 4), ('x', 20)], 5)   # [('x', 4)]
# %%
board = [[0, 0, 0, 0, 0],
         [0, 1, 2, 0, 0],
         [0, 2, 1, 0, 0],
         [0, 0, 0, 1, 0],
         [0, 0, 0, 0, 1]]

# %%
board[3][3]
# %%
def wins(board, row, col, n):
    player = board[row][col]
    r_n, c_n = len(board), len(board[0])
    for r_d, c_d in [[1,0], [0,1], [1,1], [1,-1]]:
        count = 1

        for r, c in [[r_d,c_d], [r_d*-1,c_d*-1]]:
            position = [row+r,col+c]
            while 0<=position[0]<r_n and 0<=position[1]<c_n and board[position[0]][position[1]] == player:
                position[0] += r
                position[1] += c
                count += 1
            if count >= n:
                return True
    return False

# %%
wins(board, 3, 3, 4)
