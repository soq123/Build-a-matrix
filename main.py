# add a limit to amount of rows and columns
# depending on the number you pick for row and col add that many []


rows = int(input("Enter how many rows you would like: "))
columns = int(input("Enter how many columns you would like: "))




def grid(row,col):
    matrix = [["" for _ in range(col)] for _ in range(row)]
    for r in range(row):
        for c in range(col):
            value = input(f"Enter value for row {r+1}, col {c+1}: ")
            matrix[r][c] = value
    return matrix
    


print(grid(rows,columns))


