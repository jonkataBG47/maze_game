import random
def fin_empty_fields(row,col,maze_data):
    empty_fields = [[a,b] for a in range(row) for b in range(col) if maze_data[a][b] == ' ' and not maze_data[a][b] == 'O']
    return random.choice(empty_fields)