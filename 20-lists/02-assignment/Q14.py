mat=[
    [1,2,3],
    [4,5,6]
]
total=0
for i in range(len(mat)):
    for j in range(len(mat[0])):
        total+=mat[i][j]

print(total)